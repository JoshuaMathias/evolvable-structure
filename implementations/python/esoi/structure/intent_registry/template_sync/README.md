# Follow the specification template

**Purpose:** Keep every specification true to the specification templates as their author refines them.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > Follow the specification template

Part of [intent_registry](../README.md)

## [Follow the specification template](README.md) ([`template-sync`](SPECS.md#template-sync))

**Approach:** Take the fields of every specification from the author's templates themselves, name what each refinement leaves unanswered, and carry existing specifications to the refined templates with their words intact.

**Application question:** Whose templates do you follow, and where are they kept?

**Out of scope:** Interpreting or extending the templates; their wording is their author's alone. It's also not a judgement of what is written in a field, only that the field is the template's.

- **Problems:**
  - **[Template copies drift](SPECS.md#prob-template-copies-drift):** The specification templates are refined by their author, while every copy of them held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.
  - **[Specifications stranded by a changed template](SPECS.md#prob-specs-lag-template-renames):** When a specification template changes, the specifications already written to the earlier template no longer fit it, and each must be brought across.
- **Ideals:**
  - **[Living template](SPECS.md#ideal-living-template):** The specification templates evolve with their author's understanding, and a refinement is realized when everything written to the templates follows it. What was already written keeps its meaning through every change.
- **Uses:** [Evolve a data model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Used by:** [Hold intent specifications](../README.md), [Check the structure rules](../../structure_check/README.md), [Brainstorm specifications](../../../understanding/brainstorm_specifications/README.md), [Ensure structure](../../../README.md), [Communicate intent](../../../README.md)
- **Entry call:** `esoi.run("template-sync", '.')`
- **Selected implementation:** **[Template Parser](SPECS.md#template-synctemplate-parser):** The templates' author writes them once, as prose for people, and a parser reads the types and fields of specification directly from that text. The list it reads is kept with the library, so every tool takes its fields from it, and a list that no longer matches the author's text is reported as stale. A refinement that renames or adds a field is stated once as data, and one command carries every existing specification across with each word kept, new fields empty, and nothing changed when it runs again.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-follow-the-specification-template):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: refinements to the specification templates, each applied to specifications that hold written words. Pass rule: a refinement passes when the fields in use equal the author's afterwards and every existing word is kept. Ensures: Ensures every specification follows the specification templates as their author has them now, and that nothing already written is lost when they change. Limits: The refinements evaluated first are those foreseen, so a change of a kind no one imagined is not seen until it happens. The cases tier reads sample templates only, so words kept in existing specifications are observed in constructed specifications from the cases tier on, and in real ones first at the one-refinement tier. It sees that a field follows the templates, not that what is written in it answers the field's prompt.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/template_sync/interface.py`](interface.py), [`implementations/python/esoi/structure/intent_registry/template_sync/template.py`](template.py), [`implementations/python/esoi/structure/intent_registry/template_sync/templates.py`](templates.py), [`implementations/python/esoi/structure/intent_registry/template_sync/versioning.py`](versioning.py), [`implementations/python/esoi/__main__.py`](../../../__main__.py), [`implementations/python/esoi/command_table.py`](../../../command_table.py), [`implementations/python/esoi/data/column_renames.csv`](../../../data/column_renames.csv), [`implementations/python/esoi/data/esoi_template.csv`](../../../data/esoi_template.csv) and 13 more

### Top implementations of Follow the specification template

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_parser` | 100% (17 of 17 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-follow-the-specification-template)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Template Parser](SPECS.md#template-synctemplate-parser)** | `template-sync:template-parser` | The templates' author writes them once, as prose for people, and a parser reads the types and fields of specification directly from that text. The list it reads is kept with the library, so every tool takes its fields from it, and a list that no longer matches the author's text is reported as stale. A refinement that renames or adds a field is stated once as data, and one command carries every existing specification across with each word kept, new fields empty, and nothing changed when it runs again. | [`interface.py`](interface.py) | selected | [Evolve a data model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-follow-the-specification-template):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_parser`, 17 of 17 cases)

## Problems

- **[Template copies drift](SPECS.md#prob-template-copies-drift):** The specification templates are refined by their author, while every copy of them held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.
- **[Specifications stranded by a changed template](SPECS.md#prob-specs-lag-template-renames):** When a specification template changes, the specifications already written to the earlier template no longer fit it, and each must be brought across.

## Ideals

- **[Living template](SPECS.md#ideal-living-template):** The specification templates evolve with their author's understanding, and a refinement is realized when everything written to the templates follows it. What was already written keeps its meaning through every change.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
