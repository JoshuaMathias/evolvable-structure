# Specifications of labelled_answer_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### labelled-answer-check

<!-- esoi-base: name=5ad4fe25 description=80860db7 purpose=2c7c431c approach=fb8fd1e2 out_of_scope=be7836f6 measures_of_success=3fc9a85a milestones=eedd134b limitations=49476c12 knowledge=f2fcb33d parameters=ff297228 inputs=1ebbe21e outputs=06613467 application_question=c87888b7 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=eb8e1cbd implementations=63e2a7e2 authoritative_metric_id=eb8e1cbd delegates_to=e3b121c9 -->

> No implementation is selected yet.

**Name**: Labelled-answer check

**Description**: Scores an implementation's answers against labelled cases and the answers the labellers accept, and, for one that learns from labelled cases, only on cases it did not learn from, so the result predicts new cases. Score each answer against its labelled case and the answers accepted for it; for an implementation that learns, split the labelled cases into learn and test parts and score each test part with what learned from the others.

**Purpose**: Scores an implementation's answers against labelled cases and the answers the labellers accept, and, for one that learns from labelled cases, only on cases it did not learn from, so the result predicts new cases.

**Approach**: Score each answer against its labelled case and the answers accepted for it; for an implementation that learns, split the labelled cases into learn and test parts and score each test part with what learned from the others.

**Out of scope**: How far the labellers disagree, which Second reading measures.

**Measures of success**: How far the result on cases an implementation did not learn from predicts its result on new cases.

**Milestones**: 1. A first implementation runs on one metric's cases. No code exists yet.

**Limitations**: An answer the labellers did not foresee is scored wrong until they accept it; a lead smaller than the labellers' disagreement (from second reading) is a best guess.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-labelled-answer-check-1 -->

**Parameters**: The labelled cases and the answers accepted for each, fixed before scoring; for an implementation that learns, the splits, with a fixed seed.

**Inputs**: The implementation and its labelled cases.

**Outputs**: Each case's answer and whether it was accepted; confusions by label.

**Application question**: Which labelled cases, which other answers do the labellers accept, and does the implementation learn from them?

**Problem ids**:
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-labelled-answer-check](#metric-labelled-answer-check)

**Implementations**:
- [labelled-cases](#labelled-answer-checklabelled-cases) (Labelled cases scored against accepted answers)

**Authoritative metric id**: [metric-labelled-answer-check](#metric-labelled-answer-check)

**Delegates to**:
- [second-reading](../../metric_refinement/measurement-quality/SPECS.md#second-reading) (Second reading)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### labelled-answer-check:labelled-cases

<!-- esoi-base: solution_id=06a1716c name=9fcf6ef2 description=dbd4dc67 advantages=cfdf827b disadvantages=fd20edc6 -->

**Solution id**: [labelled-answer-check](#labelled-answer-check) (Labelled-answer check)

**Name**: Labelled cases scored against accepted answers

**Description**: Not yet built. Each answer is scored against its labelled case and the answers accepted for it; for an implementation that learns, labelled cases are split with a fixed seed into learn and test parts.

**Advantages**: Because the accepted answers and the splits are fixed before scoring, the result predicts new cases.

**Disadvantages**: Labelling cases costs a person's time, and an answer the labellers did not foresee is scored wrong until they accept it.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-labelled-answer-check

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=06a1716c measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [labelled-answer-check](#labelled-answer-check) (Labelled-answer check)

**Measuring solution ids**:
- [measure-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids**:
- [metric-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
