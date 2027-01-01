# Define rating scales

**Purpose:** Show readers how likely each rated thing is to fulfill its role, in a form a rater can see and a reader can dispute.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement Quality](../README.md) > Define rating scales

Part of [Measurement Quality](../README.md)

## [Define rating scales](README.md) ([`rating-scales`](SPECS.md#rating-scales))

**Approach:** Define each scale by what it rates, the fewest levels that separate decisions, and a phrase and meaning for every level and area, then rate the scale on rating quality.

**Application question:** What do you want to rate?

**Out of scope:** Deciding what the rated thing is worth; scoring anything that has no defined levels.

- **Problems:**
  - **[Role left out of the metric](../SPECS.md#prob-role-left-out):** A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
  - **[Level meaning misfits](../SPECS.md#prob-level-meaning-misfits):** A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
  - **[Measures not judged as measures](../SPECS.md#prob-measure-quality-unjudged):** A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
  - **[Metric measures a stand-in](../../../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Checkable levels](../SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
  - **[Role reflected](../SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **Uses:** [Apply a measure across intents](../metric_application/README.md), [Compare second readings](../second_reading/README.md), [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Choose approaches by likelihood](../../../../../../understanding/approach_choice/README.md), [Write specifications](../../../../../../understanding/specification_writing/README.md), [Measure leverage](../../../leverage/README.md), [Refine metrics toward owner value](../../README.md), [Measure screen quality](../../../screen_quality/README.md), [Measure structure fit](../../../structure_fit/README.md), [Rate a measure's specification](../measure_rating/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[rating_scale.py Form Check and Rating-Quality](SPECS.md#rating-scalesdefined-levels-and-rating-quality):** Checks a scale's form in code (the parser refuses an undefined part, and problem() reports a missing area meaning) and leaves judgement to rating-quality, which applies measurement-quality to the scale, so rating effort goes only to what code cannot check. Selected because: the only implementation.
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-define-rating-scales):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: each rating scale. Intended measurement: what the scale rates. Scale: rating-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human. Agreement of two raters on the same items is Second reading.
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/leverage_scale.py`](../../../../../leaderboard/leverage_scale.py), [`implementations/python/esoi/optimization/leaderboard/screen_quality_scale.py`](../../../../../leaderboard/screen_quality_scale.py), [`implementations/python/esoi/optimization/leaderboard/structure_fit_scale.py`](../../../../../leaderboard/structure_fit_scale.py)

### Top implementations of Define rating scales

| Implementation | Result | In use |
|---|---|---|
| rating_scale.py Form Check and Rating-Quality (`defined-levels-and-rating-quality`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](SPECS.md#metric-for-define-rating-scales)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[rating_scale.py Form Check and Rating-Quality](SPECS.md#rating-scalesdefined-levels-and-rating-quality)** | `rating-scales:defined-levels-and-rating-quality` | Checks a scale's form in code (the parser refuses an undefined part, and problem() reports a missing area meaning) and leaves judgement to rating-quality, which applies measurement-quality to the scale, so rating effort goes only to what code cannot check. Selected because: the only implementation. | no code yet | selected | [Apply a measure across intents](../metric_application/README.md), [Compare second readings](../second_reading/README.md), [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |

## Metrics

- **[Rate a measure's specification](SPECS.md#metric-for-define-rating-scales):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement Quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
