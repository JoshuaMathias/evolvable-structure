# Intent registry

**Purpose:** Hold an intent's specifications as one source of truth for all who work on it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > Intent registry

Part of [ESOI library's structure tools](../README.md)

## [Intent registry](README.md) (`intent-registry`)

**Approach:** Keep each specification once in a consistent form, connected in both directions to those it relates to and marked with who chose its words, so that what is stable, what is changeable and what comes next are read from one network.

**Application question:** What is your intent, and where do you want its specifications kept?

**Out of scope:** What a specification says, and how well it says it; this solution holds specifications and their connections. It's also not a store of measured results.

- **Entry call:** `esoi.run("intent-registry", '.')`
- **Selected implementation:** **[Specifications beside what is built](SPECS.md#intent-registrybeside_code):** Each solution's specifications are kept once, in the folder that holds what is built from them; where a solution's implementations are spread over several folders, in the nearest folder that contains them all. The intent names which folders may hold specifications, and all of them are read as one network. A sub-intent is a folder that carries its own intent beside what it builds, so folders within folders show the hierarchy of intents as the work itself is organized. Each such folder gets a generated page that says what it is for. **Uses:** [Template following](template_sync/README.md), [Fact derivation](specify_from_code/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-intent-registry-spec-completeness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: sample networks of an intent's specifications, each whole or holding exactly one known gap. Pass rule: a network passes when exactly the gap present is reported, and a whole network is reported as whole. Ensures: Ensures a gap in the network an intent registry holds is reported, and a whole network is reported as whole. Limits: It sees that a field is answered and a connection held, not that either is right. A connection that should exist and was never made is not seen. The sample networks hold only the gaps foreseen.
- **Metric:** **[Real measurement](SPECS.md#metric-for-intent-registry-navigable-records):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: an intent's solutions with the two places a person starts from, what is built and the intent's entry, and the number of steps allowed. Pass rule: a solution passes when its specification is found within the steps allowed from both starts and is kept in one place only; arrangements compete on the share passed. Ensures: Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it. Limits: At the offline tier it reads only what an arrangement shows, so whether a person finds a specification sooner, and whether they can tell whose words it holds, are seen only in the tiers where readers look. A specification can be reached and still be wrong.
- Implemented by: [`esoi/COMPONENTS.md`](../../../../../esoi/COMPONENTS.md), [`esoi/components.csv`](../../../../../esoi/components.csv), [`esoi/esoi_template.csv`](../../../../../esoi/esoi_template.csv), [`esoi/metric-run-policy.md`](../../../../../esoi/metric-run-policy.md), [`esoi/network.md`](../../../../../esoi/network.md), [`esoi/standards/naming.md`](../../../../../esoi/standards/naming.md), [`esoi/standards/no-em-dash.md`](../../../../../esoi/standards/no-em-dash.md), [`esoi/standards/restructure-by-structure-quality.md`](../../../../../esoi/standards/restructure-by-structure-quality.md) and 106 more

### Top implementations of Intent registry

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (14 of 14 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Real measurement](SPECS.md#metric-for-intent-registry-spec-completeness)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Fact derivation](specify_from_code/README.md)** (solution with implementations): Spare those who specify an intent from restating what is already stated by what is built.
- **[Template following](template_sync/README.md)** (solution with implementations): Keep every specification true to the specification templates as their author refines them.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Intent registry<br/>(intent-registry)"]
    s1["Fact derivation<br/>(specify-from-code)"]
    s2["Template following<br/>(template-sync)"]
    s1 -->|"The facts stated by what is built and not yet specified, and the specifications written from them"| s0
    s2 -->|"The list of fields for each type of specification, and a report where that list no longer matches the author's templates"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Specifications in one central folder](SPECS.md#intent-registryesoi_folder)** | `intent-registry:esoi_folder` | Every specification of an intent is kept in one folder set apart for the purpose, one table for each type of specification, with a sub-intent as a folder of its own inside it. What is built lives elsewhere and is referred to by its path. | [`interface.py`](interface.py) |  | [Template following](template_sync/README.md) |
| **[Specifications beside what is built](SPECS.md#intent-registrybeside_code)** | `intent-registry:beside_code` | Each solution's specifications are kept once, in the folder that holds what is built from them; where a solution's implementations are spread over several folders, in the nearest folder that contains them all. The intent names which folders may hold specifications, and all of them are read as one network. A sub-intent is a folder that carries its own intent beside what it builds, so folders within folders show the hierarchy of intents as the work itself is organized. Each such folder gets a generated page that says what it is for. | [`interface.py`](interface.py) | selected | [Template following](template_sync/README.md), [Fact derivation](specify_from_code/README.md) |
| **[Shared sheet as source](SPECS.md#intent-registrysheet-as-source)** | `intent-registry:sheet-as-source` | The specifications are written and kept where people already write together, such as a shared spreadsheet, and the intent reads them from there. Nothing is specified beside what is built: a part leads to its specification only through a link to the shared place. | no code yet |  | [Remote copy sync](../../understanding/remote_copy_sync/README.md) |

## Metrics

- **[Real measurement](SPECS.md#metric-for-intent-registry-spec-completeness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_checker`, 14 of 14 cases)
- **[Real measurement](SPECS.md#metric-for-intent-registry-navigable-records):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `beside_code`, 23 of 50 cases)

## Problems

- **[Reason and result apart](SPECS.md#prob-spec-far-from-code):** Those who work on a part of what is built do not come across the reason for it, and those who specify a reason do not see what fulfills it.
- **[Authorship unknown](SPECS.md#prob-review-not-recorded):** A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.

## Ideals

- **[Navigable specification](SPECS.md#ideal-navigable-specs):** A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Down: [implementations/python/esoi/structure/intent_registry/specify_from_code](specify_from_code/README.md)
- Down: [implementations/python/esoi/structure/intent_registry/template_sync](template_sync/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
