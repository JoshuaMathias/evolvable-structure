# Specifications of intent_registry

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../SPECS.md#structure)

## Problems

### prob-spec-far-from-code

<!-- esoi-base: name=3ad897ad description=f39c2d5c who_has_it=7cd49cb2 significance=f2b5cdc2 impediment=833570d9 constraints=221c247e workarounds=8e9eb95e solution_ids=841740c4 ideal_ids=5013e102 parent_problem_ids=4013cee1 -->

**Name**: Reason and result apart

**Description**: Those who work on a part of what is built do not come across the reason for it, and those who specify a reason do not see what fulfills it.

**Who has it**: Those who change what is built, those who change its specification, and the intent owner who relies on the two agreeing.

**Significance**: On one extreme, a specification is never seen where the work happens, so it goes stale and what is built drifts from what was meant; on the other extreme, every reason is repeated wherever it might be needed, and the repetitions come to disagree.

**Impediment**: One specification relates to many parts and one part to many specifications, so wherever a specification is kept, some of what it describes is elsewhere.

**Constraints**: Keep each specification once. Lead from every part to its specification, and from every specification to what fulfills it, in few steps. Let the whole network be read as one from any place in it. Keep every connection sound when a specification or a part moves.

**Workarounds**: A note written by hand beside each part, a separate document of reasons, and links kept current from memory.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent registry)

**Ideal ids**:
- [ideal-navigable-specs](#ideal-navigable-specs) (Navigable specification)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-review-not-recorded

<!-- esoi-base: name=d9841dd3 description=d5c072ba who_has_it=e5e57688 significance=d88272e2 impediment=44004220 constraints=043631dc workarounds=854bc5c8 solution_ids=841740c4 ideal_ids=ade3d4a6 parent_problem_ids=4013cee1 -->

**Name**: Authorship unknown

**Description**: A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.

**Who has it**: Intent owners, and the people and AI who change specifications on their behalf.

**Significance**: On one extreme, an intent owner's own words are overwritten without their knowledge, and the intent quietly becomes someone else's; on the other extreme, every specification is treated as untouchable and improves only when the owner attends to it.

**Impediment**: Text carries no trace of who chose it, and many hands, human and AI, write in the same place.

**Constraints**: Keep with each specification who last chose its words. Treat words of unknown authorship as the intent owner's. Bring a proposed change to an owner's words to the owner, and let all else improve freely.

**Workarounds**: Remembering who wrote what, telling each delegate which specifications to leave alone, and reviewing every change.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent registry)

**Ideal ids**:
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-navigable-specs

<!-- esoi-base: name=ac58c12a principle=10dd0e19 state_description=7b4df9fc hints_of_measurement=b5a4fb2f problem_ids=ca2d89b0 solution_ids=841740c4 parent_ideal_ids=ade3d4a6 -->

**Name**: Navigable specification

**Principle**: A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.

**State description**: I am walking a mountain trail I have never walked. At each fork a small marker stands exactly where I need it, and it tells me where each path leads and why the trail divides here. I never unfold a map. When I stop at a stone shelter, a line cut into its doorpost says whom it was built to keep dry, and I look up and see the pass it guards. On the way down I take the other fork out of curiosity, and the markers there read the same way. At the trailhead I realize I never once wondered where I was.

**Hints of measurement**: The steps needed to reach a part's specification from the part, and to reach what fulfills a specification from the specification, decline toward one for readers with no prior knowledge of the intent, while no specification is kept in two places.

