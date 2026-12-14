# Evolvable Structure that Optimizes Intent (ESOI)

**Vision statement:** A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the impact of contributions.

Breadcrumb: Top

Opportunities: A root design framework improves AI's effectiveness in carrying out human intentions and continues to progress on its own with little human input required.

## How the solutions fit together

Framework application establishes the framework as the root of an intent by applying the other four solutions. It hands the intent, in its owner's words, to Pragmatic understanding, which returns an intent specification that others can act on as the owner would. It places that specification in Evolvable structure, which returns a network where everything implemented has a purpose and the next priority is clear. It learns from Pragmatic optimization which implementation of each solution is best by that solution's authoritative metric, which raises the value of each contribution. It gives that selection to Adaptable operation, which puts it to use for all who depend on the solution and so extends the reach of each contribution. The four also build on each other, each through particular solutions of another's implementation. Pragmatic understanding writes, displays and corrects its specifications in the network that Intent registry holds, and rates them on the scale that Cascading comparison keeps. Evolvable structure verifies that the pages people read and correct, and the tables they review, still say what the specifications say, through Readable specifications, Specification correction and Review tracker. Pragmatic optimization reads each solution, its implementations and its metric from Intent registry, and its determination of the best becomes the default that Contextual selection serves. Adaptable operation reads that default from the specifications that Intent registry holds, and lets a dependent system judge a newly selected implementation by its own metric through Real measurement and Cascading comparison. Value and reach together are the impact that the vision scales, and because the next priority and the measure of better are both specified, an intent owner sees the whole continue to progress with little of their input.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Framework application<br/><i>apply-esoi</i>"]
    s1["Pragmatic understanding<br/><i>esoi-understanding</i>"]
    s2["Evolvable structure<br/><i>esoi-structure</i>"]
    s3["Pragmatic optimization<br/><i>esoi-optimization</i>"]
    s4["Adaptable operation<br/><i>esoi-runtime</i>"]
    s1 -->|"The intent specification, understood as its owner means it"| s0
    s2 -->|"A network in which every specification and everything implemented has its place"| s0
    s3 -->|"The optimal fulfilling of the intent"| s0
    s4 -->|"The selected implementation in use by all who depend on the solution"| s0
