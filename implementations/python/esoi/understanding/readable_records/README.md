# Readable Specifications

**Purpose:** Display an intent specification for people to understand at a glance and correct in place.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Readable Specifications

Part of [ESOI library's understanding tools](../README.md)

## Readable Specifications (`readable-records`)

- Out of scope: Holding the specifications; a page is a view, and the source of truth stays where tools read it. It's also not what a person writes about the intent in their own words, which stays theirs.
- Delegates to: intent-registry, review-tracker
- Entry call: `esoi.run("readable-records", '.')`
- Selected implementation: At a glance, full specification below (`at_a_glance`)
- Metric: Understanding at a glance, Page fidelity, Specification editability
- Implemented by: [`implementations/python/esoi/structure/structure_check/check.py`](../../structure/structure_check/check.py), [`implementations/python/esoi/structure/structure_check/coherence.py`](../../structure/structure_check/coherence.py), [`implementations/python/esoi/structure/structure_check/coherence_code_evidence.py`](../../structure/structure_check/coherence_code_evidence.py), [`implementations/python/esoi/structure/structure_check/coherence_paragraph.py`](../../structure/structure_check/coherence_paragraph.py), [`implementations/python/esoi/structure/structure_check/coherence_records.py`](../../structure/structure_check/coherence_records.py), [`implementations/python/esoi/structure/structure_check/ratchet.py`](../../structure/structure_check/ratchet.py), [`implementations/python/esoi/structure/structure_check/rules/entry_rules.py`](../../structure/structure_check/rules/entry_rules.py), [`implementations/python/esoi/structure/structure_check/rules/generated.py`](../../structure/structure_check/rules/generated.py) and 56 more

### Top implementations of Readable Specifications

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Specification editability. Ensures a person can correct a specification where they already work, with the correction changing only what they changed and nothing lost.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Specification tables only | `readable-records:full_page` | A page in every intent folder holds what the intent is, one paragraph on how its solutions fit together, and then every problem, ideal, solution, implementation and metric by id, in the order they are kept. | [`interface.py`](interface.py) |  |
| At a glance, full specification below | `readable-records:at_a_glance` | The page opens with the intent's name, vision statement and opportunities, the paragraph on how its solutions fit together, and their diagram. Then come each solution with how it is called and its selected implementation, the problems and ideals in a line each, the metrics with their current leader, and links to the sub-intents, the parent intent and the top of the repository. Below a divider, every specification follows in full. | [`interface.py`](interface.py) | selected |
| Compact page of links | `readable-records:links_page` | The page holds the intent's name, its vision statement and links: to each sub-intent, the parent intent, the top of the repository and each file of specifications with its count. | [`interface.py`](interface.py) |  |
| Page written by hand | `readable-records:hand-written-readme` | A person writes an account of the intent beside its specifications, in their own words and order. | no code yet |  |
| Editable specification page per folder | `readable-records:records_page` | Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template, lists as bullets, and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification: each field is compared with what the page held when it was generated, so a person's edit, a change made elsewhere and a conflict between the two are told apart, and neither overwrites the other. A new section becomes a new specification. A page with edits not yet applied, and a page out of date, are each reported. | no code yet |  |

## Metrics

- Page fidelity (`metric-readme-fidelity`): Ensures a generated page says exactly what its specifications say, and that a page which differs is reported. (leader `live_readme`, 10 of 10 cases)
- Understanding at a glance (`metric-readme-glanceability`): Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next, from a page that says only what is specified. (leader `at_a_glance`, 2 of 4 cases)

## Problems

- Specifications unreadable at a glance (`prob-records-unreadable-at-a-glance`): An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.

## Ideals

- Glanceable intent (`ideal-glanceable-intent`): Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
