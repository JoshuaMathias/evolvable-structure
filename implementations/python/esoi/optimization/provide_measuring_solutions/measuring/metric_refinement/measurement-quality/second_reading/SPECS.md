# Specifications of second_reading

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### second-reading

<!-- esoi-base: name=15b4f3a4 approach=5cd3a09f purpose=8ca3df3f description=981c405d out_of_scope=4b7e7f4e measures_of_success=92057c3d milestones=e771fb56 limitations=bd634d92 knowledge=ec353d7d parameters=9c6451d4 inputs=310eefe4 outputs=69d36eb0 application_question=79e97c7e specializes=585c7005 problem_ids=fea6f6de ideal_ids=6f674623 metric_ids=a97becb3 interface_name=5abd6891 implementations=189481a4 selected=189481a4 authoritative_metric_id=a97becb3 -->

> Chosen now: [Weighted Kappa with a Bootstrap Interval](#second-readingkappa-bootstrap) (it is the one selected).

**Name:** Compare second readings

**Approach:** Compare each reading in a sample with an independent second reading, and report how often the two differ.

**Purpose:** Give metric owners and anyone choosing between options evidence that a label, grade or verdict does not depend on which reader gave it.

**Description:** Shows whether a reading is reproducible, not whether it is right, so no known correct answer is needed. A sample of readings is judged again by an independent reader, a person when the first reader is a model. The report gives the agreement rate, a chance-corrected score (kappa) and the cases that differed, each with a 95 percent range.

**Out of scope:** What the readings mean, which the metric that uses them decides; and how many readings to sample, which is settled elsewhere by stopping once the range is narrow enough.

**Measures of success:** Agreement, kappa (agreement corrected for chance) and a 95 percent range for each, reported for every reading a selection rests on. The range keeps its 95 percent however often it is checked.

**Milestones:** 1. Second reading metric, reliability level: reach the next level on the measurement-quality scale by reporting ranges that keep their 95 percent however often they are checked. Today they hold only for one fixed sample.

**Limitations:** Two readers who share a blind spot agree on it, so agreement is not correctness. Tired readers and small samples lower trust in the rate. When the first reader is a model, the second reading needs human time.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] [context: the ESOI library, 2026-12-16] <!-- k-measurement-quality-12 -->

**Parameters:** first_reader (Who gave the readings being checked), second_reader (Who reads again, independent of the first reader), sample (The readings read again by the second reader; the count is chosen outside this solution)

**Inputs:** readings (The readings to check, with the first reader's label for each), levels (The ordered levels a reading can take)

**Outputs:** agreement (1 minus the disagreement rate between the two readers, from 0 to 1, higher is better), agreement_range (The lower and upper ends of the 95 percent bootstrap interval (a range found by resampling the readings) of the agreement, each from 0 to 1. It covers one fixed sample; a range valid however often it is checked is not yet built), disagreed_cases (The cases the two readers disagreed on, as a list), kappa (The quadratic-weighted kappa of the two readers' levels, which corrects for chance: 1 is perfect agreement, 0 is what chance gives, and it can go below 0), kappa_range (The 95 percent bootstrap interval of the kappa, with a fixed seed so it is the same every run. It covers one fixed sample)

**Application question:** Who will read these readings a second time?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measure-quality-unjudged](../SPECS.md#prob-measure-quality-unjudged) (Measures not judged as measures)
- [prob-measurements-untrusted](../../../../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

**Ideal ids:**
- [ideal-checkable-levels](../SPECS.md#ideal-checkable-levels) (Checkable levels)
- [ideal-trustworthy-evidence](../../../../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

**Metric ids:**
- [metric-second-reading](#metric-for-compare-second-readings)

**Interface name:** SecondReading

**Implementations:**
- [kappa-bootstrap](#second-readingkappa-bootstrap) (Weighted Kappa with a Bootstrap Interval)

**Selected:** [kappa-bootstrap](#second-readingkappa-bootstrap) (Weighted Kappa with a Bootstrap Interval)

**Authoritative metric id:** [metric-second-reading](#metric-for-compare-second-readings)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### second-reading:kappa-bootstrap

<!-- esoi-base: name=aabc91dd description=ebf2428e advantages=f12ce284 disadvantages=c4bf171b artifacts=127c4b4c solution_id=e3b121c9 uses_solution_ids=cd5d3589 -->

**Name:** Weighted Kappa with a Bootstrap Interval

**Description:** weighted_kappa measures agreement between two raters' levels on a scale, and bootstrap_interval gives its percentile bootstrap interval at stats.CONFIDENCE (95 percent, the one level every interval of the library shares) with a fixed seed, so it is the same every time.

**Advantages:** The same agreement and interval every time it is computed, with no model called.

**Disadvantages:** The bootstrap interval is a fixed-sample interval, not valid at every look, where the method asks for one that is; it reads agreement between levels of a scale, not the rate at which two readers' verdicts differ.

**Artifacts:**
- [implementations/python/esoi/optimization/leaderboard/second_reading/interface.py::KappaBootstrap](../../../../../leaderboard/second_reading/interface.py)
- [implementations/python/esoi/optimization/leaderboard/second_reading/agreement.py::bootstrap_interval](../../../../../leaderboard/second_reading/agreement.py)
- [implementations/python/esoi/optimization/leaderboard/second_reading/agreement.py::weighted_kappa](../../../../../leaderboard/second_reading/agreement.py)

**Solution id:** [second-reading](#second-reading) (Compare second readings)

**Uses solution ids:**
- [evolve-without-breaking-dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Compare second readings

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 formula=136ba1f4 solution_ids=e3b121c9 measuring_solution_ids=2b88aaea parameters=9bc1b08e parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Metric id:** metric-second-reading · **Measures:** [second-reading](#second-reading)

**Formula:** [(measure-measurement-quality, 1)]

> **Measured by:**
>
> - **Measure measurement quality** ([measure-measurement-quality](../measure_measurement_quality/SPECS.md#measure-measurement-quality)): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

**Purpose:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction:** The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the method rates it blind on the same scale.

**Solution ids:**
- [second-reading](#second-reading) (Compare second readings)

**Measuring solution ids:**
- [measure-measurement-quality](../measure_measurement_quality/SPECS.md#measure-measurement-quality) (Measure measurement quality)

**Parameters:**

- **Measure measurement quality** ([measure-measurement-quality](../measure_measurement_quality/SPECS.md#measure-measurement-quality))
  - **Question:** Which measure is being rated?
  - **Answer:** object: the Second reading method as specified

**Parent metric ids:**
- [metric-measurement-quality](../measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
