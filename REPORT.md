# What can a three-question learning check tell us?

**A reproducible simulation of two instructional sequences**  
Sravani Veerapareddy · Fieldbook · Educational design prototype

> **All 320 learner profiles are fictional.** Every outcome in this report comes from a seeded simulation. No classroom observations, participant records or visitor responses were collected for the analysis.

## Abstract

This methods demonstration compares two ways of introducing a concept. A learner either reads a worked explanation first or predicts an outcome first. The generator gives the prediction sequence a fixed advantage on the log-odds scale. The observed paired-score contrast is negative for the garden module and positive for the shadow module. Extreme assumptions about unobserved follow-up scores allow either sign in both modules. The exercise shows why an attractive chart alone cannot establish effectiveness.

## Research question and estimand

Within a single module, how much does the **average change in points** differ between sequences among simulated learners with both tests?

Each check consists of three binary items, worth one point each. For each complete case, gain equals After minus Before, ranging from −3 to +3 points. The contrast equals the mean gain in Predict first minus the mean gain in Read first. Positive numbers favour Predict first in that run. Practice scores are excluded.

The analysis treats modules separately. The groups consist of different simulated people. No comparisons by identity, location or language are possible.

## Data-generating process

The [generator and analysis](evaluation.py) use NumPy's default random generator with seed 2718. Each module receives 160 fictional cases, randomly permuted into two groups of 80. The generator creates three skill rows per case for **960 rows** overall.

1. Draw a latent ability value from a normal distribution with mean 0 and standard deviation 0.9.
2. Add skill-specific offsets of +0.20, −0.25 and −0.70. For shadows subtract another 0.15. Call this baseline value z.
3. Convert z to a probability with the logistic function, 1 ÷ (1 + exp(−z)). Draw a binary answer independently for each skill conditional on ability.
4. For After, increase z by 0.30 in Read first or 0.75 in Predict first. Draw fresh answers. The extra 0.45 is a **programmed assumption**. Its unit is log odds.
5. Hide the entire follow-up with probability 16% if Before totals 0 or 1, and 8% otherwise. This creates a scenario where missingness depends on prior performance.

The generator does not model item wording, a language effect, teacher differences, peer effects, device availability or a learning mechanism. No parameters were fitted to real learners.

### Data dictionary

| Field | Meaning |
|---|---|
| module | garden or shadows |
| case_id | Synthetic index 0–159 within a module. Combine with module to identify a case. |
| arm | read or predict |
| skill | Integer 0, 1 or 2 in the order in the [objective map](DESIGN.md) |
| pre | 0 or 1 before the lesson |
| post | 0 or 1 after the lesson, or null for missing follow-up |

## Analysis

SQLite groups by module-filtered case and strategy. A follow-up score requires all three items. The paired means use the **same people** at both time points. Each learner contributes one gain. A missing follow-up remains missing in the primary analysis.

For each module, sample the complete learners with replacement separately within each group, keeping the observed group sizes. Compute the difference in mean gains 4,000 times with bootstrap seed 2718. Use the 2.5th and 97.5th percentiles as a nominal 95% bootstrap interval. Resampling whole gains preserves the before/after pairing and the dependence between each person's three answers.

The interval addresses resampling variability for completers under this scenario. It does not correct selection into the complete cases, recover missing outcomes or validate the model assumptions.

## Results from the fixed simulation

### Paired scores out of three

| Module | Sequence | Assigned | Paired | Missing | Before | After | Mean gain |
|---|---|---:|---:|---:|---:|---:|---:|
| Garden | Read first | 80 | 74 | 6 | 1.338 | 1.676 | +0.338 |
| Garden | Predict first | 80 | 72 | 8 | 1.389 | 1.569 | +0.181 |
| Shadows | Read first | 80 | 67 | 13 | 1.463 | 1.537 | +0.075 |
| Shadows | Predict first | 80 | 70 | 10 | 1.314 | 1.929 | +0.614 |

In total, 283 of 320 simulated learners have both tests. The 37 incomplete cases are retained in the sensitivity analysis. Each displayed value is rounded independently.

| Module | Difference in paired gains | 95% bootstrap interval | All-assigned extreme bounds |
|---|---:|---:|---:|
| Garden | −0.157 | [−0.513, +0.200] | [−0.4375, +0.0875] |
| Shadows | +0.540 | [+0.157, +0.927] | [−0.0125, +0.8500] |

For Garden the complete-case interval contains zero despite the built-in advantage. For Shadows it lies above zero. A short bounded score, chance baseline imbalance and selective loss can influence observed gains. One simulation per module cannot identify which factor explains a difference.

### Sensitivity to missing tests

The final column changes the target to **all assigned cases**, keeping every known Before score. For the lower endpoint assign 0 to every missing Predict first follow-up and 3 to every missing Read first follow-up. For the upper endpoint reverse the assignments. In each case divide group totals by 80. The range describes possible completed-data contrasts for these records. It is a sensitivity bound without sampling uncertainty.

Both ranges include zero. The positive Shadows contrast could reverse under the extreme missing-score scenario. The bound is deliberately conservative and makes no claim that these extremes are plausible.

### Which ideas warrant another example?

| Module | Lowest pooled follow-up accuracy | Incorrect / paired | Proposed design revision |
|---|---|---:|---|
| Garden | Comparing plots | 85 / 146 | Contrast 12 m² plots, then hold the perimeter fixed and compare areas. |
| Shadows | Fair test | 76 / 137 | Show a flawed trial changing both distance and card size. Ask which change to undo. |

These are examples of how to use a dashboard for planning. The third item was programmed to be harder. A real revision would need teacher feedback and independent item review.

## Limitations and next study

Three questions give coarse scores, one per objective. The before and after forms have similar intentions but lack empirical calibration. A short interval cannot establish retention. Multiple illustrative contrasts and a single seed cannot support a confirmatory conclusion. Programmed response probabilities, selective attrition and the absence of classroom clustering limit interpretation.

A responsible next step would start with bilingual comprehension interviews and accessibility review under an approved protocol. A later trial could use counterbalanced equivalent forms, randomised sequence assignment, a preregistered primary contrast, appropriate cluster-aware uncertainty where necessary and a delayed transfer task. The [design specification](DESIGN.md) describes preparation and safeguards.

## Reproduce and inspect

From the repository root with dependencies installed, run `python evaluation.py`. It prints paired counts, means, per-skill percentages, bootstrap limits and extreme bounds for both modules. Run `python -m unittest discover -v` to compare SQL results with an independent Pandas aggregation and check the fixed estimates. See [installation](README.md#run-locally) for setup.

AI assistance supported the instructional draft, software, analysis implementation and writing. The numbers above are executable outputs or arithmetic from them.
