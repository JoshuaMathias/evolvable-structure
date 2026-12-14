# Records of remote_copy_sync

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-remote-copy-drifts

<!-- esoi-base: name=d8667e42 description=b0e58e90 who_has_it=c4981a86 significance=d66e993b impediment=f1154304 constraints=1faf188a workarounds=5748a324 solution_ids=c1105401 ideal_ids=6f96074a parent_problem_ids=4013cee1 -->

**Name**: Copies of an intent drift apart

**Description**: An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.

**Who has it**: Intent owners and reviewers who work in a system other than the one where the specification is kept, and those who carry out the intent from either copy.

**Significance**: On one extreme, people are asked not to edit where they work, and their corrections go unmade; on the other extreme, each copy is edited freely, and those who carry out the intent act on different versions of it, each believing theirs is current.

**Impediment**: Each system holds a specification in its own form, with its own identifiers and fewer or different fields, and changes are made in both between the moments they are compared.

**Constraints**: Keep one source of truth that tools read. Carry a change made on either side to the other, whole and once. Lose no text when both sides change the same field, and show both. Keep what is particular to any one system out of what is general. Keep what identifies a private copy out of what is shared. Remove a specification only when that is explicitly asked for.

**Workarounds**: Copying text between systems by hand, a copy that people are asked not to edit, and comments carried back by whoever remembers.

