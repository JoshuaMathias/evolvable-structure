# Real-use replay

**Purpose:** Judges a system's handling of what people really asked, request by request, without moving their words outside the deployment that holds them.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [measurement_harness](../README.md) > Real-use replay

Part of [measurement_harness](../README.md)

## Real-use replay (`real-use-replay`)

- Out of scope: Judging a request whose state was not kept beyond what the request alone determines; and the readers' disagreement, which Second reading measures.
- Delegates to: second-reading
- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

### Top implementations of Real-use replay

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Replay inside the deployment | `real-use-replay:inside-the-deployment` | Not yet built. Recorded requests, tagged with what each needed, are replayed through the implementation inside the deployment and read there; only ids, tags and verdicts leave it. | no code yet |  |

## Metrics

- Measurement quality (`metric-real-use-replay`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
