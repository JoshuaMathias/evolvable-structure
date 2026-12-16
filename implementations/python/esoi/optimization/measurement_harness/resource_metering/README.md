# Resource metering

**Purpose:** Counts what each case costs in time, model calls and money, and fails a case that exceeds the bounds a person will wait and pay for.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [measurement_harness](../README.md) > Resource metering

Part of [measurement_harness](../README.md)

## Resource metering (`resource-metering`)

- Out of scope: Whether a run is worth its cost, which Measurement policy decides.
- Delegates to: when-metrics-are-run
- Entry call: `esoi.run("resource-metering", ...)`
- Selected implementation: Call meter and run cost (`call-meter-and-run-cost`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/resource_metering/call_meter.py`](call_meter.py), [`implementations/python/esoi/optimization/measurement_harness/resource_metering/interface.py`](interface.py), [`implementations/python/esoi/optimization/measurement_harness/resource_metering/run_cost.py`](run_cost.py)

### Top implementations of Resource metering

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Call meter and run cost | `resource-metering:call-meter-and-run-cost` | CallMeter counts the model calls, tokens and source reads of a run and replays calls from a cassette (recorded model answers replayed, so a run makes no paid call); run_cost gives the dollar cost to record, from what the provider reported or else tokens times the configured price, and never a zero that reads as free when the cost is unknown. | [`interface.py`](interface.py) | selected |

## Metrics

- Measurement quality (`metric-resource-metering`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
