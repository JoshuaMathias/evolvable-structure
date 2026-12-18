# Metric application

**Purpose:** Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement quality](../README.md) > Metric application

Part of [Measurement quality](../README.md)

## [Metric application](README.md) (`metric-application`)

**Approach:** An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words.

**Application question:** What will you rate, for whom, and what does each level mean for it?

**Out of scope:** Changing the measure itself: a change every application needs is made in the measure.

- **Entry call:** No entry declared
- **Selected implementation:** **[Scale adaptation in rating_scale.py](SPECS.md#metric-applicationscale-adaptation):** A scale text or CSV that starts with a named measure (`writing-quality; ...`, or a `builds on` row) replaces that measure's parts; values fixed, pass only raised; commits 82da7c1, 66e9d3f. Selected because: the only implementation.
- **Metric:** **[Rating quality](SPECS.md#metric-for-metric-application):** Give people who rely on a rating scale levels they can trust to guide their decisions.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Rating quality](../measure_rating_quality/README.md):** Give people who rely on a rating scale levels they can trust to guide their decisions.
      - **Parameters:** object: one application of a measure (its scale text or CSV with the meanings it gives each level)

### Top implementations of Metric application

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rating quality](SPECS.md#metric-for-metric-application)**. Give people who rely on a rating scale levels they can trust to guide their decisions.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Scale adaptation in rating_scale.py](SPECS.md#metric-applicationscale-adaptation)** | `metric-application:scale-adaptation` | A scale text or CSV that starts with a named measure (`writing-quality; ...`, or a `builds on` row) replaces that measure's parts; values fixed, pass only raised; commits 82da7c1, 66e9d3f. Selected because: the only implementation. | no code yet | selected | none |

## Metrics

- **[Rating quality](SPECS.md#metric-for-metric-application):** Give people who rely on a rating scale levels they can trust to guide their decisions.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
