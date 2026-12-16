# Assembly by interface

**Purpose:** Compose any system from parts that depend only on each other's interfaces.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's operation tools](../README.md) > Assembly by interface

Part of [ESOI library's operation tools](../README.md)

## [Assembly by interface](README.md) (`assemble-by-name`)

**Approach:** Declare each need as a solution's interface, fill every need with the implementation chosen for the context in the order the needs require, and refuse to start when a need or a requirement of the environment cannot be met.

**Application question:** What should your system do, and what existing system, if any, does it build on?

**Out of scope:** Choosing which implementation fills a need; this solution builds from choices made elsewhere. It's also not assurance that a part behaves as its interface promises, only that every need is met by a part chosen for it.

- **Entry call:** `esoi.run("assemble-by-name", 'structure-check')`
- **Selected implementation:** **[Dependency-ordered assembler](SPECS.md#assemble-by-nameassembler):** Each interface is declared once with the solution it stands for, and an implementation states a need by declaring that what it is given is of that interface. One assembler for each system reads the needs from the code and the defaults from the solutions' specifications in Intent registry, obtains the part for each need from Contextual selection, and builds the parts in the order their needs require, handing each its needs. The context it gives Contextual selection is only what the system states at start: its own choices, a pinned selection, and an environment's choice only where the system passes that environment on, so nothing outside what it was given can change what is assembled. It accepts only names the solution's specification lists and loads only code those specifications name from inside the system. A system built on another names it and holds only the choices that differ, each with a reason from its own specifications. What each chosen implementation requires of its environment is declared beside it and, as a step of assembling, is verified or installed on request for exactly the parts in use. A need can be marked to be built when it is first used and not at start. Any solution or intent is reached through its interface. **Uses:** [Contextual selection](../implementation_selection/README.md), [Intent registry](../../structure/intent_registry/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-assembly-by-interface):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: assemblies of parts, each part declaring the needs it has, some with a need that cannot be met. Pass rule: an assembly passes when it builds every part with its needs met through interfaces, or is refused before anything runs with the unmet need named. Ensures: Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet. Limits: A need that a part uses without declaring is not seen, so a dependency that bypasses an interface is found only by reading the part. Whether a dependency is known to the solution depended on is not yet measured. Whether the implementation that fills a need behaves as its interface promises is outside the measurement. Constructed systems hold the hazards their authors thought of, so one nobody imagined is not seen until a real system meets it.
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/lock_evidence.py`](../../optimization/leaderboard/lock_evidence.py), [`implementations/python/esoi/runtime/assemble_by_name/assemble.py`](assemble.py), [`implementations/python/esoi/runtime/assemble_by_name/hierarchy.py`](hierarchy.py), [`implementations/python/esoi/runtime/assemble_by_name/interface.py`](interface.py), [`implementations/python/esoi/runtime/assemble_by_name/lock_file.py`](lock_file.py), [`implementations/python/esoi/runtime/implementation_selection/lock.py`](../implementation_selection/lock.py), [`implementations/python/esoi/structure/structure_check/rules/hierarchy_rules.py`](../../structure/structure_check/rules/hierarchy_rules.py), [`implementations/python/evaluation/components/assemble_by_name/__init__.py`](../../../evaluation/components/assemble_by_name/__init__.py) and 7 more

### Top implementations of Assembly by interface

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_assembler` | 100% (43 of 43 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Real measurement](SPECS.md#metric-for-assembly-by-interface)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Dependency-ordered assembler](SPECS.md#assemble-by-nameassembler)** | `assemble-by-name:assembler` | Each interface is declared once with the solution it stands for, and an implementation states a need by declaring that what it is given is of that interface. One assembler for each system reads the needs from the code and the defaults from the solutions' specifications in Intent registry, obtains the part for each need from Contextual selection, and builds the parts in the order their needs require, handing each its needs. The context it gives Contextual selection is only what the system states at start: its own choices, a pinned selection, and an environment's choice only where the system passes that environment on, so nothing outside what it was given can change what is assembled. It accepts only names the solution's specification lists and loads only code those specifications name from inside the system. A system built on another names it and holds only the choices that differ, each with a reason from its own specifications. What each chosen implementation requires of its environment is declared beside it and, as a step of assembling, is verified or installed on request for exactly the parts in use. A need can be marked to be built when it is first used and not at start. Any solution or intent is reached through its interface. | [`interface.py`](interface.py) | selected | [Contextual selection](../implementation_selection/README.md), [Intent registry](../../structure/intent_registry/README.md) |
| **[Established dependency container](SPECS.md#assemble-by-nameinjection-container)** | `assemble-by-name:injection-container` | An established, widely used container is given the parts and connects each to what it needs, each need standing for a solution's interface. Which implementation fills a need is given to the container at start, from the choices made for the context, and the container is asked to build every part then, in the order the needs require, so a circle of needs or a need nothing meets refuses the start. A check that runs before the container verifies that everything given to it names an implementation a solution's specification lists, and that what each part requires of its environment is met. | no code yet |  | none |

## Metrics

- **[Real measurement](SPECS.md#metric-for-assembly-by-interface):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_assembler`, 43 of 43 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's operation tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
