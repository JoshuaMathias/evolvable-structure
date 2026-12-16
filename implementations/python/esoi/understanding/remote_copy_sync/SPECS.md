# Specifications of remote_copy_sync

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../SPECS.md#understanding)

## Problems

### prob-remote-copy-drifts

<!-- esoi-base: name=e58a24e1 description=b0e58e90 who_has_it=c4981a86 significance=d66e993b impediment=f1154304 constraints=e0b5ba5f workarounds=5748a324 solution_ids=c1105401 ideal_ids=af071723 parent_problem_ids=4013cee1 -->

**Name:** Copies of a specification drift apart

**Description:** An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.

**Who has it:** Intent owners and reviewers who work in a system other than the one where the specification is kept, and those who carry out the intent from either copy.

**Significance:** On one extreme, people are asked not to edit where they work, and their corrections go unmade; on the other extreme, each copy is edited freely, and those who carry out the intent act on different versions of it, each believing theirs is current.

**Impediment:** Each system holds a specification in its own form, with its own identifiers and fewer or different fields, and changes are made in both between the moments they are compared.

**Constraints:** Lose no correction and no text that either side wrote. Leave everyone who carries out the intent acting on one version. Serve any system people work in.

**Workarounds:** Copying text between systems by hand, a copy that people are asked not to edit, and comments carried back by whoever remembers.

