# Specifications of metric_application

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### metric-application

<!-- esoi-base: name=dd52edcc approach=696c4129 purpose=a371d563 description=65b02ce3 out_of_scope=22c8dab6 measures_of_success=28763dd5 milestones=4bfb499e knowledge=0f7c234f parameters=db79ef2e inputs=48464944 outputs=d57a5d9f application_question=40266f78 problem_ids=079044e6 ideal_ids=de4adef8 metric_ids=6dbdeb0c interface_name=f7d36577 implementations=4855ff6c selected=4855ff6c parent_problem_ids=afa12281 authoritative_metric_id=6dbdeb0c -->

> Chosen now: [Scale Adaptation in rating_scale.py](#metric-applicationscale-adaptation) (it is the one selected).

**Name:** Apply a measure across intents

**Approach:** An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words.

**Purpose:** Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.

**Description:** A measure is reused by answering its Application Question: what one rating is of, whose meaning counts, for which audience, and each area's own meaning for every value; its values, weights and pass stay as they are, and a pass may only be tightened.

**Out of scope:** Changing the measure itself: a change every application needs is made in the measure.

**Measures of success:** Judgements defined in more than one intent without one applying the other (target none); applications leaving an area on the measure's own words (target none).

**Milestones:**
1. Specification quality, the Super Psychic Academy site language and the content-quality skill apply one measure (2026-12-15, provisional).
2. The link is named for what it is (an application) in code and specifications.

**Knowledge:** Joshua, 2026-12-15: every application of the metric specifies its own version of meaning for each rating value; interface and application question fields help with this. The skill's metric-refinement:metric-hierarchy: one metric serves many solutions through its parameters.

**Parameters:** applied_measure (The applied measure), object (Object), owner (Owner), audience (Audience), area_meanings (Each area's meaning per value), tighter_pass (A tighter pass if wanted)

**Inputs:** application_text (The application text or CSV)

**Outputs:** applied_scale (A scale that rates on the measure's values with the application's meanings)

**Application question:** What do you want to rate, and for whom does it have to be good?

**Problem ids:**
- [prob-judgement-defined-per-use](../SPECS.md#prob-judgement-defined-per-use) (Judgement defined per use)
- [prob-level-meaning-misfits](../SPECS.md#prob-level-meaning-misfits) (Level meaning misfits)

**Ideal ids:**
- [ideal-checkable-levels](../SPECS.md#ideal-checkable-levels) (Checkable levels)
- [ideal-defined-once-applied-everywhere](../SPECS.md#ideal-defined-once-applied-everywhere) (Defined once, applied everywhere)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Metric ids:**
- [metric-metric-application](#metric-for-apply-a-measure-across-intents)

**Interface name:** rating_scale

**Implementations:**
- [scale-adaptation](#metric-applicationscale-adaptation) (Scale Adaptation in rating_scale.py)

**Selected:** [scale-adaptation](#metric-applicationscale-adaptation) (Scale Adaptation in rating_scale.py)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id:** [metric-metric-application](#metric-for-apply-a-measure-across-intents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Effects, Usage notes, Specializes, Parent ideal ids, Governs metric ids.

## Implementations

### metric-application:scale-adaptation

<!-- esoi-base: name=c85d21f7 description=09f7773e advantages=46894280 disadvantages=ba1921ba solution_id=18e3400a uses_solution_ids=cd5d3589 -->

**Name:** Scale Adaptation in rating_scale.py

**Description:** A scale text or CSV that starts with a named measure (`writing-quality; ...`, or a `builds on` row) replaces that measure's parts; values fixed, pass only raised; commits 82da7c1, 66e9d3f. Selected because: the only implementation.

**Advantages:** One mechanism for every application; equality tests keep specification quality unchanged.

**Disadvantages:** The code calls the link builds_on, a word for inheritance, not application; to rename once this intent's solutions are settled.

**Solution id:** [metric-application](#metric-application) (Apply a measure across intents)

**Uses solution ids:**
- [evolve-without-breaking-dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

## Metrics

### Metric for Apply a measure across intents

<!-- esoi-base: purpose=834e00ad cascading_conditionals=bbb72a52 formula=acf0d50a solution_ids=18e3400a measuring_solution_ids=4cab97d8 parameters=50ed154f parent_metric_ids=15b06dda -->

**Metric id:** metric-metric-application · **Measures:** [metric-application](#metric-application)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per application: a level and reason for validity, reliability and economy on the rating-quality scale; the number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=rating-quality | tier=1 | by=either]
- review [kind=idea | scale=rating-quality | tier=2 | by=either]
- agreement [real=yes | sample=sample:1 | gate=all-pass | tier=3 | by=either]

**Solution ids:**
- [metric-application](#metric-application) (Apply a measure across intents)

**Measuring solution ids:**
- [measure-rating](../measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: one application of a measure (its scale text or CSV with the meanings it gives each level). Intended measurement: what the measure applied rates. Scale: rating-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

**Parent metric ids:**
- [metric-measurement-quality](../measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
