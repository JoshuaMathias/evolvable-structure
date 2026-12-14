# Evolvable Structure that Optimizes Intent (ESOI)

**Vision statement:** A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the impact of contributions.

Breadcrumb: Top

Opportunities: A root design framework improves AI's effectiveness in carrying out human intentions and continues to progress on its own with little human input required.

## How the solutions fit together

Apply ESOI to a Project is how a project takes up ESOI, in the order the work happens. Apply ESOI to a Project reaches people and agents through Understanding, which teaches the record types, the steps and the principles in the author's words and helps each reader find the part in front of them. It keeps the project's records and code one honest and lean whole through Structure, which ties every file to a purpose and lets the whole improve itself where it falls short. It learns which implementation is best through Optimization, which measures alternatives on the same cases, judges the evidence and moves each selection to the winner. It carries that choice into running programs through Runtime, so a better measurement changes what runs without anyone editing a call site.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Apply ESOI to a Project<br/><i>apply-esoi</i>"]
    s1["Understanding<br/><i>esoi-understanding</i>"]
    s2["Structure<br/><i>esoi-structure</i>"]
    s3["Pragmatic optimization<br/><i>esoi-optimization</i>"]
    s4["Runtime<br/><i>esoi-runtime</i>"]
    s1 -->|"One read-only report from each part: what each says about the project"| s0
    s2 -->|"One read-only report from each part: records counted, files unowned, findings by rule and the budget"| s0
    s3 -->|"The optimal fulfilling of the intent"| s0
    s4 -->|"One read-only report from each part: the choice for the solution, the names it assembles and the ids a consumer knows"| s0
