# Intent registry

**Purpose:** Hold an intent's specifications as one source of truth for all who work on it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > Intent registry

Part of [ESOI library's structure tools](../README.md)

## Intent registry (`intent-registry`)

- Out of scope: What a specification says, and how well it says it; this solution holds specifications and their connections. It's also not a store of measured results.
- Delegates to: measurement-harness, readable-records, specification-correction
- Entry call: `esoi.run("intent-registry", '.')`
- Selected implementation: Specifications beside what is built (`beside_code`)
- Metric: Specification navigability, Network wholeness
- Implemented by: [`esoi/COMPONENTS.md`](../../../../../esoi/COMPONENTS.md), [`esoi/components.csv`](../../../../../esoi/components.csv), [`esoi/esoi_template.csv`](../../../../../esoi/esoi_template.csv), [`esoi/metric-run-policy.md`](../../../../../esoi/metric-run-policy.md), [`esoi/network.md`](../../../../../esoi/network.md), [`esoi/standards/naming.md`](../../../../../esoi/standards/naming.md), [`esoi/standards/no-em-dash.md`](../../../../../esoi/standards/no-em-dash.md), [`esoi/standards/restructure-by-structure-quality.md`](../../../../../esoi/standards/restructure-by-structure-quality.md) and 88 more

### Top implementations of Intent registry

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (14 of 14 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Network wholeness. Ensures the network an intent registry holds is whole: every required field answered, every connection held from both ends, and no specification left unconnected.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- [Fact derivation](specify_from_code/README.md) (solution with implementations): Spare those who specify an intent from restating what is already stated by what is built.
- [Template following](template_sync/README.md) (solution with implementations): Keep every specification true to the specification templates as their author refines them.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Intent registry<br/><i>intent-registry</i>"]
    s1["Fact derivation<br/><i>specify-from-code</i>"]
    s2["Template following<br/><i>template-sync</i>"]
    s1 -->|"The facts stated by what is built and not yet specified, and the specifications written from them"| s0
    s2 -->|"The list of fields for each type of specification, as every tool reads it"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Specifications in one central folder | `intent-registry:esoi_folder` | Every specification of an intent is kept in one folder set apart for the purpose, one table for each type of specification, with a sub-intent as a folder of its own inside it. What is built lives elsewhere and is referred to by its path. | [`interface.py`](interface.py) |  |
| Specifications beside what is built | `intent-registry:beside_code` | Each solution's specifications are kept once, in the folder that holds what is built from them; where a solution's implementations are spread over several folders, in the nearest folder that contains them all. The intent names which folders may hold specifications, and all of them are read as one network. A sub-intent is a folder that carries its own intent beside what it builds, so folders within folders show the hierarchy of intents as the work itself is organized. Each such folder gets a generated page that says what it is for. | [`interface.py`](interface.py) | selected |
| Shared sheet as source | `intent-registry:sheet-as-source` | The specifications are written and kept where people already write together, such as a shared spreadsheet, and the intent reads them from there. Nothing is specified beside what is built: a part leads to its specification only through a link to the shared place. | no code yet |  |

## Metrics

- Network wholeness (`metric-record-completeness`): Ensures the network an intent registry holds is whole: every required field answered, every connection held from both ends, and no specification left unconnected. (leader `live_checker`, 14 of 14 cases)
- Specification navigability (`metric-navigable-records`): Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it. (leader `beside_code`, 23 of 50 cases)

## Problems

- Reason and result apart (`prob-spec-far-from-code`): Those who work on a part of what is built do not come across the reason for it, and those who specify a reason do not see what fulfills it.
- Authorship unknown (`prob-review-not-recorded`): A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.

## Ideals

- Navigable specification (`ideal-navigable-records`): A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Down: [implementations/python/esoi/structure/intent_registry/specify_from_code](specify_from_code/README.md)
- Down: [implementations/python/esoi/structure/intent_registry/template_sync](template_sync/README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
