# Records of intent_registry

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../RECORDS.md#structure)

## Problems

### prob-spec-far-from-code

<!-- esoi-base: name=f26d61b4 description=c075575b who_has_it=7cd49cb2 significance=b682dad7 impediment=00cc3c83 constraints=f37748cc workarounds=497c4f70 solution_ids=841740c4 ideal_ids=05270764 parent_problem_ids=4013cee1 -->

**Name**: Specification far from what it describes

**Description**: The specification of a part is kept apart from the part itself, so whoever works on one does not meet the other.

**Who has it**: Those who change what is built, those who change its specification, and the intent owner who relies on the two agreeing.

**Significance**: On one extreme, a specification that is not met where the work happens goes stale, and what is built drifts from what was meant; on the other extreme, what is built stays after its reason is gone, because the reason cannot be seen from the part.

**Impediment**: One specification relates to many parts and one part to many specifications, so no single place is beside each of them, and the network must still be read as one whole.

**Constraints**: Keep each specification once, where those who work on what it describes will meet it. Let the whole network be read as one from any place in it. Keep every connection sound when a specification or a part moves.

**Workarounds**: One central place for all specifications, a note written by hand beside each part, and links kept current from memory.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Ideal ids**:
- [ideal-navigable-records](#ideal-navigable-records) (Navigable specification)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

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
- [intent-registry](#intent-registry) (Intent Registry)

**Ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-record-hand-editing-is-hard

<!-- esoi-base: name=f5c5ff2d description=406e7da4 who_has_it=9db03f20 significance=5300770e impediment=1606ffd8 constraints=f4eec1fb workarounds=7d788954 solution_ids=8ed62287 ideal_ids=6f96074a parent_problem_ids=4013cee1 -->

**Name**: Correction out of reach

**Description**: An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because the specification is kept in a form and a place made for tools.

**Who has it**: Intent owners, and those who review or correct specifications on their behalf.

**Significance**: On one extreme, corrections are put off, and the specification drifts from what its owner means while work continues to proceed from it; on the other extreme, a correction made in haste overwrites another's change or is itself overwritten, and trust in correcting is lost. Each correction lost is also lost to how future specifications are written.

**Impediment**: A specification is one source of truth for people and tools at once: tools need a strict form kept in a fixed place, while people correct in passing, wherever they already read and work.

**Constraints**: Let a person correct a single field where they already work, in the time it takes to notice the fault. Change only what the person changed. Keep both changes when a person and another contributor change the same specification, and show both when they change the same field. Keep a person's change distinguishable from AI's. Keep one source of truth that tools read.

**Workarounds**: Asking someone who knows the form to make the change, leaving a comment to be applied later, editing a copy and carrying it back by hand, and correcting the work instead of the specification.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Specifications)
- [remote-copy-sync](../../understanding/remote_copy_sync/RECORDS.md#remote-copy-sync) (Remote Copy Sync)

**Ideal ids**:
- [ideal-records-edited-where-people-work](#ideal-records-edited-where-people-work) (Effortless correction)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-navigable-records

<!-- esoi-base: name=ac58c12a principle=10dd0e19 state_description=7b4df9fc hints_of_measurement=b5a4fb2f problem_ids=ca2d89b0 solution_ids=841740c4 parent_ideal_ids=ade3d4a6 -->

**Name**: Navigable specification

**Principle**: A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.

**State description**: I am walking a mountain trail I have never walked. At each fork a small marker stands exactly where I need it, and it tells me where each path leads and why the trail divides here. I never unfold a map. When I stop at a stone shelter, a line cut into its doorpost says whom it was built to keep dry, and I look up and see the pass it guards. On the way down I take the other fork out of curiosity, and the markers there read the same way. At the trailhead I realize I never once wondered where I was.

**Hints of measurement**: The steps needed to reach a part's specification from the part, and to reach what fulfills a specification from the specification, decline toward one for readers with no prior knowledge of the intent, while no specification is kept in two places.

**Problem ids**:
- [prob-spec-far-from-code](#prob-spec-far-from-code) (Specification far from what it describes)

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

### ideal-records-edited-where-people-work

<!-- esoi-base: name=8a5b238f principle=1268d20f state_description=40b11a1c hints_of_measurement=0d0d3f94 problem_ids=c6e064bd solution_ids=8ed62287 parent_ideal_ids=ade3d4a6 -->

**Name**: Effortless correction

**Principle**: An intent owner's correction is among their most valuable contributions, since it improves both the specification and how future specifications are written. A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.

**State description**: I am reading a letter that will go out under my name, one of many pages on my desk, and a word in it is not what I mean. I cross it out and write the right one above it with the pen already in my hand, and keep reading. I don't look for the original or ask who keeps it. By evening the page has come back in a clean copy with my word in it and my initials beside it. A sentence further down has changed too, by another hand, and both changes are there. On one line where we each wrote something different, our words stand side by side, waiting for me. In the next letter that arrives, the word is already right.

**Hints of measurement**: The time from noticing a fault in a specification to its correction being in effect declines toward the time it takes to write the correction, while changes lost or overwritten stay at none and the share of corrections made by intent owners themselves rises.

**Problem ids**:
- [prob-record-hand-editing-is-hard](#prob-record-hand-editing-is-hard) (Correction out of reach)
- [prob-remote-copy-drifts](../../understanding/remote_copy_sync/RECORDS.md#prob-remote-copy-drifts) (Copies of an intent drift apart)

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Specifications)
- [remote-copy-sync](../../understanding/remote_copy_sync/RECORDS.md#remote-copy-sync) (Remote Copy Sync)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### intent-registry

<!-- esoi-base: name=38602627 description=8088032d purpose=0a35a751 approach=6422421f application_question=f7031d2f out_of_scope=bebae6d1 measures_of_success=cab2fc0c milestones=0c021fe7 knowledge=facaccda tags=2cb0e73a parameters=a442510a inputs=477e3b90 outputs=aa62ecf2 effects=a07c559b usage_notes=ae8605e1 problem_ids=7fc913cc ideal_ids=4b8d27ff metric_ids=b2962c39 interface_name=e4b76294 implementations=1f93f2de selected=5c2cfa6e authoritative_metric_id=6d4135ee delegates_to=552ca9d4 change_driver=f0371d4d ideal_ids_limitations=adf0846f metric_ids_limitations=1ece7569 -->

> Chosen now: [Specifications beside the code](#intent-registrybeside_code) (it leads the metric, 23 of 50 cases).

**Name**: Intent Registry

**Description**: An intent is held as one network of specifications that is the source of truth for all who work on it, human and AI. Every problem, ideal, solution, implementation and metric is specified once, in a consistent form, and connected to the others in both directions, so any one of them leads to its reasons and to what fulfills it. Each specification is kept where those who work on what it describes will meet it, and the whole is still read as one. An intent owner's words are told apart from words written on their behalf, so the owner's meaning is never changed without them, and a correction reaches exactly what it was meant to change. Because the network has one form for any system and intent, everything else in a structure reads it the same way.

**Purpose**: Hold an intent's specifications as one source of truth for all who work on it.

**Approach**: Keep each specification once in a consistent form, connected in both directions to those it relates to, placed where its subject is worked on, and marked with who chose its words.

**Application question**: Where will your intent's specifications live as one connected source of truth?

**Out of scope**: What a specification says, and how well it says it; this solution holds specifications and their connections. It's also not the measured results of metrics, nor how specifications are displayed to a reader.

**Measures of success**: The share of an intent's solutions whose specification and what is built from it are each reached from the other.

**Milestones**:
1. For every solution of 3 diverse intents, the specification and what is built from it are reached from each other in fewer steps than with the best available baseline arrangement of the same specifications.
2. All of 7 simulated AI readers, each given one part of an unfamiliar intent, reach its specification, and from a specification what fulfills it, in fewer steps than with the baseline.
3. All of 5 humans find the same in intents they work on, and any place where one of them was lost has been addressed and re-evaluated on the same person if available.

**Knowledge**:
- Decisions made from one authoritative statement are consistent across all who make them, so each specification is kept once and everything else reads that one. *(theory; Single source of truth: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-intent-registry-1 -->
- Why each part exists stays known only when the link from a need to what fulfills it is kept in both directions as the work is done. *(evidence; Gotel and Finkelstein, An Analysis of the Requirements Traceability Problem, 1994)* <!-- k-intent-registry-2 -->
- Documentation kept beside what it describes, and changed in the same act, stays current where documentation kept apart does not. *(perspective; Winters, Manshreck and Wright, Software Engineering at Google, 2020 (the chapter on documentation))* <!-- k-intent-registry-3 -->
- Keeping every specification in one central folder failed every navigation case that specifications beside what they describe passed in part. *(evidence; result:navigable_records/esoi_folder@2026-11-06)* <!-- k-intent-registry-4 -->
- A handful of people trying a thing reveals most of the obstacles everyone will meet, so five people are asked before more. *(evidence; Nielsen and Landauer, A Mathematical Model of the Finding of Usability Problems, 1993)* <!-- k-intent-registry-5 -->
- A consistent structure provides a source of truth for iterating on implementations of solutions, knowing which is selected, and knowing the metrics. *(assumption; Chosen by the author; principle 3 in the skill)* <!-- k-intent-registry-6 -->

**Tags**: [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}, {"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters**: The fields of each specification template, and where the intent keeps its specifications.

**Inputs**: The specifications of an intent, of every type.

**Outputs**: One connected network of the intent's specifications, read the same way by people and tools.

**Effects**: None on reading. A change writes only the field asked for, with who made it.

**Usage notes**: Specify before building a new capability; `esoi check` names anything missing. `esoi records where ID` finds a specification, `esoi records set ID FIELD VALUE` changes one field, and `esoi records edit ID` changes several.

**Problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-review-needs-implementations](../../understanding/review_tracker/RECORDS.md#prob-review-needs-implementations) (Review needs implementations)
- [prob-review-not-recorded](#prob-review-not-recorded) (Authorship unknown)
- [prob-spec-far-from-code](#prob-spec-far-from-code) (Specification far from what it describes)
- [prob-record-hand-editing-is-hard](#prob-record-hand-editing-is-hard) (Correction out of reach)

**Ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)
  - **Limitations**: Whether a specification says what its intent owner means is outside the measurement, which observes whether it is reached.
- [ideal-navigable-records](#ideal-navigable-records) (Navigable specification)
- [ideal-records-edited-where-people-work](#ideal-records-edited-where-people-work) (Effortless correction)
  - **Limitations**: The effort of a correction is outside the authoritative measurement; Specification editability observes it.

**Metric ids**:
- [metric-navigable-records](#metric-navigable-records) (Specification navigability)
- [metric-record-completeness](#metric-record-completeness) (Specification completeness)
  - **Limitations**: It measures whether a gap in the network is found, not whether a specification is reached from what it describes.
- [metric-record-editability](#metric-record-editability) (Specification editability)
  - **Limitations**: It measures the effort of a correction, one of this solution's ideals, not the solution as a whole.

**Interface name**: IntentRegistering

**Implementations**:
- [esoi_folder](#intent-registryesoi_folder) (Specifications in one central folder)
- [beside_code](#intent-registrybeside_code) (Specifications beside the code)
- [sheet-as-source](#intent-registrysheet-as-source) (Sheet as source)
- [edit_by_id](#intent-registryedit_by_id) (One specification found and changed by id)

**Selected**: [beside_code](#intent-registrybeside_code) (Specifications beside the code)

**Authoritative metric id**: [metric-navigable-records](#metric-navigable-records) (Specification navigability)

**Delegates to**:
- [measurement-harness](../../optimization/measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Specifications)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### intent-registry:esoi_folder

<!-- esoi-base: solution_id=841740c4 name=4b34020f description=09c58f67 advantages=5ca516e1 disadvantages=31d12276 artifacts=bfd30364 -->

**Solution id**: [intent-registry](#intent-registry) (Intent Registry)

**Name**: Specifications in one central folder

**Description**: Every specification of an intent is kept in one folder set apart for the purpose, one table for each type of specification, with a sub-intent as a folder of its own inside it. What is built lives elsewhere and is referred to by its path.

**Advantages**: Because everything is in one place, the whole network is read, compared and moved as one, and nothing but specifications lives there. It fits a project whose arrangement of what is built is fixed by something else and cannot hold specifications beside it.

**Disadvantages**: A specification is far from what it describes, so whoever changes one seldom meets the other, and the two drift. The parts of what is built carry nothing that says why they exist. Many hands writing in the same few tables collide.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/interface.py::CsvRecords](interface.py) | the entry that reads specifications kept in the central folder

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### intent-registry:beside_code

<!-- esoi-base: solution_id=841740c4 name=32c82e2e description=89cc4c99 advantages=78254483 disadvantages=4888edd1 artifacts=5c1fbcf8 uses_solution_ids=3de3f0b5 -->

**Solution id**: [intent-registry](#intent-registry) (Intent Registry)

**Name**: Specifications beside the code

**Description**: Each solution's specifications are kept once, in the folder that holds what is built from them: the lowest folder that contains all of the solution's implementations. The intent names which folders may hold specifications, and all of them are read as one network. A sub-intent is a folder that carries its own intent beside what it builds, so folders within folders show the hierarchy of intents as the work itself is organized. Each such folder gets a generated page that says what it is for.

**Advantages**: Because a specification sits with what it describes, whoever changes one meets the other, and the two are changed in the same act. Because every folder says what it is for, a reader arriving anywhere finds the reason for what they see. Nothing is copied to achieve this, so no specification exists twice.

**Disadvantages**: Problems and ideals that many solutions share have no single natural folder and live at the lowest folder that holds all of them, so the network as a whole is read through generated pages and not in one place. The folders of what is built carry files that are not part of it. It assumes that what is built is organized in folders by solution.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/interface.py::BesideCodeRecords](interface.py) | the entry that reads specifications kept beside the code as one network
- $ esoi records place | moves specifications beside what they describe
- The reference page records-beside-code | the standard for this arrangement
- The how-to page keep-records-beside-the-code | how to adopt it

**Uses solution ids**:
- [template-sync](template_sync/RECORDS.md#template-sync) (Template Sync)
- [specify-from-code](specify_from_code/RECORDS.md#specify-from-code) (Specify from the Code)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### intent-registry:sheet-as-source

<!-- esoi-base: solution_id=841740c4 name=0633e7f0 description=1aaa3d4c advantages=a4edea08 disadvantages=d2353b48 uses_solution_ids=c1105401 -->

**Solution id**: [intent-registry](#intent-registry) (Intent Registry)

**Name**: Sheet as source

**Description**: The specifications are kept where people already write together, such as a shared spreadsheet, and that copy is the source: the intent takes its specifications from there, and nothing is authored beside what is built. Keeping the two in step is the work of synchronizing a remote copy.

**Advantages**: Because people write where they already work, an intent owner needs no new tool or skill to specify and correct, and several people can refine the same specifications at once.

**Disadvantages**: The source lives apart from what is built, so the two are not changed in the same act and their histories are separate. Reading the intent depends on access to the remote place, which an openly shared project cannot require of everyone.

**Uses solution ids**:
- [remote-copy-sync](../../understanding/remote_copy_sync/RECORDS.md#remote-copy-sync) (Remote Copy Sync)

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent.

### intent-registry:edit_by_id

<!-- esoi-base: solution_id=841740c4 name=911b06a5 description=8af1e722 advantages=d7b4ff57 disadvantages=b70c268b artifacts=b451d501 -->

**Solution id**: [intent-registry](#intent-registry) (Intent Registry)

**Name**: One specification found and changed by id

**Description**: Any specification of an intent, the intent itself included, is found by its id alone: one command says where it is kept, another shows it as a document, and another changes one field of it, or several from an edited document. One locator and one writer serve every tool that changes a specification, so only the field asked for changes, an unknown field is refused with the valid ones named, who made the change is marked, and the specification is verified at once after the change.

**Advantages**: Because the id is all that is needed, whoever knows what to change need not know how or where specifications are kept. Because every tool writes through the same writer, a change by a person, a script or an AI behaves identically and touches nothing else.

**Disadvantages**: It serves someone who already knows which specification to change, and it shows one at a time, not the network around it. It is used from a command line, so a person who works elsewhere must come to it.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/rowedit.py](rowedit.py) | the one locator and one writer of a specification
- $ esoi records where | says where a specification is kept
- $ esoi records show | shows it as a document
- $ esoi records set | changes one field
- $ esoi records edit | changes several fields from an edited document

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-record-completeness

<!-- esoi-base: name=8de1e1f5 purpose=2bf5cfae record=d4b6ffa2 limitations=71234f1d cascading_conditionals=44430ddd solution_ids=841740c4 command=fd09896f parent_metric_ids=028848a5 run_policy_ids=a8083038 cascading_conditionals_instruction=bc3d894b cascading_conditionals_pass=35ba7e70 cascading_conditionals_when=9e9e930a expiration=09776922 -->

**Name**: Specification completeness

**Purpose**: Ensures a gap in an intent's network of specifications (an unanswered field, a connection held from one end only, a specification that connects to nothing) is found, so the network stays whole.

**Record**: The share of sample networks of specifications, each with one known gap or none, that are judged rightly: a gap is reported, and a whole network passes.

**Limitations**: It sees that a field is answered and a connection held, not that either is right. A connection that should exist and was never made is not seen. The sample networks hold only the gaps foreseen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that each foreseen gap, placed alone in a whole sample network, is reported, and that every whole sample network passes.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Command**: esoi run record_intent --impl live_checker

**Parent metric ids**:
- [metric-template-agreement](template_sync/RECORDS.md#metric-template-agreement) (Template agreement)
- [metric-review-coverage](../../understanding/review_tracker/RECORDS.md#metric-review-coverage) (Review coverage)
- [metric-declaration-sync](specify_from_code/RECORDS.md#metric-declaration-sync) (Declaration sync)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the specification templates change what a whole network requires; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

### metric-navigable-records

<!-- esoi-base: name=74d73340 purpose=a84af778 record=6f0f81ea limitations=b8c1acd9 cascading_conditionals=9eb4db12 solution_ids=841740c4 command=bbccb824 parent_metric_ids=087b8f57 run_policy_ids=a8083038 cascading_conditionals_instruction=756bfd3b cascading_conditionals_pass=88a17b09 cascading_conditionals_when=313f4531 expiration=e590c795 -->

**Name**: Specification navigability

**Purpose**: Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it.

**Record**: The share of solutions that pass every navigation check, over all intents evaluated: the specification and what is built from it are one step apart, the specification is reached from the intent's entry page in three steps or fewer, and it is kept in one place only.

**Limitations**: The checks are properties a navigable arrangement has; whether a person finds a specification sooner is seen only in the tiers where readers look. An intent that is not available where the measurement runs is not counted. A specification can be reached and still be wrong.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction**: A check with no cost that, for every solution of the intents available, the specification and what is built from it are one step apart, the specification is reached from the intent's entry page in three steps or fewer, each specification is kept once, and arranging the specifications again changes nothing.
  - **Pass**: No alternative arrangement passes on more solutions.
  - **When**: After the idea tier passes.
- human [sample=sample:3 | real=yes | gate=competitive | tier=3 | by=human]
  - **Instruction**: A person looks for the specification of three solutions from what is built, in each alternative arrangement, and names the arrangement they would rather work in.
  - **Pass**: The person prefers no other arrangement over it.
  - **When**: After the offline tier passes.
- thirty-readers [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty simulated AI readers across seven or more diverse intents are each given one part and reach its specification, and given one specification reach what fulfills it, with the implementation and with the best available baseline arrangement, stopping at the first failure, so the first seven passing is reached on the way.
  - **Pass**: Every reader takes fewer steps than with the baseline.
  - **When**: After the human tier passes, when a new arrangement is proposed.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people who work on intents of their own indicate whether they reach specifications, and what fulfills them, sooner than with what they used before; any place where one of them was lost is addressed and re-evaluated with the same person where available.
  - **When**: After thirty readers pass.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Command**: esoi run navigable_records --impl beside_code; esoi run navigable_records --impl esoi_folder

**Parent metric ids**:
- [metric-check-dependability](../structure_check/RECORDS.md#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when where specifications are kept, or how they connect to what is built, changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

### metric-record-editability

<!-- esoi-base: name=3ba1f9d4 purpose=276845b0 record=eee13f18 limitations=7df5b674 cascading_conditionals=929e854f solution_ids=8a7e5b59 command=600448a7 parent_metric_ids=087b8f57 run_policy_ids=a8083038 cascading_conditionals_instruction=d90b05ca cascading_conditionals_rating=44136fa3 cascading_conditionals_pass=e7db7da0 cascading_conditionals_when=8491f616 expiration=30812c82 -->

**Name**: Specification editability

**Purpose**: Ensures a person can correct a specification where they already work, with the correction changing only what they changed and nothing lost.

**Record**: The share of kinds of change (a field, a long field, a new specification, a field of the intent itself) that a way of editing lets a person make where they already work, with only that change reaching the specifications.

**Limitations**: It shows that only what was edited changes, not that a person finds the way of editing natural. A trial by one person on one change doesn't show how a way of editing holds across people and the systems they work in.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: The focused tests of a way of editing are run: only the field asked for changes, an edit on one side is told from a change on the other, and a field changed on both sides loses neither text.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and when the way of editing changes.
- human [sample=sample:1 | real=yes | gate=competitive | tier=final | by=human]
  - **Instruction**: A person changes one field of one specification with the way of editing, in the place they already work, and says whether they would use it again.
  - **When**: After the offline tier passes.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Specifications)

**Command**: python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_record_pages.py implementations/python/tests/test_remote_sync.py -q

**Parent metric ids**:
- [metric-check-dependability](../structure_check/RECORDS.md#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when a way of editing changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
