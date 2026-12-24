# Specifications of measure_rating

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### measure-rating

<!-- esoi-base: name=2d668707 approach=cac26836 purpose=260b2d2b description=24267ce9 out_of_scope=3d5ee508 measures_of_success=0b8e3e14 milestones=2ad96221 knowledge=18ba6ccf parameters=1da728fd inputs=9dc1fbb5 outputs=f1b4a287 application_question=1f36b7eb specializes=585c7005 problem_ids=265c1877 ideal_ids=ae9eb81c metric_ids=15b06dda interface_name=cde9a222 implementations=32b9f644 selected=678d10ef parent_problem_ids=afa12281 authoritative_metric_id=15b06dda -->

> Chosen now: [Measurement-Quality Scale](#measure-ratingmeasurement-quality-scale) (it is the one selected).

> Inherited, and not written here: limitations from measure-by-perspective.

**Name:** Rate a measure's specification

**Approach:** Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently.

**Purpose:** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Description:** Any measure (a metric, a rating scale, a set of cases, a check) is rated on whether its result reflects how likely the measured solution fulfills its role toward its intent's ideals (validity), whether that result repeats (reliability), and whether its cost buys a distinction a decision needs (economy).

**Out of scope:** Ranking the implementations the measure is for; that is the measure's own job.

**Measures of success:** Measures of this intent passing measurement quality, and how often a measure's selection matches the owner's (owner representation).

**Milestones:**
1. Every measure of this intent passes (Sound in all three areas).
2. Metric fit is rated on five levels and becomes an application of this one.

**Knowledge:**
- ESOI's specification structure carries Joshua's epistemology (objectivity relative and contextual; as much data as reasonably possible; quantitative comparison of alternatives; alternative perspectives) through the intent as context, knowledge and cascades, the solution and implementation split with one metric, and perspectives as implementations; three gaps were found and specified: knowledge context, data coverage, perspectives considered. *(assumption; person:Joshua, 2026-12-15: "Explain how my epistemology is applied to the ESOI spec structure", then "Specify all three" for the gaps.)* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-9 -->

**Parameters:** measure (The measure), intended_measurement (What it is meant to measure), rater (Who rates), scale (the scale it is rated on; measurement-quality by default), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Inputs:** measure_specification (The measure's specification), recorded_runs (Recorded runs)

**Outputs:** area_ratings (A level and a reason in each area), computed_number (The computed number), passes (Whether it passes)

**Application question:** What measure do you rely on, and what is it meant to measure?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-role-left-out](../SPECS.md#prob-role-left-out) (Role left out of the metric)
- [prob-measure-quality-unjudged](../SPECS.md#prob-measure-quality-unjudged) (Measures not judged as measures)
- [prob-data-coverage-unchecked](../SPECS.md#prob-data-coverage-unchecked) (Data coverage unchecked)
- [prob-perspectives-unrecorded](../SPECS.md#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Ideal ids:**
- [ideal-checkable-levels](../SPECS.md#ideal-checkable-levels) (Checkable levels)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)
- [ideal-whole-evidence](../SPECS.md#ideal-whole-evidence) (Whole evidence in context)

**Metric ids:**
- [metric-measurement-quality](#metric-for-rate-a-measures-specification)

**Interface name:** MeasureRating

**Implementations:**
- [measurement-quality-scale](#measure-ratingmeasurement-quality-scale) (Measurement-Quality Scale)
- [metric-fit](#measure-ratingmetric-fit) (Metric-Fit Scale)
- [coverage-record](#measure-ratingcoverage-record) (Coverage Record beside Each Rating)
- [likelihood_calibration](../likelihood_calibration/SPECS.md#likelihood_calibration) (Calibrated Likelihood)

**Selected:** [measurement-quality-scale](#measure-ratingmeasurement-quality-scale) (Measurement-Quality Scale)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id:** [metric-measurement-quality](#metric-for-rate-a-measures-specification)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids.

## Implementations

### measure-rating:measurement-quality-scale

<!-- esoi-base: name=09a1a9b1 description=10a0a3e0 advantages=ce9b6163 disadvantages=b7afcc87 artifacts=d91f4e56 solution_id=4cab97d8 uses_solution_ids=d61b9b28 -->

**Name:** Measurement-Quality Scale

**Description:** The named scale measurement-quality (validity 0.5, reliability 0.25, economy 0.25; five levels; pass and floor Sound). Selected because: the only one with five defined levels in three areas.

**Advantages:** Same five values as content and specification ratings, so levels read alike everywhere.

**Disadvantages:** Not yet rated against itself; metric fit's recorded ratings are on another scale.

**Artifacts:**
- `esoi.named_scale('measurement-quality')`

**Solution id:** [measure-rating](#measure-rating) (Rate a measure's specification)

**Uses solution ids:**
- [rating-scales](../rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [second-reading](../second_reading/SPECS.md#second-reading) (Compare second readings)
- [weighing-metric-parts](../../../../../measurement_harness/weighing/SPECS.md#weighing-metric-parts) (Weigh metric parts)
- [evolve-without-breaking-dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### measure-rating:metric-fit

<!-- esoi-base: name=58d5b03a description=c9dc18b0 advantages=b4511dde disadvantages=ba11a124 solution_id=4cab97d8 -->

**Name:** Metric-Fit Scale

**Description:** The existing four-level metric-fit scale for whole metrics, with recorded ratings.

**Advantages:** In use; ratings exist.

**Disadvantages:** Four levels on one question; not comparable with the five-level scales.

**Solution id:** [measure-rating](#measure-rating) (Rate a measure's specification)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### measure-rating:coverage-record

<!-- esoi-base: name=ba35c1d3 description=fa2b56b1 advantages=3f1acf72 disadvantages=0ab7b5ed solution_id=4cab97d8 -->

**Name:** Coverage Record beside Each Rating

**Description:** With each measure rating, a short record: reachable data listed with the share used, and perspectives considered and named as missing. Not yet built.

**Advantages:** Makes the first two epistemological values checkable for any measure.

**Disadvantages:** Listing what is reachable is itself a judgement; the record can be gamed by listing little.

**Solution id:** [measure-rating](#measure-rating) (Rate a measure's specification)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Rate a measure's specification

<!-- esoi-base: purpose=1cc3cdd7 cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=4cab97d8 measuring_solution_ids=4cab97d8 parameters=98029a55 parent_metric_ids=2d3a7ac8 -->

**Metric id:** metric-measurement-quality · **Measures:** [measure-rating](#measure-rating)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per measure: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]

**Solution ids:**
- [measure-rating](#measure-rating) (Rate a measure's specification)

**Measuring solution ids:**
- [measure-rating](#measure-rating) (Rate a measure's specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: each measure of the intent. Intended measurement: whether its result shows that the solution measured fulfils its role. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

**Parent metric ids:**
- [metric-owner-representation](../../SPECS.md#metric-for-refine-metrics-toward-owner-value)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
