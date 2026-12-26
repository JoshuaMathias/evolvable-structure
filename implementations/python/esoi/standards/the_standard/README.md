# Convey framework guidance

**Purpose:** Enable anyone to apply ESOI without its author.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Standards](../README.md) > Convey framework guidance

Part of [ESOI Standards](../README.md)

## Definitions

- **Evolvable**: Changeable towards a different purpose while retaining benefits from the past.
- **Structure**: Something that is relatively stable over time, and which enables other purposes which leverage the structure.
- **Evolvable Structure**: Structure that finds the ideal balance of longevity and changeability through predicting what will likely be useful to change in the future vs what is more useful as stable and unchanging. This is done through intentionally choosing a niche of changeability based on the purpose of the structure's creation and opportunities related to that purpose.
- **Adaptable**: Changeable to handle different situations or contexts in the moment.
- **Intent**: A conceptualization within consciousness which motivates a future state. Useful context can be lost when translating consciousness into the physical world. Consequently, ESOI specifies intent as Problems, Solutions, Implementations, Ideals, and Metrics. An intent brings insights on risks, uncertainties, and opportunities. Risks are addressed by considering disadvantages of Implementations and Metrics, uncertainties are addressed by Metrics, and opportunities are addressed by Solutions. Note: Downstream automation may create intents without consciousness, but any automated system originated as a conscious intent at some point. Intents of consciousness should be prioritized over non-conscious intents.

## [Convey framework guidance](README.md) ([`the-standard`](SPECS.md#the-standard))

**Approach:** Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask.

**Application question:** What do you want to build or improve, and who will be doing the work?

**Out of scope:** What ESOI says; its author decides that, and this solution is how it is conveyed. It's also not verification that an application is correct, only the understanding needed to make one.

- **Problems:**
  - **[Framework bound to its author](SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- **Ideals:**
  - **[Rooted intention](../../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
  - **[Understood intent](../../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Follow application steps](../../ui/the_steps/README.md), [Distribute guidance](../../structure/skill_distribution/README.md), [Instruct as the author](../instruct_as_author/README.md), [Evolve documentation](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation)
- **Used by:** [Design the framework](../../README.md)
- **Entry call:** `esoi.run("the-standard", '.')`
- **Selected implementation:** **[Documentation by Reader Need](SPECS.md#the-standarddocumentation-folder):** Guidance is many short pages of four kinds, by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up. The reference holds the definitions, the principles and the specification template of each type of specification, generated from the author's words whenever they change. A newcomer begins from a small worked example written into their own project, and the how-to guides follow the author's steps.
- **Metric:** **[Measure application effort](../../SPECS.md#metric-for-apply-the-framework):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-convey-framework-guidance):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the author of ESOI. Specification: the guidance alone, which is what a newcomer reads to begin. Decisions: each newcomer's application of ESOI to an intent, rated by the author on how closely it matches how the author would apply it, divided by the attention spent, each question asked counting as attention. Baseline: newcomers given the best available baseline guidance. Was the solution Guidance sufficiency (measure-docs-and-templates), now only these parameters. Purpose: Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible. Approach: Have a newcomer apply the standard from its guidance alone, rate how closely the application matches how its author would apply it, and divide the rating by the attention spent, counting each question asked as attention. Measures of success: The average rating divided by attention over newcomers, above that of newcomers given the best available baseline guidance, and a second rater giving the same rating on a sample of applications. Limitations: A simulated newcomer misreads and asks differently from a person. Each rating is the judgement of ESOI's author or of a delegate, so the metric inherits what they notice. Whether an application goes on to benefit its intent is not seen.
- Implemented by: [`implementations/python/esoi/standards/the_standard/docs.py`](docs.py), [`implementations/python/esoi/standards/the_standard/interface.py`](interface.py), [`.gitignore`](../../../../../.gitignore), [`CHANGELOG-0.1-to-0.20.md`](../../../../../CHANGELOG-0.1-to-0.20.md), [`CHANGELOG.md`](../../../../../CHANGELOG.md), [`CLAUDE.md`](../../../../../CLAUDE.md), [`CONTRIBUTING.md`](../../../../../CONTRIBUTING.md), [`LICENSE`](../../../../../LICENSE) and 144 more

### Top implementations of Convey framework guidance

| Implementation | Result | In use |
|---|---|---|
| Documentation by Reader Need (`documentation-folder`) | not measured | selected |
| Single Reference Document (`standard-document`) | not measured |  |
| Worked Example Alone (`worked-example-repository`) | not measured |  |
| Guided Questions (`guided-questionnaire`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure application effort](../../SPECS.md#metric-for-apply-the-framework)**. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Single Reference Document](SPECS.md#the-standardstandard-document)** | `the-standard:standard-document` | Guidance is one document that holds everything a newcomer needs: each definition, each principle and the specification template of each type of specification, generated from the author's words whenever they change, and read from start to end before beginning. | [`interface.py`](interface.py) |  | none |
| **[Worked Example Alone](SPECS.md#the-standardworked-example-repository)** | `the-standard:worked-example-repository` | Guidance is a small, complete application of ESOI to a simple intent, read and copied in place of explanation: every type of specification filled in, connected and measured. | no code yet |  | none |
| **[Documentation by Reader Need](SPECS.md#the-standarddocumentation-folder)** | `the-standard:documentation-folder` | Guidance is many short pages of four kinds, by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up. The reference holds the definitions, the principles and the specification template of each type of specification, generated from the author's words whenever they change. A newcomer begins from a small worked example written into their own project, and the how-to guides follow the author's steps. | [`interface.py`](interface.py) | selected | [Follow application steps](../../ui/the_steps/README.md), [Distribute guidance](../../structure/skill_distribution/README.md), [Instruct as the author](../instruct_as_author/README.md), [Evolve documentation](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation) |
| **[Guided Questions](SPECS.md#the-standardguided-questionnaire)** | `the-standard:guided-questionnaire` | Guidance is given as questions: the prompt of each field of the specification templates is asked of a newcomer one at a time, in order, and the specifications are written from the answers. | no code yet |  | none |

## Metrics

- **[Measure intent fidelity](SPECS.md#metric-for-convey-framework-guidance):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Problems

- **[Framework bound to its author](SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Standards](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
