# Readable Records

**Purpose:** Give every intent folder a page, made from its records, that says at a glance what the intent is and how its parts fit, and a page of the whole records that a person reads, follows links through and edits.

Breadcrumb: [Top](../../../../../esoi/README.md) > [How People and Agents Come to Apply ESOI](../README.md) > Readable Records

Part of [How People and Agents Come to Apply ESOI](../README.md)

## Readable Records (`readable-records`)

- Out of scope: Holding records.
- Delegates to: intent-registry, review-tracker
- Entry call: `esoi.run("readable-records", '.')`
- Selected implementation: At a glance, full record below (`at_a_glance`)
- Metric: README glanceability, README fidelity, Record editability
- Implemented by: [`implementations/python/esoi/structure/structure_check/check.py`](../../structure/structure_check/check.py), [`implementations/python/esoi/structure/structure_check/coherence.py`](../../structure/structure_check/coherence.py), [`implementations/python/esoi/structure/structure_check/coherence_code_evidence.py`](../../structure/structure_check/coherence_code_evidence.py), [`implementations/python/esoi/structure/structure_check/coherence_paragraph.py`](../../structure/structure_check/coherence_paragraph.py), [`implementations/python/esoi/structure/structure_check/coherence_records.py`](../../structure/structure_check/coherence_records.py), [`implementations/python/esoi/structure/structure_check/ratchet.py`](../../structure/structure_check/ratchet.py), [`implementations/python/esoi/structure/structure_check/rules/entry_rules.py`](../../structure/structure_check/rules/entry_rules.py), [`implementations/python/esoi/structure/structure_check/rules/generated.py`](../../structure/structure_check/rules/generated.py) and 53 more

### Top implementations of Readable Records

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Record editability. Measures whether a person can change a field of a record, or add a record, where they already work and have the change reach the records alone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Record tables only | `readable-records:full_page` | A page is written into every intent folder from its records: what the intent is, how its solutions fit together in one paragraph, then its problems, ideals, solutions, implementations and metrics by id, in file order. The check reports a page that differs from what the records generate. | [`interface.py`](interface.py) |  |
| At a glance, full record below | `readable-records:at_a_glance` | The page opens with the name, vision statement and opportunities, the paragraph on how the solutions fit, the solution diagram inline, a table of each solution's one-line entry call and selected implementation, problems and ideals in a line each, metrics with their current leader and links to the sub-intents, the parent intent and the repository's top README. A divider follows, and below it the full record tables. | [`interface.py`](interface.py) | selected |
| Compact page of links | `readable-records:links_page` | The page holds the name, the vision statement and links: to each sub-intent, the parent intent, the repository's top README and each record file with its row count. | [`interface.py`](interface.py) |  |
| README written by hand | `readable-records:hand-written-readme` | A person writes a summary of the intent beside the records. | no code yet |  |
| Editable records page per folder | `readable-records:records_page` | Each folder that holds records gets `RECORDS.md`: every record a section named by its id, its fields as `**Name**: text` in template order (empty required fields visible, empty optional ones listed in one line), lists as bullets, and every id that names another record a relative link to its section, so a person navigates the tree on GitHub. An intent page links its parent and sub-intents and shows each solution's approach with the implementation chosen now. A person edits fields on GitHub or locally and `esoi records apply` writes them into the CSV files: each field is compared with the hash the page's hidden comment holds, so a person's edit, a change to the records and a conflict are told apart and neither side is overwritten; a `### new` section becomes a record with an id. `esoi check` reports a page with unapplied edits and a page out of date as two findings. | no code yet |  |

## Metrics

- README fidelity (`metric-readme-fidelity`): Measures whether the generated page equals what the records say and is reported when it does not. (leader `live_readme`, 10 of 10 cases)
- README glanceability (`metric-readme-glanceability`): Measures whether an intent folder's README tells a person on the first screen what the intent is, how its solutions fit and where to go next. (leader `at_a_glance`, 2 of 4 cases)

## Problems

- Records unreadable at a glance (`prob-records-unreadable-at-a-glance`): An intent's folder of CSV files states it completely, but a person clicking into it cannot tell at a glance what the intent is for, how its solutions fit or where to go next: that takes opening several files and following ids between them.

## Ideals

- Glanceable intent (`ideal-glanceable-intent`): Anyone clicking into an intent folder sees on the first screen what the intent is, how its solutions fit together and where to go next.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [How People and Agents Come to Apply ESOI](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
