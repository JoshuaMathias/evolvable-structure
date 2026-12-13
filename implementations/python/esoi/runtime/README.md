# ESOI Inside Other People's Running Code

**Vision statement:** Projects continuously use the best implementations without having to change what depends on them.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI Inside Other People's Running Code

This sub-intent is an implementation of the solution `esoi-runtime` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: The Python package can become a runtime dependency inside other people's production code, not only a tool run on a repository: selection at run time, graceful declarations of alternatives (decorators, for example) and embedding without forking. That is a creative space beyond selecting an implementation from a table in one repository.

## How the solutions fit together

Runtime carries ESOI into other people's running programs. Implementation Selection serves each call with the declared implementation chosen by a per-call name, an override, the environment, the lock or the recorded default, and refuses an unknown name by listing the valid choices. Assemble Parts by Name builds whole programs from named parts in dependency order, choosing each part through Implementation Selection and checking what each part needs from its environment before it runs. Consumer Check lets a system built on the library show which library solution each of its parts serves and scores those parts with the library's cases, and it reads the pins that Implementation Selection keeps to show how far they trail the library.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Assemble Parts by Name<br/><i>assemble-by-name</i>"]
    s1["Consumer Check<br/><i>consumer-check</i>"]
    s2["Implementation Selection<br/><i>implementation-selection</i>"]
    s2 -->|"The chosen implementation's class and its configuration type"| s0
    s2 -->|"The chosen implementation's class and its configuration type"| s1
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Assemble Parts by Name](assemble_by_name/README.md) (solution with implementations): Build a program's parts from validated names in dependency order, so each part depends on a solution and never on one implementation, and check what each needs from its environment.
- [Consumer Check](consumer_check/README.md) (solution with implementations): Let a system built on the library show which library solution each part serves, score its parts on the library's cases by building on the library's metric, and see how far its pins trail.
- [Implementation Selection](implementation_selection/README.md) (solution with implementations): Choose which implementation serves a call, by a per-call name, an override, the environment, the lock or the recorded default, and refuse an unknown name by listing the valid choices.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Assemble Parts by Name: Validate each name against the solution's listed implementations, load only modules that a record names, resolve each part through the cascade of explicit name, selections, environment, lock and package default, and build the parts in dependency order. | `assemble-by-name` | `esoi.run("assemble-by-name", 'structure-check')` | Dependency-ordered assembler (`assembler`) | Assembly by name cases |
| Consumer Check: Map each integration point to a library solution, score the consumer's stores with the library's cases, and report how far its pinned version trails. | `consumer-check` | `esoi.run("consumer-check", 'esoi')` | Consumer command (`consumer-command`) | Consumer soundness |
| Implementation Selection: Resolve the implementation from a per-call name, an override, an environment setting, the lock or the recorded default, through declarations in code with one cascade or through a selection table, and refuse an unknown name by listing the valid choices. | `implementation-selection` | `esoi.run("implementation-selection", 'structure-check')` | Declarations in code (`declarations`) | Resolution correctness |

## Problems and ideals

**Problems**

- Swappable needs ceremony (`prob-swappable-needs-ceremony`): Making a part swappable takes a port class, a table entry with an import path for every alternative, a wrapper file to measure each one, and edits wherever the choice is made, so many parts are left fixed.
- Embedding soundness unknown (`prob-embedding-soundness-unknown`): A system builds on a library's solutions with its own stores and prompts, but cannot see which library solution each of its parts serves, whether its parts meet the library's own cases, or how far its pinned version lags.
- Selection default kept twice (`prob-selection-default-kept-twice`): The default implementation of a solution is written in the selection table and again in the records, and only a check holds the two equal. Choosing a winner means editing both, and a mismatch fails the build.

**Ideals**

- Sound integration (`ideal-sound-integration`): A system built on a library meets the same standard as the library, through the library's own checks and cases.

## Metrics and their leaders

