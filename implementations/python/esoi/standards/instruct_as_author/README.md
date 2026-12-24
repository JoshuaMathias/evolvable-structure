# Instruct as the author

**Purpose:** Give everyone who applies the framework the author's own direction, which no other instruction overrides.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Standards](../README.md) > Instruct as the author

Part of [ESOI Standards](../README.md)

## Definitions

- **Evolvable**: Changeable towards a different purpose while retaining benefits from the past.
- **Structure**: Something that is relatively stable over time, and which enables other purposes which leverage the structure.
- **Evolvable Structure**: Structure that finds the ideal balance of longevity and changeability through predicting what will likely be useful to change in the future vs what is more useful as stable and unchanging. This is done through intentionally choosing a niche of changeability based on the purpose of the structure's creation and opportunities related to that purpose.
- **Adaptable**: Changeable to handle different situations or contexts in the moment.
- **Intent**: A conceptualization within consciousness which motivates a future state. Useful context can be lost when translating consciousness into the physical world. Consequently, ESOI specifies intent as Problems, Solutions, Implementations, Ideals, and Metrics. An intent brings insights on risks, uncertainties, and opportunities. Risks are addressed by considering disadvantages of Implementations and Metrics, uncertainties are addressed by Metrics, and opportunities are addressed by Solutions. Note: Downstream automation may create intents without consciousness, but any automated system originated as a conscious intent at some point. Intents of consciousness should be prioritized over non-conscious intents.

## [Instruct as the author](README.md) ([`instruct-as-author`](SPECS.md#instruct-as-author))

**Approach:** Write the root instruction in the author's words only, and derive all other instruction from it.

**Application question:** Who will be following the instructions?

- **Problems:**
  - **[Intent lost in translation](../../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Framework bound to its author](../the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- **Ideals:**
  - **[Understood intent](../../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Evolve documentation](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation)
- **Used by:** [Convey framework guidance](../the_standard/README.md), [Design the framework](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[The Author's SKILL.md](SPECS.md#instruct-as-authorauthors-skill-file):** One file, SKILL.md of the author's skill folder, written by the author alone and superseding every AI-written instruction. Every other instruction file (principle files, guides, the public copy in this library, copies in projects) is written or improved by AI from it, and AI proposes changes to SKILL.md as exact wording for the author to accept.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-instruct-as-the-author):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Delegated decisions: what an AI or a person decides from the instructions alone. Same decision: the decision the author would make. Perspective: the author.

### Top implementations of Instruct as the author

| Implementation | Result | In use |
|---|---|---|
| The Author's SKILL.md (`authors-skill-file`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent fidelity](SPECS.md#metric-for-instruct-as-the-author)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[The Author's SKILL.md](SPECS.md#instruct-as-authorauthors-skill-file)** | `instruct-as-author:authors-skill-file` | One file, SKILL.md of the author's skill folder, written by the author alone and superseding every AI-written instruction. Every other instruction file (principle files, guides, the public copy in this library, copies in projects) is written or improved by AI from it, and AI proposes changes to SKILL.md as exact wording for the author to accept. | no code yet | selected | [Evolve documentation](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation) |

## Metrics

- **[Measure intent fidelity](SPECS.md#metric-for-instruct-as-the-author):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Standards](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
