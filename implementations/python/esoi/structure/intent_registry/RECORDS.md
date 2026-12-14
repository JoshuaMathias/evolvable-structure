# Records of intent_registry

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [A Project's Records and Code as One Structure](../RECORDS.md#structure)

## Problems

### prob-spec-far-from-code

<!-- esoi-base: name=c3430749 description=0c8888ae who_has_it=6980aec8 significance=14ca157e impediment=1e223672 workarounds=b1e345fa solution_ids=841740c4 ideal_ids=05270764 parent_problem_ids=4013cee1 -->

**Name**: Specification far from the code

**Description**: A person reading the code of a solution cannot find its specification without leaving the code tree: the records sit in a separate folder, a code folder carries no page that says what it is for, and a change to the code and to its spec happen in two places.

**Who has it**: People and AI agents who open a code folder and want to know why it exists, and who edit the code and then must find its record.

**Significance**: A spec that is hard to find from the code goes stale, and code with no visible reason stays after its reason is gone.

**Impediment**: Cross-cutting problems and ideals have no single code folder; the records must still be checked as one tree; moving files must not break the network.

**Workarounds**: All records in one esoi folder; a hand-written README in each code folder.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Ideal ids**:
- [ideal-navigable-records](#ideal-navigable-records) (Navigable records)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-review-not-recorded

<!-- esoi-base: name=0c3154a8 description=862ff036 who_has_it=e6dce010 significance=d44042cb impediment=43879028 workarounds=cf9ab1d9 solution_ids=841740c4 ideal_ids=ade3d4a6 -->

**Name**: Who reviewed a record is not recorded

**Description**: A record does not say whether a person reviewed it or the AI kept it, so a program that changes structure is told by its caller which records a person owns, and a record nobody told it about may be changed as if it were the AI's.

**Who has it**: Programs and AI agents that change records, and the people who own them.

**Significance**: A change to a record a person wrote or reviewed must reach that person as a proposal; the safe default is that every record is a person's until it says otherwise.

**Impediment**: The mark must live with the record and survive edits, an unmarked record must stay a person's, and the same mark must serve every kind of record.

**Workarounds**: The caller passes the marks in with the structure.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids, Parent ideal ids.

### prob-record-hand-editing-is-hard

<!-- esoi-base: name=ca19164c description=57a85734 who_has_it=ebe181ec significance=047e1922 impediment=fb937cdb constraints=0c705d93 workarounds=c549247a solution_ids=8ed62287 ideal_ids=6f96074a parent_problem_ids=4013cee1 -->

**Name**: Editing one record by hand is hard

**Description**: A person who wants to change one record cannot easily find which file and row hold it, must edit long one-paragraph cells in wide CSV files, and cannot edit where their team already works, so changes to records are slow, error-prone or put off.

**Who has it**: Owners of an intent and anyone who reviews or corrects records: people who read the records, not the code, and want to change one field.

**Significance**: Records that are hard to correct drift from what their owner means; owners stop reviewing text they cannot easily change, so the person's word reaches the structure late.

**Impediment**: Records are CSV files in many folders beside the code (the top intent of a repository can have rows in more than one place), a field is one long cell, copies of the records that other systems hold are reconciled by hand if at all, and a change by a person must stay distinguishable from one by an AI.

**Constraints**: The CSV files stay what code reads; neither a person's edit nor a change to the records may be overwritten without being reported; no repository or outside system specific to one adopter belongs in the library.

**Workarounds**: Opening a CSV file in a spreadsheet; the review tracker sheet, where only review columns flow back; a copy of the records edited elsewhere and carried back by hand.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Records)
- [remote-copy-sync](../../understanding/remote_copy_sync/RECORDS.md#remote-copy-sync) (Remote Copy Sync)

**Ideal ids**:
- [ideal-records-edited-where-people-work](#ideal-records-edited-where-people-work) (Records edited where people work)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-navigable-records

<!-- esoi-base: name=6474d4a2 principle=ee00299a state_description=ab31405f hints_of_measurement=a56b5f73 problem_ids=ca2d89b0 solution_ids=841740c4 parent_ideal_ids=ade3d4a6 -->

**Name**: Navigable records

**Principle**: A person opening a code folder finds the specification of what it holds beside it, and a person opening a specification finds its code one folder away.

**State description**: Each solution's records live once, in the folder that holds its code. Every folder that holds an implementation has a generated README with the solution, its implementations, its entry call and the selected arm, its metrics and links up to the intent and down to the folders below it. From the repository's top README every solution's spec is within three clicks, and no record is kept in two places.

**Hints of measurement**: For each solution of each repository measured: spec and code in the same folder or one link apart, spec within three clicks of the top README, no duplicated record, a README in every code folder that holds an implementation, and the same pages when generated again.

**Problem ids**:
- [prob-spec-far-from-code](#prob-spec-far-from-code) (Specification far from the code)

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

### ideal-records-edited-where-people-work

<!-- esoi-base: name=9ba0c665 principle=bc036b3c state_description=b9f0f746 hints_of_measurement=2da8ea74 problem_ids=c6e064bd solution_ids=8ed62287 parent_ideal_ids=ade3d4a6 -->

**Name**: Records edited where people work

**Principle**: A person can correct any record in seconds, where they already work, and the correction reaches the records alone, without overwriting anyone's other change.

**State description**: A person who wants to change one field of a record finds the record by its id or by clicking through links, reads it as a document, edits the one field in a page, an editor or a system their team already uses, and the change appears in the records with nothing else touched. When a person and a program change different fields of one record, both changes stay; when they change the same field, both texts are shown and nothing is lost.

**Hints of measurement**: A person who does not know the layout changes a field of a record they have never opened in under a minute; the diff of the records files shows that field alone; a record changed by a person is marked as the person's.

**Problem ids**:
- [prob-record-hand-editing-is-hard](#prob-record-hand-editing-is-hard) (Editing one record by hand is hard)
- [prob-remote-copy-drifts](../../understanding/remote_copy_sync/RECORDS.md#prob-remote-copy-drifts) (A remote copy of the records drifts)

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Records)
- [remote-copy-sync](../../understanding/remote_copy_sync/RECORDS.md#remote-copy-sync) (Remote Copy Sync)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

## Solutions

### intent-registry

<!-- esoi-base: name=38602627 description=2753c393 purpose=e6a629cc approach=111c6d4c out_of_scope=de44043f measures_of_success=5a2124f9 milestones=9ca10e46 knowledge=d80f2ae2 parameters=9bc04b08 inputs=fc145572 outputs=b6ba0680 effects=903ea500 usage_notes=b95f970a problem_ids=ce543003 ideal_ids=a79efade metric_ids=b2962c39 interface_name=e4b76294 implementations=1f93f2de selected=5c2cfa6e authoritative_metric_id=6d4135ee delegates_to=552ca9d4 change_driver=f0371d4d -->

> Chosen now: [Records beside the code](#intent-registrybeside_code) (it leads the metric, 23 of 50 cases).

**Name**: Intent Registry

**Description**: Keeps a project's whole intent as one set of linked records that a person and a program read the same way, so the reasons behind the code never live only in someone's head.

**Purpose**: Record every problem, ideal, solution, implementation and metric of a project as linked records that people and checks both read, and that a person can change one field at a time.

**Approach**: Store each intent item as one record with fixed fields and links that resolve in both directions.

**Out of scope**: Measured results; pages for readers.

**Measures of success**: A reader can follow any file to its problem and ideal, and every record is complete. Standing conditions: Every intent item is one record with every template field filled; every link resolves both ways; every file reaches a solution through the ownership map.

**Milestones**:
1. Record completeness: every record has every template field filled and every link resolving both ways, and all record cases pass. [met: 2026-10-26]
2. Navigable records: for each solution, its spec and its code are in the same folder or one link apart, the spec is within three clicks of the top README, no record is kept twice, and each folder that holds an implementation has a README.
3. Record editability: a person changes one field of one record where they already work and the change reaches the records alone, rated at tier 1, tested at tier 2 and tried by a person at tier 3.

**Knowledge**:
- The intent template in the evolvable-structure skill. *(best guess; the solution's knowledge field of intent-registry, migrated 2026-11-08)* <!-- k-intent-registry-1 -->
- Joshua's Project Documentation board (solution definitions apart from implementations). *(best guess; the solution's knowledge field of intent-registry, migrated 2026-11-08)* <!-- k-intent-registry-2 -->
- requirements traceability practice. *(best guess; the solution's knowledge field of intent-registry, migrated 2026-11-08)* <!-- k-intent-registry-3 -->

**Parameters**: The template's fields per type.

**Inputs**: Hand-edited records of each type, the ownership map.

**Outputs**: A linked intent network that the check, the tracker and the selection read.

**Effects**: None.

**Usage notes**: Add or edit a record before building a new capability; the check names anything missing. Find a record with `esoi records where ID`, change one field with `esoi records set ID FIELD VALUE` or a record with `esoi records edit ID`.

**Problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)
- [prob-purposeless-oversized-code](../RECORDS.md#prob-purposeless-oversized-code) (Purposeless, oversized code)
- [prob-review-needs-implementations](../../understanding/review_tracker/RECORDS.md#prob-review-needs-implementations) (Review needs implementations)
- [prob-review-not-recorded](#prob-review-not-recorded) (Who reviewed a record is not recorded)
- [prob-spec-far-from-code](#prob-spec-far-from-code) (Specification far from the code)
- [prob-record-hand-editing-is-hard](#prob-record-hand-editing-is-hard) (Editing one record by hand is hard)

**Ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)
- [ideal-purposeful-code](../RECORDS.md#ideal-purposeful-code) (Purposeful code)
- [ideal-navigable-records](#ideal-navigable-records) (Navigable records)
- [ideal-records-edited-where-people-work](#ideal-records-edited-where-people-work) (Records edited where people work)

**Metric ids**:
- [metric-navigable-records](#metric-navigable-records) (Navigable records)
- [metric-record-completeness](#metric-record-completeness) (Record completeness)
- [metric-record-editability](#metric-record-editability) (Record editability)

**Interface name**: IntentRegistering

**Implementations**:
- [esoi_folder](#intent-registryesoi_folder) (Records in the esoi folder)
- [beside_code](#intent-registrybeside_code) (Records beside the code)
- [sheet-as-source](#intent-registrysheet-as-source) (Sheet as source)
- [edit_by_id](#intent-registryedit_by_id) (One record found and changed by id)

**Selected**: [beside_code](#intent-registrybeside_code) (Records beside the code)

**Authoritative metric id**: [metric-navigable-records](#metric-navigable-records) (Navigable records)

**Delegates to**:
- [measurement-harness](../../optimization/measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Records)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### intent-registry:esoi_folder

<!-- esoi-base: solution_id=841740c4 name=46b050df description=c0bd451f advantages=43fcae8b disadvantages=5498458e artifacts=ab8822f7 -->

**Solution id**: [intent-registry](#intent-registry) (Intent Registry)

**Name**: Records in the esoi folder

**Description**: Every record of the top intent in one CSV per type under the project's `esoi/` folder, edited by hand and read by the check, the tracker and the selection; a sub-intent is a folder of its own inside it. Any record file may carry a `reviewed_by` mark (who reviewed and when; empty is a person's, read by `records.review_marks`) and an intent may name its `overall_solution_id`.

**Advantages**: Versioned with the code it describes, diffable, readable by any tool and any AI, public with the repository; the whole network is in one place. The layout before records beside the code. Not selected: it passes none of the 53 solutions measured, because the spec of each is far from its code and no code folder has a README; it passes the clicks, duplication and determinism checks. It stays an arm for a repository whose build or framework fixes its folder structure.

**Disadvantages**: The spec of a solution is far from its code, so the reader moves between two trees; a code folder carries no page of its own; long text is awkward in CSV, and concurrent edits by several agents can collide in one file.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/interface.py::CsvRecords](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### intent-registry:beside_code

<!-- esoi-base: solution_id=841740c4 name=55c1b4d4 description=45ea2075 advantages=79a3d592 disadvantages=97f1e347 artifacts=ecf73b7e uses_solution_ids=3de3f0b5 -->

**Solution id**: [intent-registry](#intent-registry) (Intent Registry)

**Name**: Records beside the code

**Description**: Each solution's records live once, in the folder that holds its code (the lowest folder that holds all of its implementations), next to that code; the folders are named in `[records] beside_code` in esoi.toml, the library reads them as part of the same tree, and each folder gets a generated README. The top intent stays in `esoi/` with its intent.csv; a sub-intent is a folder with its own intent.csv beside its code. `esoi records place` moves the records there.

**Advantages**: A solution's spec and code are in the same folder or one link apart; every code folder that holds an implementation has a page that says what it is; nothing is copied or gathered, so no record is kept twice; folders of folders show the intent hierarchy as the code is organized. Selected because: it passes 47 of the 53 solutions measured (this repository and the first adopting repository) on the navigable-records checks where the esoi folder passes none, a significant lead (two-sided exact McNemar test, Holm-adjusted p=1.4e-14); the 6 it fails have code in folders more than one link from the lowest folder that may hold their records.

**Disadvantages**: Cross-cutting problems and ideals live with the lowest folder that holds all of their solutions, so the whole network is read through the top README and the generated pages rather than one file; the code folders carry data files and a README that are not code.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/interface.py::BesideCodeRecords](interface.py)

**Uses solution ids**:
- [template-sync](template_sync/RECORDS.md#template-sync) (Template Sync)
- [specify-from-code](specify_from_code/RECORDS.md#specify-from-code) (Specify from the Code)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### intent-registry:sheet-as-source

<!-- esoi-base: solution_id=841740c4 name=0633e7f0 description=08e54b05 advantages=b7109d9a disadvantages=dfdce517 -->

**Solution id**: [intent-registry](#intent-registry) (Intent Registry)

**Name**: Sheet as source

**Description**: The Google Sheet holds the records and the repository pulls a copy. The general form of this arm is `remote-copy-sync:adapter_sync`, which keeps a remote copy in step through an adapter, so a sheet is one adapter of it.

**Advantages**: The easiest place for a person to write and refine.

**Disadvantages**: Not versioned with the code, needs credentials, and a public repository cannot depend on a private sheet.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### intent-registry:edit_by_id

<!-- esoi-base: solution_id=841740c4 name=273a42c8 description=7071b818 advantages=fec4f957 disadvantages=733ad3d2 -->

**Solution id**: [intent-registry](#intent-registry) (Intent Registry)

**Name**: One record found and changed by id

**Description**: `esoi records where ID` names the file, row and page section that hold any record of the intent tree (an intent id too); `show` writes it as a document; `set ID FIELD VALUE` changes one field and `edit ID` changes a record in an editor or from the document `show --out` wrote. One public row locator and one row writer (`rowedit.py`) serve these commands, `esoi select --promote` and `esoi admit`, so only the asked cell of a file changes, an unknown field is refused with the valid ones, the file's `reviewed_by` mark says who made the change, and the cheap record checks on the touched record are printed after the write.

**Advantages**: A person needs the id and nothing else: no search through folders, and a long field is edited as text, not as a cell. The row-writing logic exists once. Works from a terminal, a script or an AI agent.

**Disadvantages**: Needs a terminal and the id of the record, so it serves a person who already knows what to change; it shows one record at a time, not the network around it; the CSV files are still the only place the change is made, so a person who works elsewhere has to come here.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-record-completeness

<!-- esoi-base: name=3295e633 purpose=abbed526 record=9ca19959 solution_ids=841740c4 command=fd09896f parent_metric_ids=028848a5 run_policy_ids=a8083038 -->

**Name**: Record completeness

**Purpose**: Share of records with every template field filled and every link resolving both ways.

**Record**: The share of records with every template field filled and linked both ways, counted by the records cases and noted per review.

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Command**: esoi run record_intent --impl live_checker

**Parent metric ids**:
- [metric-template-agreement](template_sync/RECORDS.md#metric-template-agreement) (Template agreement)
- [metric-review-coverage](../../understanding/review_tracker/RECORDS.md#metric-review-coverage) (Review coverage)
- [metric-declaration-sync](specify_from_code/RECORDS.md#metric-declaration-sync) (Declaration sync)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.

### metric-navigable-records

<!-- esoi-base: name=6474d4a2 purpose=09aeacce record=3388a8d0 limitations=396c1423 cascading_conditionals=ecd38dbb solution_ids=841740c4 command=bbccb824 parent_metric_ids=087b8f57 run_policy_ids=a8083038 cascading_conditionals_when=05d65cfb -->

**Name**: Navigable records

**Purpose**: Measures whether a solution's specification and its code can be found from each other: in the same folder or one link apart, reachable from the top README, linked in one hop to the files or registry that implement it, kept once, and described by a README wherever an implementation lives.

**Record**: Cases passed out of cases run for each layout on the same cases (one case per solution of this repository and of the adopting repositories measured), one row per run in the results log pinned to the commit and the case hash. A case passes when the folder holding the solution's row and the folder of each implementation's code are the same folder or one link apart, the page of the folder holding its row, naming it, is within three clicks of the top README, the page that names it links in one hop to each file that holds its implementations (a code file, or the reference or registry file an implementation names), none of its records is kept in two places, every folder that holds the code of one of its implementations has a README.md, and laying the records out again writes the same pages.

**Limitations**: The first stage cannot say whether a person finds the spec faster; it checks properties a navigable layout has. The adopting repositories are read from ESOI_GLANCE_ADOPTERS, so a machine without them runs only this repository's cases.

**Cascading conditionals**:
- idea [kind=idea | scale=construct: how many of the folders a proposed records layout would let a reader find their way through, for one check this metric runs; object: the cases of one kind of this metric, for one proposed layout, before it is built; domain: the layout's description and the folders of the repositories it would cover, and not a built layout's results; levels because: five levels separate what changes which proposal is worth building: none, some, about half, most and every folder, and a finer split is a precision a reading of a proposal does not support; direction: higher is better; 0 means it would pass on no folder, the layout as a whole failing the check; 1 means it would pass on some folders, more than none and up to about a third; 2 means it would pass on about half of the folders, from about a third to about two thirds; 3 means it would pass on most folders, more than about two thirds but not all; 4 means it would pass on every folder; questions: case kinds; weights because: each kind of case weighs by its share of the cases, as the metric's own runs count them, and the levels already describe how many of a kind's cases pass, so one question per kind asks what the levels define; pass: 3; floor: 1 ]
- offline [sample=full | real=no | gate=competitive]
  - **When**: the layout the checks pass on more solutions is the selected one
- human [sample=sample:3 | real=yes | gate=competitive]
  - **When**: a person has looked for the spec of three solutions from their code in each layout and named the layout they would rather work in

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)

**Command**: esoi run navigable_records --impl beside_code; esoi run navigable_records --impl esoi_folder

**Parent metric ids**:
- [metric-check-dependability](../structure_check/RECORDS.md#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

### metric-record-editability

<!-- esoi-base: name=82da69a8 purpose=75e235e0 record=3eaccbca limitations=1d506d7f cascading_conditionals=c749a637 solution_ids=8a7e5b59 command=600448a7 parent_metric_ids=087b8f57 run_policy_ids=a8083038 cascading_conditionals_when=cb66489c -->

**Name**: Record editability

**Purpose**: Measures whether a person can change a field of a record, or add a record, where they already work and have the change reach the records alone.

**Record**: Per way of editing and per kind of change (one field of an existing record, a long field, a new record, a field of the intent itself): its tier 1 rating of how many kinds of change it would serve, whether the focused tests of it pass at tier 2, and at tier 3 whether a person changed one field with it and would use it again; one row per rating, run or trial.

**Limitations**: The tests show that one cell changes and nothing else, not that a person finds the way pleasant; the tier 3 trial is one person and one case.

**Cascading conditionals**:
- idea [kind=idea | scale=construct: how many of the kinds of change a person makes to a record (one field, a long field, a new record, a field of the intent itself) a proposed way of editing would let them make where they already work, the change reaching the records alone; object: the cases of one kind of this metric (one kind of change to a record), for one proposed way of editing, before it is built; domain: the way's description and the kinds of change, and not a built tool's results; levels because: five levels separate what changes which proposal is worth building: none, some, about half, most and every kind of change, and a finer split is a precision a reading of a proposal does not support; direction: higher is better; 0 means it would serve no kind of change; 1 means it would serve some kinds, more than none and up to about a third; 2 means it would serve about half of the kinds, from about a third to about two thirds; 3 means it would serve most kinds, more than about two thirds but not all; 4 means it would serve every kind; questions: case kinds; weights because: each kind of case weighs by its share of the cases, as the metric's own runs count them, and the levels already describe how many of a kind's cases are served, so one question per kind asks what the levels define; pass: 3; floor: 1 ]
- offline [sample=full | real=no | gate=all-pass]
  - **When**: the focused tests of the way pass: only the asked cell of a file changes, an edit from either side is told from a change to the other, and a field changed on both sides loses neither text
- human [sample=sample:1 | real=yes | gate=competitive]
  - **When**: a person has changed one field of one record with the way, in the place they already work, and said whether they would use it again

**Solution ids**:
- [intent-registry](#intent-registry) (Intent Registry)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable Records)

**Command**: python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_record_pages.py implementations/python/tests/test_remote_sync.py -q

**Parent metric ids**:
- [metric-check-dependability](../structure_check/RECORDS.md#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