**Solution ids**:
- [remote-copy-sync](#remote-copy-sync) (Remote Copy Sync)

**Ideal ids**:
- [ideal-records-edited-where-people-work](../../structure/intent_registry/RECORDS.md#ideal-records-edited-where-people-work) (Effortless correction)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### remote-copy-sync

<!-- esoi-base: name=78bee428 description=49b65ed8 purpose=77070e14 approach=abbbbe77 application_question=824dc68a out_of_scope=67d6610f measures_of_success=5fc50f5c milestones=1eb35e6c knowledge=ae852a42 parameters=a2e061e5 inputs=6a729be0 outputs=44d19324 effects=88772735 usage_notes=fbf591e3 problem_ids=afba5eff ideal_ids=6f96074a metric_ids=1022579e interface_name=b96231a7 implementations=98f24463 selected=dc9996e6 authoritative_metric_id=1022579e delegates_to=ea8b5c0f change_driver=bf22eee9 -->

> Chosen now: [Two-way sync through an adapter](#remote-copy-syncadapter_sync) (it is the one selected).

**Name**: Remote Copy Sync

**Description**: People correct an intent where they already work, which is often not where its specification is kept. A copy of the specification lives in the system people use, and the two are kept in step in both directions, so a correction made there reaches the source of truth and a change made at the source reaches them. Each field is compared with what both sides held when they last agreed, so changes to different fields both stay, and a field changed on both sides is shown with both texts and neither is lost. What is particular to the other system stays with that system, so the same synchronization serves any system people work in.

**Purpose**: Let people correct an intent specification in the system where they already work.

**Approach**: Match each specification with its copy, merge field by field against what both sides last agreed on, carry every change to the other side, and report every conflict with both texts.

**Application question**: In which other system do people read and correct your intent specification?

**Out of scope**: Deciding between two people's conflicting corrections; both are shown and a person decides. It's also not the connection to any particular system, which belongs to whoever uses that system.

**Measures of success**: The rate at which a change made on either side reaches the other whole, with no text lost.

**Milestones**:
1. In every situation tested (a change on one side, changes to different fields on each side, the same field changed on both, a specification added or removed, and a lost match between the copies), each change reaches the other side whole and no text is lost. [met: 2026-12-13]
2. One real copy, in a system people already use, is kept in step through a connection written outside this library over 30 changes made on both sides in the course of real work, with no text lost.
3. All of 3 intent owners who correct their specifications in another system for a month find every correction in the source of truth and every conflict shown with both texts.

**Knowledge**:
- Two copies can be reconciled without loss only by comparing each with the state they last agreed on, so that state is kept from one sync to the next. *(theory; Balasubramaniam and Pierce, What is a File Synchronizer?, 1998)* <!-- k-remote-copy-sync-1 -->
- Keeping what is particular to an outside system behind an adapter lets one core serve any such system, so no system's particulars enter what is general. *(perspective; Ports and adapters: Cockburn, Hexagonal Architecture, 2005)* <!-- k-remote-copy-sync-2 -->

**Parameters**: The adapter for the other system and its options, the intent, which side takes effect in a conflict, and whether removals apply.

**Inputs**: The specifications of one intent, and their copy read through the adapter.

**Outputs**: Changed specifications on both sides, the match between them, and a report of conflicts.

**Effects**: Writes the specification files, calls the adapter to create, update and remove in the other system, and writes the state of the last sync.

**Usage notes**: Name the adapter under `[remote]` in esoi.toml, then run `esoi remote status`, and `pull`, `push` or `sync`. What an adapter must provide is in docs/reference/remote-sync.md.

**Problem ids**:
- [prob-remote-copy-drifts](#prob-remote-copy-drifts) (Copies of an intent drift apart)
- [prob-record-hand-editing-is-hard](../../structure/intent_registry/RECORDS.md#prob-record-hand-editing-is-hard) (Correction out of reach)

**Ideal ids**:
- [ideal-records-edited-where-people-work](../../structure/intent_registry/RECORDS.md#ideal-records-edited-where-people-work) (Effortless correction)

**Metric ids**:
- [metric-remote-sync-fidelity](#metric-remote-sync-fidelity) (Sync fidelity)

**Interface name**: RemoteCopySyncing

**Implementations**:
- [adapter_sync](#remote-copy-syncadapter_sync) (Two-way sync through an adapter)
- [export_only](#remote-copy-syncexport_only) (One-way export)

**Selected**: [adapter_sync](#remote-copy-syncadapter_sync) (Two-way sync through an adapter)

**Authoritative metric id**: [metric-remote-sync-fidelity](#metric-remote-sync-fidelity) (Sync fidelity)

**Delegates to**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [review-tracker](../review_tracker/RECORDS.md#review-tracker) (Review Tracker)

**Change driver**: the other system's data model or interface

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### remote-copy-sync:adapter_sync

<!-- esoi-base: solution_id=c1105401 name=0f669a5b description=94261867 advantages=f214d709 disadvantages=d23324d2 artifacts=6ff471fc -->

**Solution id**: [remote-copy-sync](#remote-copy-sync) (Remote Copy Sync)

**Name**: Two-way sync through an adapter

**Description**: The specifications of one intent are kept in step, both ways, with a copy in another system that people edit. Each specification is matched with its copy through a kept map of identifiers, each field is merged against what both sides held at the last sync, connections between specifications are translated through the map, and a specification added on either side is created on the other; a removal is only reported unless it is asked for. When the same field changed on both sides, the other system's text takes effect by default and the local text is kept in a report of conflicts. Everything particular to the other system is behind an adapter that the repository names in its configuration, and an adapter that keeps the copy in a file serves as the worked example.

**Advantages**: People correct where they already work, in any system an adapter can read, and the library learns nothing about that system. A field edited there and another edited here both stay. The copy may hold fewer fields than the specification without the rest being lost.

**Disadvantages**: Each system needs an adapter that someone writes and keeps. The map of identifiers and the state of the last sync must be kept, and losing them means matching again by name. With two places to edit, disagreement arises that only the report of conflicts shows.

**Artifacts**:
- [implementations/python/esoi/understanding/remote_copy_sync/interface.py::AdapterSync](interface.py)
- $ esoi remote status | what differs between the two sides

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### remote-copy-sync:export_only

<!-- esoi-base: solution_id=c1105401 name=d84104b4 description=1a07cbb5 advantages=cc69a520 disadvantages=fed5fd53 -->

**Solution id**: [remote-copy-sync](#remote-copy-sync) (Remote Copy Sync)

**Name**: One-way export

**Description**: A copy of the specifications that can only be read is written to the other system at each change. People read and comment there, and a person applies what the comments say to the specifications.

**Advantages**: There is no matching, merging or conflict, so it's simple to build and can't overwrite anything at the source.

**Disadvantages**: A correction made in the other system reaches the specification only through a person's hand, so corrections are delayed or lost, and people stop making them. The copy is out of date between exports.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-remote-sync-fidelity

<!-- esoi-base: name=0d974236 purpose=bc0cbcab record=c297ddb3 limitations=c65bf11e cascading_conditionals=7b2d0037 solution_ids=c1105401 command=cd95b00f parent_metric_ids=365222e8 run_policy_ids=a8083038 cascading_conditionals_instruction=f336dd0d cascading_conditionals_rating=44136fa3 cascading_conditionals_pass=92402d57 cascading_conditionals_when=fe747d25 expiration=b3021689 -->

**Name**: Sync fidelity

**Purpose**: Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.

**Record**: The share of situations (a change on one side, changes to different fields on each side, the same field changed on both, a specification added or removed, a lost match between the copies) in which every change reaches the other side whole and no text is lost.

**Limitations**: Without a real system, the copy is kept in a file, so the limits of a real system (how often it may be called, the types of its fields, removals it makes itself) are not seen. It sees that text arrives, not whether people then correct more where they work.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: The focused tests are run against a copy kept in a file: a change on either side reaches the other once and whole, a field changed on both sides loses neither text, a lost match is recovered and reported before anything is written, and a removal waits to be asked for.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and when the sync changes.
- human [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=human]
  - **Instruction**: A person edits one field in a real copy, in a system they already use, syncs, and looks for their edit in the specification and for a change made at the source in the copy.
  - **Pass**: Both are found whole.
  - **When**: After the offline tier passes, once an adapter for a real system exists.
- thirty-changes [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: One real copy is kept in step over thirty changes made on both sides in the course of real work, and every change and every conflict is accounted for.
  - **When**: After the one edit passes.

**Solution ids**:
- [remote-copy-sync](#remote-copy-sync) (Remote Copy Sync)

**Command**: python -m pytest implementations/python/tests/test_remote_sync.py -q

**Parent metric ids**:
- [metric-record-editability](../../structure/intent_registry/RECORDS.md#metric-record-editability) (Specification editability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

**Expiration**: Results expire when how specifications are matched or fields are merged changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
