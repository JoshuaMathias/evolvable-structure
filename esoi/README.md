# Evolvable Structure that Optimizes Intent (ESOI)

**Vision statement:** A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the impact of contributions.

Breadcrumb: Top

Opportunities: A root design framework improves AI's effectiveness in carrying out human intentions and continues to progress on its own with little human input required.

## How the solutions fit together

Framework application is how a design framework becomes the root of a particular intent, and it accomplishes the vision by applying four solutions as one. Framework application first gives all who carry out the intent the meaning its owner holds, through Pragmatic understanding, so that human intentions are operationalized as they were meant. It then gives what is understood a consistent and lasting form through Root structure, in which everything built has a purpose and the next improvement is clear without instruction. It scales the value of each contribution through Pragmatic optimization, where one authoritative metric per solution determines the best implementation. It scales the impact of each contribution through Adaptable operation, which delivers that best implementation to all who depend on a solution without them changing. Each of the four returns what it provides to the application of the framework, where an intent owner experiences them as one design that continues to progress with little of their input.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Framework application<br/><i>apply-esoi</i>"]
    s1["Pragmatic understanding<br/><i>esoi-understanding</i>"]
    s2["Root structure<br/><i>esoi-structure</i>"]
    s3["Pragmatic optimization<br/><i>esoi-optimization</i>"]
    s4["Adaptable operation<br/><i>esoi-runtime</i>"]
    s1 -->|"The intent as its owner means it, understood by all who carry it out"| s0
    s2 -->|"A consistent structure in which the intent and what is built from it evolve"| s0
    s3 -->|"The optimal fulfilling of the intent"| s0
    s4 -->|"Each improvement in use by all who depend on the solution"| s0
