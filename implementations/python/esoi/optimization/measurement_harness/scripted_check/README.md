# Check promises with scripts

**Purpose:** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Measure implementations on real cases](../README.md) > Check promises with scripts

Part of [Measure implementations on real cases](../README.md)

## [Check promises with scripts](README.md) ([`scripted-check`](SPECS.md#scripted-check))

**Approach:** Check each promise with its own script, run apart from the implementation and with no model.

**Application question:** Which written promises must be checked by script?

**Out of scope:** Promises that no script can prove, such as quality that needs a reader's judgement; and combining script results with other evidence into one score.

- **Problems:**
  - **[Results untrusted](../../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](../../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](../../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve without breaking dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Measure implementations on real cases](../README.md), [Optimize intent](../../../README.md)
- **Entry call:** `esoi.run("scripted-check", {'out': {'n': 1}, 'expect': {'eq': {'n': 1}}})`
- **Selected implementation:** **[Case Expectations in expect.py](SPECS.md#scripted-checkexpect-checks):** A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model.
- **Metric:** **[Measure measurement quality](SPECS.md#metric-for-check-promises-with-scripts):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** [(measure-measurement-quality, 1)]
  - **Measured by:**
    - **[Measure measurement quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/scripted_check/expect.py`](expect.py), [`implementations/python/esoi/optimization/measurement_harness/scripted_check/interface.py`](interface.py)

### Top implementations of Check promises with scripts

| Implementation | Result | In use |
|---|---|---|
| Case Expectations in expect.py (`expect-checks`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure measurement quality](SPECS.md#metric-for-check-promises-with-scripts)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Case Expectations in expect.py](SPECS.md#scripted-checkexpect-checks)** | `scripted-check:expect-checks` | A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model. | [`interface.py`](interface.py) | selected | [Evolve without breaking dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |

## Metrics

- **[Measure measurement quality](SPECS.md#metric-for-check-promises-with-scripts):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
