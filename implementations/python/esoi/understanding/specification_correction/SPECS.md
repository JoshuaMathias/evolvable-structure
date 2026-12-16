# Specifications of specification_correction

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../SPECS.md#understanding)

## Problems

### prob-spec-hand-editing-is-hard

<!-- esoi-base: name=f5c5ff2d description=e4d6a94e who_has_it=9db03f20 significance=5300770e impediment=1606ffd8 constraints=920bd390 workarounds=7d788954 solution_ids=5d37554d ideal_ids=af071723 parent_problem_ids=4013cee1 -->

**Name:** Correction out of reach

**Description:** An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.

**Who has it:** Intent owners, and those who review or correct specifications on their behalf.

**Significance:** On one extreme, corrections are put off, and the specification drifts from what its owner means while work continues to proceed from it; on the other extreme, a correction made in haste overwrites another's change or is itself overwritten, and trust in correcting is lost. Each correction lost is also lost to how future specifications are written.

**Impediment:** A specification is one source of truth for people and tools at once: tools need a strict form kept in a fixed place, while people correct in passing, wherever they already read and work.

**Constraints:** Let a person correct a single field where they already read it, in the time it takes to notice the fault. Change only what the person changed. Keep both changes when a person and another contributor change the same specification, and show both when they change the same field. Keep a person's change distinguishable from one made by AI on their behalf. Keep one source of truth.

**Workarounds:** Asking someone who knows the form to make the change, leaving a comment to be applied later, editing a copy and carrying it back by hand, and correcting the work instead of the specification.

