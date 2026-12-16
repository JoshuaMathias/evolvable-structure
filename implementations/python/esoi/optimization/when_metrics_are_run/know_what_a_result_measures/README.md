# know_what_a_result_measures

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [when_metrics_are_run](../README.md) > know_what_a_result_measures

Part of [when_metrics_are_run](../README.md)

## Result freshness (`know-what-a-result-measures`)

Tell which results still describe what they measured.

- Out of scope: Whether an overtaken result is worth renewing; this solution says what is no longer known, not what to do about it. It's also not a judgement of whether a change was an improvement, only of which results can still speak for what is in use.
- Delegates to: when-metrics-are-run
- Entry call: `esoi.run("know-what-a-result-measures", '.')`
- Selected implementation: Changes within what is truly used (`import_closure`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/attest.py`](attest.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/import_scan.py`](import_scan.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/import_world.py`](import_world.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/interface.py`](interface.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/ownership_index.py`](ownership_index.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/stale_scope.py`](stale_scope.py), [`implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py`](staleness.py), [`implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py`](../public_evidence/evidence_grading.py) and 16 more

### Top implementations of Result freshness

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Changes within what is truly used (`import_closure`) | 84% (46 of 55 cases) | free | selected |
| 2 | Changes within the owning part (`component_paths`) | 62% (34 of 55 cases) | free |  |
| 3 | Any change overtakes every result (`repo_wide`) | 22% (12 of 55 cases) | free |  |

**How it is scored:** Currency accuracy. Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Currency accuracy (`measure-staleness-precision`)

Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Any change overtakes every result | `know-what-a-result-measures:repo_wide` | Every result is taken to have measured the whole project, the coarsest account of what a result measured. A result is therefore overtaken when anything in the project's measured code or cases changed since it was produced, and the change is named. | [`staleness.py`](staleness.py) |  |
| Changes within the owning part | `know-what-a-result-measures:component_paths` | A result is overtaken when a file changed that the project's map of ownership assigns to the part the result measured, to its cases, or to no part at all. A part the map does not cover is judged as if any change overtook it. | [`staleness.py`](staleness.py) |  |
| Changes within what is truly used | `know-what-a-result-measures:import_closure` | A result is overtaken when a file changed among those its implementation truly uses, found by following from the implementation's source to everything it draws on, and on to what those draw on, without running anything; its cases count as well. Where what is used cannot be read in full, ownership is counted in addition, so what cannot be followed is never assumed unused. | [`staleness.py`](staleness.py) | selected |

## Metrics

- Currency accuracy (`metric-staleness-precision`): Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not. (leader `import_closure`, 46 of 55 cases)

## Problems

- Result freshness unknown (`prob-results-stale-when-nothing-measured-changed`): After a change, it is not known which results still describe what they measured, so everything is measured again, or results are relied on that no longer hold.

## Ideals

- Current evidence (`ideal-stale-only-when-measured-changed`): A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.

## Where to go next

- Up: [implementations/python/esoi/optimization/when_metrics_are_run](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
