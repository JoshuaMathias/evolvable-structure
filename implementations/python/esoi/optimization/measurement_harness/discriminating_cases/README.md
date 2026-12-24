# Test metrics with known-worse implementations

**Purpose:** Show that a metric can tell a better implementation from a worse one.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Measure implementations on real cases](../README.md) > Test metrics with known-worse implementations

Part of [Measure implementations on real cases](../README.md)

## [Test metrics with known-worse implementations](README.md) ([`discriminating-cases`](SPECS.md#discriminating-cases))

**Approach:** Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower.

**Application question:** What would a hurried first attempt at your solution get wrong?

**Out of scope:** Whether a metric values what the intent owner values; a metric can tell worse from better and still reward the wrong thing. It's also not a source of alternatives: an implementation made worse on purpose is never considered for use.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Metric measures a stand-in](../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Faithful measurement](../../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Measure implementations on real cases](../README.md), [Optimize intent](../../../README.md)
- **Entry call:** `esoi.run("discriminating-cases", '.')`
- **Selected implementation:** **[Naive Implementations Kept beside the Cases](SPECS.md#discriminating-casesbroken-baselines):** Beside the cases of each metric, the project keeps a few implementations that are wrong in the ways a first attempt would be, and a test at no cost shows that the metric fails each of them. They are written by whoever knows what the solution must not get wrong, and they stay as a lasting statement of what the metric is relied on to notice.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-test-metrics-with-known-worse-implementations):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the metric rates an implementation known to be worse below the one in use. Holder: code.
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/discriminating_cases/interface.py`](interface.py)

### Top implementations of Test metrics with known-worse implementations

| Implementation | Result | In use |
|---|---|---|
| Naive Implementations Kept beside the Cases (`broken-baselines`) | not measured | selected |
| Automatic Small Changes (`mutation-testing`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-test-metrics-with-known-worse-implementations)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Naive Implementations Kept beside the Cases](SPECS.md#discriminating-casesbroken-baselines)** | `discriminating-cases:broken-baselines` | Beside the cases of each metric, the project keeps a few implementations that are wrong in the ways a first attempt would be, and a test at no cost shows that the metric fails each of them. They are written by whoever knows what the solution must not get wrong, and they stay as a lasting statement of what the metric is relied on to notice. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Automatic Small Changes](SPECS.md#discriminating-casesmutation-testing)** | `discriminating-cases:mutation-testing` | The selected implementation is changed automatically, one small change at a time, and the metric is run on each changed form. Changes are drawn from the kinds of mistake that matter for the solution, such as a dropped step or a reversed condition, and a change that leaves behaviour the same is set aside before it counts. The share the metric rates lower is its result, and each one it does not is a gap to examine. | no code yet |  | none |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-test-metrics-with-known-worse-implementations):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
