# the_standard

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > the_standard

Part of [ESOI library's understanding tools](../README.md)

## [Framework guidance](README.md) (`the-standard`)

**Purpose:** Enable anyone to apply ESOI without its author.

**Approach:** Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask.

**Application question:** What intent do you want to apply ESOI to, and will a person or an AI do it?

**Out of scope:** What ESOI says; its author decides that, and this solution is how it is conveyed. It's also not verification that an application is correct, only the understanding needed to make one.

- **Entry call:** `esoi.run("the-standard", '.')`
- **Selected implementation:** **[Documentation by reader need](SPECS.md#the-standarddocumentation-folder):** Guidance is many short pages of four kinds, by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up. The reference holds the definitions, the principles and the specification template of each type of specification, generated from the author's words whenever they change. A newcomer begins from a small worked example written into their own project, and the how-to guides follow the author's steps. **Uses:** [Application steps](the_steps/README.md), [Guidance distribution](skill_distribution/README.md).
- **Metric:** **[Application effort](../../SPECS.md#metric-for-framework-application):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Application effort](../../README.md):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **Metric:** **[Guidance sufficiency](SPECS.md#metric-for-framework-guidance):** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Guidance sufficiency](README.md):** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.
- Implemented by: [`.gitignore`](../../../../../.gitignore), [`CHANGELOG.md`](../../../../../CHANGELOG.md), [`CLAUDE.md`](../../../../../CLAUDE.md), [`CONTRIBUTING.md`](../../../../../CONTRIBUTING.md), [`LICENSE`](../../../../../LICENSE), [`NOTICE`](../../../../../NOTICE), [`SECURITY.md`](../../../../../SECURITY.md), [`docs/assets/esoi-structure.svg`](../../../../../docs/assets/esoi-structure.svg) and 122 more

### Top implementations of Framework guidance

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Application effort](../../SPECS.md#metric-for-framework-application)**. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Guidance sufficiency](README.md) (`measure-docs-and-templates`)

**Purpose:** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

**Approach:** Have a newcomer apply the standard from its guidance alone, rate how closely the application matches how its author would apply it, and divide the rating by the attention spent, counting each question asked as attention.

**Application question:** What does the newcomer set out to apply, and from which guidance alone?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## One level below

- **[Guidance distribution](skill_distribution/README.md)** (solution with implementations): Deliver an author's current guidance, whole and safe, to all who would apply it.
- **[Application steps](the_steps/README.md)** (solution with implementations): Guide anyone applying ESOI to their next step.
- **[Steps followed](the_steps/README.md)** (solution with implementations): Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Framework guidance<br/>(the-standard)"]
    s1["Guidance distribution<br/>(skill-distribution)"]
    s2["Application steps<br/>(the-steps)"]
    s1 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s0
    s1 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s2
    s2 -->|"The next step, until the intent is specified, built, measured and its best implementation selected"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Single reference document](SPECS.md#the-standardstandard-document)** | `the-standard:standard-document` | Guidance is one document that holds everything a newcomer needs: each definition, each principle and the specification template of each type of specification, generated from the author's words whenever they change, and read from start to end before beginning. | [`interface.py`](interface.py) |  | none |
| **[Worked example alone](SPECS.md#the-standardworked-example-repository)** | `the-standard:worked-example-repository` | Guidance is a small, complete application of ESOI to a simple intent, read and copied in place of explanation: every type of specification filled in, connected and measured. | no code yet |  | none |
| **[Documentation by reader need](SPECS.md#the-standarddocumentation-folder)** | `the-standard:documentation-folder` | Guidance is many short pages of four kinds, by what a reader needs at the moment: tutorials to learn by doing, how-to guides to complete a task, explanation to understand why, and reference to look up. The reference holds the definitions, the principles and the specification template of each type of specification, generated from the author's words whenever they change. A newcomer begins from a small worked example written into their own project, and the how-to guides follow the author's steps. | [`interface.py`](interface.py) | selected | [Application steps](the_steps/README.md), [Guidance distribution](skill_distribution/README.md) |
| **[Guided questions](SPECS.md#the-standardguided-questionnaire)** | `the-standard:guided-questionnaire` | Guidance is given as questions: the prompt of each field of the specification templates is asked of a newcomer one at a time, in order, and the specifications are written from the answers. | no code yet |  | none |

## Metrics

- **[Guidance sufficiency](SPECS.md#metric-for-framework-guidance):** Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

## Problems

- **[Framework bound to its author](SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Down: [implementations/python/esoi/understanding/the_standard/skill_distribution](skill_distribution/README.md)
- Down: [implementations/python/esoi/understanding/the_standard/the_steps](the_steps/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