```

## Running experiments

1. `x-research-standard` (intent `understanding`) One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [ESOI library's optimization tools](../implementations/python/esoi/optimization/README.md) (sub-intent): Solution implementations continuously improve through a pragmatic balance of measurement and efficient iteration.
- [ESOI Inside Other People's Running Code](../implementations/python/esoi/runtime/README.md) (sub-intent): Projects continuously use the best implementations without having to change what depends on them.
- [A Project's Records and Code as One Structure](../implementations/python/esoi/structure/README.md) (sub-intent): A project's structure enables the continuous evolution of interdependent parts to optimize its intent.
- [How People and Agents Come to Apply ESOI](../implementations/python/esoi/understanding/README.md) (sub-intent): Documentation ensures that an intent is optimally carried out.
- [Apply ESOI to a Project](../implementations/python/esoi/README.md) (solution with implementations and parts below it): Turn a project's intent into specifications that are checked, measured and selected by metric, so the structure keeps evolving with the intent.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Apply ESOI to a Project: Start from plain documents and templates that anyone can fill in by hand (Understanding), then add checks (Structure), measurement and selection (Optimization) and the carrying of the choice into running programs (Runtime), so the records stay true to the intent. | `apply-esoi` | `esoi.run("apply-esoi", '.')` | Through the four containers (`through-the-four-containers`) | Adoption effort, Solution coherence |
| Understanding: Compose the standard, the standing instructions for agents, the readable pages, the review tracker, the search and the local index, each measured and replaceable on its own. It stands apart from its siblings because its scores (adoption effort, steps followed, behaviour adherence, judge agreement, glanceability, review coverage, search correctness, index lookup) move when the author changes the skill or when readers need something different, even if no line of code changes; it is the only container whose metric is agreement with a person. | `esoi-understanding` | `esoi.run("esoi-understanding", '.')` | How People and Agents Come to Apply ESOI (`understanding`) | Solution coherence |
| Structure: Compose the registry of records, the map from files to solutions, the structural check and the budget that keeps the structure proportionate. It stands apart from its siblings because its scores (record completeness, navigable records, template agreement, trace completeness, violation detection, cost against catches) move when a project's records, its template or its code change: a new file, a drifted row, a refined field. | `esoi-structure` | `esoi.run("esoi-structure", '.')` | A Project's Records and Code as One Structure (`structure`) | Solution coherence |
| Pragmatic optimization: Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs intention. | `esoi-optimization` | `esoi.run("esoi-optimization", '.')` | ESOI library's optimization tools (`optimization`) | Intent owner value efficiency, Solution coherence |
| Runtime: Compose the selection of an implementation per call, the assembly of whole programs from named parts and the check of a consumer's system against the library. It stands apart from its siblings because its scores (resolution correctness, assembly cases, consumer soundness) move when the embedding programs, their environments or their pinned versions change, all outside this repository. | `esoi-runtime` | `esoi.run("esoi-runtime", 'structure-check')` | ESOI Inside Other People's Running Code (`runtime`) | Solution coherence |

## Problems and ideals

**Problems**

- Intent lost between person and code (`prob-intent-lost-between-person-and-code`): What someone meant when they asked for a capability lives in their head, a chat or a task, and the code that answers it carries little of that meaning. Months later it is hard for anyone, human or AI, to tell what a module was for, which use cases it must serve, or what "better" would mean for it.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Switching means editing code (`prob-switching-means-editing-code`): Switching a provider, runner or backend means finding and editing the call sites, often an `if` chain, and an embedding system cannot switch without forking.
- Metric measures a stand-in (`prob-metric-measures-a-stand-in`): A metric scores a scripted judge, a mocked model or a canned answer instead of the real thing, so its number measures the plumbing around the thing and not the thing. A scripted judge that passes everything scores perfectly, and a decision built on the number has no evidence about the real thing behind it.
- Duplicate solution (`prob-duplicate-solution`): A new solution can duplicate an existing one, so two solutions do the same job and their alternatives do not compete on one metric.
- Existing solution left unused (`prob-existing-solution-unused`): An existing solution that serves part of a need can go unused because its purpose only partly overlaps the need, so work is rebuilt that the solution would have improved.
- Dependents unaware of a change (`prob-dependents-unaware-of-change`): A solution can change its definition or implementation without the solutions that depend on it being aware, so they keep assumptions that no longer hold.
- Solution used where it does not fit (`prob-solution-misused`): A solution can be used for a case it was not defined for, so its result looks sound and is wrong for that case.

**Ideals**

- Explicit intent (`ideal-explicit-intent`): Every built part traces to the problems it addresses and the ideals it pursues.
- Metric-chosen defaults (`ideal-metric-chosen-defaults`): The implementation that runs is the one the solution's authoritative metric ranks best.
- Trustworthy evidence (`ideal-trustworthy-evidence`): Every number can be reproduced from the code and the cases that produced it, and only like is compared with like.
- Effortless substitution (`ideal-effortless-substitution`): Switching the implementation of a solution changes no code that depends on it.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Faithful measurement (`ideal-faithful-measurement`): What is measured is what ships.
- Declared once (`ideal-declared-once`): Each fact is stated once, where it belongs, and every place that shows it agrees with it without anyone keeping a copy in step.

## Metrics and their leaders

- Adoption effort (`metric-adoption-effort`): Steps and files needed for a newcomer, following only the standard, to add a passing solution or a passing new repository. It cannot yet separate the two ways of applying ESOI, from the documents only or with the tools, because no trial of either is recorded.
- Solution coherence (`metric-solution-coherence`): Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.

## Where to go next

- Sub-intent: [ESOI library's optimization tools](../implementations/python/esoi/optimization/README.md): Solution implementations continuously improve through a pragmatic balance of measurement and efficient iteration.
- Sub-intent: [ESOI Inside Other People's Running Code](../implementations/python/esoi/runtime/README.md): Projects continuously use the best implementations without having to change what depends on them.
- Sub-intent: [A Project's Records and Code as One Structure](../implementations/python/esoi/structure/README.md): A project's structure enables the continuous evolution of interdependent parts to optimize its intent.
- Sub-intent: [How People and Agents Come to Apply ESOI](../implementations/python/esoi/understanding/README.md): Documentation ensures that an intent is optimally carried out.
- Repository: [top README](../README.md)
- Records beside the code: [implementations/python/esoi](../implementations/python/esoi/README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)
- Records: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi records where ID` names the file of any record
- Diagram page: [diagram.md](diagram.md)

---

## The full record

### Problems

- Intent lost between person and code (`prob-intent-lost-between-person-and-code`): What someone meant when they asked for a capability lives in their head, a chat or a task, and the code that answers it carries little of that meaning. Months later it is hard for anyone, human or AI, to tell what a module was for, which use cases it must serve, or what "better" would mean for it.
- Best alternative unknown (`prob-best-alternative-unknown`): There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- Switching means editing code (`prob-switching-means-editing-code`): Switching a provider, runner or backend means finding and editing the call sites, often an `if` chain, and an embedding system cannot switch without forking.
- Metric measures a stand-in (`prob-metric-measures-a-stand-in`): A metric scores a scripted judge, a mocked model or a canned answer instead of the real thing, so its number measures the plumbing around the thing and not the thing. A scripted judge that passes everything scores perfectly, and a decision built on the number has no evidence about the real thing behind it.
- Duplicate solution (`prob-duplicate-solution`): A new solution can duplicate an existing one, so two solutions do the same job and their alternatives do not compete on one metric.
- Existing solution left unused (`prob-existing-solution-unused`): An existing solution that serves part of a need can go unused because its purpose only partly overlaps the need, so work is rebuilt that the solution would have improved.
- Dependents unaware of a change (`prob-dependents-unaware-of-change`): A solution can change its definition or implementation without the solutions that depend on it being aware, so they keep assumptions that no longer hold.
- Solution used where it does not fit (`prob-solution-misused`): A solution can be used for a case it was not defined for, so its result looks sound and is wrong for that case.

