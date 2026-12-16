# Reference-set check

**Purpose:** Decides whether a returned set holds every item that was needed, nothing that is forbidden, and no more than can be used.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [measurement_harness](../README.md) > Reference-set check

Part of [measurement_harness](../README.md)

## Reference-set check (`reference-set-check`)

- Out of scope: Whether a returned item is used, which the metric of the step that uses it sees; and the readers' disagreement on the lists, which Second reading measures.
- Delegates to: second-reading
- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

### Top implementations of Reference-set check

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Needed and forbidden items listed per case | `reference-set-check:listed-items` | Not yet built. Each case lists its needed and forbidden items, and a returned set passes only when it holds every needed item, no forbidden item and no more than the cap. | no code yet |  |

## Metrics

- Measurement quality (`metric-reference-set-check`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
