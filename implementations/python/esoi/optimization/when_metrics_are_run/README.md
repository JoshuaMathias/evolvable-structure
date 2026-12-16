# when_metrics_are_run

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > when_metrics_are_run

Part of [ESOI library's optimization tools](../README.md)

## Measurement policy (`when-metrics-are-run`)

Spend measurement only where what it teaches is worth its cost.

- Out of scope: What a metric measures, and how; this solution decides only whether and when measuring is worthwhile. It's also not a duty to keep results fresh: a result that no longer describes its implementation informs, and is renewed only when something depends on it.
- Delegates to: measurement-harness, leaderboard
- Entry call: `esoi.run("when-metrics-are-run", '.')`
- Selected implementation: When a decision depends on it (`on-a-decision`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/optimization/when_metrics_are_run/interface.py`](interface.py), [`implementations/python/evaluation/components/know_stale_results/__init__.py`](../../../evaluation/components/know_stale_results/__init__.py), [`implementations/python/evaluation/components/know_stale_results/broken/__init__.py`](../../../evaluation/components/know_stale_results/broken/__init__.py), [`implementations/python/evaluation/components/know_stale_results/broken/never_stale.py`](../../../evaluation/components/know_stale_results/broken/never_stale.py), [`implementations/python/evaluation/components/know_stale_results/cases.json`](../../../evaluation/components/know_stale_results/cases.json), [`implementations/python/evaluation/components/know_stale_results/impls/__init__.py`](../../../evaluation/components/know_stale_results/impls/__init__.py), [`implementations/python/evaluation/components/know_stale_results/impls/live_checker.py`](../../../evaluation/components/know_stale_results/impls/live_checker.py), [`implementations/python/evaluation/components/know_stale_results/interface.py`](../../../evaluation/components/know_stale_results/interface.py) and 21 more

### Top implementations of Measurement policy

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (27 of 27 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Measurement worth. Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Measurement worth (`measure-decisions-backed-by-current-results`)

Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## One level below

- [Result freshness](know_what_a_result_measures/README.md) (solution with implementations): Tell which results still describe what they measured.
- [Currency accuracy](know_what_a_result_measures/README.md) (solution with implementations): Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not.
- [Public evidence](public_evidence/README.md) (solution with implementations): Leverage what others have measured before paying to measure it again.
- [Evidence grading accuracy](public_evidence/README.md) (solution with implementations): Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measurement policy<br/><i>when-metrics-are-run</i>"]
    s1["Result freshness<br/><i>know-what-a-result-measures</i>"]
    s2["Public evidence<br/><i>public-evidence</i>"]
    s1 -->|"For each result: current or overtaken, the reason naming what changed, and what changed that was judged not to bear on the result"| s0
    s2 -->|"For each alternative and what was measured: a grade, the concerns raised, and the one measurement of one's own that would settle the question"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| When a decision depends on it | `when-metrics-are-run:on-a-decision` | A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason. | [`interface.py`](interface.py) | selected |
| When a sign of change appears | `when-metrics-are-run:on-drift` | A cheap and frequent observation watches for a sign that results may no longer hold, such as an announced change to something relied on or a shift in a quick sample, and the metric is run when the sign appears. Known improvements are made before the run, and the run stays within the limits and approvals set beforehand. | no code yet |  |

## Metrics

- Measurement worth (`metric-decisions-backed-by-current-results`): Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between. (leader `live_checker`, 27 of 27 cases)

## Problems

- Measurement at the wrong time (`prob-metrics-run-at-the-wrong-time`): A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.

## Ideals

- Worthwhile measurement (`ideal-timely-affordable-evidence`): A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Down: [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures](know_what_a_result_measures/README.md)
- Down: [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence](public_evidence/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
