# Specifications of content_representation

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### content-representation

<!-- esoi-base: name=5b291533 approach=b6f50c3f purpose=6079dc4c description=abd9e2ca out_of_scope=bc0db6b3 measures_of_success=cc4f5550 milestones=f3ae9779 knowledge=5fa01a1d parameters=1fe33268 inputs=05141893 outputs=16175421 application_question=35343038 specializes=585c7005 problem_ids=f197b156 ideal_ids=82776a0b metric_ids=69771a1a interface_name=f7d36577 implementations=ef727053 selected=92b3d9f1 parent_problem_ids=afa12281 authoritative_metric_id=69771a1a -->

> Chosen now: [One Measure, Medium as a Parameter](#content-representationone-measure-medium-parameter) (it is the one selected).

> Inherited, and not written here: limitations from measure-by-perspective.

**Name:** Measure content representation

**Approach:** One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations.

**Purpose:** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.

**Description:** How likely a piece of content fulfills its role of conveying what its owner means to its audience, judged for precision, efficiency and clarity (the skill's principle 13).

**Out of scope:** Reach and results of the content, which each channel measures.

**Measures of success:** Applications of the measure passing their own ratings, and the owner's edits shrinking where it is applied (edit share).

**Milestones:**
1. Every application gives its own meaning per value.
2. A second medium (video or image) is rated, and its ratings show whether one measure serves it or it needs its own.

**Knowledge:** Joshua, 2026-12-15: content quality is the root, with writing quality and specification quality under it; the three areas do not depend on words. Also: a metric per content medium, or separate ones at the level of each problem, are both possible solutions, a strategic choice.

**Parameters:** medium (Medium), owner (Owner), audience (Audience and the background they bring), area_meanings (Each area's meaning per value)

**Inputs:** content (The content), stated_purpose (Its owner's stated purpose)

**Outputs:** area_ratings (A level and reason per area), number (The number), passes (Whether it passes)

**Application question:** What content do you make, for whom, and what must it convey?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-judgement-defined-per-use](../SPECS.md#prob-judgement-defined-per-use) (Judgement defined per use)

**Ideal ids:**
- [ideal-defined-once-applied-everywhere](../SPECS.md#ideal-defined-once-applied-everywhere) (Defined once, applied everywhere)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Metric ids:**
- [metric-content-representation](#metric-for-measure-content-representation)

**Interface name:** rating_scale

**Implementations:**
- [one-measure-medium-parameter](#content-representationone-measure-medium-parameter) (One Measure, Medium as a Parameter)
- [measure-per-medium](#content-representationmeasure-per-medium) (A Measure per Medium)
- [measure-per-problem](#content-representationmeasure-per-problem) (Separate Measures per Problem)

**Selected:** [one-measure-medium-parameter](#content-representationone-measure-medium-parameter) (One Measure, Medium as a Parameter)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id:** [metric-content-representation](#metric-for-measure-content-representation)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids.

## Implementations

### content-representation:one-measure-medium-parameter

<!-- esoi-base: name=2f1ba448 description=201c12e7 advantages=2de6dc5e disadvantages=a7b3f0bf solution_id=130eea87 uses_solution_ids=cd5d3589 -->

**Name:** One Measure, Medium as a Parameter

**Description:** content-quality is the measure; writing-quality is its application for words, shared by its own applications (specification quality, site language, public pieces). Selected because: the simplest that serves every current use (principle 12); only words are rated today.

**Advantages:** One set of meanings to refine; a new medium needs only an application.

**Disadvantages:** If what makes a video good differs in kind from words, its application will strain the three areas.

**Solution id:** [content-representation](#content-representation) (Measure content representation)

**Uses solution ids:**
- [evolve-without-breaking-dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### content-representation:measure-per-medium

<!-- esoi-base: name=a11f2ea0 description=0540bf5b advantages=c6982224 disadvantages=4990abcf solution_id=130eea87 -->

**Name:** A Measure per Medium

**Description:** A sub-intent with one solution per medium (writing, video, image), each with its own measure and areas.

**Advantages:** Each medium's definition of best in its own terms.

**Disadvantages:** More structure before a second medium is rated; meanings drift apart.

**Solution id:** [content-representation](#content-representation) (Measure content representation)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### content-representation:measure-per-problem

<!-- esoi-base: name=94d19e5a description=5a5feb99 advantages=d6a02db0 disadvantages=3b0c087f solution_id=130eea87 -->

**Name:** Separate Measures per Problem

**Description:** No shared content measure: each problem that needs content judged (specifications lose intent, a site loses a skeptical visitor) gets its own measure beside the others.

**Advantages:** Each measure fits its problem exactly.

**Disadvantages:** The judgement is defined per use, the problem this intent exists to solve.

**Solution id:** [content-representation](#content-representation) (Measure content representation)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Measure content representation

<!-- esoi-base: purpose=8ab2bb6f cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=130eea87 measuring_solution_ids=4cab97d8 parameters=41a02a1e parent_metric_ids=2d3a7ac8 -->

**Metric id:** metric-content-representation · **Measures:** [content-representation](#content-representation)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per application of the content-quality measure: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]

**Solution ids:**
- [content-representation](#content-representation) (Measure content representation)

**Measuring solution ids:**
- [measure-rating](../measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: the content-quality measure and its applications (writing-quality, specification-quality, site language). Intended measurement: how likely content conveys its meaning to its audience. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

**Parent metric ids:**
- [metric-owner-representation](../../SPECS.md#metric-for-refine-metrics-toward-owner-value)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
