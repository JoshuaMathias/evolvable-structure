# template_sync

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's structure tools](../../README.md) > [intent_registry](../README.md) > template_sync

Part of [intent_registry](../README.md)

## Template following (`template-sync`)

Keep every specification true to the specification templates as their author refines them.

- Out of scope: Interpreting or extending the templates; their wording is their author's alone. It's also not a judgement of what is written in a field, only that the field is the template's.
- Entry call: `esoi.run("template-sync", '.')`
- Selected implementation: Template parser (`template-parser`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/__main__.py`](../../../__main__.py), [`implementations/python/esoi/command_table.py`](../../../command_table.py), [`implementations/python/esoi/data/column_renames.csv`](../../../data/column_renames.csv), [`implementations/python/esoi/data/esoi_template.csv`](../../../data/esoi_template.csv), [`implementations/python/esoi/data/skill_version.json`](../../../data/skill_version.json), [`implementations/python/esoi/structure/intent_registry/template_sync/interface.py`](interface.py), [`implementations/python/esoi/structure/intent_registry/template_sync/template.py`](template.py), [`implementations/python/esoi/structure/intent_registry/template_sync/templates.py`](templates.py) and 11 more

### Top implementations of Template following

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_parser` | 100% (17 of 17 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Template agreement. Ensures every specification follows the specification templates as their author has them now, and that nothing already written is lost when they change.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Template agreement (`measure-template-agreement`)

Ensures every specification follows the specification templates as their author has them now, and that nothing already written is lost when they change.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Template parser | `template-sync:template-parser` | The templates' author writes them once, as prose for people, and a parser reads the types and fields of specification directly from that text. The list it reads is kept with the library, so every tool takes its fields from it, and a list that no longer matches the author's text is reported as stale. A refinement that renames or adds a field is stated once as data, and one command carries every existing specification across with each word kept, new fields empty, and nothing changed when it runs again. | [`interface.py`](interface.py) | selected |

## Metrics

- Template agreement (`metric-template-agreement`): Ensures every specification follows the specification templates as their author has them now, and that nothing already written is lost when they change. (leader `live_parser`, 17 of 17 cases)

## Problems

- Template copies drift (`prob-template-copies-drift`): The specification templates are refined by their author, while every copy of them held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.
- Specifications stranded by a changed template (`prob-specs-lag-template-renames`): When a specification template changes, the specifications already written to the earlier template no longer fit it, and each must be brought across.

## Ideals

- Living template (`ideal-living-template`): The specification templates evolve with their author's understanding, and a refinement is realized when everything written to the templates follows it. What was already written keeps its meaning through every change.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [ESOI library's structure tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
