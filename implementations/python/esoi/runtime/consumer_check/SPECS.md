# Specifications of consumer_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's operation tools](../SPECS.md#runtime)

## Problems

### prob-embedding-soundness-unknown

<!-- esoi-base: name=fa877d48 description=355dc53f who_has_it=4f6d64d7 significance=0b391306 impediment=39993cbb constraints=33790338 workarounds=8a6f1df4 solution_ids=fa09114c ideal_ids=9baa4450 parent_problem_ids=c96d5a96 -->

**Name:** Dependence unverified

**Description:** A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.

**Who has it:** Those who own a system built on solutions they don't own, and those who rely on that system.

**Significance:** On one extreme, the dependent system stays on what it first adopted, and the improvements made since don't reach those who rely on it; on the other extreme, it follows every change and is broken by one that didn't fit it.

**Impediment:** The two systems have different owners and change at different rates, and much of the dependent system is private to it, so neither owner sees the whole connection.

**Constraints:** Verify the dependence from the dependent system's side, without exposing what is private to it. Hold each implementation the dependent system supplies for one of those solutions to the standard of that solution, without copying that standard. Let the dependent system take improvements on its own schedule, judged by its own metric.

**Workarounds:** Pinned versions, announcements of changes, tests of the agreed interface, and periodic upgrades.

