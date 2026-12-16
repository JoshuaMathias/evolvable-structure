# Labelled-answer check

**Purpose:** Scores an implementation's answers against labelled cases and the answers the labellers accept, and, for one that learns from labelled cases, only on cases it did not learn from, so the result predicts new cases.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [measurement_harness](../README.md) > Labelled-answer check

Part of [measurement_harness](../README.md)

## Labelled-answer check (`labelled-answer-check`)

- Out of scope: How far the labellers disagree, which Second reading measures.
- Delegates to: second-reading
- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

### Top implementations of Labelled-answer check

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Labelled cases scored against accepted answers | `labelled-answer-check:labelled-cases` | Not yet built. Each answer is scored against its labelled case and the answers accepted for it; for an implementation that learns, labelled cases are split with a fixed seed into learn and test parts. | no code yet |  |

## Metrics

- Measurement quality (`metric-labelled-answer-check`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
