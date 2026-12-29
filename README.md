# Fieldbook

**Digital Learning Design & Evaluation Platform · Grades 6–8 · English and తెలుగు**

[**Open Fieldbook**](https://sravani-learning-evaluation.streamlit.app/) · [Try the offline geometry demo](https://sveerapareddy.github.io/digital-learning-evaluation-platform/) · [Instructional design](DESIGN.md) · [Research report](REPORT.md) · [Interview walkthrough](INTERVIEW.md)

Can two gardens cover the same ground but need different lengths of fence? Fieldbook invites learners to predict an answer, move a slider and check the reasoning. A second lesson explores how a shadow changes as an object moves. Both lessons work in English and Telugu and include a printable activity for intermittent connectivity.

![Fieldbook showing the illustrated garden module, language selector and baseline check](screenshots/overview.png)

[Telugu experiment](screenshots/telugu.png) · [Learner progress](screenshots/progress.png) · [Educator comparison](screenshots/educator.png) · [Mobile view](screenshots/mobile.png)

## Try a lesson

1. Select **Mathematics · A garden on a grid**. Answer three Before questions and press **Check my answers**.
2. Start with the 6 m × 2 m garden. Change it to 4 m × 3 m. The area stays at 12 m². Look for the two metres of fence you save.
3. Switch to **తెలుగు**. Try Practice, read the explanations and complete After. Open **Progress** to find a skill to revisit or save a CSV.
4. Select **Science · A moving shadow**. Move the card from 60 cm to 30 cm from the light. Explain what changed and what stayed fixed.
5. Try **Text mode** to omit graphics and charts. **Download offline lesson** saves a UTF-8 worksheet with an answer section.

The [standalone garden activity](docs/index.html) also runs locally. Save the HTML file and open it in a browser without a server. The full Streamlit app requires a live connection to its host.

## What the design tests

| Learning need | Design choice |
|---|---|
| Connect an everyday situation to a model | Change one dimension or distance at a time. Read the matching calculation beside the drawing. |
| Check understanding across a lesson | Three checks each contain a distinct question for each of three objectives. The two modules contain 18 questions, each available in both languages. |
| Plan a next step | Inspect correct and missed items, compare Before with After and read the explanation for each item. |
| Discuss uncertainty in instructional evaluation | Compare two sequences using a separate synthetic cohort and test how missing results could affect the conclusion. |

The [design specification](DESIGN.md) applies ADDIE and maps every item to an observable learning objective using Bloom's taxonomy. The [initial brief](SCOPE.md) sets the boundaries and acceptance checks.

## Educator view

**All educator results are simulated.** No learner activity from the app enters this comparison.

Select **Educator** and switch between modules. The scenario assigns 80 fictional learners per teaching sequence per module. It builds in an advantage for predicting before reading. The observed difference in average gains can still have either sign.

| Simulated module | Paired results | Predict first minus Read first | 95% bootstrap interval |
|---|---:|---:|---:|
| Garden | 146 / 160 | −0.157 points | [−0.513, +0.200] |
| Shadows | 137 / 160 | +0.540 points | [+0.157, +0.927] |

Each check is worth three points. Extreme assumptions about missing follow-up scores allow both positive and negative differences in both modules. These numbers demonstrate a calculation and provide no evidence of actual learning improvements. See the [research report](REPORT.md) for assumptions, denominators, uncertainty and limitations.

## Architecture

```mermaid
flowchart TD
    A["Streamlit · language and module"] --> B["Lesson and three checks"]
    C["Original bilingual curriculum"] --> B
    C --> D["Printable worksheet"]
    E["SVG models and text descriptions"] --> B
    B --> F[("SQLite · current session")]
    F --> G["Progress, feedback and CSV"]
    A --> H["Educator view"]
    I["Seeded NumPy simulation"] --> J[("Separate SQLite analysis")]
    J --> K["Pandas · paired scores and skill gaps"]
    K --> L["Bootstrap and missing-score bounds"]
    L --> H
    G --> M["Plotly charts and accessible tables"]
    H --> M
```

| File | Responsibility |
|---|---|
| [app.py](app.py) | Bilingual navigation, lesson stages, accessible tables, charts and downloads |
| [curriculum.py](curriculum.py) | Original parallel assessment forms, feedback, teaching notes and worksheet generator |
| [visuals.py](visuals.py) | Local vector illustrations, grid and ray geometry |
| [evaluation.py](evaluation.py) | SQLite scoring, simulation, SQL summaries and statistical calculations |
| [test_evaluation.py](test_evaluation.py) · [test_app.py](test_app.py) | Content, storage, arithmetic, inference and end-to-end Streamlit interaction checks |
| [browser_check.py](browser_check.py) | Desktop and mobile Chromium checks and screenshot capture |

## Run locally

Use Python 3.12. On macOS or Linux, run these commands from a terminal.

```bash
git clone https://github.com/sveerapareddy/digital-learning-evaluation-platform.git
cd digital-learning-evaluation-platform
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -v
python evaluation.py
python -m streamlit run app.py
```

On Windows PowerShell, create the environment with `py -3.12 -m venv .venv` and activate it with `.venv\Scripts\Activate.ps1`. Open the local URL printed by Streamlit, normally [localhost:8501](http://localhost:8501). No API keys, data downloads or separate database server are needed.

### Browser checks

With Streamlit running on port 8501, open a second terminal in the same directory and activate the virtual environment. The optional browser checks require a separate Chromium download.

```bash
python -m pip install playwright==1.55.0
python -m playwright install chromium
python browser_check.py
```

The checks write images to `outputs/`. Review screenshots for text wrapping and Telugu rendering before updating the gallery. Browser tests complement manual checks with keyboard and screen-reader users.

### Deployment

In Streamlit Community Cloud, create an app from a copy of this repository, select branch `main`, entry point `app.py` and Python 3.12. Keep [requirements.txt](requirements.txt) and the [theme](.streamlit/config.toml) in place. Verify a lesson, text mode, both languages and the labelled Educator view after deployment. The standalone companion can be published with GitHub Pages from the `docs/` directory on `main`.

## Privacy, limitations and authorship

Fieldbook asks for no names, contact information or school records. Submitted choices live in an in-memory SQLite database on the Streamlit host, isolated to the current session. Draft choices live in session state. A reload or disconnection can lose progress. Clear each used module on shared devices and handle downloaded files privately.

The prototype uses original educational content and fictional cases. Telugu language quality, curriculum alignment, accessibility and item difficulty require independent review before classroom use. Three-item checks cannot establish mastery or justify placement, eligibility or other high-stakes decisions.

**Sravani Veerapareddy** · [GitHub](https://github.com/sveerapareddy) · [LinkedIn](https://www.linkedin.com/in/sravaniveerapareddy/)

AI assistance supported instructional planning, bilingual drafting, illustration code, implementation, simulation, tests and documentation. Runtime scoring uses fixed answer keys. No generative AI service receives learner responses.
