# Intent Registry

**Purpose:** Hold an intent's specifications as one source of truth for all who work on it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > Intent Registry

Part of [ESOI library's structure tools](../README.md)

## Intent Registry (`intent-registry`)

- Out of scope: What a specification says, and how well it says it; this solution holds specifications and their connections. It's also not the measured results of metrics, nor how specifications are displayed to a reader.
- Delegates to: measurement-harness, readable-records
- Entry call: `esoi.run("intent-registry", '.')`
- Selected implementation: Specifications beside the code (`beside_code`)
- Metric: Specification navigability, Specification completeness, Specification editability
- Implemented by: [`esoi/COMPONENTS.md`](../../../../../esoi/COMPONENTS.md), [`esoi/components.csv`](../../../../../esoi/components.csv), [`esoi/esoi_template.csv`](../../../../../esoi/esoi_template.csv), [`esoi/metric-run-policy.md`](../../../../../esoi/metric-run-policy.md), [`esoi/network.md`](../../../../../esoi/network.md), [`esoi/standards/naming.md`](../../../../../esoi/standards/naming.md), [`esoi/standards/no-em-dash.md`](../../../../../esoi/standards/no-em-dash.md), [`esoi/standards/restructure-by-structure-quality.md`](../../../../../esoi/standards/restructure-by-structure-quality.md) and 81 more

### Top implementations of Intent Registry

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 79% (11 of 14 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Specification completeness. Ensures a gap in an intent's network of specifications (an unanswered field, a connection held from one end only, a specification that connects to nothing) is found, so the network stays whole.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [Specify from the Code](specify_from_code/README.md) (solution with implementations): Spare those who specify an intent from restating what is already stated by what is built.
- [Template Sync](template_sync/README.md) (solution with implementations): Keep every specification true to its author's templates as they evolve.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Intent Registry<br/><i>intent-registry</i>"]
    s1["Specify from the Code<br/><i>specify-from-code</i>"]
    s2["Template Sync<br/><i>template-sync</i>"]
    s1 -->|"What is declared and not yet specified, the specifications written, and for a new solution its specification, a skeleton of its code and a place for its evaluation"| s0
    s2 -->|"The list of fields for each type of specification, as every tool reads it"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Specifications in one central folder | `intent-registry:esoi_folder` | Every specification of an intent is kept in one folder set apart for the purpose, one table for each type of specification, with a sub-intent as a folder of its own inside it. What is built lives elsewhere and is referred to by its path. | [`interface.py`](interface.py) |  |
| Specifications beside the code | `intent-registry:beside_code` | Each solution's specifications are kept once, in the folder that holds what is built from them: the lowest folder that contains all of the solution's implementations. The intent names which folders may hold specifications, and all of them are read as one network. A sub-intent is a folder that carries its own intent beside what it builds, so folders within folders show the hierarchy of intents as the work itself is organized. Each such folder gets a generated page that says what it is for. | [`interface.py`](interface.py) | selected |
| Sheet as source | `intent-registry:sheet-as-source` | The specifications are kept where people already write together, such as a shared spreadsheet, and that copy is the source: the intent takes its specifications from there, and nothing is authored beside what is built. Keeping the two in step is the work of synchronizing a remote copy. | no code yet |  |
| One specification found and changed by id | `intent-registry:edit_by_id` | Any specification of an intent, the intent itself included, is found by its id alone: one command says where it is kept, another shows it as a document, and another changes one field of it, or several from an edited document. One locator and one writer serve every tool that changes a specification, so only the field asked for changes, an unknown field is refused with the valid ones named, who made the change is marked, and the specification is verified at once after the change. | [`rowedit.py`](rowedit.py) |  |

## Metrics

- Specification completeness (`metric-record-completeness`): Ensures a gap in an intent's network of specifications (an unanswered field, a connection held from one end only, a specification that connects to nothing) is found, so the network stays whole. (leader `live_checker`, 11 of 14 cases)
- Specification navigability (`metric-navigable-records`): Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it. (leader `beside_code`, 23 of 50 cases)
- Specification editability (`metric-record-editability`): Ensures a person can correct a specification where they already work, with the correction changing only what they changed and nothing lost.

## Problems

- Specification far from what it describes (`prob-spec-far-from-code`): The specification of a part is kept apart from the part itself, so whoever works on one does not meet the other.
- Authorship unknown (`prob-review-not-recorded`): A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.
- Correction out of reach (`prob-record-hand-editing-is-hard`): An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because the specification is kept in a form and a place made for tools.

## Ideals

- Navigable specification (`ideal-navigable-records`): A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.
- Effortless correction (`ideal-records-edited-where-people-work`): An intent owner's correction is among their most valuable contributions, since it improves both the specification and how future specifications are written. A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Down: [implementations/python/esoi/structure/intent_registry/specify_from_code](specify_from_code/README.md)
- Down: [implementations/python/esoi/structure/intent_registry/template_sync](template_sync/README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
