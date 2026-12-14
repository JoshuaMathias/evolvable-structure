# Records of specification_correction

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-record-hand-editing-is-hard

<!-- esoi-base: name=f5c5ff2d description=406e7da4 who_has_it=9db03f20 significance=5300770e impediment=1606ffd8 constraints=f4eec1fb workarounds=7d788954 solution_ids=5d37554d ideal_ids=6f96074a parent_problem_ids=4013cee1 -->

**Name**: Correction out of reach

**Description**: An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because the specification is kept in a form and a place made for tools.

**Who has it**: Intent owners, and those who review or correct specifications on their behalf.

**Significance**: On one extreme, corrections are put off, and the specification drifts from what its owner means while work continues to proceed from it; on the other extreme, a correction made in haste overwrites another's change or is itself overwritten, and trust in correcting is lost. Each correction lost is also lost to how future specifications are written.

**Impediment**: A specification is one source of truth for people and tools at once: tools need a strict form kept in a fixed place, while people correct in passing, wherever they already read and work.

**Constraints**: Let a person correct a single field where they already work, in the time it takes to notice the fault. Change only what the person changed. Keep both changes when a person and another contributor change the same specification, and show both when they change the same field. Keep a person's change distinguishable from AI's. Keep one source of truth that tools read.

**Workarounds**: Asking someone who knows the form to make the change, leaving a comment to be applied later, editing a copy and carrying it back by hand, and correcting the work instead of the specification.

