# Resource metering

**Purpose:** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Real measurement](../README.md) > Resource metering

Part of [Real measurement](../README.md)

## [Resource metering](README.md) (`resource-metering`)

**Approach:** Fail any case whose seconds or money pass a bound the owner set in advance. Price money at fixed prices, so a result never depends on a price that moved.

**Application question:** What is the most seconds and the most dollars one case may cost, and how many runs and which prices should settle it?

**Out of scope:** Judging whether a result is worth what it cost, or ranking methods by value for money.

- **Entry call:** `esoi.run("resource-metering", ...)`
- **Selected implementation:** **[Call meter and run cost](SPECS.md#resource-meteringcall-meter-and-run-cost):** CallMeter counts the model calls, tokens and source reads of a run and replays calls from a cassette (recorded model answers replayed, so a run makes no paid call); run_cost gives the dollar cost to record, from what the provider reported or else tokens times the configured price, and never a zero that reads as free when the cost is unknown.
- **Metric:** **[Measurement quality](SPECS.md#metric-for-resource-metering):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/resource_metering/call_meter.py`](call_meter.py), [`implementations/python/esoi/optimization/measurement_harness/resource_metering/interface.py`](interface.py), [`implementations/python/esoi/optimization/measurement_harness/resource_metering/run_cost.py`](run_cost.py)

### Top implementations of Resource metering

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-resource-metering)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Call meter and run cost](SPECS.md#resource-meteringcall-meter-and-run-cost)** | `resource-metering:call-meter-and-run-cost` | CallMeter counts the model calls, tokens and source reads of a run and replays calls from a cassette (recorded model answers replayed, so a run makes no paid call); run_cost gives the dollar cost to record, from what the provider reported or else tokens times the configured price, and never a zero that reads as free when the cost is unknown. | [`interface.py`](interface.py) | selected | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-resource-metering):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
