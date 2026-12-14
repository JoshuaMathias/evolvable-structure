# Assembly by interface

**Purpose:** Compose any system from parts that depend only on each other's interfaces.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's runtime tools](../README.md) > Assembly by interface

Part of [ESOI library's runtime tools](../README.md)

## Assembly by interface (`assemble-by-name`)

- Out of scope: Choosing which implementation fills a need; this solution builds from choices made elsewhere. It's also not a way to load whatever a configuration points to: what no specification names never becomes part of the system.
- Delegates to: implementation-selection
- Entry call: `esoi.run("assemble-by-name", 'structure-check')`
- Selected implementation: Dependency-ordered assembler (`assembler`)
- Metric: Assembly soundness
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/lock_evidence.py`](../../optimization/leaderboard/lock_evidence.py), [`implementations/python/esoi/runtime/assemble_by_name/assemble.py`](assemble.py), [`implementations/python/esoi/runtime/assemble_by_name/hierarchy.py`](hierarchy.py), [`implementations/python/esoi/runtime/assemble_by_name/interface.py`](interface.py), [`implementations/python/esoi/runtime/assemble_by_name/lock_file.py`](lock_file.py), [`implementations/python/esoi/runtime/implementation_selection/lock.py`](../implementation_selection/lock.py), [`implementations/python/esoi/structure/structure_check/rules/hierarchy_rules.py`](../../structure/structure_check/rules/hierarchy_rules.py), [`implementations/python/evaluation/components/assemble_by_name/__init__.py`](../../../evaluation/components/assemble_by_name/__init__.py) and 7 more

### Top implementations of Assembly by interface

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_assembler` | 100% (41 of 41 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Assembly soundness. Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Dependency-ordered assembler | `assemble-by-name:assembler` | Each interface is declared once with the solution it stands for, and an implementation states a need by naming that interface as the type of what it is given. One assembler per package reads the needs from the code, resolves each solution to a name through the choices given for the context, a pinned selection and the defaults in the specifications, and builds the parts in the order their needs require, handing each its needs. It accepts only names the solution's specification lists and loads only code those specifications name from inside the package. A package built on another names its parent and holds only the choices that differ, each with a reason from its own specifications. What each chosen implementation requires of its environment is declared beside it and is verified, or installed, for exactly the parts in use. A need can be marked to be built on first use, and any solution or intent is reached in one line through its interface. | [`interface.py`](interface.py) | selected |
| General-purpose injection container | `assemble-by-name:injection-container` | An established, general-purpose container is given the parts and connects them by their types, building each when it is first asked for. Which implementation fills a type is registered with the container, in code or in the container's own configuration, apart from the solutions' specifications. | no code yet |  |

## Metrics

- Assembly soundness (`metric-assemble-by-name`): Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet. (leader `live_assembler`, 41 of 41 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's runtime tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
