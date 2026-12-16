# Specifications of implementation_selection

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's operation tools](../SPECS.md#runtime)

## Problems

### prob-selection-default-kept-twice

<!-- esoi-base: name=f7c96bb1 description=56eeb8db who_has_it=9b9ba71c significance=162dc1df impediment=8ca6a7d8 constraints=174ce5c6 workarounds=c39c9add solution_ids=88d8e555 ideal_ids=161e6357 -->

**Name**: Decision and use diverge

**Description**: The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

**Who has it**: Those who decide which implementation is best, and those who depend on the solution.

**Significance**: On one extreme, each place of use keeps its own copy of the decision, so a better implementation is selected while the earlier one keeps being used, and what runs is not what was measured; on the other extreme, every use is held to the one decision, and a context it doesn't suit is served poorly or departs from it unseen.

**Impediment**: A solution is used in other systems and at other times than where its implementations are compared, and each place that must know the decision tends to keep its own copy of it.

**Constraints**: Serve every use what was decided, wherever and whenever the solution is used. Make any intended difference from it explicit, with its reason. Make an unintended difference evident at once.

**Workarounds**: Repeating the decision in the configuration of each place it is used, comparing the copies, and announcing each change.

**Solution ids**:
- [implementation-selection](#implementation-selection) (Contextual selection)

**Ideal ids**:
- [ideal-metric-chosen-defaults](../../optimization/SPECS.md#ideal-metric-chosen-defaults) (Humble selection)

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids, Parent ideal ids.

## Solutions

### implementation-selection

<!-- esoi-base: name=c206ae29 description=853d1fec purpose=93bd9a69 approach=a1d9761a out_of_scope=bf8d7b54 measures_of_success=8371eaac milestones=576cfd87 knowledge=d562a1b3 tags=51a91ab8 parameters=c3856e56 inputs=088942ea outputs=7fcf888b effects=88c123fa usage_notes=ae0a011f application_question=de8a864b problem_ids=02919e31 ideal_ids=610210ab metric_ids=fb8b3202 interface_name=d3d8c0f3 implementations=452442cb selected=35e2c3de parent_problem_ids=6b2c3d7d parent_ideal_ids=31cf60cb authoritative_metric_id=fb8b3202 delegates_to=d5f90c94 change_driver=82edf9a2 ideal_ids_limitations=0cc8048c milestones_sentence=1e879837 -->

> Chosen now: [Declarations in code](#implementation-selectiondeclarations) (it is the one selected and it leads the metric, 32 of 32 cases).

**Name**: Contextual selection

**Description**: Those who depend on a solution benefit from its best implementation only when it is what they are served each time they use it. A use states the solution it needs and nothing of how the solution is carried out, so the implementation selected as best serves every use by default, and a newly selected one takes effect without any dependent changing. What is best can differ with the situation: a context may be served a different implementation than the default, the most specific context prevails, and each such difference is explicit and carries its reason, which is a result of the solution's metric for that context wherever one exists. Every use can then be explained by the choice that served it. The default is held in one place, the solution's own specification, so a difference between what is used and what was decided is either stated or evident at once.

**Purpose**: Serve every use of a solution with the implementation decided as best for its context.

**Approach**: Resolve each use of a solution to the most specific choice that applies to its context, default to the implementation the solution's metric selected, and refuse a choice that names no known implementation.

**Out of scope**: Deciding which implementation is best; this solution serves what was decided, whether by a metric or by an explicit choice for a context. It's also not a place for logic about alternatives: a use never branches on which implementation it receives.

**Measures of success**: The share of uses served by the implementation decided for their context, each explainable by the choice that served it, where every use that cannot be so served fails evidently; and the effort of making a part replaceable, relative to what changing all that depends on it would later cost.

**Milestones**:
- constructed-use-kind [met=2026-11-06]
  - **Sentence**: Every constructed use, of each kind of choice a context can make and of each unknown name, is served as decided or refused with the valid choices.
- system-real-operation
  - **Sentence**: In one system in real operation, a newly selected implementation serves every use with no dependent changed, and a context that names its own choice is served that choice, where the baseline, repeating the decision in the configuration of each place of use, requires dependents to change.
- across-three-diverse
  - **Sentence**: Across three diverse systems in real operation, one of them built on another, every kind of choice is changed at least once and every use is served as decided or fails evidently.
- through-thirty-consecutive
  - **Sentence**: Through thirty consecutive changes of selection in real operation, across every system known to use it, no use is found to have been served an implementation other than the one decided for its context.
- three-diverse-real
  - **Sentence**: In three diverse real systems, every choice that differs from the default carries a result of the solution's metric for its context, or is marked as not yet measured there.
- making-fixed-part
  - **Sentence**: Making a fixed part replaceable takes less effort, in each of three real systems, than changing all that depends on it would have cost, and a part with one implementation is explained correctly on first reading by those who depend on it.

**Knowledge**:
- What reaches a part only through a port can have the adapter behind that port replaced without the part changing, so a use names the solution and never an implementation. *(perspective; Ports and adapters: Cockburn, Hexagonal Architecture, 2005)* <!-- k-implementation-selection-1 -->
- Configuration kept apart from code lets one build serve every deployment, so a choice for a context is a setting of that context and never a change to code. *(perspective; Wiggins, The Twelve-Factor App, 2011)* <!-- k-implementation-selection-2 -->
- A fact held in two places comes to disagree with itself, so the default is held once, in the solution's specification. *(perspective; Don't repeat yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-implementation-selection-3 -->
- A failure made evident where it occurs is found sooner and nearer its cause than one that passes silently, so a choice that names no known implementation is refused and nothing is served in its place. *(perspective; Shore, Fail Fast, IEEE Software, 2004)* <!-- k-implementation-selection-4 -->
- Those who depend on a solution use, by default, the implementation with the best result on its authoritative metric. *(assumption; Chosen by the author; principle 4 in the skill)* <!-- k-implementation-selection-5 -->

**Tags**: [{"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: A solution; optionally a choice of implementation for a context, from the narrowest to the widest, with its reason. A choice may name an implementation together with settings for it. A caller may also state the tier of the solution's metric that is sufficient for switching to the best implementation.

**Inputs**: A use of a solution, the context of that use, and the implementation selected in the solution's specification

**Outputs**: The implementation that serves the use, and the choice that led to it

**Effects**: None beyond serving the use; nothing is written.

**Usage notes**: Let the solution's metric decide the default, and state any other choice in the narrowest context that needs it, with its reason.

**Application question**: In what uses of your solution do you want a particular implementation instead of the default, and why?

**Problem ids**:
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-selection-default-kept-twice](#prob-selection-default-kept-twice) (Decision and use diverge)
- [prob-swappable-needs-ceremony](../SPECS.md#prob-swappable-needs-ceremony) (Replaceability mistimed)

**Ideal ids**:
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled impact)
  - **Limitations**: How many depend on a solution and how much each gains are outside the measurement, which observes whether each use is served as decided; the effort of making a part replaceable is not yet measured and stands as a milestone.
- [ideal-metric-chosen-defaults](../../optimization/SPECS.md#ideal-metric-chosen-defaults) (Humble selection)
  - **Limitations**: Whether the default was in fact chosen by a metric is outside the measurement, which begins once a default is decided.
- [ideal-best-available-implementation](../../optimization/SPECS.md#ideal-best-available-implementation) (Realized improvement)
  - **Limitations**: Whether the implementation decided for a context is the best available is seen only where the choice carries a result of the solution's metric for that context.

**Metric ids**:
- [metric-resolution-correctness](#metric-resolution-correctness)

**Interface name**: ImplementationSelecting

**Implementations**:
- [declarations](#implementation-selectiondeclarations) (Declarations in code)
- [entry-point-plugins](#implementation-selectionentry-point-plugins) (Installed plugins)
- [metric-per-context](#implementation-selectionmetric-per-context) (Defaults per context)

**Selected**: [declarations](#implementation-selectiondeclarations) (Declarations in code)

**Parent problem ids**:
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)

**Parent ideal ids**:
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled impact)

**Authoritative metric id**: [metric-resolution-correctness](#metric-resolution-correctness)

**Delegates to**:
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)
- [promote-the-winner](../../optimization/promote_the_winner/SPECS.md#promote-the-winner) (Automatic promotion)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Governs metric ids.

### measure-resolution-correctness

<!-- esoi-base: name=1a518fc7 description=b57b74be purpose=8effd82d approach=256dd452 measures_of_success=2dc731d5 milestones=627dbffa limitations=3f94a829 application_question=679ae84d milestones_sentence=a2756666 -->

> No implementation is selected yet.

**Name**: Selection fidelity

**Description**: Carries out metric-resolution-correctness for implementation-selection.

**Purpose**: Ensures every use of a solution is served by the implementation decided for its context, and never silently by another.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-resolution-correctness is recorded for every implementation of implementation-selection.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-resolution-correctness is carried out and its result recorded.

**Limitations**: It confirms that what was decided is what served, not that the decision was good. A use that reaches an implementation without going through the solution's interface is not seen. A context that no case or observation covers is not seen. A choice for a context that has no reason, or has outlived its reason, counts as served as decided.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### implementation-selection:declarations

<!-- esoi-base: solution_id=88d8e555 name=52aa6b2d description=2b7fb588 advantages=70b3514f disadvantages=ff4d1b00 artifacts=285455be uses_solution_ids=9ef33d0f -->

**Solution id**: [implementation-selection](#implementation-selection) (Contextual selection)

**Name**: Declarations in code

**Description**: Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. The implementation is composed of two parts. A table of each solution's implementations by name, kept as plain data that the declarations fill, turns a name into its implementation and reads nothing from its surroundings. An ordered set of layers gives the table the name for each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read from Intent registry when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. A name may carry settings for its implementation, and the same implementation with other settings is then one more alternative, chosen like any other. A system that must hold still pins the selections it runs with, each pin keeping the result from Cascading comparison that justified it, and a newer selection waits until its owner moves the pin.

**Advantages**: Because alternatives are declared where they are defined, there is no separate list to keep in step with the code. Because the default is read from the solution's specification at the moment of use, a newly selected implementation serves every use without a change to anything that depends on it. Because each layer is explicit, any use can be explained: which implementation served it and which layer chose it. Because the table reads nothing from its surroundings, the same name always gives the same implementation, which keeps it simple to test.

**Disadvantages**: Reading the default at the moment of use requires the specifications, or a snapshot of them, to be shipped with the system. A pin holds a system still against improvements as well as against faults, until its owner moves it.

**Artifacts**:
- [implementations/python/esoi/runtime/implementation_selection/interface.py::Declarations](interface.py)
- [implementations/python/esoi/runtime/implementation_selection/declare.py](declare.py) | the declarations, and the layers that resolve a use
- [implementations/python/esoi/runtime/implementation_selection/select.py](select.py) | the table of implementations by name, which also serves alone where a caller passes it the choice
- $ esoi select SOLUTION | shows which implementation serves now and which layer chose it
- $ esoi lock | pins the selections in use and lists what has been selected since
- [docs/how-to/](../../../../../docs/how-to) | how an interface and its alternatives are declared (declare-a-solutions-interface), and how a system holds still and moves on its own schedule (pin-selections-for-production)
- $ esoi run select_an_implementation --impl live_selector | measures this implementation on its solution's metric

**Uses solution ids**:
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Intent registry)
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### implementation-selection:entry-point-plugins

<!-- esoi-base: solution_id=88d8e555 name=d6ee4272 description=fa087241 advantages=a945841c disadvantages=5015a06a -->

**Solution id**: [implementation-selection](#implementation-selection) (Contextual selection)

**Name**: Installed plugins

**Description**: Each alternative is a separate package that registers itself with the solution when it is installed, so anyone can contribute one with no change to the solution or to the other alternatives. A use is served the choice named for it or for its environment, and otherwise the default in the solution's specification; a name that isn't installed is refused with the names that are.

**Advantages**: Because an alternative is found by being installed, those outside the solution's owners can contribute one without touching what exists.

**Disadvantages**: What can be served depends on what happens to be installed, so one system can behave differently in two environments with no stated choice to explain the difference, and a default that isn't installed can't serve. The solution's specification can't list every alternative, so not all of them are compared on its metric before one is served.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### implementation-selection:metric-per-context

<!-- esoi-base: solution_id=88d8e555 name=078d4ace description=7f370eff advantages=3ab141ec disadvantages=4a0de4d5 -->

**Solution id**: [implementation-selection](#implementation-selection) (Contextual selection)

**Name**: Defaults per context

**Description**: The solution's specification holds, beside its default, the implementation that its metric determines best for each context the metric's cases tell apart, and lists the alternatives. Each use states its context, in the words the specification uses for contexts, and is served the implementation determined for that context, or the default where the context has none; a name the specification doesn't list is refused with the valid names. No choice is a setting kept by those who use the solution: every difference between contexts is decided by the metric and held where the default is held.

**Advantages**: Because every choice for a context is held with the solution's default, no dependent keeps a choice that can outlive its reason, and what is decided for a situation serves there without anyone who uses the solution having to know it.

**Disadvantages**: A context the metric's cases never distinguished can't be given its own choice, so an unusual situation is served the default until cases exist for it. Each use has to state its context in terms the specification knows. A choice can't be tried in one place before it is decided for every use of that context.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-resolution-correctness

<!-- esoi-base: record=296947ff cascading_conditionals=3fb7318f solution_ids=88d8e555 measuring_solution_ids=fe88b50f command=38a0e364 parent_metric_ids=91b1ec72 run_policy_ids=a8083038 cascading_conditionals_instruction=97f60105 cascading_conditionals_pass=a3d0eb5b cascading_conditionals_when=4153a703 expiration=b9d36fbe -->

**Record**: The share of uses that are served by the implementation decided for their context or, where none can be, are refused with the valid choices; over all uses evaluated.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would ensure that every use of a solution is served by the implementation decided for its context, and never silently by another, and how likely it would resolve each problem and bring about each ideal connected to Contextual selection. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Constructed uses are resolved by the implementation at no cost: each kind of choice a context can make, the default, each unknown name, and every implementation a solution lists. An implementation that falls back silently must fail them.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and again when the implementation changes before a decision or a release depends on it.
- one-system [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: In one system in real operation, or in a simulated one where none is available, an improved implementation is selected and one context names its own choice; every use is observed for which implementation served it, once with the rated implementation and once with the baseline, which is repeating the decision in the configuration of each place of use.
  - **Pass**: Every use is served as decided, and the value is above the baseline's.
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

**Measuring solution ids**:
- [measure-resolution-correctness](#measure-resolution-correctness) (Selection fidelity)

**Command**: esoi run select_an_implementation --impl live_selector

**Parent metric ids**:
- [metric-contribution-reach](../../SPECS.md#metric-contribution-reach)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the way a use is resolved changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
