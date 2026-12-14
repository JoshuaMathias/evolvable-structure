# Records of assemble_by_name

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's runtime tools](../RECORDS.md#runtime)

## Solutions

### assemble-by-name

<!-- esoi-base: name=14d8a463 description=2164ac04 purpose=52e1b46f approach=c14e9fc7 application_question=63410306 out_of_scope=041aa42e measures_of_success=f5551585 milestones=616329ee knowledge=f3478dbe tags=c48320b0 parameters=a2c60738 inputs=1c3a7b2d outputs=41e4c47f effects=f76ac258 usage_notes=fb9639e4 problem_ids=40b1b61d ideal_ids=135d0043 metric_ids=089bbfe0 interface_name=a04c6ad1 implementations=5fa2ead3 selected=1ca89e86 parent_problem_ids=6b2c3d7d parent_ideal_ids=31cf60cb authoritative_metric_id=089bbfe0 delegates_to=88d8e555 change_driver=82edf9a2 ideal_ids_limitations=4ed6d1f0 -->

> Chosen now: [Dependency-ordered assembler](#assemble-by-nameassembler) (it is the one selected). The metric's leader is `live_assembler`.

**Name**: Assembly by interface

**Description**: A system refines itself as its parts improve only when each part depends on what the others are for, and not on how they are carried out. An implementation states what it needs as other solutions' interfaces, never as particular implementations, and the system is assembled by giving each need the implementation chosen for the context, in the order the needs require. Every dependency is thereby a place where an improvement can enter without the dependent changing, and the dependencies become known as they form, in both directions. A need that nothing can meet, a circle of needs, or a requirement the environment doesn't satisfy is evident before anything runs, with the chain that led to it. Only what the solutions' specifications name can become part of the system, so a choice is always a name and never a path to something unreviewed. A system built on another inherits its choices and states only where it differs and why. Any solution or intent, at any level, is reached in the same way, through its interface.

**Purpose**: Compose any system from parts that depend only on each other's interfaces.

**Approach**: Declare each need as a solution's interface, fill every need with the implementation chosen for the context in the order the needs require, and refuse to start when a need or a requirement of the environment cannot be met.

**Application question**: How are the parts of your system connected to the solutions they need?

**Out of scope**: Choosing which implementation fills a need; this solution builds from choices made elsewhere. It's also not a way to load whatever a configuration points to: what no specification names never becomes part of the system.

**Measures of success**: The share of dependencies between solutions that are met through interfaces alone, where every one that cannot be met is evident before the system runs.

**Milestones**:
1. Every constructed system is either built with all needs met through interfaces or refused before anything runs, including hostile names, circles of needs, unmet needs and concurrent assemblies. [met: 2026-10-30]
2. One real system, assembled end to end in the environment it runs in, does what it is for with every dependency between its solutions met through an interface, where the best available baseline way of connecting its parts leaves some dependent on a particular implementation.
3. Across three diverse real systems, one of them built on another, every replaced implementation, added or removed need, and unmet requirement of the environment either leaves the system sound with no dependent changed or is refused before anything runs.
4. Through thirty consecutive changes to systems in real operation, across every system known to be assembled this way, no failure is traced to a dependency that was unmet, circular or unverified at start.

**Knowledge**:
- A part that is given what it needs, and does not construct it, can be given something better without changing. *(theory; Fowler, Inversion of Control Containers and the Dependency Injection Pattern, 2004)* <!-- k-assemble-by-name-1 -->
- Needs that form no circle can always be built in an order that satisfies every one, and a circle can be found before anything is built. *(theory; Kahn, Topological Sorting of Large Networks, 1962)* <!-- k-assemble-by-name-2 -->
- A failure at start costs less than the same failure on the first use that reaches it, so an unmet need refuses the start. *(perspective; Shore, Fail Fast, IEEE Software, 2004)* <!-- k-assemble-by-name-3 -->
- A name taken from configuration is data, while a path to code taken from configuration runs whatever it points to, so only names a specification lists are accepted. *(perspective; docs/explanation/cross-dependency-by-name.md)* <!-- k-assemble-by-name-4 -->
- A system built on another stays current with it when it holds only the choices that differ, each with its reason. *(perspective; docs/explanation/override-only-what-differs.md)* <!-- k-assemble-by-name-5 -->
- Implementations are expected to build through connecting solution interfaces, where such solutions are available. *(assumption; Chosen by the author; principle 2 in the skill)* <!-- k-assemble-by-name-6 -->

**Tags**: [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}, {"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: The package's scope and folder, and optionally a parent system whose choices it inherits (`Assembler`); the solutions to build, the choices for this context, options, a pinned selection and the circumstances of use (`AssemblyConfig`).

**Inputs**: The solutions a system is for, the needs each implementation declares, and the choices that apply to the context

**Outputs**: The assembled system: each solution's part with its needs met, the implementation chosen for it and the reason, unchangeable once built

**Effects**: Loads only what a specification of the package names from inside the package's folder; reads no environment beyond what it is given; raises before anything runs on a circle of needs or a need nothing meets.

**Usage notes**: Declare each interface once with `@solution`; an implementation needs a solution by typing a constructor parameter with its interface. Build one `Assembler` per package and call `assemble` at start; `run(id, input)` reaches any solution or intent in one line. `esoi requirements --check` verifies what the parts in use need from their environment. See docs/how-to/assemble-by-name.md.

**Problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-swappable-needs-ceremony](../RECORDS.md#prob-swappable-needs-ceremony) (Replaceability deferred)
- [prob-dependents-unaware-of-change](../../RECORDS.md#prob-dependents-unaware-of-change) (Dependents unaware of change)

**Ideal ids**:
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Leveraged structure)
  - **Limitations**: Whether a part was built on an existing solution where one would have served is outside the measurement, which observes the dependencies that exist.
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Scaled impact)
  - **Limitations**: Whether dependents then benefit from an improvement is outside the measurement, which observes that each dependency is met through an interface.

**Metric ids**:
- [metric-assemble-by-name](#metric-assemble-by-name) (Assembly soundness)

**Interface name**: AssemblingByName

**Implementations**:
- [assembler](#assemble-by-nameassembler) (Dependency-ordered assembler)
- [injection-container](#assemble-by-nameinjection-container) (General-purpose injection container)

**Selected**: [assembler](#assemble-by-nameassembler) (Dependency-ordered assembler)

**Parent problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Contributions stay local)

**Parent ideal ids**:
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Scaled impact)

**Authoritative metric id**: [metric-assemble-by-name](#metric-assemble-by-name) (Assembly soundness)

**Delegates to**:
- [implementation-selection](../implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Governs metric ids.

## Implementations

### assemble-by-name:assembler

<!-- esoi-base: solution_id=ebae0942 name=4cdfc282 description=5c19c292 advantages=32062c1c disadvantages=dbc13226 artifacts=51fa1cd4 uses_solution_ids=88d8e555 -->

**Solution id**: [assemble-by-name](#assemble-by-name) (Assembly by interface)

**Name**: Dependency-ordered assembler

**Description**: Each interface is declared once with the solution it stands for, and an implementation states a need by naming that interface as the type of what it is given. One assembler per package reads the needs from the code, resolves each solution to a name through the choices given for the context, a pinned selection and the defaults in the specifications, and builds the parts in the order their needs require, handing each its needs. It accepts only names the solution's specification lists and loads only code those specifications name from inside the package. A package built on another names its parent and holds only the choices that differ, each with a reason from its own specifications. What each chosen implementation requires of its environment is declared beside it and is verified, or installed, for exactly the parts in use. A need can be marked to be built on first use, and any solution or intent is reached in one line through its interface.

**Advantages**: Because needs are read from the types the code already states, the dependencies between solutions are known without a second list, and the specifications can be kept true to them. Because every need is resolved before anything is built, a circle or an unmet need is refused at start with the chain that led to it. Because only names the specifications list are accepted, nothing unreviewed can be made part of the system through configuration. Because a package built on another holds only its differences, it receives the other's improvements by default.

**Disadvantages**: It is strict: A choice made outside what it is given, such as a setting of the process environment, is ignored, which surprises those who expect it to apply. A need built on first use moves its failure from start to that first use. It serves only what is written in Python, and the specifications, or a snapshot of them, have to be shipped with the package.

**Artifacts**:
- [implementations/python/esoi/runtime/assemble_by_name/interface.py::AssemblerByName](interface.py)
- [implementations/python/esoi/runtime/assemble_by_name/assemble.py](assemble.py) | the assembler: needs read from the code, parts built in order
- $ esoi requirements --check | verifies what the parts in use need from their environment
- $ esoi install | installs only what the parts in use need
- [docs/how-to/](../../../../../docs/how-to) | how a package assembles its parts (assemble-by-name), holds only its differences from the package it builds on (hierarchical-defaults), and declares what a part needs from its environment (declare-environment-needs)

**Uses solution ids**:
- [implementation-selection](../implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### assemble-by-name:injection-container

<!-- esoi-base: solution_id=ebae0942 name=659871a4 description=6e7dbde7 advantages=9b821b78 disadvantages=f4bdba4e -->

**Solution id**: [assemble-by-name](#assemble-by-name) (Assembly by interface)

**Name**: General-purpose injection container

**Description**: An established, general-purpose container is given the parts and connects them by their types, building each when it is first asked for. Which implementation fills a type is registered with the container, in code or in the container's own configuration, apart from the solutions' specifications.

**Advantages**: Because such containers are mature and widely known, those who join a system already understand how its parts are connected, and capabilities such as scopes and lifetimes come ready.

**Disadvantages**: Because the container knows types and not solutions, which implementation fills a need is held apart from the solution's specification and its metric, so a newly selected implementation doesn't reach the system by default. Many containers resolve a need only when it is first asked for, so a need nothing meets is found in operation and not at start.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-assemble-by-name

<!-- esoi-base: name=34edbe8f purpose=16697401 record=2a57940e limitations=8577508b cascading_conditionals=3fb7318f solution_ids=ebae0942 command=fbe7e356 parent_metric_ids=91b1ec72 run_policy_ids=a8083038 cascading_conditionals_instruction=e2c42f34 cascading_conditionals_pass=784bd6e8 cascading_conditionals_when=4153a703 expiration=fc959ce1 -->

**Name**: Assembly soundness

**Purpose**: Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet.

**Record**: The share of assemblies that either build every part with its needs met through interfaces or are refused before anything runs, naming what cannot be met; over all assemblies evaluated.

**Limitations**: A need that a part uses without declaring is not seen. Whether the implementation that fills a need behaves as its interface promises is outside the measurement. Constructed systems hold the hazards their authors thought of, so one nobody imagined is not seen until a real system meets it.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Constructed systems are assembled by the implementation at no cost: sound ones, and ones with a hostile name, a circle of needs, a need nothing meets, a shadowed part or concurrent assemblies, and the examples its documentation gives. An implementation that builds without verifying must fail them.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and again when the implementation changes before a decision or a release depends on it.
- one-system [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One real system is assembled end to end by the implementation in the environment it runs in and is used for its purpose; the same system is connected in the best available baseline way.
  - **Pass**: The system does what it is for with every dependency met through an interface, where the baseline leaves some dependent on a particular implementation.
  - **When**: After the cases pass.
- three-systems [sample=sample:3 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Three diverse real systems, one of them built on another and inheriting its choices, are assembled and then changed in each way a system changes: an implementation replaced, a need added, a need removed, a requirement of the environment left unmet.
  - **Pass**: Every change either leaves the system sound with no dependent changed or is refused before anything runs.
  - **When**: After one system passes.
- operation [sample=sample:30 | real=yes | tier=final | by=either]
  - **Instruction**: The next thirty changes that reach real operation, across every system known to be assembled by the implementation, are observed without stopping at a failure; each failure is traced to whether a dependency caused it.
  - **When**: After three systems pass.

**Solution ids**:
- [assemble-by-name](#assemble-by-name) (Assembly by interface)

**Command**: esoi run assemble_by_name --impl live_assembler

**Parent metric ids**:
- [metric-contribution-reach](../../RECORDS.md#metric-contribution-reach) (Contribution reach)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the way needs are declared, filled or verified changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
