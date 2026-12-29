# How to explain Fieldbook

Use this as a practice guide. Try each action yourself, then describe what you observed in your own words.

## A short introduction

> My education background led me to a practical design question. How can a learner explore an idea on a phone and continue on paper when connectivity is unreliable? Fieldbook offers original English and Telugu lessons about a garden and a shadow. Learners predict, test an idea, practise and see what to revisit. A separate simulation lets educators compare lesson sequences and examine how missing results affect the answer. I used AI assistance for content, code, tests and documentation. The project demonstrates instructional design and evaluation methods. It has no classroom outcome data.

## A two-minute demonstration

**First 30 seconds — make a prediction.** Open the garden lesson. Ask whether rearranging twelve square metres can reduce the fence length. Complete the Before questions. Set the sliders to 6 and 2, then 4 and 3. Multiplication gives 12 m² in both cases. Twice the sum of the sides drops from 16 m to 14 m.

**Next 30 seconds — explain accessibility.** Switch to Telugu. The explanation changes while the dimensions stay the same. Turn on Text mode to show the calculation without the diagram. Save the offline lesson. Open the file to show the paper activity and answer section. The full app still needs connectivity.

**Next 30 seconds — show learning progress.** Complete Practice and After. A response is worth zero or one. Each check has three questions. Progress shows the score and which idea to revisit. A single wrong answer could reflect wording or a guess. Ask for a spoken explanation before drawing conclusions.

**Final 30 seconds — question a result.** Open Educator and select Science. Point out the simulated label, then the +0.54-point difference. Of 160 fictional learners, 137 have both scores. Ask what could happen if the 23 missing outcomes were very different. The extreme bounds cross zero. Even the direction can change under that assumption.

## Follow one answer through the code

1. In [curriculum.py](curriculum.py), find the first garden Before question. Its options are 7, 10 and 14 m². The key is 1 because Python counts positions from zero.
2. In [app.py](app.py), `assessment` displays the language-specific labels. The chosen position is a number, so changing languages can preserve the answer.
3. In [evaluation.py](evaluation.py), `save` checks all three choices and writes them together to SQLite. The primary key allows one answer per skill, module and stage.
4. In [app.py](app.py), `progress` adds the three marks and shows the skill breakdown. The export contains results for that session and module.
5. In [evaluation.py](evaluation.py), `evaluate` uses a separate database populated by `simulate`. A visitor's answer has no path into the educator comparison.

## Likely questions

**Why ADDIE?**  
It links the problem to what gets evaluated. Analyse the assumed connectivity and language needs, design measurable objectives, develop examples, implement the bilingual flow, then evaluate the software and propose a real pilot. The needs are assumptions until validated locally.

**What does Bloom's taxonomy add?**  
It helps distinguish finding an area by applying a rule from analysing why two gardens need different fences. A multiple-choice answer gives limited evidence. I would also ask a learner to draw and explain the comparison.

**Why use a baseline?**  
It gives context for the final score. If someone changes from 1 to 3, the gain is +2. A person starting at 3 cannot gain further on this scale. That ceiling is one reason the score is a limited measure.

**How is a strategy comparison calculated?**  
Subtract each person's Before score from their After score. Average those changes separately for the two groups. Subtract the Read first average from the Predict first average. In Shadows, the unrounded values are about 0.6143 and 0.0746, giving about +0.5397 points.

**What is a bootstrap?**  
Imagine writing each complete learner's gain on one slip of paper. Draw slips with replacement from the same group until you have its original count. Repeat for the other group, then compare the two averages. Repeat 4,000 times and keep the middle 95% of differences. This describes variability among completers. Missing people require another analysis.

**Why can a simulation favour prediction yet show a negative garden result?**  
The generator raises the probability of a correct answer. It does not force every answer to be correct. With only three questions, finite groups and missing scores, one run can move in the opposite direction. The fixed seed makes that run reproducible.

**Why would a real study be different?**  
A real study requires appropriate approval, informed participation, accessible and independently reviewed items, a comparison designed before collecting data and a delayed measure. A simulation cannot establish what worked in an actual school.

**What did AI contribute?**  
AI assisted with the bilingual material, design, code, simulation, tests and documentation. The answer keys and statistical rules are visible in the source. Educators and bilingual reviewers still need to assess the content. Be specific about what you personally inspected, changed or tested.

## Three exercises before an interview

- Find two different rectangles with perimeter 16 m. Explain why the areas differ.
- In the shadow lesson, predict what happens at 40 cm before moving the slider. Use similar triangles to check your prediction.
- Run `python evaluation.py`. Find the number missing from each Garden sequence. Explain why a blank follow-up should not automatically become a zero.

**Check your reasoning**  
A 4 × 4 plot covers 16 m² and a 6 × 2 plot covers 12 m². A 10 cm card at 40 cm casts a 30 cm model shadow. The Garden simulation has six missing follow-ups in Read first and eight in Predict first. A blank records an unknown result.
