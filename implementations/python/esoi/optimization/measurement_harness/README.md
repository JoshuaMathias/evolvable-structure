# Real measurement

**Purpose:** Measure every implementation as it is truly used.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > Real measurement

Part of [ESOI library's optimization tools](../README.md)

## Real measurement (`measurement-harness`)

- Out of scope: What a metric should value; the intent owner decides that through the metric's specification. It's also not a verdict: a result says how an implementation performed, not whether to use it or whether measuring it was worthwhile.
- Delegates to: leaderboard, when-metrics-are-run
- Entry call: `esoi.run("measurement-harness", '.')`
- Selected implementation: Cases kept beside the implementation (`component-harness`)
- Metric: Measurement fidelity
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/optimization/leaderboard/inherited_gate.py`](../leaderboard/inherited_gate.py), [`implementations/python/esoi/optimization/measurement_harness/access.py`](access.py), [`implementations/python/esoi/optimization/measurement_harness/arm_loading.py`](arm_loading.py), [`implementations/python/esoi/optimization/measurement_harness/balance.py`](balance.py), [`implementations/python/esoi/optimization/measurement_harness/call_meter.py`](call_meter.py), [`implementations/python/esoi/optimization/measurement_harness/case_corrections.py`](case_corrections.py) and 58 more

### Top implementations of Real measurement

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_harness` | 100% (29 of 29 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Measurement fidelity. Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [Discriminating cases](discriminating_cases/README.md) (solution with implementations): Show that a metric can tell a better implementation from a worse one.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Real measurement<br/><i>measurement-harness</i>"]
    s1["Discriminating cases<br/><i>discriminating-cases</i>"]
    s1 -->|"For each worse implementation, whether the metric rated it lower"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Cases kept beside the implementation | `measurement-harness:component-harness` | Each solution's metric is kept in the same repository as its implementations: a folder of cases, a scorer, and an entry for each implementation that calls it as its dependents do. One command measures an implementation on those cases, counts what it spends in calls, tokens, time and money, and combines accuracy, cost and time into one number by weights written down beforehand. A result is kept with the exact form of the implementation and of the cases that produced it, together with the outcome of each case. A run stops at its first failure unless told otherwise, measures only the failed cases when asked, and reuses what was already measured for an unchanged implementation. Calls to a model can be replayed from an earlier run, a run declared offline is refused any call or connection, and a metric can build on the results of a metric it depends on without repeating them. People's corrections to cases are kept apart from what AI wrote. | [`interface.py`](interface.py) | selected |
| A service made for evaluation | `measurement-harness:external-eval-platform` | A service made for evaluation holds the cases, runs each implementation on them, and keeps and displays the results. | no code yet |  |

## Metrics

- Measurement fidelity (`metric-provenance-completeness`): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone. (leader `live_harness`, 29 of 29 cases)

## Problems

- Measurement of a copy (`prob-evaluation-detached-from-shipped-code`): What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/discriminating_cases](discriminating_cases/README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
