# Template sync

**Purpose:** Keep every specification true to its author's templates as they evolve.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's structure tools](../../README.md) > [Intent registry](../README.md) > Template sync

Part of [Intent registry](../README.md)

## Template sync (`template-sync`)

- Out of scope: Interpreting or extending the templates; their wording is their author's alone. It's also not a judgement of what is written in a field, only that the field is the template's.
- Entry call: `esoi.run("template-sync", '.')`
- Selected implementation: Template parser (`template-parser`)
- Metric: Template agreement
- Implemented by: [`implementations/python/esoi/__main__.py`](../../../__main__.py), [`implementations/python/esoi/command_table.py`](../../../command_table.py), [`implementations/python/esoi/data/column_renames.csv`](../../../data/column_renames.csv), [`implementations/python/esoi/data/esoi_template.csv`](../../../data/esoi_template.csv), [`implementations/python/esoi/data/skill_version.json`](../../../data/skill_version.json), [`implementations/python/esoi/structure/intent_registry/template_sync/interface.py`](interface.py), [`implementations/python/esoi/structure/intent_registry/template_sync/template.py`](template.py), [`implementations/python/esoi/structure/intent_registry/template_sync/templates.py`](templates.py) and 11 more

### Top implementations of Template sync

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_parser` | 100% (11 of 11 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Template agreement. Ensures every specification follows its author's templates as they are now, and that nothing already written is lost when they change.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Template parser | `template-sync:template-parser` | The templates' author writes them once, as prose for people, and a parser reads the types and fields of specification directly from that text. The list it reads is kept with the library, so every tool takes its fields from it, and a list that no longer matches the author's text is reported as stale. A refinement that renames or adds a field is stated once as data, and one command carries every existing specification to the new form with each word kept, new fields empty, and nothing changed when it runs again. | [`interface.py`](interface.py) | selected |
| Hand-kept field list | `template-sync:hand-kept-field-list` | Each tool that reads or verifies specifications keeps its own list of the templates' fields, and a person updates each list, and each existing specification, when the author refines the templates. | no code yet |  |

## Metrics

- Template agreement (`metric-template-agreement`): Ensures every specification follows its author's templates as they are now, and that nothing already written is lost when they change. (leader `live_parser`, 11 of 11 cases)

## Problems

- Template copies drift (`prob-template-copies-drift`): The form of a specification is refined by its author, while every copy of that form held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.
- Specifications stranded by a change of form (`prob-records-lag-template-renames`): When the form of a specification changes, the specifications already written to the old form no longer fit it, and each must be brought across.

## Ideals

- Living template (`ideal-living-template`): The form of specification evolves with its author's understanding, and a refinement to the form is realized when everything written in the form follows it. What was already written keeps its meaning through every change of form.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [ESOI library's structure tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
