# Apply a measure across intents

**Purpose:** Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement Quality](../README.md) > Apply a measure across intents

Part of [Measurement Quality](../README.md)

## [Apply a measure across intents](README.md) ([`metric-application`](SPECS.md#metric-application))

**Approach:** An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words.

**Application question:** What do you want to rate, and for whom does it have to be good?

**Out of scope:** Changing the measure itself: a change every application needs is made in the measure.

- **Problems:**
  - **[Judgement defined per use](../SPECS.md#prob-judgement-defined-per-use):** Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.
  - **[Level meaning misfits](../SPECS.md#prob-level-meaning-misfits):** A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
  - **[Metric measures a stand-in](../../../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Checkable levels](../SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
  - **[Defined once, applied everywhere](../SPECS.md#ideal-defined-once-applied-everywhere):** A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
  - **[Role reflected](../SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **Uses:** [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Define rating scales](../rating_scales/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Scale Adaptation in rating_scale.py](SPECS.md#metric-applicationscale-adaptation):** A scale text or CSV that starts with a named measure (`writing-quality; ...`, or a `builds on` row) replaces that measure's parts; values fixed, pass only raised; commits 82da7c1, 66e9d3f. Selected because: the only implementation.
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-apply-a-measure-across-intents):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: one application of a measure (its scale text or CSV with the meanings it gives each level). Intended measurement: what the measure applied rates. Scale: rating-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### Top implementations of Apply a measure across intents

| Implementation | Result | In use |
|---|---|---|
| Scale Adaptation in rating_scale.py (`scale-adaptation`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](SPECS.md#metric-for-apply-a-measure-across-intents)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Scale Adaptation in rating_scale.py](SPECS.md#metric-applicationscale-adaptation)** | `metric-application:scale-adaptation` | A scale text or CSV that starts with a named measure (`writing-quality; ...`, or a `builds on` row) replaces that measure's parts; values fixed, pass only raised; commits 82da7c1, 66e9d3f. Selected because: the only implementation. | no code yet | selected | [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |

## Metrics

- **[Rate a measure's specification](SPECS.md#metric-for-apply-a-measure-across-intents):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement Quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
