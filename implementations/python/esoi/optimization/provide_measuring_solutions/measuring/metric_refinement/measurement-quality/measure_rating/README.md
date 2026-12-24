# Rate a measure's specification

**Purpose:** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement Quality](../README.md) > Rate a measure's specification

Part of [Measurement Quality](../README.md)

## [Rate a measure's specification](README.md) ([`measure-rating`](SPECS.md#measure-rating))

**Approach:** Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently.

**Application question:** What measure do you rely on, and what is it meant to measure?

**Out of scope:** Ranking the implementations the measure is for; that is the measure's own job.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Role left out of the metric](../SPECS.md#prob-role-left-out):** A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
  - **[Measures not judged as measures](../SPECS.md#prob-measure-quality-unjudged):** A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
  - **[Data coverage unchecked](../SPECS.md#prob-data-coverage-unchecked):** Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
  - **[Perspectives unrecorded](../SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
  - **[Metric measures a stand-in](../../../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Checkable levels](../SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
  - **[Role reflected](../SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
  - **[Whole evidence in context](../SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
- **Uses:** [Define rating scales](../rating_scales/README.md), [Compare second readings](../second_reading/README.md), [Weigh metric parts](../../../../../measurement_harness/weighing/README.md), [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents), [Calibrate likelihoods](../likelihood_calibration/SPECS.md#likelihood-calibration), [Measure likelihood calibration](../likelihood_calibration/SPECS.md#measure-likelihood-calibration), [Observe outcomes of results](../likelihood_calibration/SPECS.md#outcome-observation)
- **Entry call:** No entry declared
- **Selected implementation:** **[Measurement-Quality Scale](SPECS.md#measure-ratingmeasurement-quality-scale):** The named scale measurement-quality (validity 0.5, reliability 0.25, economy 0.25; five levels; pass and floor Sound). Selected because: the only one with five defined levels in three areas.
- **Metric:** **[Measure measurement quality](SPECS.md#metric-for-rate-a-measures-specification):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** [(measure-measurement-quality, 1)]
  - **Measured by:**
    - **[Measure measurement quality](../measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### Top implementations of Rate a measure's specification

| Implementation | Result | In use |
|---|---|---|
| Measurement-Quality Scale (`measurement-quality-scale`) | not measured | selected |
| Metric-Fit Scale (`metric-fit`) | not measured |  |
| Coverage Record beside Each Rating (`coverage-record`) | not measured |  |
| Calibrated Likelihood (`likelihood_calibration`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure measurement quality](SPECS.md#metric-for-rate-a-measures-specification)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Calibrated Likelihood](../likelihood_calibration/README.md)** (sub-intent): Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Measurement-Quality Scale](SPECS.md#measure-ratingmeasurement-quality-scale)** | `measure-rating:measurement-quality-scale` | The named scale measurement-quality (validity 0.5, reliability 0.25, economy 0.25; five levels; pass and floor Sound). Selected because: the only one with five defined levels in three areas. | no code yet | selected | [Define rating scales](../rating_scales/README.md), [Compare second readings](../second_reading/README.md), [Weigh metric parts](../../../../../measurement_harness/weighing/README.md), [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |
| **[Metric-Fit Scale](SPECS.md#measure-ratingmetric-fit)** | `measure-rating:metric-fit` | The existing four-level metric-fit scale for whole metrics, with recorded ratings. | no code yet |  | none |
| **[Coverage Record beside Each Rating](SPECS.md#measure-ratingcoverage-record)** | `measure-rating:coverage-record` | With each measure rating, a short record: reachable data listed with the share used, and perspectives considered and named as missing. Not yet built. | no code yet |  | none |

## Metrics

- **[Measure measurement quality](SPECS.md#metric-for-rate-a-measures-specification):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement Quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
