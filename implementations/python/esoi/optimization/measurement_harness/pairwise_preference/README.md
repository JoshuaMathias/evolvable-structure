# Pairwise preference

**Purpose:** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Real measurement](../README.md) > Pairwise preference

Part of [Real measurement](../README.md)

## [Pairwise preference](README.md) (`pairwise-preference`)

**Approach:** Prefer an output only when it wins in both presentation orders, so position cannot decide a case.

**Application question:** Which criterion, which reader and which sample of cases should decide the preference?

**Out of scope:** Judging whether either output is good enough on its own.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measurement quality](SPECS.md#metric-for-pairwise-preference):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### Top implementations of Pairwise preference

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-pairwise-preference)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Each pair read in both orders](SPECS.md#pairwise-preferenceboth-orders)** | `pairwise-preference:both-orders` | Not yet built. A reader sees the two outputs for a case once in each order; an implementation wins the case only when it is preferred in both orders, and otherwise the case is a tie. | no code yet |  | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-pairwise-preference):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
