"""Session-only learning records and a separate, reproducible simulation."""

from contextlib import closing
import sqlite3

import numpy as np
import pandas as pd

MODULES = ("garden", "shadows")
STAGES = ("pre", "practice", "post")
ARMS = ("read", "predict")
SEED = 2718
REPS = 4000


def connect():
    """Create one in-memory store per Streamlit session. Never cache this handle."""
    db = sqlite3.connect(":memory:", check_same_thread=False)
    db.execute("""
        CREATE TABLE responses (
            module TEXT NOT NULL CHECK(module IN ('garden', 'shadows')),
            stage TEXT NOT NULL CHECK(stage IN ('pre','practice','post')),
            skill INTEGER NOT NULL CHECK(skill BETWEEN 0 AND 2),
            choice INTEGER NOT NULL CHECK(choice BETWEEN 0 AND 2),
            correct INTEGER NOT NULL CHECK(correct IN (0,1)),
            PRIMARY KEY (module,stage,skill)
        )
    """)
    return db


def attempts(db, module):
    result = {}
    rows = db.execute("""
        SELECT stage,choice,correct FROM responses WHERE module=? ORDER BY skill
    """, (module,))
    for stage, pick, correct in rows:
        result.setdefault(stage, []).append((pick, correct))
    return result


def save(db, module, stage, picks):
    from curriculum import LESSONS

    if module not in MODULES or stage not in STAGES:
        raise ValueError("Unknown assessment")
    if len(picks) != 3 or any(type(p) is not int or p not in range(3) for p in picks):
        raise ValueError("Choose one answer per skill")
    history = attempts(db, module)
    if stage in history:
        if [p for p, _ in history[stage]] != list(picks):
            raise ValueError("Clear this module before starting another round")
        return
    if any(s not in history for s in STAGES[:STAGES.index(stage)]):
        raise ValueError("Complete the earlier assessments first")
    items = LESSONS[module][stage]
    with db:
        db.executemany("INSERT INTO responses VALUES (?,?,?,?,?)", [
            (module, stage, i, pick, int(pick == items[i].answer)) for i, pick in enumerate(picks)
        ])


def clear(db, module):
    with db:
        db.execute("DELETE FROM responses WHERE module=?", (module,))


def simulate(seed=SEED):
    """One row per simulated learner and skill. A learner belongs to one arm."""
    rng = np.random.default_rng(seed)
    rows = []
    for module in MODULES:
        arms = rng.permutation(np.repeat(ARMS, 80))
        for index, arm in enumerate(arms):
            ability = rng.normal(0, .9)
            base = ability + np.array([.2, -.25, -.7]) - .15 * (module == "shadows")
            # The advantage of prediction is an explicit scenario assumption.
            offset = .30 + (.45 if arm == "predict" else 0)
            before = rng.random(3) < 1 / (1 + np.exp(-base))
            after = rng.random(3) < 1 / (1 + np.exp(-(base + offset)))
            missing = rng.random() < .08 + .08 * (before.sum() < 2)
            for skill in range(3):
                rows.append((module, index, arm, skill, int(before[skill]),
                             None if missing else int(after[skill])))
    return pd.DataFrame(rows, columns=["module", "case_id", "arm", "skill", "pre", "post"])


def bootstrap(read, predict, seed=SEED):
    """Resample complete learners within arms, preserving pairing across tests."""
    rng = np.random.default_rng(seed)
    def replicate(gains):
        return rng.choice(gains, size=(REPS, len(gains)), replace=True).mean(axis=1)
    differences = replicate(predict) - replicate(read)
    return tuple(np.quantile(differences, [.025, .975]))


def evaluate(module):
    if module not in MODULES:
        raise ValueError("Choose a single module")
    with closing(sqlite3.connect(":memory:")) as db:
        simulate().to_sql("synthetic", db, index=False)
        # Only a complete set of three answers contributes to a post-test score.
        people = pd.read_sql_query("""
            SELECT arm, case_id, SUM(pre) AS pre,
                   CASE WHEN COUNT(post)=3 THEN SUM(post) END AS post
            FROM synthetic WHERE module=?
            GROUP BY arm, case_id ORDER BY arm, case_id
        """, db, params=(module,))
        skills = pd.read_sql_query("""
            SELECT arm, skill, COUNT(post) AS paired,
                   100.0 * AVG(pre) AS pre_pct, 100.0 * AVG(post) AS post_pct,
                   SUM(1-post) AS missed
            FROM synthetic WHERE module=? AND post IS NOT NULL
            GROUP BY arm, skill ORDER BY arm, skill
        """, db, params=(module,))
    output, gains, bounds = [], {}, {}
    for arm in ARMS:
        group = people[people.arm == arm]
        paired = group.dropna(subset=["post"])
        gains[arm] = (paired.post - paired.pre).to_numpy()
        # Two endpoints bound each arm using all assigned learners.
        bounds[arm] = [(group.post.fillna(score) - group.pre).mean() for score in (0, 3)]
        output.append(dict(arm=arm, assigned=len(group), paired=len(paired),
                           missing=len(group)-len(paired), pre=paired.pre.mean(),
                           post=paired.post.mean(), gain=gains[arm].mean()))
    contrast = gains["predict"].mean() - gains["read"].mean()
    limits = (bounds["predict"][0] - bounds["read"][1],
              bounds["predict"][1] - bounds["read"][0])
    return pd.DataFrame(output), skills, contrast, bootstrap(gains["read"], gains["predict"]), limits


if __name__ == "__main__":
    for module in MODULES:
        table, skills, effect, interval, bounds = evaluate(module)
        print(f"\nSIMULATED · {module}")
        print(table.round(4).to_string(index=False))
        print(skills.round(2).to_string(index=False))
        print(f"Difference {effect:+.4f}, 95% interval {interval}, sensitivity bounds {bounds}")
