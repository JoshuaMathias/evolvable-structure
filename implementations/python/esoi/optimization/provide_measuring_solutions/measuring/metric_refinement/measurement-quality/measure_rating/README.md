# Measure rating

**Purpose:** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement quality](../README.md) > Measure rating

Part of [Measurement quality](../README.md)

## [Measure rating](README.md) (`measure-rating`)

**Approach:** Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently.

**Application question:** What measure do you rely on, and what is it meant to measure?

**Out of scope:** Ranking the implementations the measure is for; that is the measure's own job.

- **Entry call:** No entry declared
- **Selected implementation:** **[measurement-quality scale](SPECS.md#measure-ratingmeasurement-quality-scale):** The named scale measurement-quality (validity 0.5, reliability 0.25, economy 0.25; five levels; pass and floor Sound). Selected because: the only one with five defined levels in three areas. **Uses:** [Rating scales](../rating_scales/README.md), [Second reading](../second_reading/README.md), [Weighing](../../../../../measurement_harness/weighing/README.md).
- **Metric:** **[Measurement quality](SPECS.md#metric-for-measure-rating):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### Top implementations of Measure rating

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-measure-rating)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Calibrated likelihood](../likelihood_calibration/README.md)** (sub-intent): Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[measurement-quality scale](SPECS.md#measure-ratingmeasurement-quality-scale)** | `measure-rating:measurement-quality-scale` | The named scale measurement-quality (validity 0.5, reliability 0.25, economy 0.25; five levels; pass and floor Sound). Selected because: the only one with five defined levels in three areas. | no code yet | selected | [Rating scales](../rating_scales/README.md), [Second reading](../second_reading/README.md), [Weighing](../../../../../measurement_harness/weighing/README.md) |
| **[metric-fit scale](SPECS.md#measure-ratingmetric-fit)** | `measure-rating:metric-fit` | The existing four-level metric-fit scale for whole metrics, with recorded ratings. | no code yet |  | none |
| **[Coverage record beside each rating](SPECS.md#measure-ratingcoverage-record)** | `measure-rating:coverage-record` | With each measure rating, a short record: reachable data listed with the share used, and perspectives considered and named as missing. Not yet built. | no code yet |  | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-measure-rating):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
