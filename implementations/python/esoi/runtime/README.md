# ESOI library's operation tools

**Vision statement:** Each use of a solution is served the best implementation for its context, with no change to what depends on it, and every dependence stays sound as implementations change.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's operation tools

This sub-intent is an implementation of the solution `esoi-runtime` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: A library that is present while a system runs sees each use as it happens: which implementation served, in what context, and what depended on it. Dependencies could then be learned from operation where no one declared them, alternatives could be compared on the real uses a system meets, and a system could show anyone what it is made of at this moment.

## How the solutions fit together

Three solutions build on one another. Contextual selection serves each use with the most specific choice made for its context, and otherwise with the solution's default. The decision of which implementation is best is made outside this intent, by the solution's authoritative metric, and written into the solution's specification. Contextual selection reads that default from the specifications that Intent registry holds, at the moment of use, so a newly selected implementation serves every use with no dependent changing. Assembly by interface composes a system from parts that state each need as a solution's interface. It reads those needs and the defaults from the specifications in Intent registry, obtains the part for each need from Contextual selection in the context the system states at start, and refuses to start when a need can't be met, so each dependency is known as it forms and a newly selected implementation enters the whole system at once. Dependent verification lets a system built on another's solutions know that it still depends on them soundly. It reads from Contextual selection what each of the two systems now selects and holds, and from Assembly by interface the choices the dependent system inherits and the reason for each one it makes differently. It judges each newly selected implementation by the dependent system's own metric, through Real measurement and Cascading comparison. Each alternative is measured as it would be served here, so a result describes what dependents receive. A contribution made once to a solution thereby reaches every use, every assembled system and every dependent system, and the owner of each can see which implementation serves it and why.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Assembly by interface<br/><i>assemble-by-name</i>"]
    s1["Dependent verification<br/><i>consumer-check</i>"]
    s2["Contextual selection<br/><i>implementation-selection</i>"]
    s0 -->|"The assembled system: each solution's part with its needs met, the implementation chosen for it and the reason, unchangeable once built"| s1
    s2 -->|"The implementation that serves the use, and the choice that led to it"| s0
    s2 -->|"The implementation that serves the use, and the choice that led to it"| s1
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Assembly by interface](assemble_by_name/README.md) (solution with implementations): Compose any system from parts that depend only on each other's interfaces.
- [Assembly soundness](assemble_by_name/README.md) (solution with implementations): Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet.
- [Dependent verification](consumer_check/README.md) (solution with implementations): Show every system built on another's solutions whether its dependence on them is sound.
- [Verification fidelity](consumer_check/README.md) (solution with implementations): Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound.
- [Contextual selection](implementation_selection/README.md) (solution with implementations): Serve every use of a solution with the implementation decided as best for its context.
- [Selection fidelity](implementation_selection/README.md) (solution with implementations): Ensures every use of a solution is served by the implementation decided for its context, and never silently by another.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Assembly by interface: Declare each need as a solution's interface, fill every need with the implementation chosen for the context in the order the needs require, and refuse to start when a need or a requirement of the environment cannot be met. | `assemble-by-name` | `esoi.run("assemble-by-name", 'structure-check')` | Dependency-ordered assembler (`assembler`) | none yet |
| Assembly soundness: See the metric's record and cascading conditionals. | `measure-assemble-by-name` | no entry declared | none selected | none yet |
| Dependent verification: Verify from the dependent system's side that each point of dependence is known, meets the standard of the solution it serves and is current or knowingly held back, and judge each improvement offered by the dependent system's own metric. | `consumer-check` | `esoi.run("consumer-check", 'esoi')` | Declared list, verified by command (`consumer-command`) | none yet |
| Verification fidelity: See the metric's record and cascading conditionals. | `measure-consumer-soundness` | no entry declared | none selected | none yet |
| Contextual selection: Resolve each use of a solution to the most specific choice that applies to its context, default to the implementation the solution's metric selected, and refuse a choice that names no known implementation. | `implementation-selection` | `esoi.run("implementation-selection", 'structure-check')` | Declarations in code (`declarations`) | none yet |
| Selection fidelity: See the metric's record and cascading conditionals. | `measure-resolution-correctness` | no entry declared | none selected | none yet |

