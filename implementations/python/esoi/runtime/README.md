# ESOI Runtime

**Vision statement:** Systems running ESOI leverage the evolving best across all areas without additional effort.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI Runtime

This sub-intent is an implementation of the solution `operate-esoi` of its parent intent [`esoi`](../../../../esoi/README.md).

**Opportunities:** A library that is present while a system runs sees each use as it happens: which implementation served, in what context, and what depended on it. Dependencies could then be learned from operation where no one declared them, alternatives could be compared on the real uses a system meets, and a system could show anyone what it is made of at this moment.

**Description:** An open-source library that a program uses while it runs, applicable to any software system and intent. Each use of a solution's interface is served the implementation selected as best, or the choice made for the context of that use. Whole systems are assembled from parts that state what they need as solutions' interfaces, in the order of those needs, and what each part requires of its environment is verified before anything runs. A system built on another's solutions verifies from its own side that it still depends on them soundly, and judges by its own metric each implementation they newly select.

**Advantages:** Because the library runs inside the program, an improvement takes effect at the next use, wherever the solution is used, with no release or change by those who depend on it. The same tools serve any software system and intent, so one system builds on another's solutions the same way it builds on its own. Because it's an open-source repository, many people can contribute alternatives and benefit from them. Because dependencies are assembled and verified automatically, a missing or mistaken one is evident before it causes harm.

**Disadvantages:** It serves only software, and only programs written in Python; operation of any other kind applies the same principles by hand. A program that uses it can't run without it, so a fault in the library reaches every program built on it. Because the implementation is chosen while the program runs, reading the code doesn't show which one runs; the library has to be asked.

**Artifacts:** [implementations/python/esoi/runtime/flow.py::RuntimeFlow](flow.py) | the entry that calls each tool in turn, run as esoi.run("operate-esoi", "<solution id>"); [implementations/python/esoi/runtime/](.) | the tools themselves, one folder per solution; $ esoi select | shows or switches the implementation in use; $ esoi requirements | lists what the implementations need from their environment; $ esoi consumer check | verifies a system built on another's solutions; [docs/how-to/](../../../../docs/how-to) | how each tool is applied

## How the solutions fit together

Four solutions build on one another. Select implementations by context serves each use with the most specific choice made for its context, and otherwise with the solution's default. The decision of which implementation is best is made outside this intent, by the solution's authoritative metric, and written into the solution's specification. Select implementations by context reads that default, at the moment of use, from the specifications kept by Hold intent specifications, so a newly selected implementation serves every use with no dependent changing. Assemble systems by interface composes a system from parts that state each need as a solution's interface. It reads those needs and the defaults from Hold intent specifications, and obtains the part for each need from Select implementations by context in the context the system states at start. It refuses to start when a need can't be met, so each dependency is known as it forms and a newly selected implementation enters the whole system at once. Verify dependent systems lets a system built on another's solutions know that it still depends on them soundly. It reads from Select implementations by context what each of the two systems now selects and holds, and from Assemble systems by interface the choices the dependent system inherits and the reason for each it makes differently. It judges each newly selected implementation by the dependent system's own metric, through Measure implementations on real cases and Compare implementations by metric. Each alternative is measured as it would be served here, so a result describes what dependents receive. Reuse unchanged outputs spares a caller the cost of recomputing an output that would come out the same, such as a derived assumption, and tells whoever recorded the output when it changes.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Assemble systems by interface<br/>(assemble-by-name)"]
    s1["Verify dependent systems<br/>(consumer-check)"]
    s2["Select implementations by context<br/>(implementation-selection)"]
    s0 -->|"assembled_system"| s1
    s2 -->|"serving_implementation, leading_choice"| s0
    s2 -->|"serving_implementation, leading_choice"| s1
```

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
assembled_system = assemble_by_name(solutions, declared_needs, context_choices, base_system=base_system, pinned_selection=pinned_selection, part_settings=part_settings)
unsound_points, distance_behind, improvement_advice = consumer_check(dependent_system, solutions_built_on, points_of_dependence=points_of_dependence, behind_policy=behind_policy)
serving_implementation, leading_choice = implementation_selection(use, use_context, selected_implementation, solution=solution, context_choice=context_choice, sufficient_tier=sufficient_tier)
outputs, reused, produced_by = reuse_outputs(solution_name, call_inputs, call_parameters, implementation_version, keep=keep, expiration=expiration)
flow_outputs, run_record = run_a_solution_flow(flow_inputs, prior_run, flow=flow)
```

## Problems and ideals

**Problems**

