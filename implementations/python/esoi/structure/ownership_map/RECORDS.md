# Records of ownership_map

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [A Project's Records and Code as One Structure](../RECORDS.md#structure)

## Solutions

### ownership-map

<!-- esoi-base: name=3905d755 description=f8ba0b14 purpose=f0dea3a6 approach=eed41a3a out_of_scope=f0e37891 measures_of_success=d49b2c3f milestones=0235458e knowledge=39104a9a parameters=18fe15b8 inputs=e17ab8c8 outputs=20d98dea effects=903ea500 usage_notes=78d4ad0d problem_ids=fabf7b9e ideal_ids=852df924 metric_ids=bb13f5e4 interface_name=db20f0bd implementations=f2a23e9f selected=53e3914f delegates_to=dd5b36fd change_driver=f0371d4d -->

> Chosen now: [Component rows](#ownership-mapcomponent-rows) (it is the one selected). The metric's leader is `live_checker`.

**Name**: Ownership Map

**Description**: Shows that every file exists for a reason by tracing it to the problem and ideal it serves, so code that serves nothing is found and removed.

**Purpose**: Assign every file to exactly one component and every component to the solutions it serves, so code with no purpose cannot hide.

**Approach**: Give each file one owner and trace that owner through its solutions to a problem and an ideal.

**Out of scope**: Describing what code does; deciding whether a part is worth its cost.

**Measures of success**: Code that serves no solution is found and removed. Standing conditions: No file unowned, no component serving nothing, no module past the size ceiling, imports pointing inward.

**Milestones**: 1. Trace completeness: every file reaches a problem and an ideal through a component and a solution, and all ownership cases pass. [met: 2026-10-26]

**Knowledge**:
- Layered and hexagonal architecture. *(best guess; the solution's knowledge field of ownership-map, migrated 2026-11-08)* <!-- k-ownership-map-1 -->
- code owners practice. *(best guess; the solution's knowledge field of ownership-map, migrated 2026-11-08)* <!-- k-ownership-map-2 -->
- the repository's split rule. *(best guess; the solution's knowledge field of ownership-map, migrated 2026-11-08)* <!-- k-ownership-map-3 -->

**Parameters**: Layer order, size ceiling.

**Inputs**: The file tree and the component records.

**Outputs**: File-to-solution links and the generated component index.

**Effects**: None.

**Usage notes**: A new file joins a component in the same change; a file that fits no solution is a sign the code should go.

**Problem ids**:
- [prob-purposeless-oversized-code](../RECORDS.md#prob-purposeless-oversized-code) (Purposeless, oversized code)
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

**Ideal ids**:
- [ideal-purposeful-code](../RECORDS.md#ideal-purposeful-code) (Purposeful code)
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

**Metric ids**:
- [metric-trace-completeness](#metric-trace-completeness) (Trace completeness)

**Interface name**: OwnershipMapping

**Implementations**:
- [component-rows](#ownership-mapcomponent-rows) (Component rows)
- [inferred-from-imports](#ownership-mapinferred-from-imports) (Ownership inferred from imports and declarations)

**Selected**: [component-rows](#ownership-mapcomponent-rows) (Component rows)

**Delegates to**:
- [intent-registry](../intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [structure-budget](../structure_budget/RECORDS.md#structure-budget) (Structure Budget)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### ownership-map:component-rows

<!-- esoi-base: solution_id=d453eae8 name=a1de3048 description=682c3b5e advantages=88fc8063 disadvantages=20366417 artifacts=95360b20 -->

**Solution id**: [ownership-map](#ownership-map) (Ownership Map)

**Name**: Component rows

**Description**: `components.csv` lists each component's layer, path globs, role and solutions; the check matches every file to exactly one row.

**Advantages**: Small, explicit, checked on every change. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: Globs need upkeep as files move.

**Artifacts**:
- [implementations/python/esoi/structure/ownership_map/interface.py::ComponentRows](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### ownership-map:inferred-from-imports

<!-- esoi-base: solution_id=d453eae8 name=8a38af89 description=9d46e4ee advantages=8a2ab3ce disadvantages=63888a50 -->

**Solution id**: [ownership-map](#ownership-map) (Ownership Map)

**Name**: Ownership inferred from imports and declarations

**Description**: Infers each file's solution from the declarations in the code and the import graph, with hand-written rows only for files nothing declares or imports.

**Advantages**: Almost nothing to keep by hand, and a moved file keeps its owner.

**Disadvantages**: Files nothing imports (documents, data, fixtures) still need rows, and a wrong inference is silent unless something checks it.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-trace-completeness

<!-- esoi-base: name=e5320a9c purpose=fee99832 record=2c010b7a solution_ids=d453eae8 command=a583cd0a parent_metric_ids=6954269e run_policy_ids=a8083038 -->

**Name**: Trace completeness

**Purpose**: Share of files that reach a problem and an ideal through a component and a solution.

**Record**: The share of files that reach a problem and an ideal, counted by the ownership cases and noted per review.

**Solution ids**:
- [ownership-map](#ownership-map) (Ownership Map)

**Command**: esoi run own_every_file --impl live_checker

**Parent metric ids**:
- [metric-violation-detection](../structure_check/RECORDS.md#metric-violation-detection) (Violation detection)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
