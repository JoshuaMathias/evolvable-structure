# Intent Registry

**Purpose:** Record every problem, ideal, solution, implementation and metric of a project as linked records that people and checks both read, and that a person can change one field at a time.

Breadcrumb: [Top](../../../../../esoi/README.md) > [A Project's Records and Code as One Structure](../README.md) > Intent Registry

Part of [A Project's Records and Code as One Structure](../README.md)

## Intent Registry (`intent-registry`)

- Out of scope: Measured results; pages for readers.
- Delegates to: measurement-harness, readable-records
- Entry call: `esoi.run("intent-registry", '.')`
- Selected implementation: Records beside the code (`beside_code`)
- Metric: Navigable records, Record completeness, Record editability
- Implemented by: [`esoi/COMPONENTS.md`](../../../../../esoi/COMPONENTS.md), [`esoi/components.csv`](../../../../../esoi/components.csv), [`esoi/esoi_template.csv`](../../../../../esoi/esoi_template.csv), [`esoi/metric-run-policy.md`](../../../../../esoi/metric-run-policy.md), [`esoi/network.md`](../../../../../esoi/network.md), [`esoi/standards/naming.md`](../../../../../esoi/standards/naming.md), [`esoi/standards/no-em-dash.md`](../../../../../esoi/standards/no-em-dash.md), [`esoi/standards/restructure-by-structure-quality.md`](../../../../../esoi/standards/restructure-by-structure-quality.md) and 76 more

### Top implementations of Intent Registry

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 79% (11 of 14 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Record completeness. Share of records with every template field filled and every link resolving both ways.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [Specify from the Code](specify_from_code/README.md) (solution with implementations): Keep the records of a solution and its alternatives in step with the code that declares them, and create a new solution in one command.
- [Template Sync](template_sync/README.md) (solution with implementations): Derive the registry's fields from the intent template in the skill so the author's wording stays the single definition.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Intent Registry<br/><i>intent-registry</i>"]
    s1["Specify from the Code<br/><i>specify-from-code</i>"]
    s2["Template Sync<br/><i>template-sync</i>"]
    s1 -->|"Findings (rule S30), the rows written, and for a new solution the records, a code skeleton and an evaluation folder"| s0
    s2 -->|"A committed field list per type"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Records in the esoi folder | `intent-registry:esoi_folder` | Every record of the top intent in one CSV per type under the project's `esoi/` folder, edited by hand and read by the check, the tracker and the selection; a sub-intent is a folder of its own inside it. Any record file may carry a `reviewed_by` mark (who reviewed and when; empty is a person's, read by `records.review_marks`) and an intent may name its `overall_solution_id`. | [`interface.py`](interface.py) |  |
| Records beside the code | `intent-registry:beside_code` | Each solution's records live once, in the folder that holds its code (the lowest folder that holds all of its implementations), next to that code; the folders are named in `[records] beside_code` in esoi.toml, the library reads them as part of the same tree, and each folder gets a generated README. The top intent stays in `esoi/` with its intent.csv; a sub-intent is a folder with its own intent.csv beside its code. `esoi records place` moves the records there. | [`interface.py`](interface.py) | selected |
| Sheet as source | `intent-registry:sheet-as-source` | The Google Sheet holds the records and the repository pulls a copy. The general form of this arm is `review-tracker:remote_copy_sync`, which keeps a remote copy in step through an adapter, so a sheet is one adapter of it. | no code yet |  |
| One record found and changed by id | `intent-registry:edit_by_id` | `esoi records where ID` names the file, row and page section that hold any record of the intent tree (an intent id too); `show` writes it as a document; `set ID FIELD VALUE` changes one field and `edit ID` changes a record in an editor or from the document `show --out` wrote. One public row locator and one row writer (`rowedit.py`) serve these commands, `esoi select --promote` and `esoi admit`, so only the asked cell of a file changes, an unknown field is refused with the valid ones, the file's `reviewed_by` mark says who made the change, and the cheap record checks on the touched record are printed after the write. | no code yet |  |

## Metrics

- Record completeness (`metric-record-completeness`): Share of records with every template field filled and every link resolving both ways. (leader `live_checker`, 11 of 14 cases)
- Navigable records (`metric-navigable-records`): Measures whether a solution's specification and its code can be found from each other: in the same folder or one link apart, reachable from the top README, linked in one hop to the files or registry that implement it, kept once, and described by a README wherever an implementation lives. (leader `beside_code`, 23 of 50 cases)
- Record editability (`metric-record-editability`): Measures whether a person can change a field of a record, or add a record, where they already work and have the change reach the records alone.

## Problems

- Specification far from the code (`prob-spec-far-from-code`): A person reading the code of a solution cannot find its specification without leaving the code tree: the records sit in a separate folder, a code folder carries no page that says what it is for, and a change to the code and to its spec happen in two places.
- Who reviewed a record is not recorded (`prob-review-not-recorded`): A record does not say whether a person reviewed it or the AI kept it, so a program that changes structure is told by its caller which records a person owns, and a record nobody told it about may be changed as if it were the AI's.
- Editing one record by hand is hard (`prob-record-hand-editing-is-hard`): A person who wants to change one record cannot easily find which file and row hold it, must edit long one-paragraph cells in wide CSV files, and cannot edit where their team already works, so changes to records are slow, error-prone or put off.

## Ideals

- Navigable records (`ideal-navigable-records`): A person opening a code folder finds the specification of what it holds beside it, and a person opening a specification finds its code one folder away.
- Records edited where people work (`ideal-records-edited-where-people-work`): A person can correct any record in seconds, where they already work, and the correction reaches the records alone, without overwriting anyone's other change.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [A Project's Records and Code as One Structure](../README.md)
- Down: [implementations/python/esoi/structure/intent_registry/specify_from_code](specify_from_code/README.md)
- Down: [implementations/python/esoi/structure/intent_registry/template_sync](template_sync/README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