**Solution ids**:
- [specification-correction](#specification-correction) (Specification correction)
- [remote-copy-sync](../remote_copy_sync/RECORDS.md#remote-copy-sync) (Remote copy sync)

**Ideal ids**:
- [ideal-records-edited-where-people-work](#ideal-records-edited-where-people-work) (Effortless correction)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-records-edited-where-people-work

<!-- esoi-base: name=8a5b238f principle=1268d20f state_description=40b11a1c hints_of_measurement=0d0d3f94 problem_ids=c6e064bd solution_ids=5d37554d parent_ideal_ids=ade3d4a6 -->

**Name**: Effortless correction

**Principle**: An intent owner's correction is among their most valuable contributions, since it improves both the specification and how future specifications are written. A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.

**State description**: I am reading a letter that will go out under my name, one of many pages on my desk, and a word in it is not what I mean. I cross it out and write the right one above it with the pen already in my hand, and keep reading. I don't look for the original or ask who keeps it. By evening the page has come back in a clean copy with my word in it and my initials beside it. A sentence further down has changed too, by another hand, and both changes are there. On one line where we each wrote something different, our words stand side by side, waiting for me. In the next letter that arrives, the word is already right.

**Hints of measurement**: The time from noticing a fault in a specification to its correction being in effect declines toward the time it takes to write the correction, while changes lost or overwritten stay at none and the share of corrections made by intent owners themselves rises.

**Problem ids**:
- [prob-record-hand-editing-is-hard](#prob-record-hand-editing-is-hard) (Correction out of reach)
- [prob-remote-copy-drifts](../remote_copy_sync/RECORDS.md#prob-remote-copy-drifts) (Copies of an intent drift apart)

**Solution ids**:
- [specification-correction](#specification-correction) (Specification correction)
- [remote-copy-sync](../remote_copy_sync/RECORDS.md#remote-copy-sync) (Remote copy sync)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### specification-correction

<!-- esoi-base: name=c854aa61 description=aeb23aad purpose=367ec39e approach=4e2fb464 application_question=e3dea7b5 out_of_scope=c921b6a4 measures_of_success=ad5bbb23 milestones=c49cf3a1 knowledge=6bd431d4 parameters=42fe110b inputs=53f07abe outputs=d8afd812 effects=79dd8b82 usage_notes=482a22ef problem_ids=11296a63 ideal_ids=6f96074a metric_ids=365222e8 interface_name=8403cb56 implementations=3acd16a7 selected=deabe1fc parent_problem_ids=4013cee1 parent_ideal_ids=ade3d4a6 authoritative_metric_id=365222e8 delegates_to=f7270074 change_driver=59e094f3 -->

> Chosen now: [Editable specification page per folder](#specification-correctionrecords_page) (it is the one selected).

**Name**: Specification correction

**Description**: An intent owner's correction is worth most at the moment they notice a fault, and it is lost when making it costs more than noticing. A specification is corrected where it is read: its owner changes the words in front of them, and the change reaches the one source of truth as that field alone, marked as theirs. A change made elsewhere in the meantime stays beside it, and where two changes meet in the same field, both are shown for a person to decide. A correction of words written on the owner's behalf is kept with what it replaced, so later writing can learn from it.

**Purpose**: Let an intent owner correct a specification at the moment and place they notice a fault.

**Approach**: Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime.

**Application question**: Where do you correct a specification?

**Out of scope**: Deciding what a specification should say, or whether a correction improves it. It's also not holding the specifications, keeping a copy in another system in step, or choosing between two people's conflicting words; both are shown and a person decides.

**Measures of success**: The share of kinds of correction that a person makes where they already read a specification, with only what they changed reaching it and nothing lost.

**Milestones**:
1. Every kind of change tested (a field, a long field, a new specification, a field of the intent itself) reaches its specification alone, and a change made elsewhere in the meantime is never overwritten.
2. For all of 5 simulated intent owners, each shown a specification with one fault, the correction is in effect in fewer steps than with the best available baseline.
3. All of 3 people correct a field of their own intent at the first attempt, where they already read it, and indicate they would correct that way again.

**Knowledge**:
- Comparing each side with what both last held tells a person's edit from a change made elsewhere, so neither overwrites the other. *(theory; Three-way merge: Khanna, Kunal and Pierce, A Formal Investigation of Diff3, 2007)* <!-- k-specification-correction-1 -->
- Human corrections are recorded separately from AI's words and learned from, so every correction is marked with who made it and kept with what it replaced. *(assumption; Chosen by the author; principle 10 in the skill)* <!-- k-specification-correction-2 -->

**Parameters**: Who is making the change, and which text to prefer where two changes meet in one field.

**Inputs**: A person's correction to a specification, made where they read it.

**Outputs**: A page of every specification on which any field can be corrected, the specification with the corrected field alone changed, and a report of corrections not yet applied or in conflict.

**Effects**: Writes the corrected field into the specification with who made it, and keeps what it replaced when the earlier words were written on the owner's behalf.

**Usage notes**: Edit a field on a RECORDS.md page and run `esoi records apply`, or change one field with `esoi records set ID FIELD VALUE`. `esoi records pages --check` reports a page with corrections not yet applied.

**Problem ids**:
- [prob-record-hand-editing-is-hard](#prob-record-hand-editing-is-hard) (Correction out of reach)

**Ideal ids**:
- [ideal-records-edited-where-people-work](#ideal-records-edited-where-people-work) (Effortless correction)

**Metric ids**:
- [metric-record-editability](#metric-record-editability) (Specification editability)

**Interface name**: SpecificationCorrecting

**Implementations**:
- [records_page](#specification-correctionrecords_page) (Editable specification page per folder)
- [edit_by_id](#specification-correctionedit_by_id) (One specification found and changed by id)

**Selected**: [records_page](#specification-correctionrecords_page) (Editable specification page per folder)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

**Authoritative metric id**: [metric-record-editability](#metric-record-editability) (Specification editability)

**Delegates to**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)
- [remote-copy-sync](../remote_copy_sync/RECORDS.md#remote-copy-sync) (Remote copy sync)
- [specification-writing](../specification_writing/RECORDS.md#specification-writing) (Specification writing)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Governs metric ids.

## Implementations

### specification-correction:records_page

<!-- esoi-base: solution_id=ada43266 name=07d106c2 description=4b821c8c advantages=2664a326 disadvantages=0663c29b artifacts=b2ac8484 uses_solution_ids=8a7e5b59 -->

**Solution id**: [specification-correction](#specification-correction) (Specification correction)

**Name**: Editable specification page per folder

**Description**: Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template, lists as bullets, and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification: each field is compared with what the page held when it was generated, so a person's edit, a change made elsewhere and a conflict between the two are told apart, and neither overwrites the other. A new section becomes a new specification. A page with edits not yet applied, and a page out of date, are each reported.

**Advantages**: Specifications are read and corrected as one linked document in the place where a team already reviews work, so a correction takes no knowledge of how specifications are kept. Because fields merge one by one, a person's edit and a change made elsewhere to the same specification both stay. A change by a person is marked as the person's.

**Disadvantages**: An edit takes effect only once the page is applied, so a correction can wait unnoticed until then. An editor that reformats the page unusually can produce text that is reported instead of applied.

**Artifacts**:
- [implementations/python/esoi/understanding/specification_correction/interface.py::EditablePage](interface.py)
- $ esoi records pages | writes the page of each folder
- $ esoi records apply | writes a person's edits on a page into the specifications
- $ esoi records show ID | displays one specification as a document

**Uses solution ids**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)
- [readable-records](../readable_records/RECORDS.md#readable-records) (Readable specifications)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### specification-correction:edit_by_id

<!-- esoi-base: solution_id=ada43266 name=911b06a5 description=8af1e722 advantages=d7b4ff57 disadvantages=b70c268b artifacts=b36a7440 uses_solution_ids=841740c4 -->

**Solution id**: [specification-correction](#specification-correction) (Specification correction)

**Name**: One specification found and changed by id

**Description**: Any specification of an intent, the intent itself included, is found by its id alone: one command says where it is kept, another shows it as a document, and another changes one field of it, or several from an edited document. One locator and one writer serve every tool that changes a specification, so only the field asked for changes, an unknown field is refused with the valid ones named, who made the change is marked, and the specification is verified at once after the change.

**Advantages**: Because the id is all that is needed, whoever knows what to change need not know how or where specifications are kept. Because every tool writes through the same writer, a change by a person, a script or an AI behaves identically and touches nothing else.

**Disadvantages**: It serves someone who already knows which specification to change, and it shows one at a time, not the network around it. It is used from a command line, so a person who works elsewhere must come to it.

**Artifacts**:
- [implementations/python/esoi/understanding/specification_correction/record_page_commands.py](record_page_commands.py) | the commands that find, show and change one specification by id
- [implementations/python/esoi/structure/intent_registry/rowedit.py](../../structure/intent_registry/rowedit.py) | the one locator and one writer of a specification
- $ esoi records where | says where a specification is kept
- $ esoi records show | shows it as a document
- $ esoi records set | changes one field
- $ esoi records edit | changes several fields from an edited document

**Uses solution ids**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-record-editability

<!-- esoi-base: name=3ba1f9d4 purpose=276845b0 record=eee13f18 limitations=7df5b674 cascading_conditionals=929e854f solution_ids=ada43266 command=600448a7 parent_metric_ids=14f44a54 run_policy_ids=a8083038 cascading_conditionals_instruction=d90b05ca cascading_conditionals_rating=44136fa3 cascading_conditionals_pass=e7db7da0 cascading_conditionals_when=8491f616 expiration=30812c82 -->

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
- [specification-correction](#specification-correction) (Specification correction)

**Command**: python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_record_pages.py implementations/python/tests/test_remote_sync.py -q

**Parent metric ids**:
- [metric-intent-fidelity](../../RECORDS.md#metric-intent-fidelity) (Intent fidelity)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when a way of editing changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
