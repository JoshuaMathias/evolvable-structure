# Pairwise preference

**Purpose:** Decides, for each case, which of two implementations' outputs a reader prefers when the outputs have no pass or fail, so a challenger can be set against the current implementation.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [measurement_harness](../README.md) > Pairwise preference

Part of [measurement_harness](../README.md)

## Pairwise preference (`pairwise-preference`)

- Out of scope: Whether a reader's preferences repeat, which Second reading measures.
- Delegates to: second-reading
- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

### Top implementations of Pairwise preference

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Each pair read in both orders | `pairwise-preference:both-orders` | Not yet built. A reader sees the two outputs for a case once in each order; an implementation wins the case only when it is preferred in both orders, and otherwise the case is a tie. | no code yet |  |

## Metrics

- Measurement quality (`metric-pairwise-preference`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
