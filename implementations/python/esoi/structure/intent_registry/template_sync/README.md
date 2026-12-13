# Template Sync

**Purpose:** Derive the registry's fields from the intent template in the skill so the author's wording stays the single definition.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [A Project's Records and Code as One Structure](../../README.md) > [Intent Registry](../README.md) > Template Sync

Part of [Intent Registry](../README.md)

## Template Sync (`template-sync`)

- Out of scope: Interpreting or extending the template.
- Entry call: `esoi.run("template-sync", '.')`
- Selected implementation: Template parser (`template-parser`)
- Metric: Template agreement
- Implemented by: [`implementations/python/esoi/__main__.py`](../../../__main__.py), [`implementations/python/esoi/command_table.py`](../../../command_table.py), [`implementations/python/esoi/data/column_renames.csv`](../../../data/column_renames.csv), [`implementations/python/esoi/data/esoi_template.csv`](../../../data/esoi_template.csv), [`implementations/python/esoi/data/skill_version.json`](../../../data/skill_version.json), [`implementations/python/esoi/structure/intent_registry/template_sync/interface.py`](interface.py), [`implementations/python/esoi/structure/intent_registry/template_sync/template.py`](template.py), [`implementations/python/esoi/structure/intent_registry/template_sync/templates.py`](templates.py) and 11 more

### Top implementations of Template Sync

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_parser` | 100% (11 of 11 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Template agreement. Whether the registry's fields equal the skill template's fields, and the count of required fields left empty after a refinement.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Template parser | `template-sync:template-parser` | A script reads the intent template's sections and fields from `SKILL.md` and writes the committed field list. | [`interface.py`](interface.py) | selected |
| Hand-kept field list | `template-sync:hand-kept-field-list` | Someone copies the template's fields into a schema when the template changes. | no code yet |  |

## Metrics

- Template agreement (`metric-template-agreement`): Whether the registry's fields equal the skill template's fields, and the count of required fields left empty after a refinement. (leader `live_parser`, 11 of 11 cases)

## Problems

- Template copies drift (`prob-template-copies-drift`): The intent template is being refined in the skill, and every registry and checker that copied its fields falls out of date.
- Records lag a template rename (`prob-records-lag-template-renames`): When the template renames or adds a field, the record files that already exist keep the old column names, so each repository fixes its headers by hand and its checks fail until it does.

## Ideals

- Living template (`ideal-living-template`): When the template's author refines it, every record and every tool that reads records follows.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [A Project's Records and Code as One Structure](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