**Solution ids:**
- [remote-copy-sync](#remote-copy-sync) (Remote copy sync)

**Ideal ids:**
- [ideal-specs-edited-where-people-work](../specification_correction/SPECS.md#ideal-specs-edited-where-people-work) (Effortless correction)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### remote-copy-sync

<!-- esoi-base: name=a81e8ead approach=e84c1824 purpose=77070e14 description=7af0495d out_of_scope=b66993af measures_of_success=5fc50f5c milestones=53ee01ae knowledge=09438018 parameters=e7a51fbd inputs=0833e3b1 outputs=ea528d6a effects=587d489d usage_notes=d82c1b28 application_question=27b9764f problem_ids=73ea429b ideal_ids=af071723 metric_ids=1022579e interface_name=b96231a7 implementations=98f24463 selected=dc9996e6 authoritative_metric_id=1022579e delegates_to=841740c4 change_driver=bf22eee9 milestones_sentence=8044610a -->

> Chosen now: [Two-way sync through an adapter](#remote-copy-syncadapter_sync) (it is the one selected).

**Name:** Remote copy sync

**Approach:** Keep a copy of an intent's specification in the system where people already work, and bring each correction made there to the source of truth, and each change at the source to the copy, with no text lost.

**Purpose:** Let people correct an intent specification in the system where they already work.

**Description:** People correct an intent where they already work, which is often not where its specification is kept. A copy of the specification lives in the system people use, and the two are kept in step, so a correction made there reaches the source of truth and a change made at the source reaches them. Nothing either side wrote is lost: where both changed the same text, both versions stay in view until the conflict is resolved. What is particular to the other system stays with that system, so any system people work in can be served.

**Out of scope:** Judging which of two conflicting corrections is right; a stated preference takes effect, and the other text is kept and shown for a person to judge. It's also not the connection to any particular system, which belongs to whoever uses that system.

**Measures of success:** The rate at which a change made on either side reaches the other whole, with no text lost.

**Milestones:**
- tier-sync-fidelity [metric=metric-remote-sync-fidelity@tier-2 | met=2026-12-13]
  - **Sentence:** Tier 2 of Sync fidelity passes: in every situation checked, each change reaches the other side whole and no text is lost, where the best available baseline, a copy that people can only read, brings no correction back unless a person carries it.
- tier-passes-person [metric=metric-remote-sync-fidelity@tier-3]
  - **Sentence:** Tier 3 passes: a person's edit in one real copy, in a system they already use, is found whole in the specification, and a change made at the source is found in the copy.
- final-tier-real [metric=metric-remote-sync-fidelity@tier-final]
  - **Sentence:** The final tier: one real copy is kept in step over 30 changes made on both sides in the course of real work, with every change and every conflict accounted for and no text lost.

**Knowledge:**
- Two copies can be reconciled without loss only by comparing each with the state they last agreed on, so that state is remembered from one reconciliation to the next. *(theory; Balasubramaniam and Pierce, What is a File Synchronizer?, 1998)* <!-- k-remote-copy-sync-1 -->
- Keeping what is particular to an outside system behind one narrow connection lets the same core serve any such system. *(perspective; Ports and adapters: Cockburn, Hexagonal Architecture, 2005)* <!-- k-remote-copy-sync-2 -->

**Parameters:** Which side's text takes effect when both changed the same field, and whether removals carry across.

**Inputs:** An intent's specification, and its copy in the other system.

**Outputs:** Both brought into step, and a report of each conflict with both texts.

**Effects:** Changes the specification at the source of truth and the copy in the other system.

**Usage notes:** Use where people read or correct an intent in a system other than the one that keeps its specification.

**Application question:** Where do people correct your intent's specification, and whose words should stand when both sides changed the same field?

**Problem ids:**
- [prob-remote-copy-drifts](#prob-remote-copy-drifts) (Copies of a specification drift apart)
- [prob-spec-hand-editing-is-hard](../specification_correction/SPECS.md#prob-spec-hand-editing-is-hard) (Correction out of reach)

**Ideal ids:**
- [ideal-specs-edited-where-people-work](../specification_correction/SPECS.md#ideal-specs-edited-where-people-work) (Effortless correction)

**Metric ids:**
- [metric-remote-sync-fidelity](#metric-for-remote-copy-sync)

**Interface name:** RemoteCopySyncing

**Implementations:**
- [adapter_sync](#remote-copy-syncadapter_sync) (Two-way sync through an adapter)
- [export_only](#remote-copy-syncexport_only) (One-way export)

**Selected:** [adapter_sync](#remote-copy-syncadapter_sync) (Two-way sync through an adapter)

**Authoritative metric id:** [metric-remote-sync-fidelity](#metric-for-remote-copy-sync)

**Delegates to:**
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Intent registry)

**Change driver:** the other system's data model or interface

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### remote-copy-sync:adapter_sync

<!-- esoi-base: name=0f669a5b description=cdb6d767 advantages=cbf9a535 disadvantages=f093e7af artifacts=a90f687c solution_id=c1105401 uses_solution_ids=841740c4 -->

**Name:** Two-way sync through an adapter

**Description:** Changes travel both ways between the specifications of one intent and a copy that people edit in another system. Each specification is paired with its copy through a kept map between the two systems' identifiers, which also translates the connections between specifications. Each field is merged against what both sides held at the last sync, by a merge that keeps what either side wrote, so changes to different fields both stay. When both sides changed the same field, one side's text takes effect (the other system's, unless stated otherwise) and the text that yields is kept in a report of conflicts. A specification added on either side is created on the other, and a removal is only reported unless it is asked for. Everything particular to the other system sits behind an adapter that whoever uses that system supplies.

**Advantages:** Because fields are merged one by one against the last agreed state, a field corrected in the other system and another changed at the source both stay. Because the other system is reached only through an adapter, any system can be served and nothing particular to it enters the library. Because a field the copy doesn't hold is left as it is, the copy may hold fewer fields than the specification.

**Disadvantages:** Each system needs an adapter that someone writes and keeps. The map of identifiers and the state of the last sync must be kept, and losing them means pairing again by name. When both sides change the same field, one text takes effect before a person has judged, by default against the text at the source, and only the report of conflicts shows it.

**Artifacts:**
- [implementations/python/esoi/understanding/remote_copy_sync/interface.py::AdapterSync](interface.py)
- $ esoi remote status | what differs between the two sides
- $ esoi remote sync | carries changes both ways (pull and push carry one way)
- [implementations/python/esoi/understanding/remote_copy_sync/remote_adapter.py::FolderAdapter](remote_adapter.py) | the worked example: an adapter whose copy is kept in files
- [docs/reference/remote-sync.md](../../../../../docs/reference/remote-sync.md) | what an adapter must provide, and how one is named in the configuration

**Solution id:** [remote-copy-sync](#remote-copy-sync) (Remote copy sync)

**Uses solution ids:**
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Intent registry)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### remote-copy-sync:export_only

<!-- esoi-base: name=d84104b4 description=1a07cbb5 advantages=cc69a520 disadvantages=38e21a4a solution_id=c1105401 baseline=d824a183 -->

**Name:** One-way export

**Description:** A copy of the specifications that can only be read is written to the other system at each change. People read and comment there, and a person applies what the comments say to the specifications.

**Advantages:** There is no matching, merging or conflict, so it's simple to build and can't overwrite anything at the source.

**Disadvantages:** A correction made in the other system reaches the specification only through a person's hand, so corrections are delayed or lost. The copy is out of date between exports.

**Solution id:** [remote-copy-sync](#remote-copy-sync) (Remote copy sync)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Remote copy sync

<!-- esoi-base: purpose=da8dbe2d cascading_conditionals=7b2d0037 expiration=e25bd58f solution_ids=c1105401 measuring_solution_ids=f9af250c parameters=99a8d3c4 command=cd95b00f parent_metric_ids=f8b4b66b run_policy_ids=a8083038 cascading_conditionals_instruction=9adde805 cascading_conditionals_rating=44136fa3 cascading_conditionals_pass=01d8f1f9 cascading_conditionals_when=fbbe038c -->

**Metric id:** metric-remote-sync-fidelity · **Measures:** [remote-copy-sync](#remote-copy-sync)

> **Formula:** The share of situations in which every change reaches the other side whole and no text is lost, over all situations evaluated: a change on one side, changes to different fields on each side, the sa...

**Formula:**

> **Measured by:**
>
> - **Scripted check** ([scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check)): Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

**Purpose:** The share of situations in which every change reaches the other side whole and no text is lost, over all situations evaluated: a change on one side, changes to different fields on each side, the same field changed on both, a specification added or removed, and the pairing between a specification and its copy lost.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would bring a correction made in either copy of an intent's specification to the other whole, with no text that either side wrote lost, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost against a stand-in for the other system: a change on either side reaches the other once and whole, a field changed on both sides loses neither text, a specification whose pairing with its copy was lost is paired again and reported before anything is written, and a removal waits to be asked for.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and when how the two sides are brought into step changes.
- human [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=human]
  - **Instruction:** A person edits one field in a real copy, in a system they already use, lets the implementation bring the two into step, and looks for their edit in the specification and for a change made at the source in the copy.
  - **Pass:** Both are found whole.
  - **When:** After the offline tier passes, once a connection to a real system exists.
- thirty-changes [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** One real copy is kept in step over thirty changes made on both sides in the course of real work, and every change and every conflict is accounted for.
  - **When:** After the one edit passes.

**Expiration:** Results expire when how a specification is paired with its copy or how fields are merged changes; a tier's result otherwise stands.

**Solution ids:**
- [remote-copy-sync](#remote-copy-sync) (Remote copy sync)

**Measuring solution ids:**
- [scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check) (Scripted check)

**Parameters:**

- **Scripted check** ([scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check))
  - **Question:** Which written promises must be checked by script?
  - **Answer:** Promises: every change reaches the other side whole and no text is lost, in each situation (a change on one side, changes to different fields on each side, the same field changed on both, a specification added or removed, the pairing between a specification and its copy lost). Scripts: python -m pytest implementations/python/tests/test_remote_sync.py -q, against a stand-in copy until a real system is paired. Ensures: Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost. Limits: Without a real system the copy is a stand-in, so the limits of a real system (how often it may be called, the types of its fields, removals it makes itself) are not seen. It sees that text arrives, not whether people then correct more where they work.

**Command:** python -m pytest implementations/python/tests/test_remote_sync.py -q

**Parent metric ids:**
- [metric-spec-editability](../specification_correction/SPECS.md#metric-for-specification-correction)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
