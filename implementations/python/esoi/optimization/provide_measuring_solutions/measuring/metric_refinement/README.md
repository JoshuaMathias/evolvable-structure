# Refine metrics toward owner value

**Purpose:** Refine each metric toward what its intent owner values.

Breadcrumb: [Top](../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../README.md) > [Measuring Solutions](../README.md) > Refine metrics toward owner value

Part of [Measuring Solutions](../README.md)

## [Refine metrics toward owner value](README.md) ([`metric-refinement`](SPECS.md#metric-refinement))

**Approach:** Hold each metric to its intent owner's own judgement of what it should value, compare alternative forms of the metric by that judgement, and refine it wherever its results and that judgement differ.

**Application question:** What metric should better reflect what you value, and on what scale will you rate how well it does?

**Out of scope:** What the intent owner should value; this solution represents their judgement and does not form it. It's also not a metric of a metric without end: the owner's own rating is where it stops.

- **Problems:**
  - **[Metric measures a stand-in](../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
  - **[Measure restated per metric](../SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
  - **[Best alternative unknown](../../../../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- **Ideals:**
  - **[Faithful measurement](../../../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
  - **[Humble selection](../../../SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
  - **[Measure defined once](../SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Uses:** [Compare implementations by metric](../../../leaderboard/README.md)
- **Used by:** [Provide measuring solutions](../../README.md)
- **Entry call:** `esoi.record_tier_one`
- **Selected implementation:** **[Fit Rated by the Intent Owner](SPECS.md#metric-refinementowner-rated-fit):** The intent owner, or an AI acting as them whom a person can override, rates each metric on a scale whose every value is defined: how fully it covers the solution's purpose, how well it resists being satisfied without serving that purpose, and how representative its cases are. Where a solution has alternative metrics, the ratings say which is used. The ratings are held by a metric of the metric, which names the metrics it rates, and rating stops there: that metric has no metric of its own.
- **Metric:** **[Prefer outputs pairwise](SPECS.md#metric-for-refine-metrics-toward-owner-value):** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Prefer outputs pairwise](../../../measurement_harness/pairwise_preference/README.md):** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.
      - **Parameters:** Criterion: which implementation the intent owner values more. Cases: pairs of implementations of one solution. Reader: the intent owner, judging each pair directly. Repeat sample: pairs the owner judges again, to count their agreement with themselves. The share of pairs the metric orders as the owner did is the result. Was the solution Owner representation (measure-owner-representation), now only these parameters. Purpose: Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values. Approach: Have the intent owner judge pairs of implementations directly, and count the pairs the metric orders as the owner did. Measures of success: The share of pairs the metric orders as the owner does, over all pairs judged, and the agreement of the owner with themselves when they judge the same pair again. Limitations: The owner's direct judgement is limited by what they can observe of an implementation, so a metric can be right where the owner is mistaken. Direct judgement costs the owner's attention, so only a sample of pairs is ever judged. A value the owner holds goes unseen where no two compared implementations differ in it.

### Top implementations of Refine metrics toward owner value

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Prefer outputs pairwise](SPECS.md#metric-for-refine-metrics-toward-owner-value)**. Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Measurement Quality](measurement-quality/README.md)** (sub-intent): All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.
- **[Measure content representation](measurement-quality/content_representation/README.md)** (solution with implementations): Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
- **[Hold knowledge in context](measurement-quality/contextual_knowledge/README.md)** (solution with implementations): Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.
- **[Settle what counts as evidence](measurement-quality/epistemology/README.md)** (solution with implementations): Settle what counts as enough evidence, and what counts as the best alternative, for an intent's owner and for every solution that measures on the owner's behalf.
- **[Measure measurement quality](measurement-quality/measure_measurement_quality/README.md)** (solution with implementations): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- **[Rate a measure's specification](measurement-quality/measure_rating/README.md)** (solution with implementations and parts below it): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
- **[Rate scale levels](measurement-quality/measure_rating_quality/README.md)** (solution with implementations): Give people who rely on a rating scale levels they can trust to guide their decisions.
- **[Set measure priorities from ideals](measurement-quality/measurement_philosophy/README.md)** (solution with implementations): Make a solution's measure priorities and each stage's required certainty follow what its ideals ask, so that no priority or stage threshold is set by hand.
- **[Apply a measure across intents](measurement-quality/metric_application/README.md)** (solution with implementations): Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.
- **[Define rating scales](measurement-quality/rating_scales/README.md)** (solution with implementations): Show readers how likely each rated thing is to fulfill its role, in a form a rater can see and a reader can dispute.
- **[Compare second readings](measurement-quality/second_reading/README.md)** (solution with implementations): Give metric owners and anyone choosing between options evidence that a label, grade or verdict does not depend on which reader gave it.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Fit Rated by the Intent Owner](SPECS.md#metric-refinementowner-rated-fit)** | `metric-refinement:owner-rated-fit` | The intent owner, or an AI acting as them whom a person can override, rates each metric on a scale whose every value is defined: how fully it covers the solution's purpose, how well it resists being satisfied without serving that purpose, and how representative its cases are. Where a solution has alternative metrics, the ratings say which is used. The ratings are held by a metric of the metric, which names the metrics it rates, and rating stops there: that metric has no metric of its own. | no code yet | selected | [Compare implementations by metric](../../../leaderboard/README.md) |
| **[Metrics as Solutions in a Hierarchy of Their Own](SPECS.md#metric-refinementmetric-hierarchy)** | `metric-refinement:metric-hierarchy` | Each metric is a solution in an intent hierarchy of metrics, separate from the intent of the solution it serves. Its implementations are alternative forms of the metric, such as other weights, other cases or another way of judging, and they are compared by the metric's own metric: how often each orders implementations as the intent owner does when judging them directly. The best form is selected automatically, and one metric serves many solutions through its parameters. The intent owner's rating remains the first tier of each metric's own metric, which is where the hierarchy ends. | no code yet |  | none |

## Metrics

- **[Prefer outputs pairwise](SPECS.md#metric-for-refine-metrics-toward-owner-value):** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions](../../README.md)
- Intent: [Measuring Solutions](../README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation](measurement-quality/content_representation/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/contextual_knowledge](measurement-quality/contextual_knowledge/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/epistemology](measurement-quality/epistemology/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality](measurement-quality/measure_measurement_quality/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating](measurement-quality/measure_rating/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating_quality](measurement-quality/measure_rating_quality/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy](measurement-quality/measurement_philosophy/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/metric_application](measurement-quality/metric_application/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales](measurement-quality/rating_scales/README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/second_reading](measurement-quality/second_reading/README.md)
- Repository: [top README](../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
