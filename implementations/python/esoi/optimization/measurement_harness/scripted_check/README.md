# Scripted check

**Purpose:** Decides, for each situation, whether what is run (a component, the workspace an agent finished, or the built world after a request has run) keeps its written promise (a contract, or a task's proof).

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [measurement_harness](../README.md) > Scripted check

Part of [measurement_harness](../README.md)

## Scripted check (`scripted-check`)

- Out of scope: A promise no script can prove, which a judge reads instead; and what the results are combined into, which Real measurement does.
- Delegates to: measurement-harness
- Entry call: `esoi.run("scripted-check", {'out': {'n': 1}, 'expect': {'eq': {'n': 1}}})`
- Selected implementation: Case expectations in expect.py (`expect-checks`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/scripted_check/expect.py`](expect.py), [`implementations/python/esoi/optimization/measurement_harness/scripted_check/interface.py`](interface.py)

### Top implementations of Scripted check

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Case expectations in expect.py | `scripted-check:expect-checks` | A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model. | [`interface.py`](interface.py) | selected |

## Metrics

- Measurement quality (`metric-scripted-check`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