**Solution ids:**
- [consumer-check](#consumer-check) (Dependent verification)

**Ideal ids:**
- [ideal-sound-integration](#ideal-sound-integration) (Sound dependence)

**Parent problem ids:**
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-dependents-unaware-of-change](../../SPECS.md#prob-dependents-unaware-of-change) (Unseen dependencies)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Ideals

### ideal-sound-integration

<!-- esoi-base: name=3b613196 principle=6df9f4c3 state_description=a8f67ea8 hints_of_measurement=06953395 problem_ids=d0e41aff solution_ids=8a03099b parent_ideal_ids=31cf60cb -->

**Name:** Sound dependence

**Principle:** A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.

**State description:** I walk my orchard in the first warm week, among trees I grafted onto rootstock another grower raised. I press my thumb to each union as I pass and find it closed and hard, the bark above it the color of the bark below. She has written that she has a hardier stock this year. I read her letter under the oldest tree, think of my own wet ground, and decide to try it on the next row and leave these as they are. Over my head the buds have opened on every branch, and I know every union by its line and trust each one.

**Hints of measurement:** The share of a dependent system's failures that are traced to its dependence on what it builds on declines toward none, while the time from an improvement at the source to the dependent system's informed decision to take it or decline it shortens.

**Problem ids:**
- [prob-embedding-soundness-unknown](#prob-embedding-soundness-unknown) (Dependence unverified)
- [prob-dependents-unaware-of-change](../../SPECS.md#prob-dependents-unaware-of-change) (Unseen dependencies)

**Solution ids:**
- [consumer-check](#consumer-check) (Dependent verification)
- [assemble-by-name](../assemble_by_name/SPECS.md#assemble-by-name) (Assembly by interface)

**Parent ideal ids:**
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled impact)

## Solutions

### consumer-check

<!-- esoi-base: name=e8807bb0 approach=44259ccb purpose=77ef3881 description=928966e3 out_of_scope=1ee74472 measures_of_success=7d50c492 milestones=f4ae29ef knowledge=3889b6c7 tags=6206ffff parameters=12f8790f inputs=a7691089 outputs=7f3b0b7e effects=d11d06b1 usage_notes=c6cf8133 application_question=fa93eb60 problem_ids=d11d776f ideal_ids=bd4ef76c metric_ids=9c675ef7 interface_name=448921cc implementations=0e9b2eac selected=ea7013f2 parent_problem_ids=c96d5a96 parent_ideal_ids=31cf60cb authoritative_metric_id=9c675ef7 delegates_to=dec5ed98 change_driver=82edf9a2 ideal_ids_limitations=73c291a0 milestones_sentence=499fe05b -->

> Chosen now: [Declared list, verified by command](#consumer-checkconsumer-command) (it is the one selected and the metric determines it best, 22 of 22 cases).

**Name:** Dependent verification

**Approach:** Verify from the dependent system's side that each point of dependence is known, meets the standard of the solution it serves and is current or knowingly held back, and judge each improvement offered by the dependent system's own metric.

**Purpose:** Show every system built on another's solutions whether its dependence on them is sound.

**Description:** An improvement that crosses from one system to another reaches people only when the system that receives it is still soundly connected to its source. A system built on another's solutions verifies that connection from its own side: every point where it touches those solutions is known and tied to the solution it serves, where it supplies its own implementation of one of those solutions, that implementation is held to the same cases as the original, and the distance between what it uses and what is now selected is visible. Where it is assembled from the other system's parts, the choices it inherits, and the reason for each one it makes differently, are verified as well. When the solutions it builds on select something better, the dependent system judges that selection by its own metric, and takes it or keeps its difference with the reason stated. The standard it is verified against stays with the owner of those solutions and is built on, never copied, and what is private to the dependent system stays private. A system that depends on what changes is thereby neither left silently behind nor broken by a change that didn't fit it.

**Out of scope:** Changing the dependent system; this solution makes its state evident and advises, and the dependent system's owner decides when to move. It's also not the measurement by which an improvement is judged; results are read where their owner keeps them.

**Measures of success:** The share of a dependent system's points of dependence whose state is made evident as it truly is, and the share of improvements offered that are judged by the dependent system's own metric before they are taken.

**Milestones:**
- constructed-dependent-system [met=2026-10-26]
  - **Sentence:** Every constructed dependent system is reported as it was constructed: each sound point of dependence passes, and each kind of unsound dependence is detected.
- real-system-built
  - **Sentence:** For one real system built on another's solutions, the state reported for every point of dependence matches what its owner finds on independent inspection, and nothing found by the best available baseline way of staying current is missed.
- across-three-diverse
  - **Sentence:** Across three diverse real dependent systems, one of them built on another dependent system, each kind of change at the source is made evident to every dependent system it affects before that system fails, and to no other.
- through-thirty-consecutive
  - **Sentence:** Through thirty consecutive changes at the source, across every known dependent system in real operation, no failure in a dependent system is traced to a cause that the verification had not made evident beforehand.
- solution-depends-another
  - **Sentence:** A solution that depends on another within the same system is verified in the same way when a newly selected implementation takes effect, so a failure the change causes there is evident at once.

**Knowledge:**
- What those who depend on a provider expect of it, stated as tests, reveals which changes would break them before the changes are made. *(perspective; Robinson, Consumer-Driven Contracts: A Service Evolution Pattern, 2006)* <!-- k-consumer-check-1 -->
- How far a deployed system is behind what it builds on can be measured, so being behind is reported as a distance and not left to impression. *(evidence; Gonzalez-Barahona et al., Technical Lag in Software Compilations: Measuring How Outdated a Software Deployment Is, 2017)* <!-- k-consumer-check-2 -->
- A dependent system's metric that reuses the results of the metric it builds on, and adds only its own cases, stays in step with that standard without copying it. *(perspective; docs/explanation/a-metric-builds-on-its-foundation.md)* <!-- k-consumer-check-3 -->
- An improvement offered by what a system builds on is judged by the dependent system's own metric before it is taken, since what is best differs with each who depends. *(perspective; docs/explanation/follow-the-parent-check-with-your-own-metric.md)* <!-- k-consumer-check-4 -->
- A dependent system follows the latest selections of what it builds on by default, and holding still is the explicit choice. *(assumption; Chosen by the author; docs/how-to/pin-selections-for-production.md)* <!-- k-consumer-check-5 -->

**Tags:** [{"tag": "adoption", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "dependency", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** The dependent system's list of its points of dependence; whether being behind fails the verification or only informs.

**Inputs:** A dependent system, with its own solutions and results, and the solutions it builds on as they now are

**Outputs:** What is unsound, each with the point of dependence it concerns; how far the dependent system is behind; and for each improvement offered, the advice to take it or keep the difference

**Effects:** Reads both systems; writes nothing.

**Usage notes:** Verify within the dependent system's own tests, so an unsound dependence fails where its owner already looks. Compare selections whenever the system it builds on selects something new.

**Application question:** What solutions does your system build on, and should being behind on them fail your checks or only tell you?

**Problem ids:**
- [prob-embedding-soundness-unknown](#prob-embedding-soundness-unknown) (Dependence unverified)
- [prob-dependents-unaware-of-change](../../SPECS.md#prob-dependents-unaware-of-change) (Unseen dependencies)
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)

**Ideal ids:**
- [ideal-sound-integration](#ideal-sound-integration) (Sound dependence)
  - **Limitations:** Whether the dependent system then becomes sound is outside the measurement, which observes whether the state of its dependence is reported as it truly is; the time from an improvement to the dependent system's decision about it is not measured either.
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled impact)

**Metric ids:**
- [metric-consumer-soundness](#metric-for-dependent-verification)

**Interface name:** ConsumerChecking

**Implementations:**
- [consumer-command](#consumer-checkconsumer-command) (Declared list, verified by command)
- [contract-test-plugin](#consumer-checkcontract-test-plugin) (Shipped cases run as tests)

**Selected:** [consumer-command](#consumer-checkconsumer-command) (Declared list, verified by command)

**Parent problem ids:**
- [prob-switching-means-editing-code](../../SPECS.md#prob-switching-means-editing-code) (Contributions stay local)
- [prob-dependents-unaware-of-change](../../SPECS.md#prob-dependents-unaware-of-change) (Unseen dependencies)

**Parent ideal ids:**
- [ideal-effortless-substitution](../../SPECS.md#ideal-effortless-substitution) (Scaled impact)

**Authoritative metric id:** [metric-consumer-soundness](#metric-for-dependent-verification)

**Delegates to:**
- [implementation-selection](../implementation_selection/SPECS.md#implementation-selection) (Contextual selection)
- [assemble-by-name](../assemble_by_name/SPECS.md#assemble-by-name) (Assembly by interface)
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Real measurement)
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)

**Change driver:** outside systems

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Governs metric ids.

## Implementations

### consumer-check:consumer-command

<!-- esoi-base: name=e09eda61 description=13c8ff94 advantages=fddc3cf0 disadvantages=4b374ea8 artifacts=eaef648b solution_id=fa09114c uses_solution_ids=ed2c6df7 -->

**Name:** Declared list, verified by command

**Description:** The dependent system keeps one list of every point where it touches the solutions it builds on: which solution each serves, how it is chosen, which tests and metric cover it, and what is still missing. One command, run within the dependent system, verifies that list against the solutions as installed: each point names a solution that exists, each implementation the dependent system supplies for one of those solutions offers everything the solution's interface requires and has a current result on that solution's own cases, and how far the installed version of those solutions is behind their latest, counted in changes to the source, is reported. A second command compares what the system it builds on now selects with what the dependent system holds, reads the choices it inherits and the reason for each one it makes differently, ranks the newly selected implementation among the dependent system's results on its own metric, and advises taking it or keeping the difference. Nothing of the dependent system is sent anywhere.

**Advantages:** Because the verification lives with the solutions and reads the dependent system where it is, every dependent system is held to one standard that improves in one place, and nothing private leaves it. Because the list is plain data, a person, a test run or an AI can read what is missing and act on it. Because each improvement offered is judged by the dependent system's own metric, it is taken only where it is better there.

**Disadvantages:** The list is kept by hand, so a point of dependence nobody listed is never verified. The dependent system has to keep its list and results in the form the command reads. Being behind is measured in changes to the source, which says how far and not how much it matters.

**Artifacts:**
- [implementations/python/esoi/runtime/consumer_check/interface.py::ConsumerCommand](interface.py)
- $ esoi consumer check --registry CSV | verifies a dependent system's list of its points of dependence
- $ esoi follow | compares the selections of the system it builds on with those the dependent system holds, judged by the dependent system's metric
- [docs/how-to/](../../../../../docs/how-to) | how a dependent system is kept current (keep-a-consumer-current-with-an-ai-agent), and how improvements offered are judged and taken (follow-a-parent-repositorys-selections)
- $ esoi run check_a_consumer --impl live_consumer_check | measures this implementation on its solution's metric

**Solution id:** [consumer-check](#consumer-check) (Dependent verification)

**Uses solution ids:**
- [implementation-selection](../implementation_selection/SPECS.md#implementation-selection) (Contextual selection)
- [assemble-by-name](../assemble_by_name/SPECS.md#assemble-by-name) (Assembly by interface)
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Real measurement)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### consumer-check:contract-test-plugin

<!-- esoi-base: name=36ebc285 description=05aab80e advantages=fb2e0d45 disadvantages=2e32307f solution_id=fa09114c -->

**Name:** Shipped cases run as tests

**Description:** The cases of each solution are shipped as tests that a dependent system installs and runs within its own tests. Each implementation it supplies for one of those solutions is registered with those tests, which is how its points of dependence become known, and the same registration states the choices it inherits and the reason for each one it makes differently or holds back. A failing case appears among the dependent system's own failures, and so does any installed case that is older than its source. A newly selected implementation is run on the dependent system's own cases in the same test run.

**Advantages:** Because the cases run inside the tests a dependent system already runs, verification needs no separate step and is hard to forget.

**Disadvantages:** A point of dependence that isn't an implementation supplied for a solution, such as a call or a setting, has nothing to register and stays unknown. The cases have to run in the dependent system's own language and test tools. Judging each newly selected implementation inside the test run adds the cost of that measurement to every run.

**Solution id:** [consumer-check](#consumer-check) (Dependent verification)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Dependent verification

<!-- esoi-base: purpose=2f36230a cascading_conditionals=3fb7318f expiration=b0bd820a solution_ids=fa09114c measuring_solution_ids=554efb0d parameters=123d4bc6 command=70fa7d9d parent_metric_ids=91b1ec72 run_policy_ids=a8083038 cascading_conditionals_instruction=4e8ff634 cascading_conditionals_pass=c0a8dc2b cascading_conditionals_when=4153a703 -->

**Metric id:** metric-consumer-soundness · **Measures:** [consumer-check](#consumer-check)

> **Formula:** The share of points of dependence whose state the implementation reports as it truly is, sound or unsound with what is wrong, counted together over all dependent systems evaluated; a point the impl...

**Formula:**

> **Measured by:**
>
> - **Real measurement** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of points of dependence whose state the implementation reports as it truly is, sound or unsound with what is wrong, counted together over all dependent systems evaluated; a point the implementation never brings to light counts as reported wrongly.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would ensure that what a system built on another's solutions is told about its dependence is true, with nothing unsound passing unseen and nothing sound called unsound, and how likely it would resolve each problem and bring about each ideal connected to Dependent verification. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Constructed dependent systems, in which the true state of every point of dependence is known beforehand, are verified by the implementation at no cost: sound points, and each kind of unsound one (a point tied to no solution, a part that lacks what the interface requires, a missing or outdated result, a version behind its source). Some lists are well formed and still unsound, so an implementation that verifies only the form of the list fails.
  - **Pass:** Every point's state is reported as constructed.
  - **When:** After the idea tier passes, and again when the implementation changes before a decision or a release depends on it.
- one-system [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real system built on another's solutions is verified end to end against those solutions as they now are, and its owner inspects it independently; the same system is kept current in the best available baseline way.
  - **Pass:** What is reported matches what the owner finds, and nothing the baseline finds is missed.
  - **When:** After the cases pass.
- three-systems [sample=sample:3 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Three diverse real dependent systems, one of them built on another dependent system, are verified through each kind of change at the source: a newly selected implementation, a changed case, a removed solution.
  - **Pass:** Every change is made evident to each dependent system it affects before that system fails, and to no other.
  - **When:** After one system passes.
- operation [sample=sample:30 | real=yes | tier=final | by=either]
  - **Instruction:** The next thirty changes at the source are followed into every system known to build on the solutions, without stopping at a failure; each failure in a dependent system is traced to whether the verification made its cause evident beforehand.
  - **When:** After three systems pass.

**Expiration:** Results expire when what is verified at a point of dependence changes; a tier's result otherwise stands.

**Solution ids:**
- [consumer-check](#consumer-check) (Dependent verification)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Real measurement)

**Parameters:**

- **Real measurement** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: dependent systems, built for the purpose and real ones, each with its points of dependence on another's solutions and the state of each, sound or unsound with what is wrong. Pass rule: a point passes when the implementation reports its state as it truly is; a point it never brings to light fails; the value is the share passed over all systems. Ensures: Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound. Limits: A point of dependence that neither the implementation nor an independent inspection brings to light is not counted. A true report that a part meets the cases of the solution it serves doesn't show that those cases represent what the dependent system's own users need. A constructed dependent system is simpler than a real one. Whether each improvement offered was judged rightly by the dependent system's own metric is not seen.

**Command:** esoi run check_a_consumer --impl live_consumer_check

**Parent metric ids:**
- [metric-contribution-reach](../../SPECS.md#metric-for-adaptable-operation)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
