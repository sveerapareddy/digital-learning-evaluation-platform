"""Reproduce the simulation and check the instructional and privacy contracts."""

import base64
import re
import unittest
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd

from curriculum import LESSONS, worksheet
import evaluation as ev
import visuals


class ContentTests(unittest.TestCase):
    def test_every_skill_has_distinct_parallel_questions_in_both_languages(self):
        self.assertEqual(tuple(LESSONS), ev.MODULES)
        for unit in LESSONS.values():
            self.assertEqual(len(unit["skills"]), 3)
            self.assertEqual(len(unit["ideas"]), 3)
            for language in (0, 1):
                prompts = set()
                for stage in ev.STAGES:
                    self.assertEqual(len(unit[stage]), 3)
                    for question in unit[stage]:
                        prompts.add(question.prompt[language])
                        self.assertEqual(len({o[language] for o in question.options}), 3)
                        self.assertIn(question.answer, range(3))
                        self.assertTrue(question.why[language].strip())
                        if language:
                            self.assertRegex(question.prompt[language], "[ఀ-౿]")
                            self.assertRegex(question.why[language], "[ఀ-౿]")
                self.assertEqual(len(prompts), 9)

    def test_garden_key_matches_independent_calculations(self):
        expected = [
            f"{5*2} m²", f"{2*(4+3)} m", "4 m × 2 m",
            f"{3*6} m²", f"{2*(5+4)} m", "4 m × 4 m",
            f"{7*3} m²", f"{2*(6+4)} m", "6 m × 3 m",
        ]
        self.assertLess(2*(4+2), 2*(8+1))
        self.assertGreater(4*4, 6*2)
        self.assertLess(2*(6+3), 2*(9+2))
        for lang in (0, 1):
            answers = [q.options[q.answer][lang] for stage in ev.STAGES for q in LESSONS["garden"][stage]]
            self.assertEqual(answers, expected)

    def test_worksheet_places_all_explanations_after_page_break(self):
        for module in ev.MODULES:
            for lang in (0, 1):
                body, key = worksheet(module, lang).split("\f")
                self.assertIn(LESSONS[module]["paper"][lang], body)
                for stage in ev.STAGES:
                    for q in LESSONS[module][stage]:
                        self.assertIn(q.prompt[lang], body)
                        self.assertIn(q.why[lang], key)
                        self.assertNotIn(q.why[lang], body)

    def test_generated_svg_is_valid_and_self_contained(self):
        drawings = [visuals.cover(m) for m in ev.MODULES]
        drawings.extend(visuals.rays(d, "test") for d in range(30, 91, 10))
        drawings.extend(visuals.plot(a, b, "test") for a in range(2, 9) for b in range(1, 6))
        for drawing in drawings:
            data = base64.b64decode(re.search('base64,([^"]+)', drawing)[1])
            self.assertTrue(ET.fromstring(data).tag.endswith("svg"))
            self.assertNotIn(b"href", data)
            self.assertNotIn(b"script", data)


class StorageTests(unittest.TestCase):
    def setUp(self):
        self.db = ev.connect()
        self.addCleanup(self.db.close)

    def test_separate_sessions_and_module_reset(self):
        other = ev.connect()
        self.addCleanup(other.close)
        for module in ev.MODULES:
            ev.save(self.db, module, "pre", [0, 0, 0])
            self.assertFalse(ev.attempts(other, module))
        ev.clear(self.db, "garden")
        self.assertFalse(ev.attempts(self.db, "garden"))
        self.assertTrue(ev.attempts(self.db, "shadows"))

    def test_rejects_invalid_and_incomplete_checks(self):
        for picks in ([0, 0], [0, 0, None], [1, 0, 3], [1, 1, True], [-1, 0, 1]):
            with self.assertRaises(ValueError):
                ev.save(self.db, "garden", "pre", picks)
        for module, stage in (("other", "pre"), ("garden", "practice"), ("garden", "post")):
            with self.assertRaises(ValueError):
                ev.save(self.db, module, stage, [0, 0, 0])
        self.assertFalse(ev.attempts(self.db, "garden"))

    def test_repeated_submission_never_adds_points_or_silently_changes_history(self):
        for _ in range(2):
            ev.save(self.db, "garden", "pre", [1, 1, 2])
        with self.assertRaises(ValueError):
            ev.save(self.db, "garden", "pre", [1, 0, 2])
        self.assertEqual(ev.attempts(self.db, "garden"), {"pre": [(1, 1), (1, 0), (2, 1)]})

    def test_all_correct_and_all_wrong(self):
        for module in ev.MODULES:
            for shift in (0, 1):
                ev.clear(self.db, module)
                for stage in ev.STAGES:
                    picks = [(q.answer + shift) % 3 for q in LESSONS[module][stage]]
                    ev.save(self.db, module, stage, picks)
                    results = ev.attempts(self.db, module)[stage]
                    self.assertEqual(sum(correct for _, correct in results), 0 if shift else 3)


class SimulationTests(unittest.TestCase):
    def test_each_simulated_case_stays_in_one_strategy(self):
        frame = ev.simulate()
        pd.testing.assert_frame_equal(frame, ev.simulate())
        self.assertFalse(frame.equals(ev.simulate(123)))
        people = frame.groupby(["module", "case_id"])
        self.assertEqual(len(people), 320)
        self.assertTrue((people.arm.nunique() == 1).all())
        self.assertTrue((people.skill.nunique() == 3).all())
        self.assertTrue(people.post.count().isin([0, 3]).all())

    def test_sql_matches_independent_pandas_reduction(self):
        raw = ev.simulate()
        for module in ev.MODULES:
            summary, skills, difference, _, _ = ev.evaluate(module)
            paired = raw[raw.module == module].dropna()
            reference = paired.groupby(["arm", "case_id"])[["pre", "post"]].sum()
            for row in summary.itertuples():
                group = reference.loc[row.arm]
                self.assertEqual(len(group), row.paired)
                self.assertEqual(row.paired + row.missing, 80)
                self.assertAlmostEqual((group.post-group.pre).mean(), row.gain)
                self.assertEqual(skills[skills.arm == row.arm].missed.sum(), 3*len(group) - group.post.sum())
            self.assertAlmostEqual(difference, summary.gain.iloc[1] - summary.gain.iloc[0])

    def test_resampling_preserves_constant_gain(self):
        np.testing.assert_allclose(ev.bootstrap(np.zeros(4), np.ones(5)), (1, 1))

    def test_report_estimates_and_missing_score_bounds(self):
        expected = {
            "garden": ([-.1573, -.5131, .1997], [-.4375, .0875]),
            "shadows": ([.5397, .1567, .9273], [-.0125, .8500]),
        }
        for module, (results, extremes) in expected.items():
            summary, _, delta, interval, bounds = ev.evaluate(module)
            np.testing.assert_allclose([delta, *interval], results, atol=.00005)
            np.testing.assert_allclose(bounds, extremes)
            self.assertAlmostEqual(bounds[1]-bounds[0], 3*summary.missing.sum()/80)


if __name__ == "__main__":
    unittest.main()
