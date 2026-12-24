# Specifications of rating_scales

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### rating-scales

<!-- esoi-base: name=0d9cfb84 approach=65e57e2a purpose=37e481c1 description=683359e7 out_of_scope=a2a0a6af measures_of_success=4a802974 milestones=d8facbf6 parameters=95689037 inputs=8626cff9 outputs=96454810 application_question=34d99b4b problem_ids=7876da2d ideal_ids=b7b0a040 metric_ids=24648696 interface_name=f7d36577 implementations=a8f07ade selected=a8f07ade parent_problem_ids=afa12281 authoritative_metric_id=24648696 -->

> Chosen now: [rating_scale.py Form Check and Rating-Quality](#rating-scalesdefined-levels-and-rating-quality) (it is the one selected).

**Name:** Define rating scales

**Approach:** Define each scale by what it rates, the fewest levels that separate decisions, and a phrase and meaning for every level and area, then rate the scale on rating quality.

**Purpose:** Show readers how likely each rated thing is to fulfill its role, in a form a rater can see and a reader can dispute.

**Description:** Gives every rating a scale whose levels are each defined, so a rating states how likely the rated thing is to fulfill its role. A scale is judged on three things: its levels describe the quality, they separate the decisions, and two raters apply them the same way. Each rating carries its reason. Its area weights, level steps and pass bar are set by Weighing with a recorded reason, never as a bare number.

**Out of scope:** Deciding what the rated thing is worth; scoring anything that has no defined levels.

**Measures of success:** Share of published scales that pass rating quality before their ratings are shown; agreement between two raters rating the same items, as the share of items given the same level.

**Milestones:**
1. Rating quality of 1 (passes) for every scale an ESOI user publishes, checked before its ratings are shown to others (first: the Super Psychic Academy mentor scales).
2. Every scale that uses this solution takes its area weights, level steps and pass bar from a reason recorded by Weighing, so none is a bare number.

**Parameters:** scale (the text of the scale, with its levels, their meanings and its areas), rated_object (what the scale rates)

**Inputs:** metric (the metric whose values the scale defines)

**Outputs:** form_problems (the list of ways the scale's structure fails), rating_quality (a value from 0 to 1 for how well the scale is defined)

**Application question:** What do you want to rate?

**Problem ids:**
- [prob-role-left-out](../SPECS.md#prob-role-left-out) (Role left out of the metric)
- [prob-level-meaning-misfits](../SPECS.md#prob-level-meaning-misfits) (Level meaning misfits)
- [prob-measure-quality-unjudged](../SPECS.md#prob-measure-quality-unjudged) (Measures not judged as measures)

**Ideal ids:**
- [ideal-checkable-levels](../SPECS.md#ideal-checkable-levels) (Checkable levels)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Metric ids:**
- [metric-rating-quality](#metric-for-define-rating-scales)

**Interface name:** rating_scale

**Implementations:**
- [defined-levels-and-rating-quality](#rating-scalesdefined-levels-and-rating-quality) (rating_scale.py Form Check and Rating-Quality)

**Selected:** [defined-levels-and-rating-quality](#rating-scalesdefined-levels-and-rating-quality) (rating_scale.py Form Check and Rating-Quality)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id:** [metric-rating-quality](#metric-for-define-rating-scales)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Effects, Usage notes, Specializes, Parent ideal ids, Governs metric ids.

## Implementations

### rating-scales:defined-levels-and-rating-quality

<!-- esoi-base: name=dc8bc750 description=e1ccd723 advantages=c610fe94 disadvantages=44bce998 artifacts=af091c08 solution_id=732bf004 uses_solution_ids=f98b00a8 -->

**Name:** rating_scale.py Form Check and Rating-Quality

**Description:** Checks a scale's form in code (the parser refuses an undefined part, and problem() reports a missing area meaning) and leaves judgement to rating-quality, which applies measurement-quality to the scale, so rating effort goes only to what code cannot check. Selected because: the only implementation.

**Advantages:** Form is checked free; judgement is on defined levels.

**Disadvantages:** A writer rating its own scale is lenient.

**Artifacts:**
- `esoi.rate_scale(scale, ratings)`

**Solution id:** [rating-scales](#rating-scales) (Define rating scales)

**Uses solution ids:**
- [metric-application](../metric_application/SPECS.md#metric-application) (Apply a measure across intents)
- [second-reading](../second_reading/SPECS.md#second-reading) (Compare second readings)
- [evolve-without-breaking-dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Define rating scales

<!-- esoi-base: purpose=6fb083fa cascading_conditionals=bbb72a52 formula=acf0d50a solution_ids=732bf004 measuring_solution_ids=4cab97d8 parameters=c5f8e10c parent_metric_ids=15b06dda -->

**Metric id:** metric-rating-quality · **Measures:** [rating-scales](#rating-scales)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per scale: a level and reason for validity, reliability and economy on the rating-quality scale (an application of measurement-quality); the number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=rating-quality | tier=1 | by=either]
- review [kind=idea | scale=rating-quality | tier=2 | by=either]
- agreement [real=yes | sample=sample:1 | gate=all-pass | tier=3 | by=either]

**Solution ids:**
- [rating-scales](#rating-scales) (Define rating scales)

**Measuring solution ids:**
- [measure-rating](../measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: each rating scale. Intended measurement: what the scale rates. Scale: rating-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human. Agreement of two raters on the same items is Second reading.

**Parent metric ids:**
- [metric-measurement-quality](../measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