- **[Replaceability mistimed](SPECS.md#prob-swappable-needs-ceremony):** Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
- **[Dependence unverified](consumer_check/SPECS.md#prob-embedding-soundness-unknown):** A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.
- **[Decision and use diverge](implementation_selection/SPECS.md#prob-selection-default-kept-twice):** The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

**Ideals**

- **[Sound dependence](consumer_check/SPECS.md#ideal-sound-integration):** A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.

## Solutions

### [Assemble systems by interface](assemble_by_name/README.md) ([`assemble-by-name`](assemble_by_name/SPECS.md#assemble-by-name))

**Purpose:** Compose any system from parts that depend only on each other's interfaces.

**Approach:** Declare each need as a solution's interface, fill every need with the implementation chosen for the context in the order the needs require, and refuse to start when a need or a requirement of the environment cannot be met.

**Application question:** What should your system do, and what existing system, if any, does it build on?

**Out of scope:** Choosing which implementation fills a need; this solution builds from choices made elsewhere. It's also not assurance that a part behaves as its interface promises, only that every need is met by a part chosen for it.

- **Problems:**
  - **[Contributions stay local](../SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
  - **[Replaceability mistimed](SPECS.md#prob-swappable-needs-ceremony):** Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
  - **[Unseen dependencies](../SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **Ideals:**
  - **[Scaled value](../SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
  - **[Sound dependence](consumer_check/SPECS.md#ideal-sound-integration):** A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.
- **Uses:** [Select implementations by context](implementation_selection/README.md), [Hold intent specifications](../structure/intent_registry/README.md)
- **Used by:** [Verify dependent systems](consumer_check/README.md), [Operate ESOI](../README.md)
- **Entry call:** `esoi.run("assemble-by-name", 'structure-check')`
- **Selected implementation:** **[Dependency-Ordered Assembler](assemble_by_name/SPECS.md#assemble-by-nameassembler):** Each interface is declared once with the solution it stands for, and an implementation states a need by declaring that what it is given is of that interface. One assembler for each system reads the needs from the code and the defaults from the solutions' specifications in Intent registry, obtains the part for each need from Contextual selection, and builds the parts in the order their needs require, handing each its needs. The context it gives Contextual selection is only what the system states at start: its own choices, a pinned selection, and an environment's choice only where the system passes that environment on, so nothing outside what it was given can change what is assembled. It accepts only names the solution's specification lists and loads only code those specifications name from inside the system. A system built on another names it and holds only the choices that differ, each with a reason from its own specifications. What each chosen implementation requires of its environment is declared beside it and, as a step of assembling, is verified or installed on request for exactly the parts in use. A need can be marked to be built when it is first used and not at start. Any solution or intent is reached through its interface.
- **Metric:** **[Measure implementations on real cases](assemble_by_name/SPECS.md#metric-for-assemble-systems-by-interface):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: assemblies of parts, each part declaring the needs it has, some with a need that cannot be met. Pass rule: an assembly passes when it builds every part with its needs met through interfaces, or is refused before anything runs with the unmet need named. Ensures: Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet. Limits: A need that a part uses without declaring is not seen, so a dependency that bypasses an interface is found only by reading the part. Whether a dependency is known to the solution depended on is not yet measured. Whether the implementation that fills a need behaves as its interface promises is outside the measurement. Constructed systems hold the hazards their authors thought of, so one nobody imagined is not seen until a real system meets it.

### [Verify dependent systems](consumer_check/README.md) ([`consumer-check`](consumer_check/SPECS.md#consumer-check))

**Purpose:** Show every system built on another's solutions whether its dependence on them is sound.

**Approach:** Verify from the dependent system's side that each point of dependence is known, meets the standard of the solution it serves and is current or knowingly held back, and judge each improvement offered by the dependent system's own metric.

**Application question:** What solutions does your system build on, and should being behind on them fail your checks or only tell you?

**Out of scope:** Changing the dependent system; this solution makes its state evident and advises, and the dependent system's owner decides when to move. It's also not the measurement by which an improvement is judged; results are read where their owner keeps them.

- **Problems:**
  - **[Dependence unverified](consumer_check/SPECS.md#prob-embedding-soundness-unknown):** A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.
  - **[Unseen dependencies](../SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
  - **[Contributions stay local](../SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
- **Ideals:**
  - **[Sound dependence](consumer_check/SPECS.md#ideal-sound-integration):** A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.
  - **[Scaled value](../SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- **Uses:** [Select implementations by context](implementation_selection/README.md), [Assemble systems by interface](assemble_by_name/README.md), [Compare implementations by metric](../optimization/leaderboard/README.md), [Measure implementations on real cases](../optimization/measurement_harness/README.md)
- **Used by:** [Operate ESOI](../README.md)
- **Entry call:** `esoi.run("consumer-check", 'esoi')`
- **Selected implementation:** **[Declared List, Verified by Command](consumer_check/SPECS.md#consumer-checkconsumer-command):** The dependent system keeps one list of every point where it touches the solutions it builds on: which solution each serves, how it is chosen, which tests and metric cover it, and what is still missing. One command, run within the dependent system, verifies that list against the solutions as installed: each point names a solution that exists, each implementation the dependent system supplies for one of those solutions offers everything the solution's interface requires and has a current result on that solution's own cases, and how far the installed version of those solutions is behind their latest, counted in changes to the source, is reported. A second command compares what the system it builds on now selects with what the dependent system holds, reads the choices it inherits and the reason for each one it makes differently, ranks the newly selected implementation among the dependent system's results on its own metric, and advises taking it or keeping the difference. Nothing of the dependent system is sent anywhere.
- **Metric:** **[Measure implementations on real cases](consumer_check/SPECS.md#metric-for-verify-dependent-systems):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: dependent systems, built for the purpose and real ones, each with its points of dependence on another's solutions and the state of each, sound or unsound with what is wrong. Pass rule: a point passes when the implementation reports its state as it truly is; a point it never brings to light fails; the value is the share passed over all systems. Ensures: Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound. Limits: A point of dependence that neither the implementation nor an independent inspection brings to light is not counted. A true report that a part meets the cases of the solution it serves doesn't show that those cases represent what the dependent system's own users need. A constructed dependent system is simpler than a real one. Whether each improvement offered was judged rightly by the dependent system's own metric is not seen.

### [Select implementations by context](implementation_selection/README.md) ([`implementation-selection`](implementation_selection/SPECS.md#implementation-selection))

**Purpose:** Serve every use of a solution with the implementation decided as best for its context.

**Approach:** Resolve each use of a solution to the most specific choice that applies to its context, default to the implementation the solution's metric selected, and refuse a choice that names no known implementation.

**Application question:** In what uses of your solution do you want a particular implementation instead of the default, and why?

**Out of scope:** Deciding which implementation is best; this solution serves what was decided, whether by a metric or by an explicit choice for a context. It's also not a place for logic about alternatives: a use never branches on which implementation it receives.

- **Problems:**
  - **[Contributions stay local](../SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
  - **[Decision and use diverge](implementation_selection/SPECS.md#prob-selection-default-kept-twice):** The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.
  - **[Replaceability mistimed](SPECS.md#prob-swappable-needs-ceremony):** Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
- **Ideals:**
  - **[Scaled value](../SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
  - **[Humble selection](../optimization/SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
  - **[Realized improvement](../optimization/SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Hold intent specifications](../structure/intent_registry/README.md), [Compare implementations by metric](../optimization/leaderboard/README.md)
- **Used by:** [Promote the best implementation](../optimization/promote_the_winner/README.md), [Assemble systems by interface](assemble_by_name/README.md), [Verify dependent systems](consumer_check/README.md), [Check the structure rules](../structure/structure_check/README.md), [Optimize intent](../README.md), [Operate ESOI](../README.md), [Design the framework](../README.md), [Ensure structure](../README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("implementation-selection", 'structure-check')`
- **Selected implementation:** **[Declarations in Code](implementation_selection/SPECS.md#implementation-selectiondeclarations):** Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. The implementation is composed of two parts. A table of each solution's implementations by name, kept as plain data that the declarations fill, turns a name into its implementation and reads nothing from its surroundings. An ordered set of layers gives the table the name for each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read from Intent registry when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. A name may carry settings for its implementation, and the same implementation with other settings is then one more alternative, chosen like any other. A system that must hold still pins the selections it runs with, each pin keeping the result from Cascading comparison that justified it, and a newer selection waits until its owner moves the pin.
- **Metric:** **[Measure implementations on real cases](implementation_selection/SPECS.md#metric-for-select-implementations-by-context):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure implementations on real cases](../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: uses of a solution in different contexts, each with the implementation decided for its context, and some contexts for which none can be. Pass rule: a use passes when it is served by the implementation decided for its context or, where none can be, is refused with the valid choices. Ensures: Ensures every use of a solution is served by the implementation decided for its context, and never silently by another. Limits: It confirms that what was decided is what served, not that the decision was good. A use that reaches an implementation without going through the solution's interface is not seen. A context that no case or observation covers is not seen. A choice for a context that has no reason, or has outlived its reason, counts as served as decided.

### [Reuse unchanged outputs](reuse_outputs/README.md) ([`reuse-outputs`](reuse_outputs/SPECS.md#reuse-outputs))

**Purpose:** Spare callers the cost of recomputing outputs that would come out the same, such as derived assumptions.

**Approach:** Keep each output under the implementation version, inputs and parameters that produced it, and recompute it when any of these changes.

**Application question:** May this solution's outputs be reused, and for how long?

**Out of scope:** Judging whether an output is correct.

- **Problems:**
  - **[Unseen dependencies](../SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
  - **[Dependence unverified](consumer_check/SPECS.md#prob-embedding-soundness-unknown):** A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.
- **Ideals:**
  - **[Leveraged structure](../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Used by:** [Apply philosophy](../standards/apply_philosophy/README.md), [Interpret philosophy](../standards/interpret_philosophy/README.md), [Operate ESOI](../README.md)
- **Entry call:** `esoi.run("reuse-outputs", ...)`
- **Selected implementation:** **[Kept Outputs in a Project File](reuse_outputs/SPECS.md#reuse-outputsjson-file-store):** Outputs are kept in one JSON file under the project (.esoi_cache/outputs.json, or the folder ESOI_REUSE_DIR names), each under a digest of the solution, its inputs and its parameters, with the implementation version that produced it (a digest of the implementation's source). A lookup returns the output only when the version matches and it has not expired. Recording an output made by a new version replaces the old one and tells the dependents registered for the solution.
- **Metric:** **[Check promises with scripts](reuse_outputs/SPECS.md#metric-for-reuse-unchanged-outputs):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (resource-metering, 0.5)]
  - **Measured by:**
    - **[Check promises with scripts](../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
    - **[Meter case resources](../optimization/measurement_harness/resource_metering/README.md):** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.

### [Run a solution flow](run_a_solution_flow/README.md) ([`run-a-solution-flow`](run_a_solution_flow/SPECS.md#run-a-solution-flow))

**Purpose:** Let an intent's flow run from its specification, re-running only what changed.

**Approach:** Walk the flow's steps in order, call each through `esoi.run` only when its input hash differs from the recorded run, and record each outcome, condition and loop.

**Application question:** Which flow should run for this intent, and with what cap?

**Out of scope:** Evaluating a condition (Evaluate a condition); writing the flow; the gap checks; creating or revising an artifact.

- **Problems:**
  - **[Replaceability mistimed](SPECS.md#prob-swappable-needs-ceremony):** Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
  - **[Short-lived work](../SPECS.md#prob-work-does-not-last):** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
- **Ideals:**
  - **[Lasting progress](../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Used by:** [Operate ESOI](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[The flow.json runner](run_a_solution_flow/SPECS.md#run-a-solution-flowflow-json-runner):** `esoi run-flow INTENT [--apply] [--budget calls=N]` reads the flow, shows the steps in a dry run, and with `--apply` runs them, keeps the record, stops before a call that would pass the budget, and ends a loop at its maximum with the outcome limit-reached.
- **Metric:** **[Reproduce results from kept records](run_a_solution_flow/SPECS.md#metric-for-run-a-solution-flow):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
  - **Formula:** [(measure-provenance-completeness, 1)]
  - **Measured by:**
    - **[Reproduce results from kept records](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Assemble systems by interface](assemble_by_name/README.md)** (solution with implementations): Compose any system from parts that depend only on each other's interfaces.
- **[Verify dependent systems](consumer_check/README.md)** (solution with implementations): Show every system built on another's solutions whether its dependence on them is sound.
- **[Select implementations by context](implementation_selection/README.md)** (solution with implementations): Serve every use of a solution with the implementation decided as best for its context.
- **[Reuse unchanged outputs](reuse_outputs/README.md)** (solution with implementations): Spare callers the cost of recomputing outputs that would come out the same, such as derived assumptions.
- **[Run a solution flow](run_a_solution_flow/README.md)** (solution with implementations): Let an intent's flow run from its specification, re-running only what changed.

## Specification files

- Specifications beside the code: [implementations/python/esoi/runtime/assemble_by_name](assemble_by_name/README.md), [implementations/python/esoi/runtime/consumer_check](consumer_check/README.md), [implementations/python/esoi/runtime/implementation_selection](implementation_selection/README.md), [implementations/python/esoi/runtime/reuse_outputs](reuse_outputs/README.md), [implementations/python/esoi/runtime/run_a_solution_flow](run_a_solution_flow/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
