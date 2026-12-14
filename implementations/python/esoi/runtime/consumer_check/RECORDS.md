# Records of consumer_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's runtime tools](../RECORDS.md#runtime)

## Problems

### prob-embedding-soundness-unknown

<!-- esoi-base: name=fa877d48 description=355dc53f who_has_it=4f6d64d7 significance=ccee0130 impediment=39993cbb constraints=d4ba306b workarounds=8a6f1df4 solution_ids=fa09114c ideal_ids=9baa4450 parent_problem_ids=c96d5a96 -->

**Name**: Dependence unverified

**Description**: A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.

**Who has it**: Those who own a system built on solutions they don't own, and those who rely on that system.

**Significance**: On one extreme, the dependent system stays on what it first adopted, and the improvements made since don't reach those who rely on it; on the other extreme, it follows every change and is broken by one that didn't fit it. In both, the quality of the solutions it builds on is lost at the point where people meet them.

**Impediment**: The two systems have different owners and change at different rates, and much of the dependent system is private to it, so neither owner sees the whole connection.

**Constraints**: Verify the dependence from the dependent system's side, without exposing what is private to it. Hold what the dependent system builds to the standard of the solutions it builds on, without copying that standard. Let the dependent system take improvements on its own schedule, judged by its own metric.

**Workarounds**: Pinned versions, announcements of changes, tests of the agreed interface, and periodic upgrades.

