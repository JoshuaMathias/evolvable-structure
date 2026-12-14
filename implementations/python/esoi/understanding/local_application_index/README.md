# Local ESOI index

**Purpose:** Orient those who carry out intents to where each intent is specified.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Local ESOI index

Part of [ESOI library's understanding tools](../README.md)

## Local ESOI index (`local-application-index`)

- Out of scope: What a system's specification says, or which of its specifications bear on a task; this solution only points to where understanding begins.
- Delegates to: spec-search
- Entry call: `esoi.run("local-application-index", '.')`
- Selected implementation: Index folder in the user's home (`live_index`)
- Metric: Orientation accuracy
- Implemented by: [`implementations/python/esoi/understanding/local_application_index/interface.py`](interface.py), [`implementations/python/esoi/understanding/local_application_index/projects.py`](projects.py), [`implementations/python/evaluation/components/index_projects/__init__.py`](../../../evaluation/components/index_projects/__init__.py), [`implementations/python/evaluation/components/index_projects/broken/__init__.py`](../../../evaluation/components/index_projects/broken/__init__.py), [`implementations/python/evaluation/components/index_projects/broken/guess_by_folder.py`](../../../evaluation/components/index_projects/broken/guess_by_folder.py), [`implementations/python/evaluation/components/index_projects/cases.json`](../../../evaluation/components/index_projects/cases.json), [`implementations/python/evaluation/components/index_projects/impls/__init__.py`](../../../evaluation/components/index_projects/impls/__init__.py), [`implementations/python/evaluation/components/index_projects/impls/live_index.py`](../../../evaluation/components/index_projects/impls/live_index.py) and 4 more

### Top implementations of Local ESOI index

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Index folder in the user's home (`live_index`) | 100% (10 of 10 cases) | free | selected |
| 2 | Routing written into the guidance (`skill_rows`) | 60% (6 of 10 cases) | free |  |
| 3 | Each system's own specifications only (`records_only`) | 30% (3 of 10 cases) | free |  |

**How it is scored:** Orientation accuracy. Ensures those beginning work are pointed to where an intent is specified and how its system relates to others, including for systems that general guidance never named.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Index folder in the user's home | `local-application-index:live_index` | A folder found by convention in the user's home, or where an environment variable says, holds one row for each system: where it is, the first file to read, where its specifications are and how it relates to others. A page for reading is generated from the rows, and the person's own notes on that page are kept apart from the generated part. A system kept online is listed like any other. | [`interface.py`](interface.py) | selected |
| Routing written into the guidance | `local-application-index:skill_rows` | The guidance that teaches the framework names particular systems itself: where each starts and what each uses. | [`skill_rows.py`](../../../evaluation/components/index_projects/impls/skill_rows.py) |  |
| Each system's own specifications only | `local-application-index:records_only` | From any place, the nearest configuration above it is found and that system's own specifications are read. Nothing is kept beyond what each system already holds. | [`records_only.py`](../../../evaluation/components/index_projects/impls/records_only.py) |  |

## Metrics

- Orientation accuracy (`metric-local-index-lookup`): Ensures those beginning work are pointed to where an intent is specified and how its system relates to others, including for systems that general guidance never named. (leader `live_index`, 10 of 10 cases)

## Problems

- Applied structure rediscovered (`prob-applied-structure-is-rediscovered`): Which systems already hold an intent specification, where each begins and how they relate is rediscovered each time work starts, because it is known only to those who were there before.

## Ideals

- Found structure (`ideal-found-structure`): Structure that already exists can serve only where it is known to exist. Awareness of where each intent is specified, and of how intents relate, is particular to each person's work, and it turns what exists into the place where work begins.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
