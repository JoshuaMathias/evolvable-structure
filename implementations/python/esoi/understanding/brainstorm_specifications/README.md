# Brainstorm specifications

**Purpose:** Put in front of whoever decides a set of specifications every candidate worth considering, including those they had not named.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Brainstorm specifications

Part of [Pragmatic Understanding](../README.md)

## [Brainstorm specifications](README.md) (`brainstorm-specifications`)

**Approach:** Read the question that the specification type exists to answer from the template data, propose candidate specifications of that type freely and widely from the intent's context and the solutions already available, and leave deciding which belong to the owner or to Write specifications.

**Application question:** What might belong in this set that has not been named yet?

**Out of scope:** Deciding which candidates belong, writing them in full, linking them and judging whether they are true; a candidate is a proposal.

- **Problems:**
  - **[Set decided from what was named](SPECS.md#prob-set-decided-from-what-was-named):** The set of problems, ideals or solutions of an intent is decided from what its owner or writer can name at the time, so something that matters is left out.
- **Ideals:**
  - **[Nothing that matters missed](SPECS.md#ideal-nothing-that-matters-missed):** A set is decided among everything worth considering, including what its owner had not thought of.
- **Uses:** [Follow the specification template](../../structure/intent_registry/template_sync/README.md)
- **Used by:** [Write specifications](../specification_writing/README.md), [Communicate intent](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Propose From the Intent's Context and the Available Solutions](SPECS.md#brainstorm-specificationspropose-from-context):** The question the type exists to answer is read from the template data by the parameter. The AI reads the intent's vision, its background and what is already specified, and the solutions already available, and proposes many candidate specifications of the type, favouring coverage and surprise over correctness. Each candidate is a name and a sentence with what it draws on, and the choice is left to the owner or to Write specifications.
- **Metric:** **[Measure exploration yield](SPECS.md#metric-for-brainstorm-specifications):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
  - **Formula:** [(measure-exploration-yield, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Measure exploration yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
      - **Parameters:** Alternatives: the candidates proposed for one set. Considered before: what the owner had named. Counted: a candidate that is in the final set and had not been named.
    - **[Measure the share of tries that turned out right](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a candidate that the owner or Write specifications accepts into the set. Tries: the candidates proposed.

### Top implementations of Brainstorm specifications

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure exploration yield](SPECS.md#metric-for-brainstorm-specifications)**. Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Propose From the Intent's Context and the Available Solutions](SPECS.md#brainstorm-specificationspropose-from-context)** | `brainstorm-specifications:propose-from-context` | The question the type exists to answer is read from the template data by the parameter. The AI reads the intent's vision, its background and what is already specified, and the solutions already available, and proposes many candidate specifications of the type, favouring coverage and surprise over correctness. Each candidate is a name and a sentence with what it draws on, and the choice is left to the owner or to Write specifications. | no code yet | selected | [Follow the specification template](../../structure/intent_registry/template_sync/README.md) |
| **[Decide Among What Was Named](SPECS.md#brainstorm-specificationsdecide-among-what-was-named)** | `brainstorm-specifications:decide-among-what-was-named` | No candidates are generated: the set is decided among what the owner or writer has named. | no code yet |  | none |

## Metrics

- **[Measure exploration yield](SPECS.md#metric-for-brainstorm-specifications):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

## Problems

- **[Set decided from what was named](SPECS.md#prob-set-decided-from-what-was-named):** The set of problems, ideals or solutions of an intent is decided from what its owner or writer can name at the time, so something that matters is left out.

## Ideals

- **[Nothing that matters missed](SPECS.md#ideal-nothing-that-matters-missed):** A set is decided among everything worth considering, including what its owner had not thought of.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
