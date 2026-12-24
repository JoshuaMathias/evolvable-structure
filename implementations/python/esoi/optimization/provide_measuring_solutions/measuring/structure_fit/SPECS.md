# Specifications of structure_fit

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measuring Solutions](../SPECS.md#measuring)

## Problems

### prob-metric-blind-to-structure

<!-- esoi-base: name=6ddc0510 description=88b68c03 who_has_it=4ec9ba89 significance=0083e7e1 impediment=66b3cbd1 constraints=3032a51c workarounds=e2d8c076 solution_ids=12ca0c7a ideal_ids=9641941d parent_problem_ids=0b42a250 -->

**Name:** Progress lost behind a good result

**Description:** A metric reads what an implementation does now, so work that passes can sit in the wrong place, repeat what exists or have to be redone for the next change, and nothing in its result shows it.

**Who has it:** Intent owners, and the people and AI who build the next change on the last one.

**Significance:** On one extreme, each piece of work passes and the structure under them gets harder to change; on the other extreme, every principle is rated on every piece of work, and the ratings cost more than the mistakes they find.

**Impediment:** The cost of a poor structure is paid by the next change, after the metric has been run, and the author who repeats something is the one who did not know it exists.

**Constraints:** Ask only what can change a decision. Never add structure to a score that measures something else. Let code answer what code can.

**Workarounds:** Written rules that authors are expected to remember, and reviews after the work is done.

**Solution ids:**
- [measure-structure-fit](#measure-structure-fit) (Measure structure fit)

**Ideal ids:**
- [ideal-metric-sees-the-next-change](#ideal-metric-sees-the-next-change) (Foresighted measurement)

**Parent problem ids:**
- [prob-work-does-not-last](../../../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-metric-sees-the-next-change

<!-- esoi-base: name=8811e47c principle=902e548a state_description=d69a599f hints_of_measurement=85ab03ff problem_ids=03fe5d8b solution_ids=12ca0c7a parent_ideal_ids=357834a0 -->

**Name:** Foresighted measurement

**Principle:** A result is worth more when the next one can be built on it, and a measure that sees only the first rewards work that has to be done again.

**State description:** I set a stone on a wall I will not finish today. Before I let go, I feel that it lies flat on the one below and leaves a level face for the one above, and only then does it feel done. I step back and see that the whole wall is like this: each stone rests on another, and each is ready for the next. In spring someone I have never met goes on from where I stopped, and does not have to take a single stone down.

**Hints of measurement:** The share of changes that are later moved, merged or redone falls, while the effort spent on judging structure stays a small part of the work.

**Problem ids:**
- [prob-metric-blind-to-structure](#prob-metric-blind-to-structure) (Progress lost behind a good result)

**Solution ids:**
- [measure-structure-fit](#measure-structure-fit) (Measure structure fit)

**Parent ideal ids:**
- [ideal-lasting-progress](../../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### measure-structure-fit

<!-- esoi-base: name=d079957e approach=baa6b305 purpose=6adf1caf description=229e8c8f out_of_scope=845ad736 measures_of_success=a1bf7045 milestones=fdff8e6c limitations=83ed29ed knowledge=e2e0ff73 tags=5c7bc81a parameters=4943ef5d inputs=2282635f outputs=9b143464 effects=36c91fff usage_notes=31a36e43 application_question=3b45a69e specializes=585c7005 problem_ids=03fe5d8b ideal_ids=9641941d metric_ids=0744fc4b interface_name=ed420222 implementations=e3ea6a6a selected=b040cd4e authoritative_metric_id=0744fc4b milestones_sentence=e6fd2316 -->

> Chosen now: [Two Questions in One Reading](#measure-structure-fittwo-questions-one-call) (it is the one selected).

**Name:** Measure structure fit

**Approach:** Judge each change to a structure by whether it belongs where it is and whether it makes later progress easier, after every check that needs no judgement.

**Purpose:** Ensures a metric prefers the work that later progress can build on.

**Description:** A metric reads a result, and the framework's principles are about what that result leaves behind. One measure applies them all, so an improvement to it reaches every metric. Each principle is reduced to the cheapest thing that can apply it: a check that code runs, a rating that already exists, or one of two questions. A question is kept only when it can change a decision that no other question would. The two questions are answered in one reading, on five levels that name what to do next, from a brief that has to say what already exists. The answers are a gate and settle a near tie. They are never part of the score, so a good structure cannot hide a poor result, and a poor structure cannot hide behind a good one.

**Out of scope:** Whether the change works. How well a whole structure divides its work, which is read from the code without a rating. How clearly a specification is written.

**Measures of success:** Every mistake of structure that reached use is refused, and the change that mended it is accepted. Each of the two questions finds mistakes the other does not. The number of ratings stays below the number of changes that create structure.

**Milestones:**
- mistakes-refused [metric=metric-structure-fit@tier-4]
  - **Sentence:** Tier 4 passes: every mistake among the cases is refused, and at least nine in ten of all cases are right, by a model of the cheapest kind.
- settles-near-ties
  - **Sentence:** The selection of an implementation asks this measure when results are within the metric's noise, in every project, unless the metric states why not.
- thirty-changes-in-use [metric=metric-structure-fit@tier-5]
  - **Sentence:** Tier 5 passes: thirty changes made after the scale was written, in three or more projects, are judged as their owners later judge them.
- owners-agree [metric=metric-structure-fit@tier-final]
  - **Sentence:** The final tier: the changes it accepted were not moved, merged or redone within three months for a reason it could have seen.

**Limitations:** It judges what the brief says, so a brief that leaves out what exists, or describes the places wrongly, leads to a wrong rating. A value fixed in several places is sometimes accepted, and a fault of one question sometimes lowers both. Readings of a change near the pass level can differ. It cannot tell whether the stated places are themselves right.

**Knowledge:**
- The two questions are not one: cases exist that only the first refuses and cases that only the second refuses, and each kind was refused as expected. *(evidence; result:measure_structure_fit@2026-12-22)* <!-- k-structure-fit-1 -->
- A rating must be of what the change does and not of what was there before it. While the scale did not say so, a change that removed a copy was refused for a fault it had not made. *(lesson; result:measure_structure_fit@2026-12-22)* <!-- k-structure-fit-2 -->
- A reader who isn't told that calling something in another place is using it, and that tests and settings belong with what they serve, refuses sound changes for having parts with no place of their own. The long definitions need this said; the short prompt does not. *(lesson; result:measure_structure_fit@2026-12-22)* <!-- k-structure-fit-3 -->
- A short prompt that says what each level means in a few words judges as well as one that defines every level for each question. One open question with the same brief accepts far more mistakes, so the two questions earn their place and the long definitions do not. *(evidence; result:measure_structure_fit@2026-12-22)* <!-- k-structure-fit-4 -->
- Alternatives are intended: one solution, several implementations, a metric chooses. A brief that listed the sibling implementations as what already exists got alternatives refused as duplicates, so they are left out of it. Code written again from another solution is still a second copy. *(lesson; Joshua 2026-12-22)* <!-- k-structure-fit-5 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:**
- places (the places a change can go in this project, and what each is for)
- words (which prompt asks: the short one by default, or the one that defines every level for each question)

**Inputs:**
- change (what is added, moved or removed)
- solution (the purpose and scope of the solution it serves)
- next_priority (the next milestone it works toward)
- exists (what a search found that does the same or part of it)

**Outputs:**
- belongs (a level and its reason)
- builds (a level and its reason)
- score (one number between 0 and 1 that orders by belongs first)
- passed (whether both reach Sound)

**Effects:** reports_only (it reports, and what is in use changes only through the selection that asks it)

**Usage notes:** Applies to every metric by default. A metric that does not apply it records why. Rate only work that creates specifications or structure, and results a metric cannot tell apart. A refusal names the part to mend, so mend that part and rate again. The caller supplies the model.

**Application question:** What are the places a change can go in your project, and what is each one for?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-metric-blind-to-structure](#prob-metric-blind-to-structure) (Progress lost behind a good result)

**Ideal ids:**
- [ideal-metric-sees-the-next-change](#ideal-metric-sees-the-next-change) (Foresighted measurement)

**Metric ids:**
- [metric-structure-fit](#metric-for-measure-structure-fit)

**Interface name:** StructureFitMeasuring

**Implementations:**
- [two-questions-one-call](#measure-structure-fittwo-questions-one-call) (Two Questions in One Reading)
- [defined-levels](#measure-structure-fitdefined-levels) (Every Level Defined for Each Question)
- [one-open-question](#measure-structure-fitone-open-question) (One Open Question)

**Selected:** [two-questions-one-call](#measure-structure-fittwo-questions-one-call) (Two Questions in One Reading)

**Authoritative metric id:** [metric-structure-fit](#metric-for-measure-structure-fit)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

## Implementations

### measure-structure-fit:two-questions-one-call

<!-- esoi-base: name=cfd07000 description=a6113b2b advantages=02879f21 disadvantages=605bdfec artifacts=411f9f96 solution_id=12ca0c7a uses_solution_ids=2380fa8a -->

**Name:** Two Questions in One Reading

**Description:** A table says how each of the thirteen principles is applied: by rules the structure check already runs, by the ratings of metrics and specifications that already exist, or by one of two questions, Belongs and Builds. Free checks come first and a brief that lacks a part is not rated. Both questions are asked in one short prompt that says what each level means in a few words. The number orders by Belongs, and by Builds only among equals.

**Advantages:** Most principles cost nothing, because rules and ratings that exist already apply them. A refusal names the part that decides it, so the next step is clear. A principle, a level or a question is changed in one place.

**Disadvantages:** It depends on a brief whose list of what exists is complete. It sometimes lowers both questions for a fault of one.

**Artifacts:**
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/structure_fit/interface.py::TwoQuestionsOneCall](interface.py)
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/structure_fit/principles.py](principles.py)
- [implementations/python/esoi/optimization/leaderboard/structure_fit_scale.py](../../../leaderboard/structure_fit_scale.py)

**Solution id:** [measure-structure-fit](#measure-structure-fit) (Measure structure fit)

**Uses solution ids:**
- [rating-scales](../metric_refinement/measurement-quality/rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [structure-check](../../../../structure/structure_check/SPECS.md#structure-check) (Check the structure rules)
- [evolve-without-breaking-dependents](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### measure-structure-fit:defined-levels

<!-- esoi-base: name=7b9bcafd description=9fd97f0b advantages=f845aa3c disadvantages=d47203cd artifacts=382aa27a solution_id=12ca0c7a uses_solution_ids=732bf004 -->

**Name:** Every Level Defined for Each Question

**Description:** The table, the checks and the brief are the same. The prompt defines each of the five levels separately for Belongs and for Builds, has the reader name each part of the change and its place before giving a level, and asks for the lower level when in doubt.

**Advantages:** It names the question at fault more surely, and mistakes rarely pass it.

**Disadvantages:** It is about twice as long, and it refuses more sound changes, each of which costs a rework that was not needed.

**Artifacts:**
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/structure_fit/interface.py::defined_levels_prompt](interface.py)
- [implementations/python/evaluation/components/measure_structure_fit/impls/defined_levels.py](../../../../../evaluation/components/measure_structure_fit/impls/defined_levels.py)

**Solution id:** [measure-structure-fit](#measure-structure-fit) (Measure structure fit)

**Uses solution ids:**
- [rating-scales](../metric_refinement/measurement-quality/rating_scales/SPECS.md#rating-scales) (Define rating scales)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### measure-structure-fit:one-open-question

<!-- esoi-base: name=f4b8b9ca description=e63c21c3 advantages=3efbad14 disadvantages=0db13092 artifacts=0bbee2ce solution_id=12ca0c7a -->

**Name:** One Open Question

**Description:** The same brief is read with one question, whether the change is good structure that enables progress over time, answered yes or no with no levels.

**Advantages:** It is the shortest prompt, and needs no scale to be written or kept.

**Disadvantages:** It does not say which principle is broken or how far, so near ties stay tied, and what counts as good is the reader's own.

**Artifacts:**
- [implementations/python/evaluation/components/measure_structure_fit/impls/one_open_question.py](../../../../../evaluation/components/measure_structure_fit/impls/one_open_question.py)

**Solution id:** [measure-structure-fit](#measure-structure-fit) (Measure structure fit)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Measure structure fit

<!-- esoi-base: cascading_conditionals=ff492c97 formula=6d3b68c5 expiration=b9e3dea7 solution_ids=12ca0c7a measuring_solution_ids=06a1716c command=de0c70b9 parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=82d94e73 cascading_conditionals_rating=5921c0c9 cascading_conditionals_pass=09a24168 cascading_conditionals_when=1b1ed205 parameters=ac57a9eb -->

**Metric id:** metric-structure-fit · **Measures:** [measure-structure-fit](#measure-structure-fit)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Check answers against labels** ([labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before it is built, the implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Tests with no model: the scale defines every level for both questions, every principle is applied by a check, an existing rating or a question, a reply that cannot be read is a failed call, and a near tie is settled as specified.
  - **Pass:** Every test passes.
  - **When:** On every change to the scale or the code.
- one-mistake [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One mistake that was made is read by a small model.
  - **Pass:** The mistake is refused by the question that finds it.
  - **When:** After the form tier passes.
- mistakes [sample=full | real=yes | gate=competitive | min-pass-rate=0.9 | tier=4]
  - **Instruction:** A small model reads each case: mistakes of structure that were made, the change that mended each, sound changes, and changes in which only one of the two questions finds the fault. A part of the cases is held out from the wording of the scale.
  - **Rating:** A case is right when a mistake is refused and a sound change accepted, and when the question a case names finds the fault.
  - **Pass:** No mistake is accepted, and at least nine in ten of all cases are right.
  - **When:** After the one mistake is refused, when the wording of the scale or the prompt changes.
- in-use [sample=sample:30 | real=yes | gate=competitive | min-pass-rate=0.9 | tier=5 | by=either]
  - **Instruction:** Thirty changes made after the scale was written, in three or more projects, are rated before they are made, and their owners judge them afterwards without seeing the rating.
  - **Pass:** At least nine in ten ratings match the owner's judgement.
  - **When:** After the mistakes tier passes, as changes are made.
- kept [sample=full | real=yes | tier=final | by=human]
  - **Instruction:** The changes it accepted are read three months later for whether they were moved, merged or redone for a reason the brief could have shown.
  - **When:** Three months after the in-use tier passes.

**Expiration:** Results expire when the wording of the scale, the prompt or the cases change; a tier's result otherwise stands.

**Solution ids:**
- [measure-structure-fit](#measure-structure-fit) (Measure structure fit)

**Measuring solution ids:**
- [labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Command:** esoi run measure_structure_fit --impl two_questions; esoi run measure_structure_fit --impl defined_levels; esoi run measure_structure_fit --impl one_open_question; esoi run measure_structure_fit --impl refuses_everything

**Parent metric ids:**
- [metric-evolvability](../../../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Check answers against labels** ([labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?
  - **Answer:** Labelled cases: changes to a structure whose mistake is known because it was later mended or was written with one fault. Accepted answers: whether the change passes, and which question finds the fault. Parts: cases the wording was adjusted on, and cases held out. Limits: a mistake is described by someone who knows it is one, so the brief states what the author may not have seen.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations.
