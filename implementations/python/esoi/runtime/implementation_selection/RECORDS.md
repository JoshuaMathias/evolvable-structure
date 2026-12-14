# Records of implementation_selection

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's runtime tools](../RECORDS.md#runtime)

## Problems

### prob-selection-default-kept-twice

<!-- esoi-base: name=ed53c693 description=48720f81 who_has_it=2a26ab94 significance=e3503956 impediment=0a93a291 workarounds=f9d9cc2c solution_ids=88d8e555 ideal_ids=ec0650c8 -->

**Name**: Selection default kept twice

**Description**: The default implementation of a solution is written in the selection table and again in the records, and only a check holds the two equal. Choosing a winner means editing both, and a mismatch fails the build.

**Who has it**: Developers who embed the esoi package and keep a selection table, and whoever promotes a winner.

**Significance**: Two copies of one decision are upkeep: the default that runs and the recorded one drift, and the recorded one is the one the metric decides.

**Impediment**: The table is read in other people's running code, which may not ship the records, so the default has to reach it some way other than a second hand-kept copy.

**Workarounds**: Defaults repeated in configuration per environment; feature-flag services; a check that compares the copies.

**Solution ids**:
- [implementation-selection](#implementation-selection) (Implementation Selection)

**Ideal ids**:
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Leveraged structure)
- [ideal-metric-chosen-defaults](../../optimization/RECORDS.md#ideal-metric-chosen-defaults) (Metric-chosen defaults)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids, Parent ideal ids.

## Solutions

### implementation-selection

<!-- esoi-base: name=2ad40ecc description=70eebbec purpose=67182616 approach=9a3872cd out_of_scope=98263536 measures_of_success=630de340 milestones=5fa3e2e5 knowledge=09eb2e0f parameters=0f04b94f inputs=87abd4e8 outputs=06a2b2c3 effects=9c744aa6 usage_notes=2fe89330 problem_ids=e1ca6200 ideal_ids=6fb90e6b metric_ids=fb8b3202 interface_name=d3d8c0f3 implementations=d06d6d2c selected=35e2c3de parent_problem_ids=8a205962 authoritative_metric_id=fb8b3202 delegates_to=d5f90c94 change_driver=82edf9a2 -->

> Chosen now: [Declarations in code](#implementation-selectiondeclarations) (it is the one selected). The metric's leader is `live_selector`.

**Name**: Implementation Selection

**Description**: Lets a project and a running program switch between alternatives by changing data, and fails loudly on a mistyped name instead of quietly running something else. A call is served by the implementation that a per-call name, an override, the environment, the lock or the recorded default chooses.

**Purpose**: Choose which implementation serves a call, by a per-call name, an override, the environment, the lock or the recorded default, and refuse an unknown name by listing the valid choices.

**Approach**: Resolve the implementation from a per-call name, an override, an environment setting, the lock or the recorded default, through declarations in code with one cascade or through a selection table, and refuse an unknown name by listing the valid choices.

**Out of scope**: Deciding which is best; branching at every call site.

**Measures of success**: Every switch works from configuration alone and no typo falls back silently. Standing conditions: Switching is a data change; an unknown name fails with the choices; every listed implementation loads; a program that embeds the package carries no second copy of the default.

**Milestones**:
1. Resolution correctness: a recorded run of the entry-point rival and of the chosen implementation on the selection cases.
2. Runtime selection: the selector resolves every selection case as specified: name, override, environment and table default.

**Knowledge**:
- Ports and adapters. *(best guess; the solution's knowledge field of implementation-selection, migrated 2026-11-08)* <!-- k-implementation-selection-1 -->
- plugin registries. *(best guess; the solution's knowledge field of implementation-selection, migrated 2026-11-08)* <!-- k-implementation-selection-2 -->
- lazy loading of optional dependencies. *(best guess; the solution's knowledge field of implementation-selection, migrated 2026-11-08)* <!-- k-implementation-selection-3 -->
- how libraries let an embedding program declare and select alternatives. *(best guess; the solution's knowledge field of implementation-selection, migrated 2026-11-08)* <!-- k-implementation-selection-4 -->

**Parameters**: Solution id, implementation name per call, a context block, an environment variable, a deployment table, configuration overrides.

**Inputs**: The implementations declared in code, the records' selected cell, an optional selection table of module:Attribute targets.

**Outputs**: The chosen implementation's class and its configuration type.

**Effects**: Imports the chosen implementation lazily.

**Usage notes**: Every swappable solution has declared implementations and a selected cell whose value equals the measured winner or a declared tie. The records' selected cell is the project default; let the metric decide it and leave it out of any selection table.

**Problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-selection-default-kept-twice](#prob-selection-default-kept-twice) (Selection default kept twice)
- [prob-swappable-needs-ceremony](../RECORDS.md#prob-swappable-needs-ceremony) (Swappable needs ceremony)

**Ideal ids**:
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Scaled impact)
- [ideal-metric-chosen-defaults](../../optimization/RECORDS.md#ideal-metric-chosen-defaults) (Metric-chosen defaults)
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Leveraged structure)
- [ideal-best-available-implementation](../../optimization/RECORDS.md#ideal-best-available-implementation) (Best available implementation)

**Metric ids**:
- [metric-resolution-correctness](#metric-resolution-correctness) (Resolution correctness)

**Interface name**: ImplementationSelecting

**Implementations**:
- [declarations](#implementation-selectiondeclarations) (Declarations in code)
- [select](#implementation-selectionselect) (Selector class and table)
- [entry-point-plugins](#implementation-selectionentry-point-plugins) (Entry-point plugins)

**Selected**: [declarations](#implementation-selectiondeclarations) (Declarations in code)

**Parent problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

**Authoritative metric id**: [metric-resolution-correctness](#metric-resolution-correctness) (Resolution correctness)

**Delegates to**:
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [promote-the-winner](../../optimization/promote_the_winner/RECORDS.md#promote-the-winner) (Promote the Winner)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent ideal ids, Governs metric ids.

## Implementations

### implementation-selection:declarations

<!-- esoi-base: solution_id=88d8e555 name=52aa6b2d description=36f4168d advantages=91de755e disadvantages=92e55769 artifacts=f3cca704 -->

**Solution id**: [implementation-selection](#implementation-selection) (Implementation Selection)

**Name**: Declarations in code

**Description**: Each implementation is declared where its code is (`@implementation`, or `register` for an object that cannot carry a decorator), and the records list the same implementations with the path of their module, so there is no second list to keep. A call runs the implementation one cascade chooses (per call, context, environment, deployment, then the solution's selected cell in the records), importing it lazily. A selection table written by hand still works underneath. The Runtime container grows from this arm.

**Advantages**: No logic at call sites and no hand-kept table, optional dependencies load only when chosen, typos fail with the choices, and a switch is data in the layer that should decide it. Selected because: it is the only arm built, and the cases of selection at run time pin the behaviour a rival must keep.

**Disadvantages**: Declaring needs the esoi package at run time, and the module of an implementation must be named in its record so it can be imported when chosen.

**Artifacts**:
- [implementations/python/esoi/runtime/implementation_selection/interface.py::Declarations](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### implementation-selection:entry-point-plugins

<!-- esoi-base: solution_id=88d8e555 name=452abd3e description=ba332339 advantages=4fcfb644 disadvantages=d4788379 -->

**Solution id**: [implementation-selection](#implementation-selection) (Implementation Selection)

**Name**: Entry-point plugins

**Description**: Implementations register through Python package entry points.

**Advantages**: Third parties add implementations without touching the library.

**Disadvantages**: Discovery depends on installation state, and the default is harder to see.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### implementation-selection:select

<!-- esoi-base: solution_id=88d8e555 name=977308b1 description=6424fe1a advantages=dfdb8c41 disadvantages=d7dab14f artifacts=07d9be0b -->

**Solution id**: [implementation-selection](#implementation-selection) (Implementation Selection)

**Name**: Selector class and table

**Description**: The selector class in `esoi/runtime/implementation_selection/select.py`: a pure-data table lists each solution's implementations and default, and a resolver turns a name, an override or the default into the class, importing it lazily.

**Advantages**: No logic at the program's call sites, optional dependencies load only when chosen, and a typo fails with the choices.

**Disadvantages**: Python only, and the embedding program must ship the table; kept as the lower layer under the declared one.

**Artifacts**:
- [implementations/python/esoi/runtime/implementation_selection/select.py](select.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-resolution-correctness

<!-- esoi-base: name=6b59c550 purpose=7dd40460 record=36490a12 solution_ids=88d8e555 command=38a0e364 parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Resolution correctness

**Purpose**: Share of selection cases (name, override, default, typo, every listed implementation) that resolve as specified. No run measures the solution itself; its chosen implementation is measured through runtime-selection in the esoi-runtime intent.

**Record**: The share of selection cases that resolve as specified, per run of the selection cases.

**Solution ids**:
- [implementation-selection](#implementation-selection) (Implementation Selection)

**Command**: esoi run select_an_implementation --impl live_selector

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Application effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