### Ideals

- Explicit intent (`ideal-explicit-intent`): Every built part traces to the problems it addresses and the ideals it pursues.
- Metric-chosen defaults (`ideal-metric-chosen-defaults`): The implementation that runs is the one the solution's authoritative metric ranks best.
- Trustworthy evidence (`ideal-trustworthy-evidence`): Every number can be reproduced from the code and the cases that produced it, and only like is compared with like.
- Effortless substitution (`ideal-effortless-substitution`): Switching the implementation of a solution changes no code that depends on it.
- Optimized human value (`ideal-review-by-metric`): An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- Faithful measurement (`ideal-faithful-measurement`): What is measured is what ships.
- Declared once (`ideal-declared-once`): Each fact is stated once, where it belongs, and every place that shows it agrees with it without anyone keeping a copy in step.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Apply ESOI to a Project: Start from plain documents and templates that anyone can fill in by hand (Understanding), then add checks (Structure), measurement and selection (Optimization) and the carrying of the choice into running programs (Runtime), so the records stay true to the intent. | `apply-esoi` | Through the four containers (`through-the-four-containers`) | Adoption effort, Solution coherence |
| Understanding: Compose the standard, the standing instructions for agents, the readable pages, the review tracker, the search and the local index, each measured and replaceable on its own. It stands apart from its siblings because its scores (adoption effort, steps followed, behaviour adherence, judge agreement, glanceability, review coverage, search correctness, index lookup) move when the author changes the skill or when readers need something different, even if no line of code changes; it is the only container whose metric is agreement with a person. | `esoi-understanding` | How People and Agents Come to Apply ESOI (`understanding`) | Solution coherence |
| Structure: Compose the registry of records, the map from files to solutions, the structural check and the budget that keeps the structure proportionate. It stands apart from its siblings because its scores (record completeness, navigable records, template agreement, trace completeness, violation detection, cost against catches) move when a project's records, its template or its code change: a new file, a drifted row, a refined field. | `esoi-structure` | A Project's Records and Code as One Structure (`structure`) | Solution coherence |
| Pragmatic optimization: Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs intention. | `esoi-optimization` | ESOI library's optimization tools (`optimization`) | Intent owner value efficiency, Solution coherence |
| Runtime: Compose the selection of an implementation per call, the assembly of whole programs from named parts and the check of a consumer's system against the library. It stands apart from its siblings because its scores (resolution correctness, assembly cases, consumer soundness) move when the embedding programs, their environments or their pinned versions change, all outside this repository. | `esoi-runtime` | ESOI Inside Other People's Running Code (`runtime`) | Solution coherence |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Documents only, applied by hand | `apply-esoi:documents-only` | [implementations/python/esoi/apply_esoi.py::DocumentsOnly](../implementations/python/esoi/apply_esoi.py) |  |
| Through the four containers | `apply-esoi:through-the-four-containers` | [implementations/python/esoi/apply_esoi.py::ThroughTheFourContainers](../implementations/python/esoi/apply_esoi.py) |  |
| ESOI library's optimization tools | `esoi-optimization:optimization` | [implementations/python/esoi/optimization/flow.py::OptimizationFlow](../implementations/python/esoi/optimization/flow.py) | [optimization](../implementations/python/esoi/optimization/README.md) |
| ESOI Inside Other People's Running Code | `esoi-runtime:runtime` | [implementations/python/esoi/runtime/flow.py::RuntimeFlow](../implementations/python/esoi/runtime/flow.py) | [runtime](../implementations/python/esoi/runtime/README.md) |
| A Project's Records and Code as One Structure | `esoi-structure:structure` | [implementations/python/esoi/structure/flow.py::StructureFlow](../implementations/python/esoi/structure/flow.py) | [structure](../implementations/python/esoi/structure/README.md) |
| How People and Agents Come to Apply ESOI | `esoi-understanding:understanding` | [implementations/python/esoi/understanding/flow.py::UnderstandingFlow](../implementations/python/esoi/understanding/flow.py) | [understanding](../implementations/python/esoi/understanding/README.md) |

### Metrics

- Adoption effort (`metric-adoption-effort`): Steps and files needed for a newcomer, following only the standard, to add a passing solution or a passing new repository. It cannot yet separate the two ways of applying ESOI, from the documents only or with the tools, because no trial of either is recorded.; `none`
- Solution coherence (`metric-solution-coherence`): Every intent's solutions are explained by one coherent paragraph and one diagram that match how they relate in the records and in the code, in a hierarchy a reader can take in.; `python3 -m esoi.structure.structure_check.coherence --gate`
- Intent owner value efficiency (`metric-intent-owner-value-efficiency`): Ensures an intent owner's contributions fulfill as much of their intent as possible through ESOI's structure.; `none`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
