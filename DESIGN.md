# Fieldbook · Instructional design specification

**Design question**  
How could a learner check a mathematical or scientific prediction on a shared phone, then continue on paper if the connection drops?

Fieldbook is a design prototype for grades 6–8 in English and Telugu. It combines a short prediction task, a visual model and three brief checks. The [scope](SCOPE.md) lists acceptance checks. The [evaluation report](REPORT.md) documents the separate synthetic study.

## 1. Analyse

The imagined learner can read short questions in one of the two languages, add and multiply whole numbers, and recognise a rectangle. A teacher or peer can support reading. A phone may be shared. A class might have paper, a pencil and only occasional connectivity. These are design assumptions. No needs assessment, field observation or interview took place.

The two modules use ordinary contexts with different reasoning demands. A vegetable plot makes the distinction between covering a surface and measuring its edge visible. A shadow introduces a controlled comparison. Both can be drawn by hand. Each can be completed independently.

Before a pilot, ask local teachers which units, Telugu terms and examples learners already use. Try the task on shared devices with local fonts, real network constraints and assistive technology. Ask learners to describe a diagram in their own words before accepting it as clear.

## 2. Design

### Learning objectives and assessment map

Each row represents one instructional objective. The item number repeats across the three checks. “After” uses a new example. The Bloom level describes the intended thinking, which can exceed what a single multiple-choice answer can demonstrate.

| Module and item | Observable objective | Bloom level | Before → practice → after | Verification beyond the quiz |
|---|---|---|---|---|
| Garden 1 | Compute the area of a rectangular bed in m². | Apply | 5 × 2 → 3 rows of 6 → 7 × 3 | Sketch rows and label one unit square. |
| Garden 2 | Calculate the length of the surrounding fence in m. | Apply | Perimeter of 4 × 3 → 5 × 4 → 6 × 4 | Trace and label all four sides. |
| Garden 3 | Compare two plots while holding area or perimeter fixed. | Analyse | Same area → same fence → same area | Explain why equal area can require unequal fencing. |
| Shadows 1 | Explain how an opaque object creates a dark region. | Understand | Blocking material → blocked rays → shadow location | Draw two boundary rays and identify the region between them. |
| Shadows 2 | Predict how moving a card changes shadow height. | Apply | Move toward source → select distance → move away | Predict the direction of change before moving the slider. |
| Shadows 3 | Identify what must stay constant to test one variable. | Analyse | Fixed controls → choose a trial → detect confounding | Explain why changing size and distance together weakens the comparison. |

One keyed response earns one point. A missed item prompts a review of that idea. A full score prompts an explanation to a partner. Neither proves mastery. The prompts in the last column are proposed teacher checks, separate from automated scoring.

### Suggested 15-minute session

| Time | Facilitation | Purpose |
|---|---|---|
| 0–3 min | Choose a language and attempt all three Before questions independently. | Bring prior knowledge to mind. Preserve the answer key until later. |
| 3–7 min | Ask for a prediction. Move one control at a time. Compare the number, diagram and paper sketch. | Make reasoning visible and link concrete and symbolic representations. |
| 7–10 min | Read the three explanations. Attempt Practice and discuss the feedback. | Encourage retrieval and correction before the final check. |
| 10–13 min | Try After independently with a fresh example. | Check immediate transfer to a similar task. |
| 13–15 min | Review one missed skill or explain one correct answer aloud. Export results if wanted. | Encourage self-monitoring and identify a next example. |

This schedule is an estimate. There is no countdown, leaderboard or forced pace.

### Instructional contrasts

The interactive lesson places a prediction prompt above the explanation. A teacher could instead introduce the worked example first. For a future comparison, the two sequences would use the same illustrations, questions, practice time and feedback. Only the order of the prediction and explanation would change. The app lets a learner scroll freely and makes no attempt to assign real visitors to conditions. The Educator view **simulates** these two sequences.

## 3. Develop

All bilingual copy, distractors, explanations and SVG illustrations were created for this prototype with AI assistance. The modules use no external textbook excerpts or student records. Both languages share a question identifier and answer index. A learner can switch languages without changing the selected answer. Native-speaker and subject-teacher review remain necessary.

**Garden model.** Each cell represents 1 m². The coloured outer line is the fence. The length and width controls allow integers from 2 to 8 and 1 to 5 respectively. The plot resizes to fit its frame. Compare counts and dimensions across settings because the on-screen scale may change. The initial 6 × 2 plot uses 16 m of fence. Switching to 4 × 3 preserves 12 m² while reducing the fence to 14 m.

**Shadow model.** A point light, an upright opaque 10 cm card and a parallel wall form similar triangles. The wall stays 120 cm from the source. For card distance d in centimetres, shadow height is 10 × 120 ÷ d. At 60 cm the shadow is 20 cm high. At 30 cm it is 40 cm high. A real extended light can produce soft edges. This model omits partial shadows, reflection and scattering.

| Likely confusion | Teaching move | Follow-up question |
|---|---|---|
| Treating square metres as metres | Shade the cells, then trace only the border. | Which quantity would you buy as rope? |
| Assuming the same area always means the same fence | Rearrange 12 squares into two and then three rows. | Which outer edges disappeared? |
| Thinking a shadow belongs on the light-facing side | Trace the straight paths that would reach the wall without the card. | Where is light missing now? |
| Changing card size and distance together | Repeat with the original card and move it only. | What did you keep the same? |

## 4. Implement

- **Connected learner** — open Lesson, select a language and complete the checks. Progress summarises only this module and session.
- **Intermittent access** — download the UTF-8 lesson before disconnecting. It includes the paper experiment, all nine questions, a page break and explanations. Print the key separately or cover it. A text editor and Telugu-capable font may be needed.
- **Shared device** — export only if appropriate. Clear each used module and close the session before handing over the device. Remove local files if they should not be shared.
- **Educator** — use the labelled simulation to discuss how missing results affect a comparison. The dashboard has no roster and never aggregates visitor responses.

### Accessibility and low bandwidth

Native form controls support keyboard use. Questions, answer choices and feedback remain text. Skill tables use row and column headers. Every instructional diagram has a text equivalent, and chart values are available as tables. Text mode skips the diagrams and Plotly rendering. Streamlit still needs a live connection for interaction. The saved worksheet is the independent offline path.

Before field use, check keyboard order, visible focus, screen-reader pronunciation in both languages, zoom, Telugu font fallback, 320 px layout, touch targets and worksheet printing. Screen-reader behaviour may depend on the browser and on language metadata in Streamlit widgets. No accessibility certification or measured bandwidth saving is claimed.

## 5. Evaluate and revise

The software tests check routing, translation coverage, answer keys, persistence, reset, simulation, calculations and uncertainty. A [synthetic comparison](REPORT.md) tests the educator workflow. Neither step validates learning in a classroom.

For a future study, obtain institutional and community approval, age-appropriate consent and assent, minimise data collection, pilot both language versions, counterbalance test forms and define a delayed transfer item. Record why participants cannot finish where appropriate. Predefine the unit of assignment, primary outcome, missing-data strategy and stop criteria before recruiting anyone. Revise materials after a teacher and learner debrief, then test again.

## Design references

- [Stanford Teaching Commons · Instructional design framework](https://teachingcommons.stanford.edu/teaching-guides/foundations-course-design/theory-practice/instructional-design-framework) informs the ADDIE sequence.
- [Cornell Center for Teaching Innovation · Bloom's taxonomy](https://teaching.cornell.edu/resource/blooms-taxonomy) informs the observable verbs and cognitive levels.

These references guide the design. The scenarios and learning materials are original.
