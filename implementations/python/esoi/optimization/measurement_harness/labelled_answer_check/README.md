# Labelled-answer check

**Purpose:** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Real measurement](../README.md) > Labelled-answer check

Part of [Real measurement](../README.md)

## [Labelled-answer check](README.md) (`labelled-answer-check`)

**Approach:** Compare each answer with its case's label and accepted answers. For an implementation that learns, score only cases it did not learn from.

**Application question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?

**Out of scope:** How far the labellers disagree with each other.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measurement quality](SPECS.md#metric-for-labelled-answer-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### Top implementations of Labelled-answer check

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-labelled-answer-check)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Labelled cases scored against accepted answers](SPECS.md#labelled-answer-checklabelled-cases)** | `labelled-answer-check:labelled-cases` | Not yet built. Each answer is scored against its labelled case and the answers accepted for it; for an implementation that learns, labelled cases are split with a fixed seed into learn and test parts. | no code yet |  | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-labelled-answer-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
