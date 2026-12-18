# Scripted check

**Purpose:** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Real measurement](../README.md) > Scripted check

Part of [Real measurement](../README.md)

## [Scripted check](README.md) (`scripted-check`)

**Approach:** Check each promise with its own script, run apart from the implementation and with no model.

**Application question:** Which written promises must be checked by script?

**Out of scope:** Promises that no script can prove, such as quality that needs a reader's judgement; and combining script results with other evidence into one score.

- **Entry call:** `esoi.run("scripted-check", {'out': {'n': 1}, 'expect': {'eq': {'n': 1}}})`
- **Selected implementation:** **[Case expectations in expect.py](SPECS.md#scripted-checkexpect-checks):** A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model.
- **Metric:** **[Measurement quality](SPECS.md#metric-for-scripted-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/scripted_check/expect.py`](expect.py), [`implementations/python/esoi/optimization/measurement_harness/scripted_check/interface.py`](interface.py)

### Top implementations of Scripted check

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-scripted-check)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Case expectations in expect.py](SPECS.md#scripted-checkexpect-checks)** | `scripted-check:expect-checks` | A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model. | [`interface.py`](interface.py) | selected | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-scripted-check):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
