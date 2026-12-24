# Specifications of implementation_selection

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Runtime](../SPECS.md#runtime)

## Problems

### prob-selection-default-kept-twice

<!-- esoi-base: name=f7c96bb1 description=56eeb8db who_has_it=9b9ba71c significance=162dc1df impediment=8ca6a7d8 constraints=174ce5c6 workarounds=c39c9add solution_ids=88d8e555 ideal_ids=161e6357 -->

**Name:** Decision and use diverge

**Description:** The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

**Who has it:** Those who decide which implementation is best, and those who depend on the solution.

**Significance:** On one extreme, each place of use keeps its own copy of the decision, so a better implementation is selected while the earlier one keeps being used, and what runs is not what was measured; on the other extreme, every use is held to the one decision, and a context it doesn't suit is served poorly or departs from it unseen.

**Impediment:** A solution is used in other systems and at other times than where its implementations are compared, and each place that must know the decision tends to keep its own copy of it.

**Constraints:** Serve every use what was decided, wherever and whenever the solution is used. Make any intended difference from it explicit, with its reason. Make an unintended difference evident at once.

**Workarounds:** Repeating the decision in the configuration of each place it is used, comparing the copies, and announcing each change.

**Solution ids:**
- [implementation-selection](#implementation-selection) (Select implementations by context)

**Ideal ids:**
- [ideal-metric-chosen-defaults](../../optimization/SPECS.md#ideal-metric-chosen-defaults) (Humble selection)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Solutions

### implementation-selection

<!-- esoi-base: name=a80f0c01 approach=a1d9761a purpose=93bd9a69 description=853d1fec out_of_scope=bf8d7b54 measures_of_success=8371eaac milestones=576cfd87 knowledge=d562a1b3 tags=51a91ab8 parameters=3cfb2468 inputs=8fc88bf3 outputs=cb249815 effects=97e07308 usage_notes=ae0a011f application_question=de8a864b problem_ids=02919e31 ideal_ids=610210ab metric_ids=ce3ca848 interface_name=a739c209 implementations=452442cb selected=35e2c3de parent_problem_ids=6b2c3d7d parent_ideal_ids=31cf60cb authoritative_metric_id=fb8b3202 ideal_ids_limitations=0cc8048c milestones_sentence=1e879837 -->

> Chosen now: [Declarations in Code](#implementation-selectiondeclarations) (it is the one selected and it leads the metric, 32 of 32 cases).

**Name:** Select implementations by context

**Approach:** Resolve each use of a solution to the most specific choice that applies to its context, default to the implementation the solution's metric selected, and refuse a choice that names no known implementation.

**Purpose:** Serve every use of a solution with the implementation decided as best for its context.

**Description:** Those who depend on a solution benefit from its best implementation only when it is what they are served each time they use it. A use states the solution it needs and nothing of how the solution is carried out, so the implementation selected as best serves every use by default, and a newly selected one takes effect without any dependent changing. What is best can differ with the situation: a context may be served a different implementation than the default, the most specific context prevails, and each such difference is explicit and carries its reason, which is a result of the solution's metric for that context wherever one exists. Every use can then be explained by the choice that served it. The default is held in one place, the solution's own specification, so a difference between what is used and what was decided is either stated or evident at once.

**Out of scope:** Deciding which implementation is best; this solution serves what was decided, whether by a metric or by an explicit choice for a context. It's also not a place for logic about alternatives: a use never branches on which implementation it receives.

**Measures of success:** The share of uses served by the implementation decided for their context, each explainable by the choice that served it, where every use that cannot be so served fails evidently; and the effort of making a part replaceable, relative to what changing all that depends on it would later cost.

**Milestones:**
- constructed-use-kind [met=2026-11-06]
  - **Sentence:** Every constructed use, of each kind of choice a context can make and of each unknown name, is served as decided or refused with the valid choices.
- system-real-operation
  - **Sentence:** In one system in real operation, a newly selected implementation serves every use with no dependent changed, and a context that names its own choice is served that choice, where the baseline, repeating the decision in the configuration of each place of use, requires dependents to change.
- across-three-diverse
  - **Sentence:** Across three diverse systems in real operation, one of them built on another, every kind of choice is changed at least once and every use is served as decided or fails evidently.
- through-thirty-consecutive
  - **Sentence:** Through thirty consecutive changes of selection in real operation, across every system known to use it, no use is found to have been served an implementation other than the one decided for its context.
- three-diverse-real
  - **Sentence:** In three diverse real systems, every choice that differs from the default carries a result of the solution's metric for its context, or is marked as not yet measured there.
- making-fixed-part
  - **Sentence:** Making a fixed part replaceable takes less effort, in each of three real systems, than changing all that depends on it would have cost, and a part with one implementation is explained correctly on first reading by those who depend on it.

**Knowledge:**
- What reaches a part only through a port can have the adapter behind that port replaced without the part changing, so a use names the solution and never an implementation. *(perspective; Ports and adapters: Cockburn, Hexagonal Architecture, 2005)* <!-- k-implementation-selection-1 -->
- Configuration kept apart from code lets one build serve every deployment, so a choice for a context is a setting of that context and never a change to code. *(perspective; Wiggins, The Twelve-Factor App, 2011)* <!-- k-implementation-selection-2 -->
- A fact held in two places comes to disagree with itself, so the default is held once, in the solution's specification. *(perspective; Don't repeat yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-implementation-selection-3 -->
- A failure made evident where it occurs is found sooner and nearer its cause than one that passes silently, so a choice that names no known implementation is refused and nothing is served in its place. *(perspective; Shore, Fail Fast, IEEE Software, 2004)* <!-- k-implementation-selection-4 -->
- Those who depend on a solution use, by default, the implementation with the best result on its authoritative metric. *(assumption; Chosen by the author; principle 4 in the skill)* <!-- k-implementation-selection-5 -->

**Tags:** [{"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** solution (A solution), context_choice (Optionally a choice of implementation for a context, from the narrowest to the widest, with its reason. A choice may name an implementation together with settings for it), sufficient_tier (A caller may also state the tier of the solution's metric that is sufficient for switching to the best implementation)

**Inputs:** use (A use of a solution), use_context (The context of that use), selected_implementation (The implementation selected in the solution's specification)

**Outputs:** serving_implementation (The implementation that serves the use), leading_choice (The choice that led to it)

**Effects:** writes_nothing (None beyond serving the use; nothing is written)

**Usage notes:** Let the solution's metric decide the default, and state any other choice in the narrowest context that needs it, with its reason.

**Application question:** In what uses of your solution do you want a particular implementation instead of the default, and why?

**Problem ids:**
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-selection-default-kept-twice](#prob-selection-default-kept-twice) (Decision and use diverge)
- [prob-swappable-needs-ceremony](../SPECS.md#prob-swappable-needs-ceremony) (Replaceability mistimed)

**Ideal ids:**
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled value)
  - **Limitations:** How many depend on a solution and how much each gains are outside the measurement, which observes whether each use is served as decided; the effort of making a part replaceable is not yet measured and stands as a milestone.
- [ideal-metric-chosen-defaults](../../optimization/SPECS.md#ideal-metric-chosen-defaults) (Humble selection)
  - **Limitations:** Whether the default was in fact chosen by a metric is outside the measurement, which begins once a default is decided.
- [ideal-best-available-implementation](../../optimization/SPECS.md#ideal-best-available-implementation) (Realized improvement)
  - **Limitations:** Whether the implementation decided for a context is the best available is seen only where the choice carries a result of the solution's metric for that context.

**Metric ids:**
- [metric-resolution-correctness](#metric-for-select-implementations-by-context-resolution-correctness)
- [metric-cost-of-running](#metric-for-select-implementations-by-context-cost-of-running)

**Interface name:** choose_implementation

**Implementations:**
- [declarations](#implementation-selectiondeclarations) (Declarations in Code)
- [entry-point-plugins](#implementation-selectionentry-point-plugins) (Installed Plugins)
- [metric-per-context](#implementation-selectionmetric-per-context) (Defaults per Context)

**Selected:** [declarations](#implementation-selectiondeclarations) (Declarations in Code)

**Parent problem ids:**
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)

**Parent ideal ids:**
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled value)

**Authoritative metric id:** [metric-resolution-correctness](#metric-for-select-implementations-by-context-resolution-correctness)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Specializes, Governs metric ids.

## Implementations

### implementation-selection:declarations

<!-- esoi-base: name=34a62cca description=2b7fb588 advantages=70b3514f disadvantages=ff4d1b00 artifacts=70e17f07 solution_id=88d8e555 uses_solution_ids=1db314c7 -->

**Name:** Declarations in Code

**Description:** Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. The implementation is composed of two parts. A table of each solution's implementations by name, kept as plain data that the declarations fill, turns a name into its implementation and reads nothing from its surroundings. An ordered set of layers gives the table the name for each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read from Intent registry when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. A name may carry settings for its implementation, and the same implementation with other settings is then one more alternative, chosen like any other. A system that must hold still pins the selections it runs with, each pin keeping the result from Cascading comparison that justified it, and a newer selection waits until its owner moves the pin.

**Advantages:** Because alternatives are declared where they are defined, there is no separate list to keep in step with the code. Because the default is read from the solution's specification at the moment of use, a newly selected implementation serves every use without a change to anything that depends on it. Because each layer is explicit, any use can be explained: which implementation served it and which layer chose it. Because the table reads nothing from its surroundings, the same name always gives the same implementation, which keeps it simple to test.

**Disadvantages:** Reading the default at the moment of use requires the specifications, or a snapshot of them, to be shipped with the system. A pin holds a system still against improvements as well as against faults, until its owner moves it.

**Artifacts:**
- [implementations/python/esoi/runtime/implementation_selection/interface.py::declarations](interface.py)
- [implementations/python/esoi/runtime/implementation_selection/declare.py](declare.py) | the declarations, and the layers that resolve a use
- [implementations/python/esoi/runtime/implementation_selection/select.py](select.py) | the table of implementations by name, which also serves alone where a caller passes it the choice
- $ esoi select SOLUTION | shows which implementation serves now and which layer chose it
- $ esoi lock | pins the selections in use and lists what has been selected since
- [docs/how-to/](../../../../../docs/how-to) | how an interface and its alternatives are declared (declare-a-solutions-interface), and how a system holds still and moves on its own schedule (pin-selections-for-production)
- $ esoi run select_an_implementation --impl live_selector | measures this implementation on its solution's metric

**Solution id:** [implementation-selection](#implementation-selection) (Select implementations by context)

**Uses solution ids:**
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### implementation-selection:entry-point-plugins

<!-- esoi-base: name=15c82606 description=fa087241 advantages=a945841c disadvantages=5015a06a solution_id=88d8e555 -->

**Name:** Installed Plugins

**Description:** Each alternative is a separate package that registers itself with the solution when it is installed, so anyone can contribute one with no change to the solution or to the other alternatives. A use is served the choice named for it or for its environment, and otherwise the default in the solution's specification; a name that isn't installed is refused with the names that are.

**Advantages:** Because an alternative is found by being installed, those outside the solution's owners can contribute one without touching what exists.

**Disadvantages:** What can be served depends on what happens to be installed, so one system can behave differently in two environments with no stated choice to explain the difference, and a default that isn't installed can't serve. The solution's specification can't list every alternative, so not all of them are compared on its metric before one is served.

**Solution id:** [implementation-selection](#implementation-selection) (Select implementations by context)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### implementation-selection:metric-per-context

<!-- esoi-base: name=9628888d description=7f370eff advantages=3ab141ec disadvantages=4a0de4d5 solution_id=88d8e555 -->

**Name:** Defaults per Context

**Description:** The solution's specification holds, beside its default, the implementation that its metric determines best for each context the metric's cases tell apart, and lists the alternatives. Each use states its context, in the words the specification uses for contexts, and is served the implementation determined for that context, or the default where the context has none; a name the specification doesn't list is refused with the valid names. No choice is a setting kept by those who use the solution: every difference between contexts is decided by the metric and held where the default is held.

**Advantages:** Because every choice for a context is held with the solution's default, no dependent keeps a choice that can outlive its reason, and what is decided for a situation serves there without anyone who uses the solution having to know it.

**Disadvantages:** A context the metric's cases never distinguished can't be given its own choice, so an unusual situation is served the default until cases exist for it. Each use has to state its context in terms the specification knows. A choice can't be tried in one place before it is decided for every use of that context.

**Solution id:** [implementation-selection](#implementation-selection) (Select implementations by context)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Select implementations by context (resolution-correctness)

<!-- esoi-base: purpose=296947ff cascading_conditionals=3fb7318f formula=0099c5fa expiration=b9d36fbe solution_ids=88d8e555 measuring_solution_ids=554efb0d parameters=86f05a58 command=38a0e364 parent_metric_ids=91b1ec72 run_policy_ids=a8083038 cascading_conditionals_instruction=97f60105 cascading_conditionals_pass=a3d0eb5b cascading_conditionals_when=4153a703 -->

**Metric id:** metric-resolution-correctness · **Measures:** [implementation-selection](#implementation-selection)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of uses that are served by the implementation decided for their context or, where none can be, are refused with the valid choices; over all uses evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would ensure that every use of a solution is served by the implementation decided for its context, and never silently by another, and how likely it would resolve each problem and bring about each ideal connected to Contextual selection. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Constructed uses are resolved by the implementation at no cost: each kind of choice a context can make, the default, each unknown name, and every implementation a solution lists. An implementation that falls back silently must fail them.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and again when the implementation changes before a decision or a release depends on it.
- one-system [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** In one system in real operation, or in a simulated one where none is available, an improved implementation is selected and one context names its own choice; every use is observed for which implementation served it, once with the rated implementation and once with the baseline, which is repeating the decision in the configuration of each place of use.
  - **Pass:** Every use is served as decided, and the value is above the baseline's.
  - **When:** After the cases pass.
- three-systems [sample=sample:3 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Three diverse systems in real operation, one of them built on another, each change every kind of choice at least once; every use is observed in the same way.
  - **Pass:** In all three, every use is served as decided or fails evidently.
  - **When:** After one system passes.
- operation [sample=sample:30 | real=yes | tier=final | by=either]
  - **Instruction:** The next thirty changes of selection that reach real operation, across every system known to use the implementation, are observed without stopping at a failure; every use served other than as decided is traced to its cause.
  - **When:** After three systems pass.

**Expiration:** Results expire when the way a use is resolved changes; a tier's result otherwise stands.

**Solution ids:**
- [implementation-selection](#implementation-selection) (Select implementations by context)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: uses of a solution in different contexts, each with the implementation decided for its context, and some contexts for which none can be. Pass rule: a use passes when it is served by the implementation decided for its context or, where none can be, is refused with the valid choices. Ensures: Ensures every use of a solution is served by the implementation decided for its context, and never silently by another. Limits: It confirms that what was decided is what served, not that the decision was good. A use that reaches an implementation without going through the solution's interface is not seen. A context that no case or observation covers is not seen. A choice for a context that has no reason, or has outlived its reason, counts as served as decided.

**Command:** esoi run select_an_implementation --impl live_selector

**Parent metric ids:**
- [metric-contribution-reach](../../SPECS.md#metric-for-operate-esoi)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.

### Metric for Select implementations by context (cost-of-running)

<!-- esoi-base: purpose=cd8ef715 cascading_conditionals=844fd386 formula=0099c5fa expiration=bfac7cb1 solution_ids=88d8e555 measuring_solution_ids=554efb0d parameters=c0d87d06 command=6bfed96f run_policy_ids=a8083038 cascading_conditionals_instruction=bae5a79e cascading_conditionals_pass=3986d135 cascading_conditionals_when=64220d54 -->

**Metric id:** metric-cost-of-running · **Measures:** [implementation-selection](#implementation-selection)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** What running a program as solutions adds to running the same program without ESOI, in time for each call, for the whole program and for its start.

**Cascading conditionals:**
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The program is timed in both forms in a process of its own, each time several times, and the shortest time of each is compared.
  - **Pass:** All pass.
  - **When:** When the way a call finds its implementation changes.
- one-program [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** A real program is timed before and after its functions are made solutions.
  - **Pass:** It takes at most a few percent longer.
  - **When:** After the cases pass.

**Expiration:** Results expire when the way a call finds its implementation changes; a tier's result otherwise stands.

**Solution ids:**
- [implementation-selection](#implementation-selection) (Select implementations by context)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: one program, written as plain functions and as solutions, with functions that do no work, a tenth of a millisecond and a millisecond, called directly and inside an assembled system. Pass rule: the answers are the same, a call adds less than its ceiling, and a program whose functions do real work takes at most a few percent longer. Ensures: Ensures that a part can be made replaceable without its users paying for it in speed. Limits: It times one process on one computer; memory, and what is saved by outputs that are reused, are outside it.

**Command:** esoi run run_with_and_without_esoi --impl settled_choice

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent metric ids.
