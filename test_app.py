"""Streamlit integration tests, using simulated clicks and no network services."""

from pathlib import Path
import unittest

from streamlit.testing.v1 import AppTest

import evaluation as ev
from curriculum import LESSONS


class FieldbookTests(unittest.TestCase):
    def setUp(self):
        self.app = AppTest.from_file(str(Path(__file__).with_name("app.py")), default_timeout=20).run()
        self.addCleanup(self.app.session_state["db"].close)
        self.assertFalse(self.app.exception)

    def submit(self, picks):
        self.assertEqual(len(self.app.radio), 3)
        for question, choice in zip(self.app.radio, picks):
            question.set_value(choice)
        self.app.button(key="submit").click().run()
        self.assertFalse(self.app.exception)

    def test_incomplete_answer_does_not_advance(self):
        app = self.app
        app.radio[2].set_value(1)
        app.button(key="submit").click().run()
        self.assertTrue(app.warning)
        self.assertFalse(ev.attempts(app.session_state["db"], "garden"))

    def test_change_language_and_module_mid_question(self):
        app = self.app
        app.selectbox(key="module_0").select("shadows").run()
        app.radio[1].set_value(0).run()
        app.selectbox(key="language").select("తెలుగు").run()
        self.assertEqual(app.radio[1].options[0], "పెరుగుతుంది")
        self.assertEqual(app.radio[1].value, 0)
        app.selectbox(key="module_1").select("garden").run()
        self.assertIsNone(app.radio[1].value)
        app.selectbox(key="module_1").select("shadows").run()
        self.assertEqual(app.radio[1].value, 0)
        self.submit([2, 0, 1])
        app.slider(key="distance").set_value(30).run()
        app.selectbox(key="language").select("English").run()
        self.assertEqual(app.slider(key="distance").value, 30)
        self.assertTrue(any("40.0 cm" in block.proto.body for block in app.get("html")))

    def test_garden_experiment_and_progress_reset(self):
        app = self.app
        app.button_group[0].select("progress").run()
        self.assertTrue(app.info)
        app.button_group[0].select("lesson").run()
        self.submit([0, 0, 0])
        app.slider(key="length").set_value(4)
        app.slider(key="width").set_value(3).run()
        self.assertTrue(any("12 m²" in b.proto.body and "14 m" in b.proto.body for b in app.get("html")))
        for stage in ("practice", "post"):
            self.submit([q.answer for q in LESSONS["garden"][stage]])
        app.button_group[0].select("progress").run()
        self.assertTrue(any("+2 points" in b.value for b in app.markdown))
        self.assertTrue(app.get("plotly_chart"))
        app.button(key="clear").click().run()
        self.assertTrue(app.info)
        app.button_group[0].select("lesson").run()
        self.assertEqual([r.value for r in app.radio], [None]*3)

    def test_text_mode_and_simulated_dashboard(self):
        app = self.app
        app.toggle[0].set_value(True).run()
        self.assertFalse(any("data:image" in b.proto.body for b in app.get("html")))
        app.button_group[0].select("educator").run()
        self.assertEqual(app.metric[0].value, "-0.16")
        self.assertFalse(app.get("plotly_chart"))
        self.assertTrue(any("SIMULATED" in block.proto.body for block in app.get("html")))
        app.selectbox(key="module_0").select("shadows").run()
        self.assertEqual(app.metric[0].value, "+0.54")
        app.selectbox(key="language").select("తెలుగు").run()
        self.assertEqual(app.metric[0].value, "+0.54")
        self.assertFalse(app.get("plotly_chart"))
        self.assertFalse(app.exception)

    def test_science_complete_in_telugu_and_review_in_english(self):
        app = self.app
        app.selectbox(key="language").select("తెలుగు").run()
        app.selectbox(key="module_1").select("shadows").run()
        for stage in ev.STAGES:
            self.submit([q.answer for q in LESSONS["shadows"][stage]])
        app.button_group[0].select("progress").run()
        app.selectbox(key="language").select("English").run()
        self.assertEqual(app.title[0].value, "Your progress")
        self.assertTrue(any("+0 points" in b.value for b in app.markdown))
        self.assertEqual(len(ev.attempts(app.session_state["db"], "shadows")), 3)
        self.assertFalse(app.exception)


if __name__ == "__main__":
    unittest.main()
