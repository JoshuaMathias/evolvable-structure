# local_application_index

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > local_application_index

Part of [ESOI library's understanding tools](../README.md)

## Intent orientation (`local-application-index`)

Orient those who carry out intents to where each intent is specified.

- Out of scope: What an intent's specification says, and which of its specifications bear on a task; this solution only points to where understanding begins.
- Entry call: `esoi.run("local-application-index", '.')`
- Selected implementation: Index kept by the person (`live_index`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/understanding/local_application_index/interface.py`](interface.py), [`implementations/python/esoi/understanding/local_application_index/projects.py`](projects.py), [`implementations/python/evaluation/components/index_projects/__init__.py`](../../../evaluation/components/index_projects/__init__.py), [`implementations/python/evaluation/components/index_projects/broken/__init__.py`](../../../evaluation/components/index_projects/broken/__init__.py), [`implementations/python/evaluation/components/index_projects/broken/guess_by_folder.py`](../../../evaluation/components/index_projects/broken/guess_by_folder.py), [`implementations/python/evaluation/components/index_projects/cases.json`](../../../evaluation/components/index_projects/cases.json), [`implementations/python/evaluation/components/index_projects/impls/__init__.py`](../../../evaluation/components/index_projects/impls/__init__.py), [`implementations/python/evaluation/components/index_projects/impls/live_index.py`](../../../evaluation/components/index_projects/impls/live_index.py) and 4 more

### Top implementations of Intent orientation

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Index kept by the person (`live_index`) | 100% (10 of 10 cases) | free | selected |
| 2 | Routing written into the guidance (`skill_rows`) | 60% (6 of 10 cases) | free |  |
| 3 | Each intent's own specifications only (`specs_only`) | 30% (3 of 10 cases) | free |  |

**How it is scored:** Orientation accuracy. Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Orientation accuracy (`measure-local-index-lookup`)

Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Index kept by the person | `local-application-index:live_index` | The person keeps an index of their own, outside every intent: one entry for each intent they work with, holding where it is kept, what to read first, where its specifications are and how it relates to others. A page for reading is generated from the entries, with the person's own notes kept apart from the generated part. | [`interface.py`](interface.py) | selected |
| Routing written into the guidance | `local-application-index:skill_rows` | The guidance that teaches the framework names particular intents itself: what to read first in each and which others it relates to. | [`skill_rows.py`](../../../evaluation/components/index_projects/impls/skill_rows.py) |  |
| Each intent's own specifications only | `local-application-index:specs_only` | From wherever work begins, the nearest intent that contains it is found and its own specifications are read. Nothing is kept beyond what each intent already holds. | [`specs_only.py`](../../../evaluation/components/index_projects/impls/specs_only.py) |  |

## Metrics

- Orientation accuracy (`metric-local-index-lookup`): Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew. (leader `live_index`, 10 of 10 cases)

## Problems

- Applied structure rediscovered (`prob-applied-structure-is-rediscovered`): Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.

## Ideals

- Known structure (`ideal-found-structure`): Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
