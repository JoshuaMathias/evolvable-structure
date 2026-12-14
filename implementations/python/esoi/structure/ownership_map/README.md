# Ownership Map

**Purpose:** Give every part of what is built a known purpose.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > Ownership Map

Part of [ESOI library's structure tools](../README.md)

## Ownership Map (`ownership-map`)

- Out of scope: What a part does, or how well; this solution says only what the part is for. It's also not the decision to remove a part that serves no solution, which stays with the intent owner.
- Delegates to: intent-registry, structure-budget
- Entry call: `esoi.run("ownership-map", '.')`
- Selected implementation: Component rows (`component-rows`)
- Metric: Trace completeness
- Implemented by: [`implementations/python/esoi/structure/ownership_map/interface.py`](interface.py), [`implementations/python/esoi/structure/structure_check/rules/layout.py`](../structure_check/rules/layout.py), [`implementations/python/evaluation/components/own_every_file/__init__.py`](../../../evaluation/components/own_every_file/__init__.py), [`implementations/python/evaluation/components/own_every_file/broken/__init__.py`](../../../evaluation/components/own_every_file/broken/__init__.py), [`implementations/python/evaluation/components/own_every_file/broken/coverage_only.py`](../../../evaluation/components/own_every_file/broken/coverage_only.py), [`implementations/python/evaluation/components/own_every_file/cases.json`](../../../evaluation/components/own_every_file/cases.json), [`implementations/python/evaluation/components/own_every_file/impls/__init__.py`](../../../evaluation/components/own_every_file/impls/__init__.py), [`implementations/python/evaluation/components/own_every_file/impls/live_checker.py`](../../../evaluation/components/own_every_file/impls/live_checker.py) and 2 more

### Top implementations of Ownership Map

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (16 of 16 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Trace completeness. Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Component rows | `ownership-map:component-rows` | One list names every component of what is built: the files it owns by pattern, its role, its layer and the solutions it serves. On each change every file is matched to exactly one component, and a file matched by none or by two, a component that serves no solution, and a pattern that matches nothing are each reported. An index of components is generated from the list for readers. | [`interface.py`](interface.py) | selected |
| Ownership inferred from imports and declarations | `ownership-map:inferred-from-imports` | The solution each part serves is inferred from what the part declares about itself and from what depends on it, and only the parts that nothing declares or depends on are assigned by hand. | no code yet |  |

## Metrics

- Trace completeness (`metric-trace-completeness`): Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident. (leader `live_checker`, 16 of 16 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
