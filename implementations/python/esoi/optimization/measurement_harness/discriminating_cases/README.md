# discriminating_cases

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [measurement_harness](../README.md) > discriminating_cases

Part of [measurement_harness](../README.md)

## [Known-worse implementations](README.md) (`discriminating-cases`)

**Purpose:** Show that a metric can tell a better implementation from a worse one.

**Approach:** Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower.

**Application question:** What would a hurried first attempt at your solution get wrong?

**Out of scope:** Whether a metric values what the intent owner values; a metric can tell worse from better and still reward the wrong thing. It's also not a source of alternatives: an implementation made worse on purpose is never considered for use.

- **Entry call:** `esoi.run("discriminating-cases", '.')`
- **Selected implementation:** **[Naive implementations kept beside the cases](SPECS.md#discriminating-casesbroken-baselines):** Beside the cases of each metric, the project keeps a few implementations that are wrong in the ways a first attempt would be, and a test at no cost shows that the metric fails each of them. They are written by whoever knows what the solution must not get wrong, and they stay as a lasting statement of what the metric is relied on to notice.
- **Metric:** **[Metric discrimination](SPECS.md#metric-for-known-worse-implementations):** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Metric discrimination](README.md):** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/discriminating_cases/interface.py`](interface.py)

### Top implementations of Known-worse implementations

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Metric discrimination](SPECS.md#metric-for-known-worse-implementations)**. Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Metric discrimination](README.md) (`measure-case-discrimination`)

**Purpose:** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

**Approach:** Present each metric with implementations made deliberately worse in ways that matter to the intent owner, and count those it rates below the implementation in use.

**Application question:** What would a hurried first attempt at the solution get wrong, and which of those faults does each metric rate lower?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Naive implementations kept beside the cases](SPECS.md#discriminating-casesbroken-baselines)** | `discriminating-cases:broken-baselines` | Beside the cases of each metric, the project keeps a few implementations that are wrong in the ways a first attempt would be, and a test at no cost shows that the metric fails each of them. They are written by whoever knows what the solution must not get wrong, and they stay as a lasting statement of what the metric is relied on to notice. | [`interface.py`](interface.py) | selected | none |
| **[Small changes made automatically](SPECS.md#discriminating-casesmutation-testing)** | `discriminating-cases:mutation-testing` | The selected implementation is changed automatically, one small change at a time, and the metric is run on each changed form. Changes are drawn from the kinds of mistake that matter for the solution, such as a dropped step or a reversed condition, and a change that leaves behaviour the same is set aside before it counts. The share the metric rates lower is its result, and each one it does not is a gap to examine. | no code yet |  | none |

## Metrics

- **[Metric discrimination](SPECS.md#metric-for-known-worse-implementations):** Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