**Solution ids:**
- [specification-correction](#specification-correction) (Specification correction)
- [remote-copy-sync](../remote_copy_sync/SPECS.md#remote-copy-sync) (Remote copy sync)

**Ideal ids:**
- [ideal-specs-edited-where-people-work](#ideal-specs-edited-where-people-work) (Effortless correction)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Ideals

### ideal-specs-edited-where-people-work

<!-- esoi-base: name=8a5b238f principle=5274af14 state_description=40b11a1c hints_of_measurement=0d0d3f94 problem_ids=0d3c10a1 solution_ids=5d37554d parent_ideal_ids=ade3d4a6 -->

**Name:** Effortless correction

**Principle:** A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.

**State description:** I am reading a letter that will go out under my name, one of many pages on my desk, and a word in it is not what I mean. I cross it out and write the right one above it with the pen already in my hand, and keep reading. I don't look for the original or ask who keeps it. By evening the page has come back in a clean copy with my word in it and my initials beside it. A sentence further down has changed too, by another hand, and both changes are there. On one line where we each wrote something different, our words stand side by side, waiting for me. In the next letter that arrives, the word is already right.

**Hints of measurement:** The time from noticing a fault in a specification to its correction being in effect declines toward the time it takes to write the correction, while changes lost or overwritten stay at none and the share of corrections made by intent owners themselves rises.

**Problem ids:**
- [prob-spec-hand-editing-is-hard](#prob-spec-hand-editing-is-hard) (Correction out of reach)
- [prob-remote-copy-drifts](../remote_copy_sync/SPECS.md#prob-remote-copy-drifts) (Copies of a specification drift apart)

**Solution ids:**
- [specification-correction](#specification-correction) (Specification correction)
- [remote-copy-sync](../remote_copy_sync/SPECS.md#remote-copy-sync) (Remote copy sync)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### specification-correction

<!-- esoi-base: name=c854aa61 approach=4e2fb464 purpose=367ec39e description=aeb23aad out_of_scope=d4d8e3ef measures_of_success=6bc9eab7 milestones=8afbb588 knowledge=6bd431d4 parameters=f1ce64b9 inputs=53f07abe outputs=67c7346e effects=79dd8b82 usage_notes=e7cb02eb application_question=4922ed9e problem_ids=f646955c ideal_ids=af071723 metric_ids=f8b4b66b interface_name=8403cb56 implementations=1573c289 selected=1573c289 parent_problem_ids=4013cee1 parent_ideal_ids=ade3d4a6 authoritative_metric_id=f8b4b66b delegates_to=a5801e14 change_driver=59e094f3 milestones_sentence=6205425d -->

> Chosen now: [Field-by-field correction](#specification-correctionspecs_page) (it is the one selected).

**Name:** Specification correction

**Approach:** Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime.

**Purpose:** Let an intent owner correct a specification at the moment and place they notice a fault.

**Description:** An intent owner's correction is worth most at the moment they notice a fault, and it is lost when making it costs more than noticing. A specification is corrected where it is read: its owner changes the words in front of them, and the change reaches the one source of truth as that field alone, marked as theirs. A change made elsewhere in the meantime stays beside it, and where two changes meet in the same field, both are shown for a person to decide. A correction of words written on the owner's behalf is kept with what it replaced, so later writing can learn from it.

**Out of scope:** Deciding what a specification should say, or whether a correction improves it.

**Measures of success:** The share of corrections that take effect at the first attempt where the person already reads, with only what they changed reaching the specification and nothing lost, and the steps each takes from noticing the fault.

**Milestones:**
- offline-tier-specification [metric=metric-spec-editability@tier-2]
  - **Sentence:** The offline tier of Specification editability passes: every kind of change (a field, a long field, a new specification, a field of the intent itself) reaches its specification alone, and a change made elsewhere in the meantime is never overwritten.
- tier-passes-simulated [metric=metric-spec-editability@tier-4]
  - **Sentence:** Tier 4 passes: for all of 5 simulated intent owners, each shown a specification with one fault, the correction is in effect at the first attempt and in fewer steps than with the best available baseline.
- final-tier-people [metric=metric-spec-editability@tier-final]
  - **Sentence:** The final tier: all of 3 people correct a field of their own intent at the first attempt, where they already read it, and indicate they would correct that way again.

**Knowledge:**
- Comparing each side with what both last held tells a person's edit from a change made elsewhere, so neither overwrites the other. *(theory; Three-way merge: Khanna, Kunal and Pierce, A Formal Investigation of Diff3, 2007)* <!-- k-specification-correction-1 -->
- Human corrections are recorded separately from AI's words and learned from, so every correction is marked with who made it and kept with what it replaced. *(assumption; Chosen by the author; principle 10 in the skill)* <!-- k-specification-correction-2 -->

**Parameters:** Who is making the change, and which side to keep where two changes meet in one field.

**Inputs:** A person's correction to a specification, made where they read it.

**Outputs:** The specification with the corrected field alone changed, and a report of corrections not yet applied or in conflict.

**Effects:** Writes the corrected field into the specification with who made it, and keeps what it replaced when the earlier words were written on the owner's behalf.

**Usage notes:** Correct where the fault is noticed, at the moment it is noticed.

**Application question:** What do you want to correct in a specification, and whose words should stand if the same field was changed elsewhere meanwhile?

**Problem ids:**
- [prob-spec-hand-editing-is-hard](#prob-spec-hand-editing-is-hard) (Correction out of reach)

**Ideal ids:**
- [ideal-specs-edited-where-people-work](#ideal-specs-edited-where-people-work) (Effortless correction)

**Metric ids:**
- [metric-spec-editability](#metric-for-specification-correction)

**Interface name:** SpecificationCorrecting

**Implementations:**
- [specs_page](#specification-correctionspecs_page) (Field-by-field correction)

**Selected:** [specs_page](#specification-correctionspecs_page) (Field-by-field correction)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Authoritative metric id:** [metric-spec-editability](#metric-for-specification-correction)

**Delegates to:**
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Intent registry)
- [specification-writing](../specification_writing/SPECS.md#specification-writing) (Specification writing)

**Change driver:** alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Governs metric ids.

## Implementations

### specification-correction:specs_page

<!-- esoi-base: name=5336cdcf description=56ed74fc advantages=2a4b32a7 disadvantages=1467e112 artifacts=ea4b97bb solution_id=ada43266 uses_solution_ids=95cdbfdf -->

**Name:** Field-by-field correction

**Description:** Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification. Each field is compared with the text the page was generated from, which tells a person's edit, a change made elsewhere and a conflict between the two apart, so neither overwrites the other. A new section becomes a new specification. Where no page is open, one field of a specification is changed by naming its id alone, and an unknown field is refused with the valid ones named. Both ways mark who made the change and verify the specification at once after it.

**Advantages:** Specifications are read and corrected as one linked document, in the repository where the work itself is reviewed, so a correction takes no knowledge of how specifications are kept. Because fields merge one by one, a person's edit and a change made elsewhere to the same specification both stay. Because a change by id needs only the id, a person, a script or an AI corrects one field without opening a page.

**Disadvantages:** An edit on a page takes effect only once the page is applied, so a correction can wait unnoticed until then. An editor that reformats the page unusually can produce text that is reported instead of applied. A change by id is made from a command line, so a person who reads elsewhere must come to it.

**Artifacts:**
- [implementations/python/esoi/understanding/specification_correction/interface.py::EditablePage](interface.py)
- [implementations/python/esoi/understanding/specification_correction/spec_page_commands.py](spec_page_commands.py) | the commands that find, show and change one specification by id
- $ esoi specs pages | writes the page of each folder
- $ esoi specs apply | writes a person's edits on a page into the specifications
- $ esoi specs where | says where a specification is kept
- $ esoi specs set | changes one field by id
- $ esoi specs edit | changes several fields by id from an edited document

**Solution id:** [specification-correction](#specification-correction) (Specification correction)

**Uses solution ids:**
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Intent registry)
- [readable-specs](../readable_specs/SPECS.md#readable-specs) (Readable specifications)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Specification correction

<!-- esoi-base: purpose=7c0bf17e cascading_conditionals=01422fb8 expiration=a289ad77 solution_ids=ada43266 measuring_solution_ids=f9af250c parameters=27ed4339 command=6b937dc5 parent_metric_ids=14f44a54 run_policy_ids=a8083038 cascading_conditionals_instruction=3031478d cascading_conditionals_pass=43b23061 cascading_conditionals_when=97151f60 -->

**Metric id:** metric-spec-editability · **Measures:** [specification-correction](#specification-correction)

> **Formula:** The share of corrections evaluated that take effect at the first attempt, with only what was changed reaching the specification and no other change lost; the steps each took from noticing the fault...

**Formula:**

> **Measured by:**
>
> - **Scripted check** ([scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check)): Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

**Purpose:** The share of corrections evaluated that take effect at the first attempt, with only what was changed reaching the specification and no other change lost; the steps each took from noticing the fault are kept beside it.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an intent owner's correction take effect with as little effort as noticing the fault, changing only what they changed, with nothing lost, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost on every kind of change (a field, a long field, a new specification, a field of the intent itself): only what was changed reaches the specification, an edit is told from a change made elsewhere in the meantime, and a field changed on both sides loses neither text.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and when the way of correcting changes.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated intent owner, shown a specification with one fault where they would read it, corrects it with the way of correcting and with the best available baseline.
  - **Pass:** The correction takes effect at the first attempt, in fewer steps than with the baseline.
  - **When:** After the offline tier passes.
- five-owners [sample=sample:5 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Five simulated intent owners of differing habit do the same, each on a different kind of change.
  - **Pass:** All five corrections take effect at the first attempt, each in fewer steps than with the baseline.
  - **When:** After one owner passes.
- human [sample=sample:3 | real=yes | tier=final | by=human]
  - **Instruction:** Three people each correct a field of their own intent with the way of correcting, where they already read it, and say whether they would correct that way again.
  - **When:** After five owners pass.

**Expiration:** Results expire when the way of correcting changes; a tier's result otherwise stands.

**Solution ids:**
- [specification-correction](#specification-correction) (Specification correction)

**Measuring solution ids:**
- [scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check) (Scripted check)

**Parameters:**

- **Scripted check** ([scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check))
  - **Question:** Which written promises must be checked by script?
  - **Answer:** Promises: a correction takes effect at the first attempt, only what was changed reaches the specification, and no other change is lost. Scripts: python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_spec_pages.py -q; the steps each correction took from noticing the fault are kept beside the result. Ensures: Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost. Limits: It counts whether a correction took effect and what it cost, not whether the correction improved the specification. A simulated intent owner notices and corrects differently from a person.

**Command:** python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_spec_pages.py -q

**Parent metric ids:**
- [metric-intent-fidelity](../../SPECS.md#metric-for-pragmatic-understanding-intent-fidelity)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