```

## Running experiments

1. `x-research-standard` (intent `understanding`) One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [ESOI library's optimization tools](../implementations/python/esoi/optimization/README.md) (sub-intent): Solution implementations continuously improve through a pragmatic balance of measurement and efficient iteration.
- [ESOI library's runtime tools](../implementations/python/esoi/runtime/README.md) (sub-intent): Projects continuously use the best implementations without having to change what depends on them.
- [ESOI library's structure tools](../implementations/python/esoi/structure/README.md) (sub-intent): A project's structure enables the continuous evolution of interdependent parts to optimize its intent.
- [ESOI library's understanding tools](../implementations/python/esoi/understanding/README.md) (sub-intent): Documentation ensures that an intent is optimally carried out.
- [Framework application](../implementations/python/esoi/README.md) (solution with implementations and parts below it): Establish ESOI as the root structure of any intent.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Framework application: Specify the intent in its owner's words, then apply understanding, structure, optimization and operation in the proportion its next priority requires. | `apply-esoi` | `esoi.run("apply-esoi", '.')` | ESOI library applied throughout (`through-the-four-containers`) | Application effort, Solution coherence |
| Pragmatic understanding: Establish specification that represents an intent with precision, efficiency and clarity, provides each reader only what is relevant to them, and improves through the intent owner's corrections. | `esoi-understanding` | `esoi.run("esoi-understanding", '.')` | ESOI library's understanding tools (`understanding`) | Intent fidelity, Solution coherence |
| Root structure: Establish a consistent network of intent specifications that defines what is stable and what is changeable, places everything that exists under a solution, maintains awareness of what exists and what depends on it, and improves by its own metrics. | `esoi-structure` | `esoi.run("esoi-structure", '.')` | ESOI library's structure tools (`structure`) | Evolvability, Solution coherence |
| Pragmatic optimization: Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs intention. | `esoi-optimization` | `esoi.run("esoi-optimization", '.')` | ESOI library's optimization tools (`optimization`) | Intent owner value efficiency, Solution coherence |
| Adaptable operation: Connect dependents to solutions through stable interfaces, so that the best implementation for each context is used automatically and dependencies remain sound as implementations change. | `esoi-runtime` | `esoi.run("esoi-runtime", 'structure-check')` | ESOI library's runtime tools (`runtime`) | Contribution reach, Solution coherence |

## Problems and ideals

**Problems**

- Intent lost in translation (`prob-intent-lost-between-person-and-code`): An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- Structure reinvented (`prob-structure-reinvented`): Each system and intent designs its own way to hold its purpose and judge its work, so what is learned in one does not carry to another.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Contributions stay local (`prob-switching-means-editing-code`): A contribution benefits only the place where it was made, while others who could benefit must each discover it and change what they do.
- Progress waits on people (`prob-progress-waits-on-people`): Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- Duplicate solution (`prob-duplicate-solution`): A new solution is added that duplicates an existing one.
- Existing solution unused (`prob-existing-solution-unused`): The benefits of an existing solution are not leveraged where it could serve, such as where its purpose partially overlaps a need.
- Dependents unaware of change (`prob-dependents-unaware-of-change`): A solution's definition or implementation changes, and the solutions that need to change as a result are not known.
- Solution misused (`prob-solution-misused`): A solution is used for a use case it should not be used for.

**Ideals**

- Understood intent (`ideal-explicit-intent`): An intention is fulfilled only to the degree that it is understood by those who carry it out. Understanding is pragmatic when it is precise, efficient and clear together.
- Consistent structure (`ideal-adoptable-structure`): A consistent structure, applied across systems and contexts, is a source of truth through which what is learned in one place benefits every other. A structure serves longest when it balances what is stable with what is changeable for its purpose.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Scaled impact (`ideal-effortless-substitution`): The impact of a contribution is the sum of all that benefits from it. Where solutions depend on each other's interfaces and not on how each is carried out, one contribution benefits all who depend on it.
- Self-evolving structure (`ideal-self-evolving-structure`): A structure that makes clear how it can improve, and what its next highest priority improvement is, continues to progress without waiting for instruction. Progress over time comes from iterating on the same things.
- Leveraged structure (`ideal-declared-once`): What already exists is the most valuable material for what comes next, when it is known where it is useful and where it is not. Effort that builds on existing structure compounds, effort that duplicates it divides, and what is built upon stays sound while those who depend on it are aware of its changes.

## Metrics and their leaders

- Application effort (`metric-adoption-effort`): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own effort as possible.
- Intent fidelity (`metric-intent-fidelity`): Ensures those who carry out an intent act as its owner would, from the intent specification alone.
- Evolvability (`metric-evolvability`): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.
- Contribution reach (`metric-contribution-reach`): Ensures an improvement to a solution benefits all who depend on it, without them changing.
- Solution coherence (`metric-solution-coherence`): Ensures the solutions of every intent are explained as one coherent whole that matches how they truly connect.

## Where to go next

- Sub-intent: [ESOI library's optimization tools](../implementations/python/esoi/optimization/README.md): Solution implementations continuously improve through a pragmatic balance of measurement and efficient iteration.
- Sub-intent: [ESOI library's runtime tools](../implementations/python/esoi/runtime/README.md): Projects continuously use the best implementations without having to change what depends on them.
- Sub-intent: [ESOI library's structure tools](../implementations/python/esoi/structure/README.md): A project's structure enables the continuous evolution of interdependent parts to optimize its intent.
- Sub-intent: [ESOI library's understanding tools](../implementations/python/esoi/understanding/README.md): Documentation ensures that an intent is optimally carried out.
- Repository: [top README](../README.md)
- Records beside the code: [implementations/python/esoi](../implementations/python/esoi/README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)
- Records: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi records where ID` names the file of any record
- Diagram page: [diagram.md](diagram.md)

---

## The full record

### Problems

- Intent lost in translation (`prob-intent-lost-between-person-and-code`): An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- Structure reinvented (`prob-structure-reinvented`): Each system and intent designs its own way to hold its purpose and judge its work, so what is learned in one does not carry to another.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Contributions stay local (`prob-switching-means-editing-code`): A contribution benefits only the place where it was made, while others who could benefit must each discover it and change what they do.
- Progress waits on people (`prob-progress-waits-on-people`): Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- Duplicate solution (`prob-duplicate-solution`): A new solution is added that duplicates an existing one.
- Existing solution unused (`prob-existing-solution-unused`): The benefits of an existing solution are not leveraged where it could serve, such as where its purpose partially overlaps a need.
- Dependents unaware of change (`prob-dependents-unaware-of-change`): A solution's definition or implementation changes, and the solutions that need to change as a result are not known.
- Solution misused (`prob-solution-misused`): A solution is used for a use case it should not be used for.

### Ideals

