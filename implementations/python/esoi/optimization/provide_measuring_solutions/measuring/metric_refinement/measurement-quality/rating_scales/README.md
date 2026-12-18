# Rating scales

**Purpose:** Show readers how likely each rated thing is to fulfill its role, in a form a rater can see and a reader can dispute.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement quality](../README.md) > Rating scales

Part of [Measurement quality](../README.md)

## [Rating scales](README.md) (`rating-scales`)

**Approach:** Define each scale by what it rates, the fewest levels that separate decisions, and a phrase and meaning for every level and area, then rate the scale on rating quality.

**Application question:** What do you want to rate?

**Out of scope:** Deciding what the rated thing is worth; scoring anything that has no defined levels.

- **Entry call:** No entry declared
- **Selected implementation:** **[rating_scale.py form check and rating-quality](SPECS.md#rating-scalesdefined-levels-and-rating-quality):** Checks a scale's form in code (the parser refuses an undefined part, and problem() reports a missing area meaning) and leaves judgement to rating-quality, which applies measurement-quality to the scale, so rating effort goes only to what code cannot check. Selected because: the only implementation. **Uses:** [Metric application](../metric_application/README.md), [Second reading](../second_reading/README.md).
- **Metric:** **[Rating quality](SPECS.md#metric-for-rating-scales):** Give people who rely on a rating scale levels they can trust to guide their decisions.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Rating quality](../measure_rating_quality/README.md):** Give people who rely on a rating scale levels they can trust to guide their decisions.

### Top implementations of Rating scales

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rating quality](SPECS.md#metric-for-rating-scales)**. Give people who rely on a rating scale levels they can trust to guide their decisions.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[rating_scale.py form check and rating-quality](SPECS.md#rating-scalesdefined-levels-and-rating-quality)** | `rating-scales:defined-levels-and-rating-quality` | Checks a scale's form in code (the parser refuses an undefined part, and problem() reports a missing area meaning) and leaves judgement to rating-quality, which applies measurement-quality to the scale, so rating effort goes only to what code cannot check. Selected because: the only implementation. | no code yet | selected | [Metric application](../metric_application/README.md), [Second reading](../second_reading/README.md) |

## Metrics

- **[Rating quality](SPECS.md#metric-for-rating-scales):** Give people who rely on a rating scale levels they can trust to guide their decisions.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
