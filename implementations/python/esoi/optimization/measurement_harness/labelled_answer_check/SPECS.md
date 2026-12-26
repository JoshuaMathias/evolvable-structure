# Specifications of labelled_answer_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../../SPECS.md#optimization)

## Solutions

### labelled-answer-check

<!-- esoi-base: name=66eafac8 approach=c42793fb purpose=15a254d1 description=ea6af5a4 out_of_scope=05c13723 measures_of_success=40e93fc7 milestones=75c8d91a limitations=e45a37c3 knowledge=f2fcb33d parameters=03e48b37 inputs=00dd3f06 outputs=509f08fc application_question=93a66dc0 specializes=585c7005 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=eb8e1cbd interface_name=a97eff91 implementations=63e2a7e2 selected=63e2a7e2 authoritative_metric_id=eb8e1cbd -->

> Chosen now: [Labelled Cases Scored against Accepted Answers](#labelled-answer-checklabelled-cases) (it is the one selected).

**Name:** Check answers against labels

**Approach:** Compare each answer with its case's label and accepted answers. For an implementation that learns, score only cases it did not learn from.

**Purpose:** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Description:** Gives an honest, repeatable accuracy figure for an implementation that answers questions with known correct answers. Every answer is checked against its case's label and the other answers the labellers accept, so a correct answer worded differently still counts. An implementation that learns from labelled cases is tested only on cases it did not learn from, so the figure predicts how it will do on new cases instead of rewarding memorizing. A repeat run gives the same figure.

**Out of scope:** How far the labellers disagree with each other.

**Measures of success:** The accepted share on test cases predicts the implementation's share on new cases, and a repeat run gives the same share.

**Milestones:** 1. Tier 1 (self-rating) of the measurement-quality metric, reached on one metric's cases with the accepted share reported and a repeat run giving the same share. Gap: no bar is decided by Weighing yet, so none is stated.

**Limitations:** An answer the labellers did not foresee is scored wrong until they accept it. Labels that are themselves wrong make the share wrong.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-labelled-answer-check-1 -->

**Parameters:** labelled_cases (The cases, each with its label, fixed before scoring), accepted_answers (The other answers the labellers accept for each case, fixed before scoring), parts (How many learn and test parts a learning implementation's cases are divided into; optional, only for one that learns), part_assignment (Which cases go in each part; optional, only for one that learns), seed (The fixed number that makes the parts the same each time; optional, only for one that learns)

**Inputs:** implementation (The implementation whose answers are scored)

**Outputs:** case_answers (Each case's answer, and whether it was accepted), accepted_share (The share of cases whose answer was accepted (on the test parts only, for an implementation that learns), from 0 to 1, higher is better), confusions (A table with one cell per pair of labels, counting how often the first label was answered where the second was the case's label. Counts on the diagonal are correct answers; fewer off-diagonal counts is better)

**Application question:** What would you accept as a right answer in each of your cases?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids:**
- [metric-labelled-answer-check](#metric-for-check-answers-against-labels)

**Interface name:** LabelledAnswerChecking

**Implementations:**
- [labelled-cases](#labelled-answer-checklabelled-cases) (Labelled Cases Scored against Accepted Answers)

**Selected:** [labelled-cases](#labelled-answer-checklabelled-cases) (Labelled Cases Scored against Accepted Answers)

**Authoritative metric id:** [metric-labelled-answer-check](#metric-for-check-answers-against-labels)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### labelled-answer-check:labelled-cases

<!-- esoi-base: name=97bcdcaf description=df3f14b9 advantages=538b2d09 disadvantages=cc91b39c artifacts=585e3069 solution_id=06a1716c uses_solution_ids=cd5d3589 -->

**Name:** Labelled Cases Scored against Accepted Answers

**Description:** Each answer of a function is held against the label of its case and is right, wrong or empty; where the label is empty, an empty answer is right. The cases are a table with one row per case and one column for the label. It compares two functions once, without a project, or measures them again whenever a case is added. What an empty answer is worth beside a wrong one can be set.

**Advantages:** A person's own examples are used as they are, wrong and empty answers are told apart, and the same check serves the first look and every later run.

**Disadvantages:** An answer has to say exactly what the label says. Other accepted answers, and learning from a part of the cases, are not built yet.

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/labelled_answer_check/interface.py::LabelledCases](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/labelled_answer_check/labelled_cases.py::judge](labelled_cases.py)
- [implementations/python/esoi/optimization/measurement_harness/labelled_answer_check/compare_functions.py](compare_functions.py)

**Solution id:** [labelled-answer-check](#labelled-answer-check) (Check answers against labels)

**Uses solution ids:**
- [evolve-without-breaking-dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Check answers against labels

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=06a1716c measuring_solution_ids=4cab97d8 parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 parameters=a1c40a65 -->

**Metric id:** metric-labelled-answer-check · **Measures:** [labelled-answer-check](#labelled-answer-check)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction:** The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the method rates it blind on the same scale.

**Solution ids:**
- [labelled-answer-check](#labelled-answer-check) (Check answers against labels)

**Measuring solution ids:**
- [measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parent metric ids:**
- [metric-measurement-quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: scoring answers against labelled cases. Intended measurement: how well an implementation answers cases it has not seen. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
