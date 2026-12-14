# Records of remote_copy_sync

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-remote-copy-drifts

<!-- esoi-base: name=df22f985 description=4edf1af8 who_has_it=7f1705b5 significance=3c2c03fb impediment=e1dff724 constraints=bb13942d workarounds=850c7674 solution_ids=c1105401 ideal_ids=6f96074a parent_problem_ids=4013cee1 -->

**Name**: A remote copy of the records drifts

**Description**: A copy of an intent's records that people edit in another system drifts from the repository: edits made there do not reach the records, and changes made here overwrite them, so two versions of one intent are kept and reconciled by hand.

**Who has it**: Owners and reviewers who work in a system other than the repository, and the people who keep the repository's records true.

**Significance**: The version people read and the version code reads differ, so a correction made where people work is lost or noticed late, and a reviewer stops trusting either copy.

**Impediment**: The other system numbers its records differently, holds fewer fields than the records have, edits one field while the repository edits another, and may delete or add records on its own.

**Constraints**: The CSV files stay what code reads; a field changed on both sides must not lose either text; the state that maps ids stays out of a public repository; no outside system specific to one adopter belongs in the library.

**Workarounds**: Copying text between the two by hand; an export that people are asked not to edit; the review tracker sheet, where only review columns flow back.

**Solution ids**:
- [remote-copy-sync](#remote-copy-sync) (Remote Copy Sync)

**Ideal ids**:
- [ideal-records-edited-where-people-work](../../structure/intent_registry/RECORDS.md#ideal-records-edited-where-people-work) (Records edited where people work)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### remote-copy-sync

<!-- esoi-base: name=78bee428 description=159c9d3c purpose=e36ff87c approach=4c377e36 out_of_scope=af6c1031 measures_of_success=25e785c6 milestones=6295aae1 parameters=6185503c inputs=f4d885f1 outputs=d0806808 effects=d0b6d7a2 usage_notes=50d7efdc problem_ids=afba5eff ideal_ids=6f96074a metric_ids=1022579e interface_name=b96231a7 implementations=98f24463 selected=dc9996e6 delegates_to=ea8b5c0f change_driver=bf22eee9 -->

> Chosen now: [Sync through an adapter](#remote-copy-syncadapter_sync) (it is the one selected).

**Name**: Remote Copy Sync

**Description**: Keeps the records of an intent in step with a copy that another system holds and people edit, so a person corrects a record where they already work, the correction reaches the repository, a change here reaches them, and neither side overwrites the other.

**Purpose**: Keep the records of one intent in step, both ways, with a copy that people edit in another system.

**Approach**: Match records through a map of ids, merge each field against what both sides held at the last sync, and leave what is specific to the other system to an adapter.

**Out of scope**: Holding the records, which stay in the CSV files for code to read; any one outside system, whose adapter belongs to the application that uses it; choosing between two people's conflicting edits.

**Measures of success**: A person edits a field in the other system and finds it in the records after one pull; a change here reaches them after one push; no text either side wrote is lost; a lost map of ids is recovered by reported matches. Standing conditions: A conflict is listed with both texts and the state that maps ids stays out of version control.

**Milestones**:
1. Remote sync fidelity: a field edited remotely and another edited here both survive, a field changed on both sides loses neither text, a first sync with no map of ids recovers its matches and reports them before writing, and the focused sync tests pass. [met: 2026-12-13]
2. One adapter written outside this library keeps a real copy of an intent in step.

**Parameters**: The adapter (`module:factory`) and its options, the intent, which side wins a conflict, whether deletions apply.

**Inputs**: The records of one intent and the remote copy read through the adapter.

**Outputs**: Changed records here and there, a map of ids, a conflicts report.

**Effects**: Writes CSV files, calls the adapter's create, update and remove, and writes the state file.

**Usage notes**: Configure `[remote]` in esoi.toml, then run `esoi remote status`, and `pull`, `push` or `sync`; the contract is in docs/reference/remote-sync.md.

**Problem ids**:
- [prob-remote-copy-drifts](#prob-remote-copy-drifts) (A remote copy of the records drifts)
- [prob-record-hand-editing-is-hard](../../structure/intent_registry/RECORDS.md#prob-record-hand-editing-is-hard) (Editing one record by hand is hard)

**Ideal ids**:
- [ideal-records-edited-where-people-work](../../structure/intent_registry/RECORDS.md#ideal-records-edited-where-people-work) (Records edited where people work)

**Metric ids**:
- [metric-remote-sync-fidelity](#metric-remote-sync-fidelity) (Remote sync fidelity)

**Interface name**: RemoteCopySyncing

**Implementations**:
- [adapter_sync](#remote-copy-syncadapter_sync) (Sync through an adapter)
- [export_only](#remote-copy-syncexport_only) (One-way export)

**Selected**: [adapter_sync](#remote-copy-syncadapter_sync) (Sync through an adapter)

**Delegates to**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [review-tracker](../review_tracker/RECORDS.md#review-tracker) (Review Tracker)

**Change driver**: the other system's data model or interface

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Knowledge, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### remote-copy-sync:adapter_sync

<!-- esoi-base: solution_id=c1105401 name=7af5c9ba description=c60ddc13 advantages=ccce2f2a disadvantages=d6f37fb2 artifacts=b795fa73 -->

**Solution id**: [remote-copy-sync](#remote-copy-sync) (Remote Copy Sync)

**Name**: Sync through an adapter

**Description**: `esoi remote status|pull|push|sync` keeps the records of one intent in step, both ways, with a copy another system holds and people edit, through an adapter the repository names in `[remote]` of esoi.toml (a `module:factory` and its options). The library holds the stages: match records by a map of local and remote ids, merge per field against the last sync, translate link columns through the map, create and delete (a deletion is a dry run unless `--delete`). A folder adapter, which keeps the copy in one JSON file, is the worked example and the test double and no adapter for a product lives in the library. The remote's edit wins a conflict by default, and the local text is kept in a conflicts report.

**Advantages**: People edit where they already work, in any system an adapter can read, without the library learning that system; a field edited there and another edited here both survive; the remote may hold fewer columns; the state file is kept out of git; an adopter writes its adapter in its own repository. Selected because: it is the only implementation built, and its tests pin the behaviour any rival must keep.

**Disadvantages**: An adapter is code each adopter writes and keeps; the id map and base hashes in the state file are one more thing to lose (a first sync matches by the recorded local id, then by name, and reports before writing); two places to edit one set of fields invite disagreement that only the conflicts report shows.

**Artifacts**:
- [implementations/python/esoi/understanding/remote_copy_sync/interface.py::AdapterSync](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### remote-copy-sync:export_only

<!-- esoi-base: solution_id=c1105401 name=d84104b4 description=6f2aae66 advantages=6dd2c267 disadvantages=06293017 -->

**Solution id**: [remote-copy-sync](#remote-copy-sync) (Remote Copy Sync)

**Name**: One-way export

**Description**: The repository writes a read-only copy of its records to the other system on each change; people comment there and a person applies what they say by hand.

**Advantages**: No map of ids, no merge and no conflict; the adapter is a single write.

**Disadvantages**: An edit made in the other system is lost or carried by hand, so people stop editing there; the copy is stale between exports.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-remote-sync-fidelity

<!-- esoi-base: name=692354c2 purpose=113a926b record=bf0fb3af limitations=e3d8add1 cascading_conditionals=48122b69 solution_ids=c1105401 command=cd95b00f parent_metric_ids=365222e8 run_policy_ids=a8083038 cascading_conditionals_when=1a0d0be8 -->

**Name**: Remote sync fidelity

**Purpose**: Measures whether an edit made in the remote copy and a change made here both reach the other side whole, and whether a conflict or a lost map of ids loses either text.

**Record**: Per way of keeping a copy in step and per situation (an edit on one side, an edit of different fields on each side, the same field on both, a record added or deleted, a lost map): its tier 1 rating of how many situations it would handle, whether the focused tests pass at tier 2, and at tier 3 whether one real remote copy was kept in step; one row per rating, run or trial.

**Limitations**: The tests use an adapter that holds the copy in a file, so they do not show how a real system's limits (rate limits, field types, deletions it makes itself) change the result; the tier 3 trial is one copy.

**Cascading conditionals**:
- idea [kind=idea | scale=construct: how many of the situations a remote copy meets (an edit there, an edit here, an edit of one field on each side, the same field edited on both, a record added or deleted on either side, a lost map of ids) a proposed way of keeping the copy in step would handle without losing a person's text; object: the cases of one kind of this metric (one situation of a remote copy), for one proposed way of editing, before it is built; domain: the way's description and the situations, and not a built tool's results; levels because: five levels separate what changes which proposal is worth building: none, some, about half, most and every situation, and a finer split is a precision a reading of a proposal does not support; direction: higher is better; 0 means it would handle no situation; 1 means it would handle some situations, more than none and up to about a third; 2 means it would handle about half of the situations, from about a third to about two thirds; 3 means it would handle most situations, more than about two thirds but not all; 4 means it would handle every situation; questions: case kinds; weights because: each kind of case weighs by its share of the cases, as the metric's own runs count them, and the levels already describe how many of a kind's cases are served, so one question per kind asks what the levels define; pass: 3; floor: 1 ]
- offline [sample=full | real=no | gate=all-pass]
  - **When**: the focused tests of the way pass: an edit on either side reaches the other once and whole, a field changed on both sides loses neither text, a lost map of ids is recovered by reported matches, and a deletion waits for its flag
- human [sample=sample:1 | real=yes | gate=competitive]
  - **When**: a person has edited one field in a real remote copy, synced, and found it in the records and the records' own change in the copy

**Solution ids**:
- [remote-copy-sync](#remote-copy-sync) (Remote Copy Sync)

**Command**: python -m pytest implementations/python/tests/test_remote_sync.py -q

**Parent metric ids**:
- [metric-record-editability](../../structure/intent_registry/RECORDS.md#metric-record-editability) (Record editability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
