# ESOI Standards

**Vision statement:** ESOI's instructions are sufficient for AI to embody the ESOI philosophy at every moment and context.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI Standards

This sub-intent is an implementation of the solution `design-framework` of its parent intent [`esoi`](../../../../esoi/README.md).

**Opportunities:** The author's philosophy and assumptions, held in the author's own words, could be interpreted into a framework that any AI applies to decisions the author never wrote about, and could be examined, compared with other philosophies and revised as the author's thinking develops. Each judgement derived from them could be traced to the assumption it rests on, and changed where that assumption changes.

**Description:** The root philosophy, the assumptions that follow from it and the instruction of the framework, kept as the author's words, with the solutions that interpret the philosophy and apply it to decisions. Following the current state of ESOI principles, AI extrapolates as much as possible based on what the author provides and does so with the highest quality reasonably possible according to metrics. Framework guidance teaches the instruction to everyone who applies the framework.

**Advantages:** Every judgement in the framework can be traced to one place, the author's own words, so AI acts from the author's meaning and not from habit. The philosophy is interpreted once and applied wherever a decision needs it, and a judgement that rests on an assumption changes where the assumption changes.

**Disadvantages:** It is one person's philosophy in that person's words, so readers of a different background may need those words translated, and a judgement derived from it is only as sound as the interpretation of the philosophy. Changes to the author's own words are only proposed to the author, so they wait for the author.

**Artifacts:** [implementations/python/esoi/standards/flow.py::StandardsFlow](flow.py) | the entry that calls each part in turn, run as esoi.run("design-framework", "."); [implementations/python/esoi/standards/the_standard/](the_standard) | Framework guidance, the standard document and the documentation folder

## How the solutions fit together

The framework is sufficient for AI to embody its philosophy when the philosophy is interpreted into how judgements are made, and each decision is judged that way and traced to what it rests on. Interpret philosophy turns the author's philosophy and assumptions, held here in the author's words, into an interpretive framework. Apply philosophy judges each decision by an interpretive framework and names the assumptions the judgement rests on, so a caller can keep the judgement as its own derived assumption. Instruct as the author holds the root instruction in the author's words only. Convey framework guidance takes that root instruction from Instruct as the author, and teaches anyone to carry out the author's instructions without the author.

## Definitions

- **Evolvable**: Changeable towards a different purpose while retaining benefits from the past.
- **Structure**: Something that is relatively stable over time, and which enables other purposes which leverage the structure.
- **Evolvable Structure**: Structure that finds the ideal balance of longevity and changeability through predicting what will likely be useful to change in the future vs what is more useful as stable and unchanging. This is done through intentionally choosing a niche of changeability based on the purpose of the structure's creation and opportunities related to that purpose.
- **Adaptable**: Changeable to handle different situations or contexts in the moment.
- **Intent**: A conceptualization within consciousness which motivates a future state. Useful context can be lost when translating consciousness into the physical world. Consequently, ESOI specifies intent as Problems, Solutions, Implementations, Ideals, and Metrics. An intent brings insights on risks, uncertainties, and opportunities. Risks are addressed by considering disadvantages of Implementations and Metrics, uncertainties are addressed by Metrics, and opportunities are addressed by Solutions. Note: Downstream automation may create intents without consciousness, but any automated system originated as a conscious intent at some point. Intents of consciousness should be prioritized over non-conscious intents.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of ESOI Standards connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Instruct as the author<br/>(instruct-as-author)"]
    s1["Convey framework guidance<br/>(the-standard)"]
    s0 -->|"instruction"| s1
```

The same in words:

- Instruct as the author gives instruction to Convey framework guidance

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
judgement, assumptions_applied, upstream = apply_philosophy(decision, solution, framework=framework)
instruction = instruct_as_author(author_words, reader=reader)
interpretive_framework = interpret_philosophy(philosophy, assumptions, person_layer, holder=holder)
steps_and_explanations = the_standard(author_words, newcomer, intent=intent, newcomer_kind=newcomer_kind)
```

## Problems and ideals

**Problems**

