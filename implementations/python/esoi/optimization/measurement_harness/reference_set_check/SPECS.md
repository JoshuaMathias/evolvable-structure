# Specifications of reference_set_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### reference-set-check

<!-- esoi-base: name=07dd924d description=065b0e32 purpose=cfe01ec5 approach=d72fd308 out_of_scope=52deae9f measures_of_success=0f3c650d milestones=eedd134b limitations=d1396219 knowledge=e5ca2615 parameters=e45ae483 inputs=03a701a6 outputs=f5382809 application_question=3245f18e problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=76dfcd70 implementations=7b0501a3 authoritative_metric_id=76dfcd70 delegates_to=e3b121c9 -->

> No implementation is selected yet.

**Name**: Reference-set check

**Description**: Decides whether a returned set holds every item that was needed, nothing that is forbidden, and no more than can be used. Compare the returned set with the listed needed items, the forbidden items and the cap, and pass it only when all three hold.

**Purpose**: Decides whether a returned set holds every item that was needed, nothing that is forbidden, and no more than can be used.

**Approach**: Compare the returned set with the listed needed items, the forbidden items and the cap, and pass it only when all three hold.

**Out of scope**: Whether a returned item is used, which the metric of the step that uses it sees; and the readers' disagreement on the lists, which Second reading measures.

**Measures of success**: Agreement between the readers' lists of needed and forbidden items, and cases whose verdict an owner accepts on reading the list.

**Milestones**: 1. A first implementation runs on one metric's cases. No code exists yet.

**Limitations**: A need no one listed is not seen; returning an item is not using it, which the metric of the step that uses it sees.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-reference-set-check-1 -->

**Parameters**: For each case, the needed items (some cases need none, and any item returned for them fails) and the forbidden items, each listed by one reader, with a sample listed again by a second reader; and the cap, from the limit of the step that uses the set.

**Inputs**: The returned set for each case.

**Outputs**: Pass or fail per case; needed items missed; forbidden items returned; recall and the share of returned items that were needed, as diagnostics; the readers' disagreement on the lists (from second reading).

**Application question**: What does each case need, what must never be returned, and how many items can the step that uses them take?

**Problem ids**:
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-reference-set-check](#metric-reference-set-check)

**Implementations**:
- [listed-items](#reference-set-checklisted-items) (Needed and forbidden items listed per case)

**Authoritative metric id**: [metric-reference-set-check](#metric-reference-set-check)

**Delegates to**:
- [second-reading](../../metric_refinement/measurement-quality/SPECS.md#second-reading) (Second reading)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### reference-set-check:listed-items

<!-- esoi-base: solution_id=86d2c9a8 name=8b0c1235 description=3c6527ea advantages=1ec355ab disadvantages=88fa3e71 -->

**Solution id**: [reference-set-check](#reference-set-check) (Reference-set check)

**Name**: Needed and forbidden items listed per case

**Description**: Not yet built. Each case lists its needed and forbidden items, and a returned set passes only when it holds every needed item, no forbidden item and no more than the cap.

**Advantages**: A pass or fail per case that names the item missed or wrongly returned.

**Disadvantages**: A need no one listed is not seen, and listing needs a reader per case.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-reference-set-check

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=86d2c9a8 measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [reference-set-check](#reference-set-check) (Reference-set check)

**Measuring solution ids**:
- [measure-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids**:
- [metric-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