- Understood intent (`ideal-explicit-intent`): An intention is fulfilled only to the degree that it is understood by those who carry it out. Understanding is pragmatic when it is precise, efficient and clear together.
- Consistent structure (`ideal-adoptable-structure`): A consistent structure, applied across systems and contexts, is a source of truth through which what is learned in one place benefits every other. A structure serves longest when it balances what is stable with what is changeable for its purpose.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Scaled impact (`ideal-effortless-substitution`): The impact of a contribution is the sum of all that benefits from it. Where solutions depend on each other's interfaces and not on how each is carried out, one contribution benefits all who depend on it.
- Self-evolving structure (`ideal-self-evolving-structure`): A structure that makes clear how it can improve, and what its next highest priority improvement is, continues to progress without waiting for instruction. Progress over time comes from iterating on the same things.
- Leveraged structure (`ideal-declared-once`): What already exists is the most valuable material for what comes next, when it is known where it is useful and where it is not. Effort that builds on existing structure compounds, effort that duplicates it divides, and what is built upon stays sound while those who depend on it are aware of its changes.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Framework application: Specify the intent in its owner's words, then apply understanding, structure, optimization and operation in the proportion its next priority requires. | `apply-esoi` | ESOI library applied throughout (`through-the-four-containers`) | Application effort, Solution coherence |
| Pragmatic understanding: Establish specification that represents an intent with precision, efficiency and clarity, provides each reader only what is relevant to them, and improves through the intent owner's corrections. | `esoi-understanding` | ESOI library's understanding tools (`understanding`) | Intent fidelity, Solution coherence |
| Root structure: Establish a consistent network of intent specifications that defines what is stable and what is changeable, places everything that exists under a solution, maintains awareness of what exists and what depends on it, and improves by its own metrics. | `esoi-structure` | ESOI library's structure tools (`structure`) | Evolvability, Solution coherence |
| Pragmatic optimization: Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs intention. | `esoi-optimization` | ESOI library's optimization tools (`optimization`) | Intent owner value efficiency, Solution coherence |
| Adaptable operation: Connect dependents to solutions through stable interfaces, so that the best implementation for each context is used automatically and dependencies remain sound as implementations change. | `esoi-runtime` | ESOI library's runtime tools (`runtime`) | Contribution reach, Solution coherence |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Documentation applied by hand | `apply-esoi:documents-only` | [implementations/python/esoi/apply_esoi.py::DocumentsOnly](../implementations/python/esoi/apply_esoi.py) |  |
| ESOI library applied throughout | `apply-esoi:through-the-four-containers` | [implementations/python/esoi/apply_esoi.py::ThroughTheFourContainers](../implementations/python/esoi/apply_esoi.py) |  |
| ESOI library's optimization tools | `esoi-optimization:optimization` | [implementations/python/esoi/optimization/flow.py::OptimizationFlow](../implementations/python/esoi/optimization/flow.py) | [optimization](../implementations/python/esoi/optimization/README.md) |
| ESOI library's runtime tools | `esoi-runtime:runtime` | [implementations/python/esoi/runtime/flow.py::RuntimeFlow](../implementations/python/esoi/runtime/flow.py) | [runtime](../implementations/python/esoi/runtime/README.md) |
| ESOI library's structure tools | `esoi-structure:structure` | [implementations/python/esoi/structure/flow.py::StructureFlow](../implementations/python/esoi/structure/flow.py) | [structure](../implementations/python/esoi/structure/README.md) |
| ESOI library's understanding tools | `esoi-understanding:understanding` | [implementations/python/esoi/understanding/flow.py::UnderstandingFlow](../implementations/python/esoi/understanding/flow.py) | [understanding](../implementations/python/esoi/understanding/README.md) |

### Metrics

- Application effort (`metric-adoption-effort`): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own effort as possible.; `none`
- Intent fidelity (`metric-intent-fidelity`): Ensures those who carry out an intent act as its owner would, from the intent specification alone.; `none`
- Evolvability (`metric-evolvability`): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.; `none`
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.; `none`
- Contribution reach (`metric-contribution-reach`): Ensures an improvement to a solution benefits all who depend on it, without them changing.; `none`
- Solution coherence (`metric-solution-coherence`): Ensures the solutions of every intent are explained as one coherent whole that matches how they truly connect.; `python3 -m esoi.structure.structure_check.coherence --gate`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
