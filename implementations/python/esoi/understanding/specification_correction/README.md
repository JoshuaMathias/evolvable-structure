# specification_correction

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > specification_correction

Part of [ESOI library's understanding tools](../README.md)

## Specification correction (`specification-correction`)

Let an intent owner correct a specification at the moment and place they notice a fault.

- Out of scope: Deciding what a specification should say, or whether a correction improves it.
- Delegates to: intent-registry, specification-writing
- Entry call: `esoi.run("specification-correction", '.')`
- Selected implementation: Field-by-field correction (`specs_page`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/structure/intent_registry/milestone_migration.py`](../../structure/intent_registry/milestone_migration.py), [`implementations/python/esoi/structure/intent_registry/milestone_work.py`](../../structure/intent_registry/milestone_work.py), [`implementations/python/esoi/structure/intent_registry/milestones.py`](../../structure/intent_registry/milestones.py), [`implementations/python/esoi/understanding/review_tracker/field_merge.py`](../review_tracker/field_merge.py), [`implementations/python/esoi/understanding/specification_correction/interface.py`](interface.py), [`implementations/python/esoi/understanding/specification_correction/spec_page.py`](spec_page.py), [`implementations/python/esoi/understanding/specification_correction/spec_page_chosen.py`](spec_page_chosen.py), [`implementations/python/esoi/understanding/specification_correction/spec_page_commands.py`](spec_page_commands.py) and 2 more

### Top implementations of Specification correction

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Specification editability. Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Specification editability (`measure-spec-editability`)

Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Field-by-field correction | `specification-correction:specs_page` | Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification. Each field is compared with the text the page was generated from, which tells a person's edit, a change made elsewhere and a conflict between the two apart, so neither overwrites the other. A new section becomes a new specification. Where no page is open, one field of a specification is changed by naming its id alone, and an unknown field is refused with the valid ones named. Both ways mark who made the change and verify the specification at once after it. | [`interface.py`](interface.py) | selected |

## Metrics

- Specification editability (`metric-spec-editability`): Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost.

## Problems

- Correction out of reach (`prob-spec-hand-editing-is-hard`): An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.

## Ideals

- Effortless correction (`ideal-specs-edited-where-people-work`): A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