```

## Running experiments

1. `x-research-standard` (intent `understanding`) One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [ESOI library's optimization tools](../implementations/python/esoi/optimization/README.md) (sub-intent): The best known implementation of every solution is determined by a metric that represents its intent owner, and implementations improve continuously through a pragmatic balance of measurement and immediate improvement.
- [ESOI library's runtime tools](../implementations/python/esoi/runtime/README.md) (sub-intent): Everything that depends on a solution uses its best implementation without changing.
- [ESOI library's structure tools](../implementations/python/esoi/structure/README.md) (sub-intent): An intent's structure keeps the benefit of everything built on it as the intent changes.
- [ESOI library's understanding tools](../implementations/python/esoi/understanding/README.md) (sub-intent): An intent is understood as its owner means it by everyone who carries it out.
- [Framework application](../implementations/python/esoi/README.md) (solution with implementations and parts below it): Establish ESOI as the root structure of any intent.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Framework application: Specify the intent in its owner's words, then apply understanding, structure, optimization and operation in the proportion that the intent's next priority requires. | `apply-esoi` | `esoi.run("apply-esoi", '.')` | ESOI library applied to every part (`through-the-four-containers`) | Application effort, Solution coherence |
| Pragmatic understanding: Establish specification that represents an intent with precision, efficiency and clarity, provides each reader only what is relevant to them, and improves through the intent owner's corrections. | `esoi-understanding` | `esoi.run("esoi-understanding", '.')` | ESOI library's understanding tools (`understanding`) | Intent fidelity, Solution coherence |
| Evolvable structure: Establish a network of intent specifications that defines what is stable and what is changeable, places everything implemented under a solution, and makes the next highest priority improvement clear. | `esoi-structure` | `esoi.run("esoi-structure", '.')` | ESOI library's structure tools (`structure`) | Evolvability, Solution coherence |
| Pragmatic optimization: Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs decision. | `esoi-optimization` | `esoi.run("esoi-optimization", '.')` | ESOI library's optimization tools (`optimization`) | Intent owner value efficiency, Solution coherence |
| Adaptable operation: Connect dependents to solutions through stable interfaces, so that the best implementation for each context is used automatically and dependencies remain sound as implementations change. | `esoi-runtime` | `esoi.run("esoi-runtime", 'structure-check')` | ESOI library's runtime tools (`runtime`) | Contribution reach, Solution coherence |

## Problems and ideals

**Problems**

- Intent lost in translation (`prob-intent-lost-between-person-and-code`): An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- Structure reinvented (`prob-structure-reinvented`): Those who pursue an intent design a structure for it anew or go without one, because establishing structure appears to cost more than the task at hand justifies.
- Short-lived work (`prob-work-does-not-last`): What is built to finish the task at hand serves only that task, so when the purpose changes it is rebuilt, and effort does not accumulate into progress over time.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Contributions stay local (`prob-switching-means-editing-code`): An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
- Progress waits on people (`prob-progress-waits-on-people`): Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- Duplicate solution (`prob-duplicate-solution`): A new solution is added that duplicates an existing one.
- Existing solution unused (`prob-existing-solution-unused`): The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- Dependents unaware of change (`prob-dependents-unaware-of-change`): Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- Solution misused (`prob-solution-misused`): A solution is applied to a case it was not meant for.

**Ideals**

- Understood intent (`ideal-explicit-intent`): An intention is fulfilled only to the degree that it is understood by those who carry it out. Understanding is pragmatic when it is precise, efficient and clear together.
- Ready foundation (`ideal-adoptable-structure`): A structure that is already there when an intention forms lets effort go to the intention itself. Because it is the same structure under every intent, it brings what was learned under the others.
- Lasting progress (`ideal-lasting-progress`): Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Scaled impact (`ideal-effortless-substitution`): The impact of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- Self-sustaining progress (`ideal-self-evolving-structure`): Progress that knows its own next step does not wait. Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
- Leveraged structure (`ideal-declared-once`): What already exists is often worth more than what could be built anew, wherever its advantages outweigh its disadvantages for the purpose. Effort that builds on existing structure compounds, and effort that duplicates it divides.

## Metrics and their leaders

- Application effort (`metric-adoption-effort`): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own effort as possible.
- Intent fidelity (`metric-intent-fidelity`): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- Evolvability (`metric-evolvability`): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
- Contribution reach (`metric-contribution-reach`): Ensures an improvement to a solution benefits all who depend on it, without them changing.
- Solution coherence (`metric-solution-coherence`): Ensures a reader of an intent understands how its solutions fit together, as they truly connect.

## Where to go next

- Sub-intent: [ESOI library's optimization tools](../implementations/python/esoi/optimization/README.md): The best known implementation of every solution is determined by a metric that represents its intent owner, and implementations improve continuously through a pragmatic balance of measurement and immediate improvement.
- Sub-intent: [ESOI library's runtime tools](../implementations/python/esoi/runtime/README.md): Everything that depends on a solution uses its best implementation without changing.
- Sub-intent: [ESOI library's structure tools](../implementations/python/esoi/structure/README.md): An intent's structure keeps the benefit of everything built on it as the intent changes.
- Sub-intent: [ESOI library's understanding tools](../implementations/python/esoi/understanding/README.md): An intent is understood as its owner means it by everyone who carries it out.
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
- Structure reinvented (`prob-structure-reinvented`): Those who pursue an intent design a structure for it anew or go without one, because establishing structure appears to cost more than the task at hand justifies.
- Short-lived work (`prob-work-does-not-last`): What is built to finish the task at hand serves only that task, so when the purpose changes it is rebuilt, and effort does not accumulate into progress over time.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Contributions stay local (`prob-switching-means-editing-code`): An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
- Progress waits on people (`prob-progress-waits-on-people`): Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- Duplicate solution (`prob-duplicate-solution`): A new solution is added that duplicates an existing one.
- Existing solution unused (`prob-existing-solution-unused`): The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- Dependents unaware of change (`prob-dependents-unaware-of-change`): Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- Solution misused (`prob-solution-misused`): A solution is applied to a case it was not meant for.

### Ideals

- Understood intent (`ideal-explicit-intent`): An intention is fulfilled only to the degree that it is understood by those who carry it out. Understanding is pragmatic when it is precise, efficient and clear together.
- Ready foundation (`ideal-adoptable-structure`): A structure that is already there when an intention forms lets effort go to the intention itself. Because it is the same structure under every intent, it brings what was learned under the others.
- Lasting progress (`ideal-lasting-progress`): Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Scaled impact (`ideal-effortless-substitution`): The impact of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- Self-sustaining progress (`ideal-self-evolving-structure`): Progress that knows its own next step does not wait. Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
- Leveraged structure (`ideal-declared-once`): What already exists is often worth more than what could be built anew, wherever its advantages outweigh its disadvantages for the purpose. Effort that builds on existing structure compounds, and effort that duplicates it divides.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Framework application: Specify the intent in its owner's words, then apply understanding, structure, optimization and operation in the proportion that the intent's next priority requires. | `apply-esoi` | ESOI library applied to every part (`through-the-four-containers`) | Application effort, Solution coherence |
| Pragmatic understanding: Establish specification that represents an intent with precision, efficiency and clarity, provides each reader only what is relevant to them, and improves through the intent owner's corrections. | `esoi-understanding` | ESOI library's understanding tools (`understanding`) | Intent fidelity, Solution coherence |
| Evolvable structure: Establish a network of intent specifications that defines what is stable and what is changeable, places everything implemented under a solution, and makes the next highest priority improvement clear. | `esoi-structure` | ESOI library's structure tools (`structure`) | Evolvability, Solution coherence |
| Pragmatic optimization: Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs decision. | `esoi-optimization` | ESOI library's optimization tools (`optimization`) | Intent owner value efficiency, Solution coherence |
| Adaptable operation: Connect dependents to solutions through stable interfaces, so that the best implementation for each context is used automatically and dependencies remain sound as implementations change. | `esoi-runtime` | ESOI library's runtime tools (`runtime`) | Contribution reach, Solution coherence |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Documentation applied by hand | `apply-esoi:documents-only` | [implementations/python/esoi/apply_esoi.py::DocumentsOnly](../implementations/python/esoi/apply_esoi.py) |  |
| ESOI library applied to every part | `apply-esoi:through-the-four-containers` | [implementations/python/esoi/apply_esoi.py::ThroughTheFourContainers](../implementations/python/esoi/apply_esoi.py) |  |
| ESOI library's optimization tools | `esoi-optimization:optimization` | [implementations/python/esoi/optimization/flow.py::OptimizationFlow](../implementations/python/esoi/optimization/flow.py) | [optimization](../implementations/python/esoi/optimization/README.md) |
| ESOI library's runtime tools | `esoi-runtime:runtime` | [implementations/python/esoi/runtime/flow.py::RuntimeFlow](../implementations/python/esoi/runtime/flow.py) | [runtime](../implementations/python/esoi/runtime/README.md) |
| ESOI library's structure tools | `esoi-structure:structure` | [implementations/python/esoi/structure/flow.py::StructureFlow](../implementations/python/esoi/structure/flow.py) | [structure](../implementations/python/esoi/structure/README.md) |
| ESOI library's understanding tools | `esoi-understanding:understanding` | [implementations/python/esoi/understanding/flow.py::UnderstandingFlow](../implementations/python/esoi/understanding/flow.py) | [understanding](../implementations/python/esoi/understanding/README.md) |

### Metrics

- Application effort (`metric-adoption-effort`): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own effort as possible.; `none`
- Intent fidelity (`metric-intent-fidelity`): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.; `none`
- Evolvability (`metric-evolvability`): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.; `none`
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.; `none`
- Contribution reach (`metric-contribution-reach`): Ensures an improvement to a solution benefits all who depend on it, without them changing.; `none`
- Solution coherence (`metric-solution-coherence`): Ensures a reader of an intent understands how its solutions fit together, as they truly connect.; `python3 -m esoi.structure.structure_check.coherence --gate`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
