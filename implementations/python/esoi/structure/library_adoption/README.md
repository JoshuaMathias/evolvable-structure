# Library Adoption

**Purpose:** Let an intent build on solutions defined elsewhere while specifying only what is its own.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > Library Adoption

Part of [ESOI library's structure tools](../README.md)

## Library Adoption (`library-adoption`)

- Out of scope: The judgement that two solutions are the same; a person makes it. It's also not the reuse of measured results or of what is built, only of what is specified.
- Delegates to: intent-registry, structure-check, readable-records, consumer-check
- Entry call: `esoi.run("library-adoption", '.')`
- Selected implementation: Adopted by reference (`reference-column`)
- Metric: Adoption clarity
- Implemented by: [`implementations/python/esoi/structure/library_adoption/interface.py`](interface.py), [`implementations/python/esoi/structure/library_adoption/resolve.py`](resolve.py), [`implementations/python/esoi/structure/structure_check/rules/adoption_rules.py`](../structure_check/rules/adoption_rules.py), [`implementations/python/esoi/understanding/readable_records/readme_adopted.py`](../../understanding/readable_records/readme_adopted.py)

### Top implementations of Library Adoption

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Adoption clarity. Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Adopted by reference | `library-adoption:reference-column` | Each solution an intent adopts or specializes names the solution it refers to and the library that defines it, in the same form used for any dependency across projects. The intent states once where each library is found. Adopted solutions are kept apart from the intent's own wherever its solutions are listed, each reference is resolved against the library's specifications, and an adopted solution that restates its source is reported. Where specifications are displayed, an adopted solution links to its page at the source. | [`interface.py`](interface.py) | selected |
| Copied specifications | `library-adoption:copied-records` | The intent copies the specifications of the solutions it needs from the library into its own, edits them to fit, and notes where each one came from. | no code yet |  |

## Metrics

- Adoption clarity (`metric-adoption-clarity`): Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.

## Problems

- Borrowed solutions restated (`prob-copied-library-solutions`): An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.

## Ideals

- Clear provenance (`ideal-own-records-only`): An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
