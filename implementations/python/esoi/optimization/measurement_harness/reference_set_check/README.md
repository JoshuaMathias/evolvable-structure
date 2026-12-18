# Reference-set check

**Purpose:** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Real measurement](../README.md) > Reference-set check

Part of [Real measurement](../README.md)

## [Reference-set check](README.md) (`reference-set-check`)

**Approach:** Judge each returned set against reader-listed needed items, forbidden items and a size cap, and pass it only when it holds every needed item, no forbidden item and no more than the cap.

**Application question:** Which items must each case's returned set hold, and which must it never hold?

**Out of scope:** Whether a returned item is later used. Any claim about the quality of the step's results beyond the returned set.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measurement quality](SPECS.md#metric-for-reference-set-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

### Top implementations of Reference-set check

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-reference-set-check)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Needed and forbidden items listed per case](SPECS.md#reference-set-checklisted-items)** | `reference-set-check:listed-items` | Not yet built. Each case lists its needed and forbidden items, and a returned set passes only when it holds every needed item, no forbidden item and no more than the cap. | no code yet |  | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-reference-set-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
