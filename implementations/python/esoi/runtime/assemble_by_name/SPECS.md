# Specifications of assemble_by_name

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Runtime](../SPECS.md#runtime)

## Solutions

### assemble-by-name

<!-- esoi-base: name=9d9bd01f approach=c14e9fc7 purpose=52e1b46f description=69e9d8bc out_of_scope=149c33d2 measures_of_success=24c82c5c milestones=c51aa893 knowledge=5a8802e6 tags=4999fd2f parameters=9f3b00cc inputs=3b535ec1 outputs=4279e5f5 effects=dead5dee usage_notes=816e8a45 application_question=c22b26f6 problem_ids=40b1b61d ideal_ids=73d04e33 metric_ids=089bbfe0 interface_name=a04c6ad1 implementations=5fa2ead3 selected=1ca89e86 parent_problem_ids=6b2c3d7d parent_ideal_ids=31cf60cb authoritative_metric_id=089bbfe0 ideal_ids_limitations=6d1f171f milestones_sentence=9545e247 -->

> Chosen now: [Dependency-Ordered Assembler](#assemble-by-nameassembler) (it is the one selected and the metric determines it best, 43 of 43 cases).

**Name:** Assemble systems by interface

**Approach:** Declare each need as a solution's interface, fill every need with the implementation chosen for the context in the order the needs require, and refuse to start when a need or a requirement of the environment cannot be met.

**Purpose:** Compose any system from parts that depend only on each other's interfaces.

**Description:** A system refines itself as its parts improve only when each part depends on what the others are for, and not on how they are carried out. An implementation states what it needs as other solutions' interfaces, never as particular implementations, and the system is assembled by giving each need the implementation chosen for the context, in the order the needs require. Every dependency is thereby a place where an improvement can enter without the dependent changing, and because each need is stated, a system knows what it depends on as soon as the dependency forms, and each solution's specification can show what depends on it. A need that nothing can meet, a circle of needs, or a requirement the environment doesn't satisfy (something a part needs installed or present where it runs) is evident before anything runs, with the chain that led to it. Only an implementation that a solution's specification names can become part of the system. A system built on another inherits its choices and states only where it differs and why. Any solution or intent, at any level, is reached in the same way, through its interface.

**Out of scope:** Choosing which implementation fills a need; this solution builds from choices made elsewhere. It's also not assurance that a part behaves as its interface promises, only that every need is met by a part chosen for it.

**Measures of success:** The share of assemblies in which every stated need is met through an interface, or the start is refused with what cannot be met before anything runs; and the share of dependencies that the solution depended on can see without a list kept by hand.

**Milestones:**
- constructed-system-either [met=2026-10-30]
  - **Sentence:** Every constructed system is either built with all needs met through interfaces or refused before anything runs.
- real-system-assembled
  - **Sentence:** One real system, assembled end to end in the environment it runs in, does what it is for with every stated need met through an interface, where the baseline, parts connected directly to particular implementations, leaves a dependent to change when an implementation is replaced.
- across-three-diverse
  - **Sentence:** Across three diverse real systems, one of them built on another, every replaced implementation, added or removed need, and unmet requirement of the environment either leaves the system sound with no dependent changed or is refused before anything runs.
- through-thirty-consecutive
  - **Sentence:** Through thirty consecutive changes to systems in real operation, across every system known to be assembled this way, no failure is traced to a dependency that was unmet, circular or unverified at start.
- three-diverse-real
  - **Sentence:** In three diverse real systems, each solution's specification shows every part that depends on it, kept true from the needs the parts state, with no list kept by hand.

**Knowledge:**
- A part that is given what it needs, and does not construct it, can be given something better without changing. *(theory; Fowler, Inversion of Control Containers and the Dependency Injection Pattern, 2004)* <!-- k-assemble-by-name-1 -->
- Needs that form no circle can always be built in an order that satisfies every one, and a circle can be found before anything is built. *(theory; Kahn, Topological Sorting of Large Networks, 1962)* <!-- k-assemble-by-name-2 -->
- A failure at start costs less than the same failure on the first use that reaches it, so an unmet need refuses the start. *(perspective; Shore, Fail Fast, IEEE Software, 2004)* <!-- k-assemble-by-name-3 -->
- A name taken from configuration is data, while a path to code taken from configuration runs whatever it points to, so only names a specification lists are accepted. *(perspective; docs/explanation/cross-dependency-by-name.md)* <!-- k-assemble-by-name-4 -->
- A system built on another stays current with it when it holds only the choices that differ, each with its reason. *(perspective; docs/explanation/override-only-what-differs.md)* <!-- k-assemble-by-name-5 -->
- Implementations are expected to build through connecting solution interfaces, where such solutions are available. *(assumption; Chosen by the author; principle 2 in the skill)* <!-- k-assemble-by-name-6 -->
- When several uses need the same behaviour, they run one shared code path, so any improvement made to it applies everywhere it is used. *(lesson; person:the author, 2026-11-24 (said once))* <!-- k-assemble-by-name-7 -->

**Tags:** [{"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "dependency", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** base_system (Optionally: the system this one builds on, whose choices it inherits), pinned_selection (Optionally: a pinned selection), part_settings (Optionally: the settings each part is built with)

**Inputs:** solutions (The solutions a system is for), declared_needs (The needs each implementation declares), context_choices (The choices that apply to the context)

**Outputs:** assembled_system (The assembled system: each solution's part with its needs met, the implementation chosen for it and the reason, unchangeable once built)

**Effects:** refuses_start (Refuses the start, with the chain that led to it, on a circle of needs, a need nothing meets, or a requirement of the environment that is not met), otherwise_unchanged (Otherwise changes nothing)

**Usage notes:** Assemble once, at start, and reach every solution through its interface from then on. Verify what the parts in use require of the environment before the system is deployed.

**Application question:** What should your system do, and what existing system, if any, does it build on?

**Problem ids:**
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-swappable-needs-ceremony](../SPECS.md#prob-swappable-needs-ceremony) (Replaceability mistimed)
- [prob-dependents-unaware-of-change](../../SPECS.md#prob-dependents-unaware-of-change) (Unseen dependencies)

**Ideal ids:**
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled value)
  - **Limitations:** Whether dependents then benefit from an improvement, and the effort of stating each need as an interface, are outside the measurement, which observes that each dependency is met through an interface.
- [ideal-sound-integration](../consumer_check/SPECS.md#ideal-sound-integration) (Sound dependence)
  - **Limitations:** Only that each dependency is known and met at start is within the measurement; whether what is depended on is proven for the system that depends on it is not.

**Metric ids:**
- [metric-assemble-by-name](#metric-for-assemble-systems-by-interface)

**Interface name:** AssemblingByName

**Implementations:**
- [assembler](#assemble-by-nameassembler) (Dependency-Ordered Assembler)
- [injection-container](#assemble-by-nameinjection-container) (Established Dependency Container)

**Selected:** [assembler](#assemble-by-nameassembler) (Dependency-Ordered Assembler)

**Parent problem ids:**
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)

**Parent ideal ids:**
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled value)

**Authoritative metric id:** [metric-assemble-by-name](#metric-for-assemble-systems-by-interface)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Governs metric ids.

## Implementations

### assemble-by-name:assembler

<!-- esoi-base: name=8566815e description=06365127 advantages=ae4baec4 disadvantages=2f985664 artifacts=92f575ba solution_id=ebae0942 uses_solution_ids=80c4f2f2 -->

**Name:** Dependency-Ordered Assembler

**Description:** Each interface is declared once with the solution it stands for, and an implementation states a need by declaring that what it is given is of that interface. One assembler for each system reads the needs from the code and the defaults from the solutions' specifications in Intent registry, obtains the part for each need from Contextual selection, and builds the parts in the order their needs require, handing each its needs. The context it gives Contextual selection is only what the system states at start: its own choices, a pinned selection, and an environment's choice only where the system passes that environment on, so nothing outside what it was given can change what is assembled. It accepts only names the solution's specification lists and loads only code those specifications name from inside the system. A system built on another names it and holds only the choices that differ, each with a reason from its own specifications. What each chosen implementation requires of its environment is declared beside it and, as a step of assembling, is verified or installed on request for exactly the parts in use. A need can be marked to be built when it is first used and not at start. Any solution or intent is reached through its interface.

**Advantages:** Because needs are read from what the code already states, the dependencies between solutions are known without a second list, and the specifications can be kept true to them. Because every need is resolved before anything is built, a circle or an unmet need is refused at start with the chain that led to it. Because only names the specifications list are accepted, nothing a specification doesn't list can be made part of the system through configuration. Because a system built on another holds only its differences, it receives the other's improvements by default.

**Disadvantages:** A choice set in the environment applies only where the system passes that environment on, which surprises those who expect such a setting to apply by itself. A need built on first use moves its failure from start to that first use. It serves only what is written in Python, and the specifications, or a snapshot of them, have to be shipped with the system.

**Artifacts:**
- [implementations/python/esoi/runtime/assemble_by_name/interface.py::AssemblerByName](interface.py)
- [implementations/python/esoi/runtime/assemble_by_name/assemble.py](assemble.py) | the assembler: needs read from the code, parts built in order
- $ esoi requirements --check | verifies what the parts in use need from their environment
- $ esoi install | installs only what the parts in use need
- [docs/how-to/](../../../../../docs/how-to) | how a system assembles its parts (assemble-by-name), holds only its differences from the system it builds on (hierarchical-defaults), and declares what a part needs from its environment (declare-environment-needs)
- $ esoi run assemble_by_name --impl live_assembler | measures this implementation on its solution's metric

**Solution id:** [assemble-by-name](#assemble-by-name) (Assemble systems by interface)

**Uses solution ids:**
- [implementation-selection](../implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### assemble-by-name:injection-container

<!-- esoi-base: name=8fbb5787 description=5a1ef923 advantages=39950e91 disadvantages=16b1fc59 solution_id=ebae0942 -->

**Name:** Established Dependency Container

**Description:** An established, widely used container is given the parts and connects each to what it needs, each need standing for a solution's interface. Which implementation fills a need is given to the container at start, from the choices made for the context, and the container is asked to build every part then, in the order the needs require, so a circle of needs or a need nothing meets refuses the start. A check that runs before the container verifies that everything given to it names an implementation a solution's specification lists, and that what each part requires of its environment is met.

**Advantages:** Because such containers are mature and widely known, those who join a system already understand how its parts are connected, and what they already provide comes ready, such as building a part once for the whole system or anew for each piece of work.

**Disadvantages:** Because the container knows needs by their kind and not by their solution, what is given to it states a second time what the specifications already decide, and stays true to them only through the check that runs before it. The check and the container are two things to keep in step, where one assembler would be one.

**Solution id:** [assemble-by-name](#assemble-by-name) (Assemble systems by interface)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Assemble systems by interface

<!-- esoi-base: purpose=2a57940e cascading_conditionals=3fb7318f expiration=fc959ce1 solution_ids=ebae0942 measuring_solution_ids=554efb0d parameters=98a40af9 command=fbe7e356 parent_metric_ids=91b1ec72 run_policy_ids=a8083038 cascading_conditionals_instruction=40ff947c cascading_conditionals_pass=10863706 cascading_conditionals_when=4153a703 -->

**Metric id:** metric-assemble-by-name · **Measures:** [assemble-by-name](#assemble-by-name)

> **Formula:** The share of assemblies that either build every part with its needs met through interfaces or are refused before anything runs, naming what cannot be met; over all assemblies evaluated.

**Formula:**

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of assemblies that either build every part with its needs met through interfaces or are refused before anything runs, naming what cannot be met; over all assemblies evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would ensure that a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet, and how likely it would resolve each problem and bring about each ideal connected to Assembly by interface. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Constructed systems are assembled by the implementation at no cost: sound ones, the examples its documentation gives, and ones built to fail, with a circle of needs, a need nothing meets, a name crafted to load what no specification lists, a part that takes the name of one already declared, or several assemblies at the same time. Each of these must be refused before anything runs, except that assemblies made at the same time must each be built with none receiving another's parts. An implementation that builds without verifying fails them.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and again when the implementation changes before a decision or a release depends on it.
- one-system [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real system is assembled end to end by the implementation in the environment it runs in and is used for its purpose; an implementation in it is then replaced, once as assembled by the rated implementation and once in the baseline, in which parts are connected directly to particular implementations.
  - **Pass:** The system does what it is for with every stated need met through an interface, and the replacement changes no dependent, where the baseline requires one to change.
  - **When:** After the cases pass.
- three-systems [sample=sample:3 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Three diverse real systems, one of them built on another and inheriting its choices, are assembled and then changed in each way a system changes: an implementation replaced, a need added, a need removed, a requirement of the environment left unmet.
  - **Pass:** Every change either leaves the system sound with no dependent changed or is refused before anything runs.
  - **When:** After one system passes.
- operation [sample=sample:30 | real=yes | tier=final | by=either]
  - **Instruction:** The next thirty changes that reach real operation, across every system known to be assembled by the implementation, are observed without stopping at a failure; each failure is traced to whether a dependency caused it.
  - **When:** After three systems pass.

**Expiration:** Results expire when the way needs are declared, filled or verified changes; a tier's result otherwise stands.

**Solution ids:**
- [assemble-by-name](#assemble-by-name) (Assemble systems by interface)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: assemblies of parts, each part declaring the needs it has, some with a need that cannot be met. Pass rule: an assembly passes when it builds every part with its needs met through interfaces, or is refused before anything runs with the unmet need named. Ensures: Ensures a system is composed only of parts that meet each other's needs through interfaces, and never starts with a need unmet. Limits: A need that a part uses without declaring is not seen, so a dependency that bypasses an interface is found only by reading the part. Whether a dependency is known to the solution depended on is not yet measured. Whether the implementation that fills a need behaves as its interface promises is outside the measurement. Constructed systems hold the hazards their authors thought of, so one nobody imagined is not seen until a real system meets it.

**Command:** esoi run assemble_by_name --impl live_assembler

**Parent metric ids:**
- [metric-contribution-reach](../../SPECS.md#metric-for-operate-esoi)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
