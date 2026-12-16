# measurement_harness

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > measurement_harness

Part of [ESOI library's optimization tools](../README.md)

## Real measurement (`measurement-harness`)

Measure every implementation as it is truly used.

- Out of scope: What a metric should value; the intent owner decides that through the metric's specification. It's also not a verdict: a result says how an implementation performed, and nothing about what should follow from it.
- Delegates to: leaderboard, when-metrics-are-run
- Entry call: `esoi.run("measurement-harness", '.')`
- Selected implementation: Cases kept beside the implementation (`component-harness`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/optimization/leaderboard/inherited_gate.py`](../leaderboard/inherited_gate.py), [`implementations/python/esoi/optimization/measurement_harness/access.py`](access.py), [`implementations/python/esoi/optimization/measurement_harness/arm_loading.py`](arm_loading.py), [`implementations/python/esoi/optimization/measurement_harness/balance.py`](balance.py), [`implementations/python/esoi/optimization/measurement_harness/call_meter.py`](call_meter.py), [`implementations/python/esoi/optimization/measurement_harness/case_corrections.py`](case_corrections.py) and 57 more

### Top implementations of Real measurement

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_harness` | 100% (29 of 29 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Measurement fidelity. Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Measurement fidelity (`measure-provenance-completeness`)

Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## One level below

- [Known-worse implementations](discriminating_cases/README.md) (solution with implementations): Show that a metric can tell a better implementation from a worse one.
- [Metric discrimination](discriminating_cases/README.md) (solution with implementations): Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Real measurement<br/><i>measurement-harness</i>"]
    s1["Known-worse implementations<br/><i>discriminating-cases</i>"]
    s1 -->|"For each worse implementation, whether the metric rated it lower"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Cases kept beside the implementation | `measurement-harness:component-harness` | Each solution's metric is kept in the same repository as its implementations: its cases, its scorer, and for each implementation the call by which its dependents use it. Because cases and implementation are versioned together, a result is tied to the exact form of both. What a run spends is counted as it runs and enters the one number by the weights written beforehand. A run declared offline is refused any call to a model or connection to a network, and a model's earlier answers can be replayed, so measuring again need not spend again. People's corrections to cases are kept apart from what AI wrote. | [`interface.py`](interface.py) | selected |
| A service made for evaluation | `measurement-harness:external-eval-platform` | A service made for evaluation holds the cases and keeps and displays the results. Each implementation is run from within its project, through the same path its dependents use, and reports each case's outcome to the service. The weights that combine what is valued are fixed in the solution's specification before any run, and each result is stored in the service with the form of the implementation and the cases that produced it. | no code yet |  |

## Metrics

- Measurement fidelity (`metric-provenance-completeness`): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone. (leader `live_harness`, 29 of 29 cases)

## Problems

- Measurement of a copy (`prob-evaluation-detached-from-shipped-code`): What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/discriminating_cases](discriminating_cases/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