**Problem ids**:
- [prob-spec-far-from-code](#prob-spec-far-from-code) (Reason and result apart)

**Solution ids**:
- [intent-registry](#intent-registry) (Intent registry)

**Parent ideal ids**:
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### intent-registry

<!-- esoi-base: name=a427f43c description=a6b7cb01 purpose=0a35a751 approach=ef1b680e out_of_scope=d465f61e measures_of_success=09d9ed0a milestones=02d2f765 knowledge=e39650d1 tags=2cb0e73a parameters=ac83d4e0 inputs=ea06dab6 outputs=aa62ecf2 effects=a7de967b usage_notes=c00d6536 application_question=2e180c6b problem_ids=3e2c385b ideal_ids=a7085812 metric_ids=afbdf2e0 interface_name=e4b76294 implementations=4bebbea3 selected=5c2cfa6e authoritative_metric_id=6d4135ee delegates_to=dbbd6e59 change_driver=f0371d4d ideal_ids_limitations=10647df9 metric_ids_limitations=2b5d54de milestones_sentence=0582a4fc -->

> Chosen now: [Specifications beside what is built](#intent-registrybeside_code) (it is the one selected and it leads the metric, 23 of 50 cases).

**Name**: Intent registry

**Description**: An intent is held as one network of specifications that is the source of truth for all who work on it, human and AI. Every problem, ideal, solution, implementation and metric is specified once, in a consistent form, and connected to the others in both directions, so any one of them leads to its reasons, to what fulfills it and to what a change to it would touch. The network itself says what stays and what may change: a solution's specification is what those who depend on it rely on, its implementations are free to change beneath it, and its milestones give its priorities in order. An intent owner's words are told apart from words written on their behalf, so the owner's meaning is never changed without them. Because the network has one form for any system and intent, everything else in a structure reads it the same way.

**Purpose**: Hold an intent's specifications as one source of truth for all who work on it.

**Approach**: Keep each specification once in a consistent form, connected in both directions to those it relates to and marked with who chose its words, so that what is stable, what is changeable and what comes next are read from one network.

**Out of scope**: What a specification says, and how well it says it; this solution holds specifications and their connections. It's also not a store of measured results.

**Measures of success**: The share of an intent's solutions whose specification is reached from what is built and back, kept once, whole in its fields and connections, and marked with who chose its words.

**Milestones [human]**:
- tier-specification-navigabilit [metric=metric-navigable-records@tier-2 | met=2026-11-06]
  - **Sentence**: Tier 2 of Specification navigability passes: over every solution of the intents available, no alternative arrangement of the same specifications has more solutions passing every check of reach.
- network-wholeness-passes [met=2026-12-14]
  - **Sentence**: Network wholeness passes its cases tier: every sample network that is whole passes unreported, and each gap present is reported.
- tier-passes-simulated [metric=metric-navigable-records@tier-4]
  - **Sentence**: Tier 4 passes: all of 30 simulated AI readers across 7 or more diverse intents find more specifications, and tell whose words they hold, than with the best available baseline arrangement.
- tier-passes-person [metric=metric-navigable-records@tier-3]
  - **Sentence**: Tier 3 passes: a person, starting from what is built, finds the specification of each of 3 solutions within the steps allowed, and no alternative arrangement has more found.
- final-tier-humans [metric=metric-navigable-records@tier-final]
  - **Sentence**: The final tier: all of 5 humans find the same in intents they work on, and any place where one of them was lost has been addressed and re-evaluated on the same person if available.
- solution-three-real
  - **Sentence**: For every solution of three real intents, the next unmet milestone and the next act toward it are shown from the network alone, and a delegate acts on it without asking.

**Knowledge**:
- Each piece of knowledge has one authoritative representation, and whatever repeats it comes to contradict it, so each specification is kept once and everything else reads that one. *(theory; Don't Repeat Yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-intent-registry-1 -->
- Documentation kept beside what it describes, and changed in the same act, stays current where documentation kept apart does not. *(perspective; Winters, Manshreck and Wright, Software Engineering at Google, 2020 (the chapter on documentation))* <!-- k-intent-registry-3 -->
- In the first comparison of two arrangements, no solution kept in one central folder passed every check of reach, while about half of those kept beside what they describe did, so where specifications are placed decides whether they are reached. *(evidence; result:navigable_specs/esoi_folder@2026-11-06)* <!-- k-intent-registry-4 -->
- A consistent structure provides a source of truth for iterating on implementations of solutions, knowing which is selected, and knowing the metrics. *(assumption; Chosen by the author; principle 3 in the skill)* <!-- k-intent-registry-6 -->

**Tags**: [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}, {"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters**: Where the intent keeps its specifications.

**Inputs**: An intent, and its specifications of every type.

**Outputs**: One connected network of the intent's specifications, read the same way by people and tools.

**Effects**: Holds an intent's specifications as one network; a change alters only the field addressed and keeps who made it.

**Usage notes**: Keep each specification beside what it specifies, and change it through the registry so its connections stay whole.

**Application question**: What is your intent, and where do you want its specifications kept?

**Problem ids**:
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-review-not-recorded](#prob-review-not-recorded) (Authorship unknown)
- [prob-spec-far-from-code](#prob-spec-far-from-code) (Reason and result apart)
- [prob-change-reach-unknown](../SPECS.md#prob-change-reach-unknown) (Reach of a change unknown)

**Ideal ids**:
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)
  - **Limitations**: Whether a specification says what its intent owner means is outside the measurement, which observes that it is reached and whose words it holds.
- [ideal-navigable-specs](#ideal-navigable-specs) (Navigable specification)

**Metric ids**:
- [metric-navigable-records](#metric-navigable-records)
- [metric-spec-completeness](#metric-spec-completeness)
  - **Limitations**: It measures whether the network is whole in its fields and connections, not whether a specification is reached or whose words it holds.

**Interface name**: IntentRegistering

**Implementations**:
- [esoi_folder](#intent-registryesoi_folder) (Specifications in one central folder)
- [beside_code](#intent-registrybeside_code) (Specifications beside what is built)
- [sheet-as-source](#intent-registrysheet-as-source) (Shared sheet as source)

**Selected**: [beside_code](#intent-registrybeside_code) (Specifications beside what is built)

**Authoritative metric id**: [metric-navigable-records](#metric-navigable-records)

**Delegates to**:
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Real measurement)
- [readable-specs](../../understanding/readable_specs/SPECS.md#readable-specs) (Readable specifications)
- [specification-correction](../../understanding/specification_correction/SPECS.md#specification-correction) (Specification correction)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Parent problem ids, Parent ideal ids, Governs metric ids.

### measure-spec-completeness

<!-- esoi-base: name=fd58f2ef description=fb75350c purpose=131f8aa3 approach=256dd452 measures_of_success=97b1cbe3 milestones=627dbffa limitations=71234f1d application_question=679ae84d milestones_sentence=4adc0757 -->

> No implementation is selected yet.

**Name**: Network wholeness

**Description**: Carries out metric-spec-completeness for intent-registry.

**Purpose**: Ensures a gap in the network an intent registry holds is reported, and a whole network is reported as whole.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-spec-completeness is recorded for every implementation of intent-registry.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-spec-completeness is carried out and its result recorded.

**Limitations**: It sees that a field is answered and a connection held, not that either is right. A connection that should exist and was never made is not seen. The sample networks hold only the gaps foreseen.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

### measure-navigable-records

<!-- esoi-base: name=74d73340 description=8ad0c04b purpose=a84af778 approach=256dd452 measures_of_success=f1417e14 milestones=627dbffa limitations=f19134ae application_question=679ae84d milestones_sentence=d25b7817 -->

> No implementation is selected yet.

**Name**: Specification navigability

**Description**: Carries out metric-navigable-records for intent-registry.

**Purpose**: Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-navigable-records is recorded for every implementation of intent-registry.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-navigable-records is carried out and its result recorded.

**Limitations**: At the offline tier it reads only what an arrangement shows, so whether a person finds a specification sooner, and whether they can tell whose words it holds, are seen only in the tiers where readers look. A specification can be reached and still be wrong.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### intent-registry:esoi_folder

<!-- esoi-base: solution_id=841740c4 name=4b34020f description=09c58f67 advantages=5ca516e1 disadvantages=31d12276 artifacts=db2b998c uses_solution_ids=289155a5 -->

**Solution id**: [intent-registry](#intent-registry) (Intent registry)

**Name**: Specifications in one central folder

**Description**: Every specification of an intent is kept in one folder set apart for the purpose, one table for each type of specification, with a sub-intent as a folder of its own inside it. What is built lives elsewhere and is referred to by its path.

**Advantages**: Because everything is in one place, the whole network is read, compared and moved as one, and nothing but specifications lives there. It fits a project whose arrangement of what is built is fixed by something else and cannot hold specifications beside it.

**Disadvantages**: A specification is far from what it describes, so whoever changes one seldom meets the other, and the two drift. The parts of what is built carry nothing that says why they exist. Many hands writing in the same few tables collide.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/interface.py::CsvSpecs](interface.py) | the entry that reads specifications kept in the central folder

**Uses solution ids**:
- [template-sync](template_sync/SPECS.md#template-sync) (Template following)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### intent-registry:beside_code

<!-- esoi-base: solution_id=841740c4 name=d69481dd description=0913ee0d advantages=78254483 disadvantages=13b140d2 artifacts=ced6cbe9 uses_solution_ids=3de3f0b5 -->

**Solution id**: [intent-registry](#intent-registry) (Intent registry)

**Name**: Specifications beside what is built

**Description**: Each solution's specifications are kept once, in the folder that holds what is built from them; where a solution's implementations are spread over several folders, in the nearest folder that contains them all. The intent names which folders may hold specifications, and all of them are read as one network. A sub-intent is a folder that carries its own intent beside what it builds, so folders within folders show the hierarchy of intents as the work itself is organized. Each such folder gets a generated page that says what it is for.

**Advantages**: Because a specification sits with what it describes, whoever changes one meets the other, and the two are changed in the same act. Because every folder says what it is for, a reader arriving anywhere finds the reason for what they see. Nothing is copied to achieve this, so no specification exists twice.

**Disadvantages**: Problems and ideals that many solutions share have no folder of their own and are kept in the nearest folder that contains every solution sharing them, so the network as a whole is read through generated pages and not in one place. The folders of what is built carry files that are not part of it. It assumes that what is built is organized in folders by solution.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/interface.py::BesideCodeSpecs](interface.py) | the entry that reads specifications kept beside the code as one network
- $ esoi specs place | moves specifications beside what they describe
- The reference page specs-beside-code | the standard for this arrangement
- The how-to page keep-specs-beside-the-code | how to adopt it

**Uses solution ids**:
- [template-sync](template_sync/SPECS.md#template-sync) (Template following)
- [specify-from-code](specify_from_code/SPECS.md#specify-from-code) (Fact derivation)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### intent-registry:sheet-as-source

<!-- esoi-base: solution_id=841740c4 name=fd4e4be4 description=7191c993 advantages=a4edea08 disadvantages=d2353b48 uses_solution_ids=c1105401 -->

**Solution id**: [intent-registry](#intent-registry) (Intent registry)

**Name**: Shared sheet as source

**Description**: The specifications are written and kept where people already write together, such as a shared spreadsheet, and the intent reads them from there. Nothing is specified beside what is built: a part leads to its specification only through a link to the shared place.

**Advantages**: Because people write where they already work, an intent owner needs no new tool or skill to specify and correct, and several people can refine the same specifications at once.

**Disadvantages**: The source lives apart from what is built, so the two are not changed in the same act and their histories are separate. Reading the intent depends on access to the remote place, which an openly shared project cannot require of everyone.

**Uses solution ids**:
- [remote-copy-sync](../../understanding/remote_copy_sync/SPECS.md#remote-copy-sync) (Remote copy sync)

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent.

## Metrics

### metric-spec-completeness

<!-- esoi-base: record=a609fdf8 cascading_conditionals=44430ddd solution_ids=841740c4 measuring_solution_ids=a4edf088 command=fd09896f parent_metric_ids=6d4135ee run_policy_ids=a8083038 cascading_conditionals_instruction=3978598f cascading_conditionals_pass=35c7e7ba cascading_conditionals_when=9e9e930a expiration=09776922 -->

**Record**: The share of sample networks, each whole or with one known gap, in which exactly the gap present is reported.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would keep the network an intent registry holds whole, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost in which each foreseen gap (an unanswered field, a connection held from one end only, a specification that connects to nothing) is placed alone in a whole sample network.
  - **Pass**: Every gap is reported, and every whole network passes unreported.
  - **When**: After the idea tier passes.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent registry)

**Measuring solution ids**:
- [measure-spec-completeness](#measure-spec-completeness) (Network wholeness)

**Command**: esoi run record_intent --impl live_checker

**Parent metric ids**:
- [metric-navigable-records](#metric-navigable-records)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the specification templates change what a whole network requires; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

### metric-navigable-records

<!-- esoi-base: record=9ab19384 cascading_conditionals=9eb4db12 solution_ids=841740c4 measuring_solution_ids=39afa445 command=541f4496 parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=5108bc10 cascading_conditionals_pass=c91f3911 cascading_conditionals_when=d77da898 expiration=e590c795 -->

**Record**: The share of an intent's solutions whose specification is found within the steps allowed, from what is built and from the intent's entry, and is kept in one place only, over all intents evaluated.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let anyone working on a part of an intent reach the specification of that part, and from any specification reach what fulfills it, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction**: A check with no cost, for every solution of the intents available, of what an arrangement itself shows: the specification and what is built from it are one step apart, the specification is reached from the intent's entry page in three steps or fewer, each specification is kept in one place only, and generating the pages that link them a second time changes nothing, so no link is kept by hand.
  - **Pass**: No alternative arrangement has more solutions passing every check.
  - **When**: After the idea tier passes.
- human [sample=sample:3 | real=yes | gate=competitive | tier=3 | by=human]
  - **Instruction**: A person, starting from what is built, looks for the specification of each of three solutions in each alternative arrangement, and those found within the steps allowed are counted.
  - **Pass**: No alternative arrangement has more found.
  - **When**: After the offline tier passes.
- thirty-readers [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty simulated AI readers across seven or more diverse intents are each given one part and look for its specification, and given one specification look for what fulfills it and say whether its words are the intent owner's, with the implementation and with the best available baseline arrangement, stopping at the first failure.
  - **Pass**: Every reader finds more, and tells authorship rightly more often, than with the baseline.
  - **When**: After the human tier passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people who work on intents of their own do the same in those intents, against what they used before; any place where one of them was lost is addressed and re-evaluated with the same person where available.
  - **When**: After thirty readers pass.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent registry)

**Measuring solution ids**:
- [measure-navigable-records](#measure-navigable-records) (Specification navigability)

**Command**: esoi run navigable_specs --impl beside_code; esoi run navigable_specs --impl esoi_folder

**Parent metric ids**:
- [metric-evolvability](../../SPECS.md#metric-evolvability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when where specifications are kept, or how they connect to what is built, changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
