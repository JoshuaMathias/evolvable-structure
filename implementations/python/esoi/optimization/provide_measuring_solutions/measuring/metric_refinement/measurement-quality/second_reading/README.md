# Compare second readings

**Purpose:** Give metric owners and anyone choosing between options evidence that a label, grade or verdict does not depend on which reader gave it.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement Quality](../README.md) > Compare second readings

Part of [Measurement Quality](../README.md)

## [Compare second readings](README.md) ([`second-reading`](SPECS.md#second-reading))

**Approach:** Compare each reading in a sample with an independent second reading, and report how often the two differ.

**Application question:** Who else could judge this without knowing what the first person said?

**Out of scope:** What the readings mean, which the metric that uses them decides; and how many readings to sample, which is settled elsewhere by stopping once the range is narrow enough.

- **Problems:**
  - **[Measures not judged as measures](../SPECS.md#prob-measure-quality-unjudged):** A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
  - **[Results untrusted](../../../../../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- **Ideals:**
  - **[Checkable levels](../SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
  - **[Trustworthy evidence](../../../../../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- **Uses:** [Evolve Python code](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Rate a measure's specification](../measure_rating/README.md), [Define rating scales](../rating_scales/README.md)
- **Entry call:** `esoi.run("second-reading", ...)`
- **Selected implementation:** **[Weighted Kappa with a Bootstrap Interval](SPECS.md#second-readingkappa-bootstrap):** weighted_kappa measures agreement between two raters' levels on a scale, and bootstrap_interval gives its percentile bootstrap interval at stats.CONFIDENCE (95 percent, the one level every interval of the library shares) with a fixed seed, so it is the same every time.
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-compare-second-readings):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the Second reading method as specified. Intended measurement: whether two readers agree beyond chance. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/second_reading/agreement.py`](../../../../../leaderboard/second_reading/agreement.py), [`implementations/python/esoi/optimization/leaderboard/second_reading/interface.py`](../../../../../leaderboard/second_reading/interface.py)

### Top implementations of Compare second readings

| Implementation | Result | In use |
|---|---|---|
| Weighted Kappa with a Bootstrap Interval (`kappa-bootstrap`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](SPECS.md#metric-for-compare-second-readings)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Weighted Kappa with a Bootstrap Interval](SPECS.md#second-readingkappa-bootstrap)** | `second-reading:kappa-bootstrap` | weighted_kappa measures agreement between two raters' levels on a scale, and bootstrap_interval gives its percentile bootstrap interval at stats.CONFIDENCE (95 percent, the one level every interval of the library shares) with a fixed seed, so it is the same every time. | [`interface.py`](../../../../../leaderboard/second_reading/interface.py) | selected | [Evolve Python code](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Rate a measure's specification](SPECS.md#metric-for-compare-second-readings):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement Quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
