# start_where_owner_is

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI User Interface](../README.md) > start_where_owner_is

Part of [ESOI User Interface](../README.md)

## [Start where the owner is](README.md) ([`start-where-owner-is`](SPECS.md#start-where-owner-is))

**Purpose:** Give every intent owner the best entry into the framework for where they are now.

**Approach:** Take the owner's prompt as the answer to the one question, ask it aloud once and only when nothing was given, and begin from what the owner says they are trying to do now; an empty answer or I don't know goes straight to Life Design, with no second ask.

**Application question:** What's top of mind right now?

**Out of scope:** Steps after the entry; the rest of the path belongs to the solution this sub-intent implements.

- **Problems:**
  - **[Missing root structure](../../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[No order to follow](../the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Rooted intention](../../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Specify an integrated self](README.md), [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Apply the framework](../../README.md)
- **Entry call:** `esoi next --prompt "WORDS"`
- **Selected implementation:** **[Product ESOI Integration](SPECS.md#start-where-owner-isproduct-esoi-integration):** A product that applies ESOI is where the owner enters. It asks the one entry question of the solution, and when the owner does not know or does not say, Life Design comes first, where the owner's top intentions are specified once through Specify an integrated self. A new intention is created as its own top-level intent with no parent. Both are interfaces of the product over the framework's solutions, so each improves as the solutions beneath it improve.
- **Metric:** **[Measure application effort](SPECS.md#metric-for-start-where-the-owner-is):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### Top implementations of Start where the owner is

| Implementation | Result | In use |
|---|---|---|
| Product ESOI Integration (`product-esoi-integration`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure application effort](SPECS.md#metric-for-start-where-the-owner-is)**. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Specify an integrated self](README.md) ([`specify-integrated-self`](SPECS.md#specify-integrated-self))

**Purpose:** Give a person one integrated self: a coherent set of top-level intents that what they want and must do all falls under.

**Approach:** Start from what they would say at the end of their life, gather everything they want and must do, propose the areas that cover it, and let them reshape and confirm; then create the one top intent with a solution and a placed intent for each confirmed area.

**Application question:** At the end of your life, what is one thing you could say to remind yourself that you're satisfied with the life you lived?

**Out of scope:** What happens after the intents exist (the Specify loop for each intent); placing existing work under the intents; the first piece of work.

- **Problems:**
  - **[Missing root structure](../../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[No order to follow](../the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Rooted intention](../../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Start where the owner is](README.md), [Apply the framework](../../README.md)
- **Entry call:** `implements`
- **Selected implementation:** **[Life design flow](SPECS.md#specify-integrated-selflife-design-flow):** Translated from the life design flow of a product that applies ESOI: one answer from the end of life, one list of everything wanted and needed, a proposal of about four top-level intents, reshaping by the person with the AI rewriting only the intents that need it, and one batch that creates the confirmed intents. The answers are kept so a changed answer resumes at the first changed step.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-specify-an-integrated-self):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1), (measure-intent-owner-value-efficiency, 1), (measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
    - **[Measure intent owner value efficiency](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
    - **[Measure application effort](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### Top implementations of Specify an integrated self

| Implementation | Result | In use |
|---|---|---|
| Life design flow (`life-design-flow`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent fidelity](SPECS.md#metric-for-specify-an-integrated-self)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of ui connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Start where the owner is<br/>(start-where-owner-is)"]
    s1["Specify an integrated self<br/>(specify-integrated-self)"]
    s1 -->|"top_intent"| s0
```

The same in words:

- Specify an integrated self gives top intent to Start where the owner is

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Product ESOI Integration](SPECS.md#start-where-owner-isproduct-esoi-integration)** | `start-where-owner-is:product-esoi-integration` | A product that applies ESOI is where the owner enters. It asks the one entry question of the solution, and when the owner does not know or does not say, Life Design comes first, where the owner's top intentions are specified once through Specify an integrated self. A new intention is created as its own top-level intent with no parent. Both are interfaces of the product over the framework's solutions, so each improves as the solutions beneath it improve. | no code yet | selected | [Specify an integrated self](README.md), [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |
| **[Life design flow](SPECS.md#specify-integrated-selflife-design-flow)** | `specify-integrated-self:life-design-flow` | Translated from the life design flow of a product that applies ESOI: one answer from the end of life, one list of everything wanted and needed, a proposal of about four top-level intents, reshaping by the person with the AI rewriting only the intents that need it, and one batch that creates the confirmed intents. The answers are kept so a changed answer resumes at the first changed step. | no code yet | selected | [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |

## Metrics

- **[Measure application effort](SPECS.md#metric-for-start-where-the-owner-is):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **[Measure intent fidelity](SPECS.md#metric-for-specify-an-integrated-self):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI User Interface](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