**Solution ids**:
- [consumer-check](#consumer-check) (Dependent verification)

**Ideal ids**:
- [ideal-sound-integration](#ideal-sound-integration) (Sound dependence)

**Parent problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-dependents-unaware-of-change](../../RECORDS.md#prob-dependents-unaware-of-change) (Dependents unaware of change)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-sound-integration

<!-- esoi-base: name=3b613196 principle=d9671a0f state_description=09581ad7 hints_of_measurement=99c74520 problem_ids=727d2e2b solution_ids=fa09114c parent_ideal_ids=31cf60cb -->

**Name**: Sound dependence

**Principle**: A system is only as sound as its dependence on what it builds on. Dependence is sound when every point of it is known, held to the standard of what is depended on, and current by choice.

**State description**: I am partway up a long wall, climbing on anchors that a party above me set. At each one a small tag tells me who placed it, what it was tested to hold and when, and before I trust it I load it with the same test they used. It holds. Looking up, I count three new anchors on a cleaner line they have found since I left the ground, and a mark on my rope tells me exactly how far below them I am. I finish the stretch I am on. Then I test their line against the weight I actually carry, find it better, and move across at a ledge of my choosing. For the last hour I have been looking at the view, not at my hands.

**Hints of measurement**: The share of a dependent system's points of dependence that are known and verified approaches one, and the time from an improvement to the dependent system's informed decision to take it or decline it shortens, while failures that follow from taking one decline toward none.

**Problem ids**:
- [prob-embedding-soundness-unknown](#prob-embedding-soundness-unknown) (Dependence unverified)

**Solution ids**:
- [consumer-check](#consumer-check) (Dependent verification)

**Parent ideal ids**:
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Scaled impact)

## Solutions

### consumer-check

<!-- esoi-base: name=e8807bb0 description=2a440fed purpose=475e17f0 approach=d4b088ba application_question=5ab8ccfe out_of_scope=7a1f83fe measures_of_success=9aa19454 milestones=8b4a04c0 knowledge=83f9236a tags=9ea6c7ab parameters=b55fe453 inputs=264f0e21 outputs=6c21e04b effects=d11d06b1 usage_notes=22629cca problem_ids=d0e41aff ideal_ids=9baa4450 metric_ids=9c675ef7 interface_name=448921cc implementations=0e9b2eac selected=ea7013f2 parent_problem_ids=c96d5a96 parent_ideal_ids=31cf60cb authoritative_metric_id=9c675ef7 delegates_to=51cfee52 change_driver=82edf9a2 ideal_ids_limitations=26f154ac -->

> Chosen now: [Declared list, verified by command](#consumer-checkconsumer-command) (it is the one selected). The metric's leader is `live_consumer_check`.

**Name**: Dependent verification

**Description**: An improvement that crosses from one system to another reaches people only when the system that receives it is still soundly connected to its source. A system built on another's solutions verifies that connection from its own side: every point where it touches those solutions is known and tied to the solution it serves, what it builds in a solution's place is held to the same cases as the original, and the distance between what it uses and what is now selected is visible. When the solutions it builds on select something better, the dependent system judges that selection by its own metric, and takes it or keeps its difference with the reason stated. The standard it is verified against stays with the owner of those solutions and is built on, never copied, and what is private to the dependent system stays private. A system that depends on what changes is thereby neither left silently behind nor broken by a change that didn't fit it.

**Purpose**: Keep every system built on another's solutions sound and current with them.

**Approach**: Verify from the dependent system's side that each point of dependence is known, meets the standard of the solution it serves and is current, and judge each improvement offered by the dependent system's own metric.

**Application question**: How does a system built on your solutions know that it still uses them soundly, and how far behind it is?

**Out of scope**: Changing the dependent system; this solution makes its state evident and advises, and the dependent system's owner decides when to move. It's also not a copy of the standard it verifies against, which stays with the owner of the solutions depended on.

**Measures of success**: The share of a dependent system's points of dependence that are known, verified against the standard of the solution they serve, and current or knowingly held back.

**Milestones**:
1. Every constructed dependent system is judged correctly: the sound ones pass, and each kind of unsound dependence is detected. [met: 2026-10-26]
2. One real system built on another's solutions has every point of dependence known, verified and current or knowingly held back, as its owner confirms, where the best available baseline way of staying current leaves some unknown.
3. Across three diverse real dependent systems, one of them built on another dependent system, each kind of change at the source is made evident to every dependent system it affects before that system fails, and to no other.
4. Through thirty consecutive changes at the source, across every known dependent system in real operation, no failure in a dependent system is traced to a dependence that was unknown, unverified or unknowingly behind.

**Knowledge**:
- What those who depend on a provider expect of it, stated as tests, reveals which changes would break them before the changes are made. *(perspective; Robinson, Consumer-Driven Contracts: A Service Evolution Pattern, 2006)* <!-- k-consumer-check-1 -->
- How far a deployed system is behind what it builds on can be measured, and the cost of catching up grows with that distance. *(evidence; Gonzalez-Barahona et al., Technical Lag in Software Compilations, 2017)* <!-- k-consumer-check-2 -->
- A dependent system's metric that reuses the results of the metric it builds on, and adds only its own cases, stays in step with that standard without copying it. *(perspective; docs/explanation/a-metric-builds-on-its-foundation.md)* <!-- k-consumer-check-3 -->
- An improvement offered by what a system builds on is judged by the dependent system's own metric before it is taken, since what is best differs with each who depends. *(perspective; docs/explanation/follow-the-parent-check-with-your-own-metric.md)* <!-- k-consumer-check-4 -->
- A dependent system follows the latest selections of what it builds on by default, and holding still is the explicit choice. *(assumption; Chosen by the author; docs/how-to/pin-selections-for-production.md)* <!-- k-consumer-check-5 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "dependency", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters**: The dependent system's list of its points of dependence, its root, its requirements, and its solutions and results; whether being behind fails the verification or only informs.

**Inputs**: A dependent system, and the solutions it builds on as they now are

**Outputs**: What is unsound, each with the point of dependence it concerns, and how far the dependent system is behind

**Effects**: Reads both systems; writes nothing.

**Usage notes**: Run `esoi consumer check --registry CSV` within the dependent system's own tests. `esoi follow` compares the selections of the system depended on with those the dependent system holds, judged by the dependent system's metric. See docs/how-to/keep-a-consumer-current-with-an-ai-agent.md and docs/how-to/follow-a-parent-repositorys-selections.md.

**Problem ids**:
- [prob-embedding-soundness-unknown](#prob-embedding-soundness-unknown) (Dependence unverified)
- [prob-dependents-unaware-of-change](../../RECORDS.md#prob-dependents-unaware-of-change) (Dependents unaware of change)

**Ideal ids**:
- [ideal-sound-integration](#ideal-sound-integration) (Sound dependence)
  - **Limitations**: The time from an improvement to the dependent system's decision about it is not measured, only whether each point of dependence is current or knowingly held back when verified.

**Metric ids**:
- [metric-consumer-soundness](#metric-consumer-soundness) (Dependence soundness)

**Interface name**: ConsumerChecking

**Implementations**:
- [consumer-command](#consumer-checkconsumer-command) (Declared list, verified by command)
- [contract-test-plugin](#consumer-checkcontract-test-plugin) (Installed contract tests)

**Selected**: [consumer-command](#consumer-checkconsumer-command) (Declared list, verified by command)

**Parent problem ids**:
- [prob-switching-means-editing-code](../../RECORDS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-dependents-unaware-of-change](../../RECORDS.md#prob-dependents-unaware-of-change) (Dependents unaware of change)

**Parent ideal ids**:
- [ideal-effortless-substitution](../../RECORDS.md#ideal-effortless-substitution) (Scaled impact)

**Authoritative metric id**: [metric-consumer-soundness](#metric-consumer-soundness) (Dependence soundness)

**Delegates to**:
- [implementation-selection](../implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)
- [measurement-harness](../../optimization/measurement_harness/RECORDS.md#measurement-harness) (Real measurement)

**Change driver**: outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Governs metric ids.

## Implementations

### consumer-check:consumer-command

<!-- esoi-base: solution_id=fa09114c name=e09eda61 description=ef9b0f9c advantages=fddc3cf0 disadvantages=4b374ea8 artifacts=c99ec9b1 uses_solution_ids=ed2c6df7 -->

**Solution id**: [consumer-check](#consumer-check) (Dependent verification)

**Name**: Declared list, verified by command

**Description**: The dependent system keeps one list of every point where it touches the solutions it builds on: which solution each serves, how it is chosen, which tests and metric cover it, and what is still missing. One command, run within the dependent system, verifies that list against the solutions as installed: each point names a solution that exists, each part built in a solution's place offers everything the solution's interface requires and has a current result on that solution's own cases, and the distance of the pinned version from its source is reported. A second command compares what the system depended on now selects with what the dependent system holds, judges each difference by the dependent system's metric, and advises taking it or keeping the difference. Nothing of the dependent system is sent anywhere.

**Advantages**: Because the verification lives with the solutions and reads the dependent system where it is, every dependent system is held to one standard that improves in one place, and nothing private leaves it. Because the list is plain data, a person, a test run or an AI can read what is missing and act on it. Because each improvement offered is judged by the dependent system's own metric, it is taken only where it is better there.

**Disadvantages**: The list is kept by hand, so a point of dependence nobody listed is never verified. The dependent system has to keep its list and results in the form the command reads. Being behind is measured in changes to the source, which says how far and not how much it matters.

**Artifacts**:
- [implementations/python/esoi/runtime/consumer_check/interface.py::ConsumerCommand](interface.py)
- $ esoi consumer check --registry CSV | verifies a dependent system's list of its points of dependence
- $ esoi follow | compares the selections of the system depended on with those held, judged by the dependent system's metric
- [docs/how-to/](../../../../../docs/how-to) | how a dependent system is kept current (keep-a-consumer-current-with-an-ai-agent), and how improvements offered are judged and taken (follow-a-parent-repositorys-selections)

**Uses solution ids**:
- [implementation-selection](../implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)
- [assemble-by-name](../assemble_by_name/RECORDS.md#assemble-by-name) (Assembly by interface)
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [measurement-harness](../../optimization/measurement_harness/RECORDS.md#measurement-harness) (Real measurement)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### consumer-check:contract-test-plugin

<!-- esoi-base: solution_id=fa09114c name=555c30c0 description=974a64ec advantages=fb2e0d45 disadvantages=95341dd9 -->

**Solution id**: [consumer-check](#consumer-check) (Dependent verification)

**Name**: Installed contract tests

**Description**: The cases of each solution are shipped as tests that a dependent system installs and runs within its own tests, against the parts it built in that solution's place. Verification happens wherever the dependent system already runs its tests, and a failing case appears among its own failures.

**Advantages**: Because the cases run inside the tests a dependent system already runs, verification needs no separate step and is hard to forget.

**Disadvantages**: It verifies only the parts the cases can exercise, so which points of dependence exist, and how far the dependent system is behind, stay unknown without something more. The cases have to run in the dependent system's own language and test tools.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-consumer-soundness

<!-- esoi-base: name=3d8401ff purpose=ea7e367c record=b3a1e994 limitations=b7192c79 cascading_conditionals=3fb7318f solution_ids=fa09114c command=70fa7d9d parent_metric_ids=91b1ec72 run_policy_ids=a8083038 cascading_conditionals_instruction=fd5898e7 cascading_conditionals_pass=4365fb9a cascading_conditionals_when=4153a703 expiration=b0bd820a -->

**Name**: Dependence soundness

**Purpose**: Ensures a system built on another's solutions depends on them soundly: nothing unknown, nothing unverified, and nothing behind unknowingly.

**Record**: The share of a dependent system's points of dependence that are tied to the solution they serve, verified against that solution's standard, and current or knowingly held back; over all dependent systems evaluated.

**Limitations**: A point of dependence that the dependent system never listed cannot be counted. Verification says a part meets the cases of the solution it serves, not that those cases represent what the dependent system's own users need. A constructed dependent system is simpler than a real one.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Constructed dependent systems are verified by the implementation at no cost: sound ones must pass, and each kind of unsound dependence must be detected (a point tied to no solution, a part that lacks what the interface requires, a missing or outdated result, a version behind its source). An implementation that reads only the form of the list must fail them.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and again when the implementation changes before a decision or a release depends on it.
- one-system [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One real system built on another's solutions is verified end to end against those solutions as they now are, and its owner inspects it independently; the same system is kept current in the best available baseline way.
  - **Pass**: What is reported matches what the owner finds, and nothing the baseline finds is missed.
  - **When**: After the cases pass.
- three-systems [sample=sample:3 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Three diverse real dependent systems, one of them built on another dependent system, are verified through each kind of change at the source: a newly selected implementation, a changed case, a removed solution.
  - **Pass**: Every change is made evident to each dependent system it affects before that system fails, and to no other.
  - **When**: After one system passes.
- operation [sample=sample:30 | real=yes | tier=final | by=either]
  - **Instruction**: The next thirty changes at the source are followed into every system known to build on the solutions, without stopping at a failure; each failure in a dependent system is traced to whether the verification made its cause evident beforehand.
  - **When**: After three systems pass.

**Solution ids**:
- [consumer-check](#consumer-check) (Dependent verification)

**Command**: esoi run check_a_consumer --impl live_consumer_check

**Parent metric ids**:
- [metric-contribution-reach](../../RECORDS.md#metric-contribution-reach) (Contribution reach)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when what is verified at a point of dependence changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