- **[Framework bound to its author](the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.

## Solutions

### [Apply philosophy](apply_philosophy/README.md) ([`apply-philosophy`](apply_philosophy/SPECS.md#apply-philosophy))

**Purpose:** Give every decision in the framework a judgement traced to its philosophy.

**Approach:** Judge each decision through the interpretive framework, and name the assumptions the judgement rests on.

**Application question:** Whose way of judging things do you trust here?

**Out of scope:** Decisions the intent owner has already made.

- **Problems:**
  - **[Intent lost in translation](../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Framework bound to its author](the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- **Ideals:**
  - **[Understood intent](../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Reuse unchanged outputs](../runtime/reuse_outputs/README.md), [Evolve a philosophy](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy)
- **Used by:** [Weigh metric parts](../optimization/measurement_harness/weighing/README.md), [Design the framework](../README.md), [Provide measuring solutions](../optimization/provide_measuring_solutions/README.md)
- **Entry call:** `esoi.run("apply-philosophy", ...)`
- **Selected implementation:** **[Model Judge with the Framework in Its Prompt](apply_philosophy/SPECS.md#apply-philosophymodel-judge):** A cheap pinned model is given the interpretive framework of the call (or one passed in), the solution and the decision, and answers with a judgement and the assumptions it applies, each with how. Assumption ids the framework does not hold are dropped. The judgement is kept under the framework's fingerprint, the decision and the model, so it is not paid for again until an assumption changes. Its upstream operation walks a recorded judgement back through the assumptions applied (with their holders, sources and interpretations) to the framework, and writes the question for the owner, with no model call.
- **Latest result:** not measured yet
- **Metric:** **[Measure intent fidelity](apply_philosophy/SPECS.md#metric-for-apply-philosophy):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Delegated decisions: the judgements made by applying a philosophy to a case. Same decision: the judgement the owner or the panel would settle on. Perspective: the owner of the philosophy.

### [Instruct as the author](instruct_as_author/README.md) ([`instruct-as-author`](instruct_as_author/SPECS.md#instruct-as-author))

**Purpose:** Give everyone who applies the framework the author's own direction, which no other instruction overrides.

**Approach:** Write the root instruction in the author's words only, and derive all other instruction from it.

**Application question:** Who will be following the instructions?

- **Problems:**
  - **[Intent lost in translation](../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Framework bound to its author](the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- **Ideals:**
  - **[Understood intent](../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Evolve documentation](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation)
- **Used by:** [Convey framework guidance](the_standard/README.md), [Design the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[The Author's SKILL.md](instruct_as_author/SPECS.md#instruct-as-authorauthors-skill-file):** One file, SKILL.md of the author's skill folder, written by the author alone and superseding every AI-written instruction. Every other instruction file (principle files, guides, the public copy in this library, copies in projects) is written or improved by AI from it, and AI proposes changes to SKILL.md as exact wording for the author to accept.
- **Latest result:** not measured yet
- **Metric:** **[Measure intent fidelity](instruct_as_author/SPECS.md#metric-for-instruct-as-the-author):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Delegated decisions: what an AI or a person decides from the instructions alone. Same decision: the decision the author would make. Perspective: the author.

### [Interpret philosophy](interpret_philosophy/README.md) ([`interpret-philosophy`](interpret_philosophy/SPECS.md#interpret-philosophy))

**Purpose:** Let anyone judge as a philosophy would, without its holder.

**Approach:** Specify how the philosophy's assumptions about reality, knowledge, value and method decide judgements.

**Application question:** Whose words say what good judgement is here?

**Out of scope:** Choosing which philosophy to hold.

- **Problems:**
  - **[Intent lost in translation](../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Framework bound to its author](the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- **Ideals:**
  - **[Understood intent](../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Reuse unchanged outputs](../runtime/reuse_outputs/README.md), [Evolve a philosophy](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy)
- **Used by:** [Design the framework](../README.md)
- **Entry call:** `esoi.run("interpret-philosophy", {'person_layer': None})`
- **Selected implementation:** **[Judged Merge of a Person's Layer](interpret_philosophy/SPECS.md#interpret-philosophyjudged-merge):** A person's or project's assumptions are laid over the author's. One call to claude-sonnet-5-5 (a foundational judgement: a layer is merged once, kept, and every judgement after it depends on it, so the model is a parameter in the cache key and not the cheapest tier) reads both lists and names which of the author's assumptions each of the person's contradicts. The author's assumption is kept wherever the person states nothing for it, and is dropped only where the person's contradicts it; every assumption of the person's is added with its source. With no layer it returns the author's framework without a call. The decision is kept under the base framework, the layer and the model, so the same layer is judged once.
- **Latest result:** not measured yet
- **Metric:** **[Measure intent fidelity](interpret_philosophy/SPECS.md#metric-for-interpret-philosophy):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Delegated decisions: the judgements made from an interpreted philosophy. Same decision: the judgement the owner or the panel would settle on. Perspective: the owner of the philosophy.

### [Convey framework guidance](the_standard/README.md) ([`the-standard`](the_standard/SPECS.md#the-standard))

**Purpose:** Enable anyone to apply ESOI without its author.

**Approach:** Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask.

**Application question:** What do you want to build or improve, and who will be doing the work?

**Out of scope:** What ESOI says; its author decides that, and this solution is how it is conveyed. It's also not verification that an application is correct, only the understanding needed to make one.

- **Problems:**
  - **[Framework bound to its author](the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- **Ideals:**
  - **[Rooted intention](../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
  - **[Understood intent](../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Follow application steps](../ui/the_steps/README.md), [Distribute guidance](../structure/skill_distribution/README.md), [Instruct as the author](instruct_as_author/README.md), [Evolve documentation](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation)
- **Used by:** [Design the framework](../README.md)
- **Entry call:** `esoi.run("the-standard", '.')`
- **Selected implementation:** **[Documentation by Reader Need](the_standard/SPECS.md#the-standarddocumentation-folder):** Guidance is many short pages of four kinds, by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up. The reference holds the definitions, the principles and the specification template of each type of specification, generated from the author's words whenever they change. A newcomer begins from a small worked example written into their own project, and the how-to guides follow the author's steps.
- **Latest result:** not measured yet
- **Metric:** **[Measure application effort](../SPECS.md#metric-for-apply-the-framework):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **Metric:** **[Measure intent fidelity](the_standard/SPECS.md#metric-for-convey-framework-guidance):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the author of ESOI. Specification: the guidance alone, which is what a newcomer reads to begin. Decisions: each newcomer's application of ESOI to an intent, rated by the author on how closely it matches how the author would apply it, divided by the attention spent, each question asked counting as attention. Baseline: newcomers given the best available baseline guidance. Was the solution Guidance sufficiency (measure-docs-and-templates), now only these parameters. Purpose: Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible. Approach: Have a newcomer apply the standard from its guidance alone, rate how closely the application matches how its author would apply it, and divide the rating by the attention spent, counting each question asked as attention. Measures of success: The average rating divided by attention over newcomers, above that of newcomers given the best available baseline guidance, and a second rater giving the same rating on a sample of applications. Limitations: A simulated newcomer misreads and asks differently from a person. Each rating is the judgement of ESOI's author or of a delegate, so the metric inherits what they notice. Whether an application goes on to benefit its intent is not seen.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Apply philosophy](apply_philosophy/README.md)** (solution with implementations): Give every decision in the framework a judgement traced to its philosophy.
- **[Instruct as the author](instruct_as_author/README.md)** (solution with implementations): Give everyone who applies the framework the author's own direction, which no other instruction overrides.
- **[Interpret philosophy](interpret_philosophy/README.md)** (solution with implementations): Let anyone judge as a philosophy would, without its holder.
- **[Convey framework guidance](the_standard/README.md)** (solution with implementations): Enable anyone to apply ESOI without its author.

## Specification files

- Specifications beside the code: [implementations/python/esoi/standards/apply_philosophy](apply_philosophy/README.md), [implementations/python/esoi/standards/instruct_as_author](instruct_as_author/README.md), [implementations/python/esoi/standards/interpret_philosophy](interpret_philosophy/README.md), [implementations/python/esoi/standards/the_standard](the_standard/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
