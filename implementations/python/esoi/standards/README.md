# ESOI Standards

**Vision statement:** ESOI's instructions are sufficient for AI to embody the ESOI philosophy at every moment and context.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI Standards

This sub-intent is an implementation of the solution `design-framework` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: The author's philosophy and assumptions, held in the author's own words, could be interpreted into a framework that any AI applies to decisions the author never wrote about, and could be examined, compared with other philosophies and revised as the author's thinking develops. Each judgement derived from them could be traced to the assumption it rests on, and changed where that assumption changes.

## How the solutions fit together

The framework is sufficient for AI to embody its philosophy when the philosophy is interpreted into how judgements are made, and each decision is judged that way and traced to what it rests on. Interpret philosophy turns the author's philosophy and assumptions, held here in the author's words, into an interpretive framework. Apply philosophy judges each decision by an interpretive framework and names the assumptions the judgement rests on, so a caller can keep the judgement as its own derived assumption. Framework guidance teaches anyone to carry out the author's instructions without the author.

## Problems and ideals

**Problems**

- **[Framework bound to its author](the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.

## Solutions

### [Apply philosophy](apply_philosophy/README.md) (`apply-philosophy`)

**Purpose:** Give every decision in the framework a judgement traced to its philosophy.

**Approach:** Judge each decision through the interpretive framework, and name the assumptions the judgement rests on.

**Application question:** What decision needs a judgement?

**Out of scope:** Decisions the intent owner has already made.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Intent fidelity](apply_philosophy/SPECS.md#metric-for-apply-philosophy):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Intent fidelity](../README.md):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

### [Interpret philosophy](interpret_philosophy/README.md) (`interpret-philosophy`)

**Purpose:** Let anyone judge as a philosophy would, without its holder.

**Approach:** Specify how the philosophy's assumptions about reality, knowledge, value and method decide judgements.

**Application question:** What philosophy should judgements follow?

**Out of scope:** Choosing which philosophy to hold.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Intent fidelity](interpret_philosophy/SPECS.md#metric-for-interpret-philosophy):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Intent fidelity](../README.md):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

### [Framework guidance](the_standard/README.md) (`the-standard`)

**Purpose:** Enable anyone to apply ESOI without its author.

**Approach:** Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask.

**Application question:** What intent do you want to apply ESOI to, and will a person or an AI do it?

**Out of scope:** What ESOI says; its author decides that, and this solution is how it is conveyed. It's also not verification that an application is correct, only the understanding needed to make one.

- **Entry call:** `esoi.run("the-standard", '.')`
- **Selected implementation:** **[Documentation by reader need](the_standard/SPECS.md#the-standarddocumentation-folder):** Guidance is many short pages of four kinds, by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up. The reference holds the definitions, the principles and the specification template of each type of specification, generated from the author's words whenever they change. A newcomer begins from a small worked example written into their own project, and the how-to guides follow the author's steps. **Uses:** [Application steps](../ui/the_steps/README.md), [Guidance distribution](../structure/skill_distribution/README.md).
- **Metric:** **[Application effort](../SPECS.md#metric-for-apply-the-framework):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Application effort](../README.md):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **Metric:** **[Guidance sufficiency](the_standard/SPECS.md#metric-for-framework-guidance):** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Guidance sufficiency](the_standard/README.md):** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

### [Guidance sufficiency](the_standard/README.md) (`measure-docs-and-templates`)

**Purpose:** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

**Approach:** Have a newcomer apply the standard from its guidance alone, rate how closely the application matches how its author would apply it, and divide the rating by the attention spent, counting each question asked as attention.

**Application question:** What does the newcomer set out to apply, and from which guidance alone?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Apply philosophy](apply_philosophy/README.md)** (solution with implementations): Give every decision in the framework a judgement traced to its philosophy.
- **[Interpret philosophy](interpret_philosophy/README.md)** (solution with implementations): Let anyone judge as a philosophy would, without its holder.
- **[Framework guidance](the_standard/README.md)** (solution with implementations): Enable anyone to apply ESOI without its author.
- **[Guidance sufficiency](the_standard/README.md)** (solution with implementations): Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Specifications beside the code: [implementations/python/esoi/standards/apply_philosophy](apply_philosophy/README.md), [implementations/python/esoi/standards/interpret_philosophy](interpret_philosophy/README.md), [implementations/python/esoi/standards/the_standard](the_standard/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
