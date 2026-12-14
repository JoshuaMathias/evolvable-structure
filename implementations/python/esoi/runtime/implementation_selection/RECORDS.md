# Records of implementation_selection

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's runtime tools](../RECORDS.md#runtime)

## Problems

### prob-selection-default-kept-twice

<!-- esoi-base: name=f7c96bb1 description=56eeb8db who_has_it=9b9ba71c significance=427f8f0b impediment=8ca6a7d8 constraints=82009261 workarounds=c39c9add solution_ids=88d8e555 ideal_ids=161e6357 -->

**Name**: Decision and use diverge

**Description**: The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

**Who has it**: Those who decide which implementation is best, and those who depend on the solution.

**Significance**: On one extreme, a better implementation is selected while the earlier one keeps being used, so an improvement appears delivered while those who depend on the solution go without it; on the other extreme, what is used is not what was measured, so its results describe something else.

**Impediment**: A solution is used in other systems and at other times than where its implementations are compared, and each place that must know the decision tends to keep its own copy of it.

**Constraints**: Hold the decision in one place that every use reads. Make any intended difference from it explicit, with its reason. Make an unintended difference evident at once.

**Workarounds**: Repeating the decision in the configuration of each place it is used, comparing the copies, and announcing each change.

**Solution ids**:
- [implementation-selection](#implementation-selection) (Contextual selection)

**Ideal ids**:
- [ideal-metric-chosen-defaults](../../optimization/RECORDS.md#ideal-metric-chosen-defaults) (Humble selection)

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids, Parent ideal ids.

## Solutions

### implementation-selection

<!-- esoi-base: name=c206ae29 description=88a286b3 purpose=954dd8da approach=a1d9761a application_question=88d26b9a out_of_scope=bf8d7b54 measures_of_success=d1ba3bd2 milestones=78b6350b knowledge=6ce27cd0 tags=51a91ab8 parameters=9b68003a inputs=088942ea outputs=7fcf888b effects=4ca9fd29 usage_notes=30254837 problem_ids=02919e31 ideal_ids=610210ab metric_ids=fb8b3202 interface_name=d3d8c0f3 implementations=7683dbe6 selected=35e2c3de parent_problem_ids=8a205962 parent_ideal_ids=31cf60cb authoritative_metric_id=fb8b3202 delegates_to=d5f90c94 change_driver=82edf9a2 ideal_ids_limitations=9241f529 -->

> Chosen now: [Declarations in code](#implementation-selectiondeclarations) (it is the one selected). The metric's leader is `live_selector`.

**Name**: Contextual selection

**Description**: Those who depend on a solution benefit from its best implementation only when it is what they are served each time they use it. A use states the solution it needs and nothing of how the solution is carried out, so the implementation selected as best serves every use by default, and a newly selected one takes effect without any dependent changing. What is best can differ with the situation: a single use, a scope of work, an environment or a deployment may each name the implementation that suits it, the most specific choice prevails, and every use can be explained by the choice that served it. The default is held in one place, the solution's own specification, so what is used can't drift from what was decided. A choice that names no known implementation fails at once and names the valid choices, and nothing else is ever served in its place. An alternative becomes available by being declared where it is defined, so making a part replaceable costs one statement.

**Purpose**: Serve every use of a solution with the implementation that is best for its context.

**Approach**: Resolve each use of a solution to the most specific choice that applies to its context, default to the implementation the solution's metric selected, and refuse a choice that names no known implementation.

**Application question**: What determines which implementation serves a given use of your solution?

**Out of scope**: Deciding which implementation is best; this solution serves what was decided, whether by a metric or by an explicit choice for a context. It's also not a place for logic about alternatives: a use never branches on which implementation it receives.

**Measures of success**: The share of uses served by the implementation decided for their context, where every use that cannot be so served fails evidently.

**Milestones**:
1. Every constructed use, of each kind of choice a context can make and of each unknown name, is served as decided or refused with the valid choices. [met: 2026-11-06]
2. In one system in real operation, a newly selected implementation serves every use with no dependent changed, and a context that names its own choice is served that choice, where the best available baseline way of choosing requires dependents to change.
3. Across three diverse systems in real operation, one of them built on another, every kind of choice is changed at least once and every use is served as decided or fails evidently.
4. Through thirty consecutive changes of selection in real operation, across every system known to use it, no use is found to have been served an implementation other than the one decided for its context.
5. For every context of one system in real operation that has results enough to tell implementations apart, the implementation served is the one the solution's metric shows best for that context, with no choice named by a person.

**Knowledge**:
- What reaches a part only through a port can have the adapter behind that port replaced without the part changing, so a use names the solution and never an implementation. *(perspective; Ports and adapters: Cockburn, Hexagonal Architecture, 2005)* <!-- k-implementation-selection-1 -->
- Configuration kept apart from code lets one build serve every deployment, so a choice for a context is a setting of that context and never a change to code. *(perspective; Wiggins, The Twelve-Factor App, 2011)* <!-- k-implementation-selection-2 -->
- A fact held in two places comes to disagree with itself, so the default is held once, in the solution's specification. *(perspective; Don't repeat yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-implementation-selection-3 -->
- An error that passes silently is found later and farther from its cause, so a choice that names no known implementation is refused and nothing is served in its place. *(perspective; Peters, The Zen of Python (PEP 20), 2004)* <!-- k-implementation-selection-4 -->
- Those who depend on a solution use, by default, the implementation with the best result on its authoritative metric. *(assumption; Chosen by the author; principle 4 in the skill)* <!-- k-implementation-selection-5 -->

**Tags**: [{"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: A solution id; optionally an implementation name for one use (`using=`), for a scope of work (`override`), for an environment (`ESOI_SELECT_<SOLUTION_ID>`) or for a deployment (`[selection]` in the configuration). A name may carry parameters as a variant (`name@key=value`).

**Inputs**: A use of a solution, the context of that use, and the implementation selected in the solution's specification

**Outputs**: The implementation that serves the use, and the choice that led to it

**Effects**: Loads the chosen implementation when it is first used; writes nothing.

**Usage notes**: Declare the interface with `@solution` and each alternative with `@implementation`, then call the interface. `esoi select SOLUTION` shows which implementation serves now and which choice led to it. Let the solution's metric decide the default, and state any other choice in the narrowest context that needs it. See docs/how-to/declare-a-solutions-interface.md.

**Problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-selection-default-kept-twice](#prob-selection-default-kept-twice) (Decision and use diverge)
- [prob-swappable-needs-ceremony](../RECORDS.md#prob-swappable-needs-ceremony) (Replaceability deferred)

**Ideal ids**:
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Scaled impact)
  - **Limitations**: How many depend on a solution, and how much each gains, are outside the measurement, which observes whether each use is served as decided.
- [ideal-metric-chosen-defaults](../../optimization/RECORDS.md#ideal-metric-chosen-defaults) (Humble selection)
  - **Limitations**: Whether the default was in fact chosen by a metric is outside the measurement, which begins once a default is decided.
- [ideal-best-available-implementation](../../optimization/RECORDS.md#ideal-best-available-implementation) (Realized improvement)
  - **Limitations**: Whether the implementation decided for a context is the best available is outside the measurement.

**Metric ids**:
- [metric-resolution-correctness](#metric-resolution-correctness) (Selection fidelity)

**Interface name**: ImplementationSelecting

**Implementations**:
- [declarations](#implementation-selectiondeclarations) (Declarations in code)
- [select](#implementation-selectionselect) (Selection table)
- [entry-point-plugins](#implementation-selectionentry-point-plugins) (Installed plugins)
- [metric-per-context](#implementation-selectionmetric-per-context) (Selection by each context's results)

**Selected**: [declarations](#implementation-selectiondeclarations) (Declarations in code)

**Parent problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

**Parent ideal ids**:
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Scaled impact)

**Authoritative metric id**: [metric-resolution-correctness](#metric-resolution-correctness) (Selection fidelity)

**Delegates to**:
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [promote-the-winner](../../optimization/promote_the_winner/RECORDS.md#promote-the-winner) (Automatic promotion)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Governs metric ids.

## Implementations

### implementation-selection:declarations

<!-- esoi-base: solution_id=88d8e555 name=52aa6b2d description=3791e86b advantages=db722df2 disadvantages=72a41bbb artifacts=a37c8134 -->

**Solution id**: [implementation-selection](#implementation-selection) (Contextual selection)

**Name**: Declarations in code

**Description**: Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. One ordered set of layers resolves each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. The same implementation with other parameters is a named variant, chosen like any other. A system that must hold still pins the selections it runs with, sees with evidence what a newer selection would change, and moves when its owner chooses.

**Advantages**: Because alternatives are declared where they are defined, there is no separate list to keep in step with the code, and making a part replaceable costs one statement. Because the default is read from the solution's specification at the moment of use, a newly selected implementation serves every use without a change to anything that depends on it. Because each layer is explicit, any use can be explained: which implementation served it and which layer chose it.

**Disadvantages**: Whatever uses it depends on the library while running. Which implementation runs can't be known from reading the calling code alone; it has to be asked. It serves only what is written in Python, and reading the default at the moment of use requires the specifications, or a snapshot of them, to be shipped with the system.

**Artifacts**:
- [implementations/python/esoi/runtime/implementation_selection/interface.py::Declarations](interface.py)
- [implementations/python/esoi/runtime/implementation_selection/declare.py](declare.py) | the declarations, and the layers that resolve a use
- $ esoi select SOLUTION | shows which implementation serves now and which layer chose it
- $ esoi lock | pins the selections in use and shows what a newer selection would change
- [docs/how-to/](../../../../../docs/how-to) | how an interface and its alternatives are declared (declare-a-solutions-interface), and how a system holds still and moves on its own schedule (pin-selections-for-production)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### implementation-selection:entry-point-plugins

<!-- esoi-base: solution_id=88d8e555 name=d6ee4272 description=9022209c advantages=a945841c disadvantages=c645fc82 -->

**Solution id**: [implementation-selection](#implementation-selection) (Contextual selection)

**Name**: Installed plugins

**Description**: Each alternative announces itself through the packaging system when it is installed, and a use is served from whichever alternatives the environment holds, by name or by a default. Anyone can contribute an alternative as a separate package, with no change to the solution or to the other alternatives.

**Advantages**: Because an alternative is found by being installed, those outside the solution's owners can contribute one without touching what exists.

**Disadvantages**: What can be served depends on what happens to be installed, so one system can behave differently in two environments with no choice on file to explain why. The solution's specification can't list every alternative, so not all of them are compared on its metric before one is served.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### implementation-selection:select

<!-- esoi-base: solution_id=88d8e555 name=16eeca52 description=92ebdd47 advantages=c80c89a6 disadvantages=11d49fef artifacts=07d9be0b -->

**Solution id**: [implementation-selection](#implementation-selection) (Contextual selection)

**Name**: Selection table

**Description**: A table kept as plain data lists each solution's implementations and its default. A use passes the table the solution and, where it differs from the default, a name or a set of overrides, and receives the implementation, loaded only then. The table reads nothing from its surroundings: whatever calls it decides the choice and passes it in. An implementation can be added to the table while the system runs.

**Advantages**: Because the table is plain data that reads nothing from its surroundings, the same inputs always resolve to the same implementation, which makes it simple to test and to reason about. It needs none of the solution's specifications where the system runs.

**Disadvantages**: The table is a second list of the implementations and of the default, which has to be kept in step with the code and with what the solution's metric selected. It doesn't adapt to context by itself: each caller has to carry the choice to it.

**Artifacts**:
- [implementations/python/esoi/runtime/implementation_selection/select.py](select.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### implementation-selection:metric-per-context

<!-- esoi-base: solution_id=88d8e555 name=7500f06d description=958c3de7 advantages=0ee18099 disadvantages=3f2a5bd6 -->

**Solution id**: [implementation-selection](#implementation-selection) (Contextual selection)

**Name**: Selection by each context's results

**Description**: Each result of a solution's metric is kept with the context of the case that produced it, and a use is served the implementation whose results are best among cases of its own context. Where a context has too few results to tell implementations apart, the use is served the implementation that is best overall. No one names a choice for a context; the choice follows the evidence of that context.

**Advantages**: Because the choice for each context follows the metric, what is best for a situation is used there without anyone having to know it or state it.

**Disadvantages**: It needs results enough within each context to tell implementations apart, so a rare context is served the overall choice. Each use has to state its context, and two contexts can be served differently with only the results to explain why.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-resolution-correctness

<!-- esoi-base: name=1a518fc7 purpose=8effd82d record=296947ff limitations=9669b088 cascading_conditionals=3fb7318f solution_ids=88d8e555 command=38a0e364 parent_metric_ids=91b1ec72 run_policy_ids=a8083038 cascading_conditionals_instruction=22b2cb8e cascading_conditionals_pass=0a9be693 cascading_conditionals_when=4153a703 expiration=b9d36fbe -->

**Name**: Selection fidelity

**Purpose**: Ensures every use of a solution is served by the implementation decided for its context, and never silently by another.

**Record**: The share of uses that are served by the implementation decided for their context or, where none can be, are refused with the valid choices; over all uses evaluated.

**Limitations**: It confirms that what was decided is what served, not that the decision was good. A use that reaches an implementation without going through the solution's interface is not seen. A context that no case or observation covers is not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Constructed uses are resolved by the implementation at no cost: each kind of choice a context can make, the default, each unknown name, and every implementation a solution lists. An implementation that falls back silently must fail them.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and again when the implementation changes before a decision or a release depends on it.
- one-system [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: In one system in real operation, simulated where needed, an improved implementation is selected and one context names its own choice; every use is observed for which implementation served it, with the implementation and with the best available baseline way of choosing.
  - **Pass**: Every use is served as decided with no dependent changed, where the baseline requires a change.
  - **When**: After the cases pass.
- three-systems [sample=sample:3 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Three diverse systems in real operation, one of them built on another, each change every kind of choice at least once; every use is observed in the same way.
  - **Pass**: In all three, every use is served as decided or fails evidently.
  - **When**: After one system passes.
- operation [sample=sample:30 | real=yes | tier=final | by=either]
  - **Instruction**: The next thirty changes of selection that reach real operation, across every system known to use the implementation, are observed without stopping at a failure; every use served other than as decided is traced to its cause.
  - **When**: After three systems pass.

**Solution ids**:
- [implementation-selection](#implementation-selection) (Contextual selection)

**Command**: esoi run select_an_implementation --impl live_selector

**Parent metric ids**:
- [metric-contribution-reach](../../RECORDS.md#metric-contribution-reach) (Contribution reach)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the way a use is resolved changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
