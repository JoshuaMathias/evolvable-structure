# Correct specifications in place

**Purpose:** Let an intent owner correct a specification at the moment and place they notice a fault.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Correct specifications in place

Part of [Pragmatic Understanding](../README.md)

## [Correct specifications in place](README.md) ([`specification-correction`](SPECS.md#specification-correction))

**Approach:** Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime.

**Application question:** What do you want to correct in a specification, and whose words should stand if the same field was changed elsewhere meanwhile?

**Out of scope:** Deciding what a specification should say, or whether a correction improves it.

- **Problems:**
  - **[Correction out of reach](SPECS.md#prob-spec-hand-editing-is-hard):** An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.
  - **[Intent lost in translation](../../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **Ideals:**
  - **[Effortless correction](SPECS.md#ideal-specs-edited-where-people-work):** A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
  - **[Understood intent](../../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Hold intent specifications](../../structure/intent_registry/README.md), [Display specifications readably](../readable_specs/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](../../structure/structure_check/README.md), [Follow application steps](../../ui/the_steps/README.md), [Ensure structure](../../README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("specification-correction", '.')`
- **Selected implementation:** **[Field-by-Field Correction](SPECS.md#specification-correctionspecs_page):** Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification. Each field is compared with the text the page was generated from, which tells a person's edit, a change made elsewhere and a conflict between the two apart, so neither overwrites the other. A new section becomes a new specification. Where no page is open, one field of a specification is changed by naming its id alone, and an unknown field is refused with the valid ones named. Both ways mark who made the change and verify the specification at once after it.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-correct-specifications-in-place):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](../../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: a correction takes effect at the first attempt, only what was changed reaches the specification, and no other change is lost. Scripts: python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_spec_pages.py -q; the steps each correction took from noticing the fault are kept beside the result. Ensures: Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost. Limits: It counts whether a correction took effect and what it cost, not whether the correction improved the specification. A simulated intent owner notices and corrects differently from a person.
- Implemented by: [`implementations/python/esoi/understanding/specification_correction/interface.py`](interface.py), [`implementations/python/esoi/understanding/specification_correction/spec_page.py`](spec_page.py), [`implementations/python/esoi/understanding/specification_correction/spec_page_chosen.py`](spec_page_chosen.py), [`implementations/python/esoi/understanding/specification_correction/spec_page_commands.py`](spec_page_commands.py), [`implementations/python/esoi/understanding/specification_correction/spec_page_metric.py`](spec_page_metric.py), [`implementations/python/esoi/understanding/specification_correction/spec_page_parse.py`](spec_page_parse.py), [`implementations/python/esoi/understanding/specification_correction/spec_page_sync.py`](spec_page_sync.py), [`implementations/python/esoi/structure/intent_registry/milestone_migration.py`](../../structure/intent_registry/milestone_migration.py) and 3 more

### Top implementations of Correct specifications in place

| Implementation | Result | In use |
|---|---|---|
| Field-by-Field Correction (`specs_page`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-correct-specifications-in-place)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Field-by-Field Correction](SPECS.md#specification-correctionspecs_page)** | `specification-correction:specs_page` | Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification. Each field is compared with the text the page was generated from, which tells a person's edit, a change made elsewhere and a conflict between the two apart, so neither overwrites the other. A new section becomes a new specification. Where no page is open, one field of a specification is changed by naming its id alone, and an unknown field is refused with the valid ones named. Both ways mark who made the change and verify the specification at once after it. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../../structure/intent_registry/README.md), [Display specifications readably](../readable_specs/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Check promises with scripts](SPECS.md#metric-for-correct-specifications-in-place):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

## Problems

- **[Correction out of reach](SPECS.md#prob-spec-hand-editing-is-hard):** An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.

## Ideals

- **[Effortless correction](SPECS.md#ideal-specs-edited-where-people-work):** A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