## Problems and ideals

**Problems**

- Replaceability mistimed (`prob-swappable-needs-ceremony`): Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
- Dependence unverified (`prob-embedding-soundness-unknown`): A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.
- Decision and use diverge (`prob-selection-default-kept-twice`): The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

**Ideals**

- Sound dependence (`ideal-sound-integration`): A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.

## Metrics and their leaders

- Assembly soundness (`metric-assemble-by-name`): Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet.: leader `live_assembler`, 43 of 43 cases
- Verification fidelity (`metric-consumer-soundness`): Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound.: leader `live_consumer_check`, 22 of 22 cases
- Selection fidelity (`metric-resolution-correctness`): Ensures every use of a solution is served by the implementation decided for its context, and never silently by another.: leader `live_selector`, 32 of 32 cases

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Specifications beside the code: [implementations/python/esoi/runtime/assemble_by_name](assemble_by_name/README.md), [implementations/python/esoi/runtime/consumer_check](consumer_check/README.md), [implementations/python/esoi/runtime/implementation_selection](implementation_selection/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Replaceability mistimed (`prob-swappable-needs-ceremony`): Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
- Dependence unverified (`prob-embedding-soundness-unknown`): A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.
- Decision and use diverge (`prob-selection-default-kept-twice`): The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

### Ideals

- Sound dependence (`ideal-sound-integration`): A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Assembly by interface: Declare each need as a solution's interface, fill every need with the implementation chosen for the context in the order the needs require, and refuse to start when a need or a requirement of the environment cannot be met. | `assemble-by-name` | Dependency-ordered assembler (`assembler`) | none yet |
| Assembly soundness: See the metric's record and cascading conditionals. | `measure-assemble-by-name` | none selected | none yet |
| Dependent verification: Verify from the dependent system's side that each point of dependence is known, meets the standard of the solution it serves and is current or knowingly held back, and judge each improvement offered by the dependent system's own metric. | `consumer-check` | Declared list, verified by command (`consumer-command`) | none yet |
| Verification fidelity: See the metric's record and cascading conditionals. | `measure-consumer-soundness` | none selected | none yet |
| Contextual selection: Resolve each use of a solution to the most specific choice that applies to its context, default to the implementation the solution's metric selected, and refuse a choice that names no known implementation. | `implementation-selection` | Declarations in code (`declarations`) | none yet |
| Selection fidelity: See the metric's record and cascading conditionals. | `measure-resolution-correctness` | none selected | none yet |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Dependency-ordered assembler | `assemble-by-name:assembler` | [implementations/python/esoi/runtime/assemble_by_name/interface.py::AssemblerByName](assemble_by_name/interface.py) |  |
| Established dependency container | `assemble-by-name:injection-container` |  |  |
| Declared list, verified by command | `consumer-check:consumer-command` | [implementations/python/esoi/runtime/consumer_check/interface.py::ConsumerCommand](consumer_check/interface.py) |  |
| Shipped cases run as tests | `consumer-check:contract-test-plugin` |  |  |
| Declarations in code | `implementation-selection:declarations` | [implementations/python/esoi/runtime/implementation_selection/interface.py::Declarations](implementation_selection/interface.py) |  |
| Installed plugins | `implementation-selection:entry-point-plugins` |  |  |
| Defaults per context | `implementation-selection:metric-per-context` |  |  |

### Metrics

- Assembly soundness (`metric-assemble-by-name`): Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet.; `esoi run assemble_by_name --impl live_assembler`
- Verification fidelity (`metric-consumer-soundness`): Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound.; `esoi run check_a_consumer --impl live_consumer_check`
- Selection fidelity (`metric-resolution-correctness`): Ensures every use of a solution is served by the implementation decided for its context, and never silently by another.; `esoi run select_an_implementation --impl live_selector`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
