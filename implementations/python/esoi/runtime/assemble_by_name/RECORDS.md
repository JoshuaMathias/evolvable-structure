# Records of assemble_by_name

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Inside Other People's Running Code](../RECORDS.md#runtime)

## Solutions

### assemble-by-name

<!-- esoi-base: name=6e28d8d6 description=9c753288 purpose=f8c53692 approach=75956015 out_of_scope=5876e979 measures_of_success=738173ed milestones=b16248d3 knowledge=0ac03717 parameters=e740a1f7 inputs=4f031cb3 outputs=c315c40e effects=3e8956c5 usage_notes=dd7d9820 problem_ids=40b1b61d ideal_ids=135d0043 metric_ids=089bbfe0 interface_name=a04c6ad1 implementations=5fa2ead3 selected=1ca89e86 parent_problem_ids=6b2c3d7d parent_ideal_ids=31cf60cb delegates_to=88d8e555 change_driver=82edf9a2 -->

> Chosen now: [Dependency-ordered assembler](#assemble-by-nameassembler) (it is the one selected). The metric's leader is `live_assembler`.

**Name**: Assemble Parts by Name

**Description**: Lets one solution's implementation need another by name instead of by import, so configuration can swap a part and a missing or circular need fails when the program starts.

**Purpose**: Build a program's parts from validated names in dependency order, so each part depends on a solution and never on one implementation, and check what each needs from its environment.

**Approach**: Validate each name against the solution's listed implementations, load only modules that a record names, resolve each part through the cascade of explicit name, selections, environment, lock and package default, and build the parts in dependency order.

**Out of scope**: Choosing each part (it asks Implementation Selection); importing a module no record names.

**Measures of success**: Every offline case of the live assembler passes. Standing conditions: A hostile name, snapshot or parent configuration runs nothing; a cycle or a need nothing meets fails at startup naming the chain; the assembled system is frozen once built.

**Milestones**: 1. Assembly correctness: every offline case of the live assembler passes, hostile names, cycles, unmet needs and concurrent assembles included.

**Knowledge**:
- Implementations depend on solutions, never on other implementations; a name is data, while an import path read from a file runs code nobody reviewed; a cycle or an unmet need is cheaper to find at startup than on the first call that reaches it. *(best guess; the solution's knowledge field of assemble-by-name, migrated 2026-11-08)* <!-- k-assemble-by-name-1 -->
- See docs/explanation/cross-dependency-by-name.md. *(best guess; the solution's knowledge field of assemble-by-name, migrated 2026-11-08)* <!-- k-assemble-by-name-2 -->

**Parameters**: Assembler: scope, package_dir, modules, records, parent. AssemblyConfig: solutions, selections, options, selection_environ, consumer_environ, lock, circumstances. assemble(config, provided=...).

**Inputs**: The package's scope and folder, the solutions to build, the consumer's selections, options and ready objects, and the records or packaged snapshot that name the implementations and each solution's default.

**Outputs**: A frozen Assembly: the built part of each solution in dependency order, with the choice and reason line of each (choice, implementation, reasons); explain lists every layer of one solution.

**Effects**: Imports a module only when a record of the package names it and its file lies inside the package folder; leaves sys.path unchanged; reads no environment beyond the mapping it is given; raises at startup on a cycle or an unmet need.

**Usage notes**: Declare each solution once as a Protocol with @solution, type a constructor parameter with it to need it, build one Assembler(scope, folder, modules=...) in the package and call assemble(AssemblyConfig(...)) at startup. See docs/how-to/assemble-by-name.md.

**Problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Switching means editing code)
- [prob-swappable-needs-ceremony](../RECORDS.md#prob-swappable-needs-ceremony) (Swappable needs ceremony)
- [prob-dependents-unaware-of-change](../../RECORDS.md#prob-dependents-unaware-of-change) (Dependents unaware of a change)

**Ideal ids**:
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Declared once)
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Effortless substitution)

**Metric ids**:
- [metric-assemble-by-name](#metric-assemble-by-name) (Assembly by name cases)

**Interface name**: AssemblingByName

**Implementations**:
- [assembler](#assemble-by-nameassembler) (Dependency-ordered assembler)
- [injection-container](#assemble-by-nameinjection-container) (Dependency injection container)

**Selected**: [assembler](#assemble-by-nameassembler) (Dependency-ordered assembler)

**Parent problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Switching means editing code)

**Parent ideal ids**:
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Effortless substitution)

**Delegates to**:
- [implementation-selection](../implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Governs metric ids, Authoritative metric id.

## Implementations

### assemble-by-name:assembler

<!-- esoi-base: solution_id=ebae0942 name=4cdfc282 description=ad0b880a advantages=cfd994fb disadvantages=89e75d43 artifacts=9d42e61c uses_solution_ids=88d8e555 -->

**Solution id**: [assemble-by-name](#assemble-by-name) (Assemble Parts by Name)

**Name**: Dependency-ordered assembler

**Description**: An Assembler over a package's solutions: it resolves each part by validated name through the cascade, builds the parts in dependency order and hands each typed need to the part that declares it.

**Advantages**: Parts meet by name, so configuration, a row or an environment variable can swap an implementation; a cycle or an unmet need fails at startup naming the chain; nothing is imported that no record vouches for.

**Disadvantages**: Strict by design: it ignores the deployment table, override() and the process environment and refuses dots and colons in names, and a part nothing can build fails at assembly (at first use for a Lazy part).

**Artifacts**:
- [implementations/python/esoi/runtime/assemble_by_name/interface.py::AssemblerByName](interface.py)

**Uses solution ids**:
- [implementation-selection](../implementation_selection/RECORDS.md#implementation-selection) (Implementation Selection)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### assemble-by-name:injection-container

<!-- esoi-base: solution_id=ebae0942 name=ea14d8ed description=69e78e4c advantages=d436b8c3 disadvantages=a7f8e46a -->

**Solution id**: [assemble-by-name](#assemble-by-name) (Assemble Parts by Name)

**Name**: Dependency injection container

**Description**: An existing dependency injection library wires the parts from their types or import paths.

**Advantages**: Mature, documented and familiar to many developers.

**Disadvantages**: Wires by type or import path rather than by the names in the records, so a misspelled choice may fall back silently and the records cannot say which part runs.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-assemble-by-name

<!-- esoi-base: name=39fbeb4c purpose=3820f540 record=2d68d6f3 limitations=455f89b1 solution_ids=ebae0942 command=fbe7e356 parent_metric_ids=fb8b3202 run_policy_ids=a8083038 -->

**Name**: Assembly by name cases

**Purpose**: Measures whether the assembler builds parts by validated name as its solution defines, and refuses what it must refuse.

**Record**: Cases passed out of cases run for the live assembler, one row per run in the results log pinned to the commit and the case hash.

**Limitations**: It sees the risks its cases name (hostile names, cycles, unmet needs, concurrent assembles, the examples in the docs), not how a consumer's own assembly behaves.

**Solution ids**:
- [assemble-by-name](#assemble-by-name) (Assemble Parts by Name)

**Command**: esoi run assemble_by_name --impl live_assembler

**Parent metric ids**:
- [metric-resolution-correctness](../implementation_selection/RECORDS.md#metric-resolution-correctness) (Resolution correctness)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals.