- Assembly by name cases (`metric-assemble-by-name`): Measures whether the assembler builds parts by validated name as its solution defines, and refuses what it must refuse.: leader `live_assembler`, 41 of 41 cases
- Consumer soundness (`metric-consumer-soundness`): Unmapped integration points, consumer stores not scored by the library's cases, and commits of pin lag.: leader `live_consumer_check`, 22 of 22 cases
- Resolution correctness (`metric-resolution-correctness`): Share of selection cases (name, override, default, typo, every listed implementation) that resolve as specified. No run measures the solution itself; its chosen implementation is measured through runtime-selection in the esoi-runtime intent.: leader `live_selector`, 32 of 32 cases

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Records beside the code: [implementations/python/esoi/runtime/assemble_by_name](assemble_by_name/README.md), [implementations/python/esoi/runtime/consumer_check](consumer_check/README.md), [implementations/python/esoi/runtime/implementation_selection](implementation_selection/README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)
- Records: [intent.csv](intent.csv), [problems.csv](problems.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi records where ID` names the file of any record
- Diagram page: [diagram.md](diagram.md)

---

## The full record

### Problems

- Swappable needs ceremony (`prob-swappable-needs-ceremony`): Making a part swappable takes a port class, a table entry with an import path for every alternative, a wrapper file to measure each one, and edits wherever the choice is made, so many parts are left fixed.
- Embedding soundness unknown (`prob-embedding-soundness-unknown`): A system builds on a library's solutions with its own stores and prompts, but cannot see which library solution each of its parts serves, whether its parts meet the library's own cases, or how far its pinned version lags.
- Selection default kept twice (`prob-selection-default-kept-twice`): The default implementation of a solution is written in the selection table and again in the records, and only a check holds the two equal. Choosing a winner means editing both, and a mismatch fails the build.

### Ideals

- Sound integration (`ideal-sound-integration`): A system built on a library meets the same standard as the library, through the library's own checks and cases.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Assemble Parts by Name: Validate each name against the solution's listed implementations, load only modules that a record names, resolve each part through the cascade of explicit name, selections, environment, lock and package default, and build the parts in dependency order. | `assemble-by-name` | Dependency-ordered assembler (`assembler`) | Assembly by name cases |
| Consumer Check: Map each integration point to a library solution, score the consumer's stores with the library's cases, and report how far its pinned version trails. | `consumer-check` | Consumer command (`consumer-command`) | Consumer soundness |
| Implementation Selection: Resolve the implementation from a per-call name, an override, an environment setting, the lock or the recorded default, through declarations in code with one cascade or through a selection table, and refuse an unknown name by listing the valid choices. | `implementation-selection` | Declarations in code (`declarations`) | Resolution correctness |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Dependency-ordered assembler | `assemble-by-name:assembler` | [implementations/python/esoi/runtime/assemble_by_name/interface.py::AssemblerByName](assemble_by_name/interface.py) |  |
| Dependency injection container | `assemble-by-name:injection-container` |  |  |
| Consumer command | `consumer-check:consumer-command` | [implementations/python/esoi/runtime/consumer_check/interface.py::ConsumerCommand](consumer_check/interface.py) |  |
| Contract tests the consumer installs | `consumer-check:contract-test-plugin` |  |  |
| Declarations in code | `implementation-selection:declarations` | [implementations/python/esoi/runtime/implementation_selection/interface.py::Declarations](implementation_selection/interface.py) |  |
| Entry-point plugins | `implementation-selection:entry-point-plugins` |  |  |
| Selector class and table | `implementation-selection:select` | [implementations/python/esoi/runtime/implementation_selection/select.py](implementation_selection/select.py) |  |

### Metrics

- Assembly by name cases (`metric-assemble-by-name`): Measures whether the assembler builds parts by validated name as its solution defines, and refuses what it must refuse.; `esoi run assemble_by_name --impl live_assembler`
- Consumer soundness (`metric-consumer-soundness`): Unmapped integration points, consumer stores not scored by the library's cases, and commits of pin lag.; `esoi run check_a_consumer --impl live_consumer_check`
- Resolution correctness (`metric-resolution-correctness`): Share of selection cases (name, override, default, typo, every listed implementation) that resolve as specified. No run measures the solution itself; its chosen implementation is measured through runtime-selection in the esoi-runtime intent.; `esoi run select_an_implementation --impl live_selector`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
