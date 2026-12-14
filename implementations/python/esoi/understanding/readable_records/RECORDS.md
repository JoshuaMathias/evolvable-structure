# Records of readable_records

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-records-unreadable-at-a-glance

<!-- esoi-base: name=34f6bd5d description=b7846c6c who_has_it=2e7bb239 significance=269fe628 impediment=16af68b9 workarounds=826be188 solution_ids=2b26ad7d ideal_ids=a138da57 parent_problem_ids=1e2748a9 -->

**Name**: Records unreadable at a glance

**Description**: An intent's folder of CSV files states it completely, but a person clicking into it cannot tell at a glance what the intent is for, how its solutions fit or where to go next: that takes opening several files and following ids between them.

**Who has it**: Newcomers, reviewers and AI agents who open an intent's folder or click through the folders of a repository that applies ESOI.

**Significance**: Records that take several files and many ids to read are reviewed less often, so mistakes in them last longer, and hand-written summaries beside them repeat the records and drift from them.

**Impediment**: A readable page has to agree with the records at all times, so it cannot be kept by hand; the records can be long (one repository holds hundreds of rows in one intent) and in an order that differs from what a reader needs first; a page that summarizes must not hide a record; and a person's own prose about the network is theirs and has to stay.

**Workarounds**: A README per folder written by hand; a page that lists the record tables in file order; a separate diagram page; spreadsheets for review; generated indexes of components.

**Solution ids**:
- [readable-records](#readable-records) (Readable Records)

**Ideal ids**:
- [ideal-glanceable-intent](#ideal-glanceable-intent) (Glanceable intent)

**Parent problem ids**:
- [prob-review-needs-implementations](../review_tracker/RECORDS.md#prob-review-needs-implementations) (Review needs implementations)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-glanceable-intent

<!-- esoi-base: name=64a929d7 principle=cac04887 state_description=f231afc3 hints_of_measurement=0bcb2810 problem_ids=705835ca solution_ids=2b26ad7d parent_ideal_ids=ade3d4a6 -->

**Name**: Glanceable intent

**Principle**: Anyone clicking into an intent folder sees on the first screen what the intent is, how its solutions fit together and where to go next.

**State description**: A person who clicks into any intent folder knows within the first screen what the intent is for, how its solutions fit together and which folder or file to open next, without opening a record file. Everything they read agrees with the records, and nothing in the records is hidden from someone who reads on.

**Hints of measurement**: Every intent folder's page passes the first-screen, solution-row, link, finished-text, determinism and size checks; a person comparing the layouts side by side opens the selected one first.

**Problem ids**:
- [prob-records-unreadable-at-a-glance](#prob-records-unreadable-at-a-glance) (Records unreadable at a glance)

**Solution ids**:
- [readable-records](#readable-records) (Readable Records)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

## Solutions

### readable-records

<!-- esoi-base: name=f6a4336d description=ecdc697b purpose=d331cf4e approach=d3f7fa5d out_of_scope=f5858be8 measures_of_success=270c7438 milestones=f7ce68d5 knowledge=2ec6c1ed parameters=903ea500 inputs=a7763eee outputs=1c8350e6 effects=88908c0a usage_notes=556c1ad0 problem_ids=7ccd33af ideal_ids=68593d88 metric_ids=6cfe277e interface_name=6675f667 implementations=c71faa5c selected=d4c78d5b authoritative_metric_id=b174f121 delegates_to=ea8b5c0f change_driver=59e094f3 -->

> Chosen now: [At a glance, full record below](#readable-recordsat_a_glance) (it leads the metric, 2 of 4 cases).

**Name**: Readable Records

**Description**: Gives every intent folder a page that cannot disagree with its records, because the page is made from them.

**Purpose**: Give every intent folder a page, made from its records, that says at a glance what the intent is and how its parts fit, and a page of the whole records that a person reads, follows links through and edits.

**Approach**: Generate the pages from the records, report any page that no longer matches them, and write a person's edits on a page back to the records.

**Out of scope**: Holding records.

**Measures of success**: The page states the intent and lists every record by id, and the check reports a page that no longer matches its records. Standing conditions: Opening a folder tells a reader what the intent is for, and the page cannot disagree with the records.

**Milestones**:
1. README fidelity: the generated page equals what the records say, and a page that no longer matches is reported. [met: 2026-10-26]
2. Record editability: a person edits a field on a records page and it reaches the records alone, a change to the records never overwrites an unapplied edit, and the focused page tests pass.

**Knowledge**:
- Generated indexes of components. *(best guess; the solution's knowledge field of readable-records, migrated 2026-11-08)* <!-- k-readable-records-1 -->
- README conventions. *(best guess; the solution's knowledge field of readable-records, migrated 2026-11-08)* <!-- k-readable-records-2 -->
- the intent specification in the author's skill. *(best guess; the solution's knowledge field of readable-records, migrated 2026-11-08)* <!-- k-readable-records-3 -->

**Parameters**: None.

**Inputs**: The records of one intent.

**Outputs**: A README.md in the intent's folder.

**Effects**: Writes README.md in each intent folder when the docs are regenerated.

**Usage notes**: Run `esoi check --write-docs` after editing records; edit the CSV files, never a README; edit the fields on a RECORDS.md page and run `esoi records apply`.

**Problem ids**:
- [prob-records-unreadable-at-a-glance](#prob-records-unreadable-at-a-glance) (Records unreadable at a glance)
- [prob-record-hand-editing-is-hard](../../structure/intent_registry/RECORDS.md#prob-record-hand-editing-is-hard) (Editing one record by hand is hard)

**Ideal ids**:
- [ideal-glanceable-intent](#ideal-glanceable-intent) (Glanceable intent)
- [ideal-records-edited-where-people-work](../../structure/intent_registry/RECORDS.md#ideal-records-edited-where-people-work) (Records edited where people work)

**Metric ids**:
- [metric-readme-glanceability](#metric-readme-glanceability) (README glanceability)
- [metric-readme-fidelity](#metric-readme-fidelity) (README fidelity)
- [metric-record-editability](../../structure/intent_registry/RECORDS.md#metric-record-editability) (Record editability)

**Interface name**: ReadableRecording

**Implementations**:
- [full_page](#readable-recordsfull_page) (Record tables only)
- [at_a_glance](#readable-recordsat_a_glance) (At a glance, full record below)
- [links_page](#readable-recordslinks_page) (Compact page of links)
- [hand-written-readme](#readable-recordshand-written-readme) (README written by hand)
- [records_page](#readable-recordsrecords_page) (Editable records page per folder)

**Selected**: [at_a_glance](#readable-recordsat_a_glance) (At a glance, full record below)

**Authoritative metric id**: [metric-readme-glanceability](#metric-readme-glanceability) (README glanceability)

**Delegates to**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [review-tracker](../review_tracker/RECORDS.md#review-tracker) (Review Tracker)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### readable-records:full_page

<!-- esoi-base: solution_id=2b26ad7d name=d6bfcd40 description=f7673b16 advantages=674286ee disadvantages=2814567c artifacts=eac854ad -->

**Solution id**: [readable-records](#readable-records) (Readable Records)

**Name**: Record tables only

**Description**: A page is written into every intent folder from its records: what the intent is, how its solutions fit together in one paragraph, then its problems, ideals, solutions, implementations and metrics by id, in file order. The check reports a page that differs from what the records generate.

**Advantages**: Complete and cannot disagree with the records; one command regenerates it. Not selected: it passes none of the 4 intent folders on the glance checks, because the record comes before anything that says what the intent is.

**Disadvantages**: A reader meets the whole record before learning what the intent is; it shows no diagram, no entry calls and no links to sub-intents, the parent or the repository.

**Artifacts**:
- [implementations/python/esoi/understanding/readable_records/interface.py::FullPageReadme](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### readable-records:at_a_glance

<!-- esoi-base: solution_id=2b26ad7d name=859422e6 description=32bfd38c advantages=8c604b15 disadvantages=78cbc81c artifacts=44b73fa1 -->

**Solution id**: [readable-records](#readable-records) (Readable Records)

**Name**: At a glance, full record below

**Description**: The page opens with the name, vision statement and opportunities, the paragraph on how the solutions fit, the solution diagram inline, a table of each solution's one-line entry call and selected implementation, problems and ideals in a line each, metrics with their current leader and links to the sub-intents, the parent intent and the repository's top README. A divider follows, and below it the full record tables.

**Advantages**: A reader learns what the intent is, how it fits and where to go next on the first screen; the diagram and the entry calls come from the records and the code, so nothing is hand-kept. Selected because: it passes all 4 intent folders on the glance checks where the record tables alone and the compact page pass none (a best guess on 4 folders, not yet significant).

**Disadvantages**: Longer than the record tables alone, because the summary repeats ids; a long coherence paragraph pushes the diagram down the page.

**Artifacts**:
- [implementations/python/esoi/understanding/readable_records/interface.py::AtAGlanceReadme](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### readable-records:links_page

<!-- esoi-base: solution_id=2b26ad7d name=9f9dc4f0 description=ba0529c2 advantages=54cb0867 disadvantages=d8afacc8 artifacts=18226200 -->

**Solution id**: [readable-records](#readable-records) (Readable Records)

**Name**: Compact page of links

**Description**: The page holds the name, the vision statement and links: to each sub-intent, the parent intent, the repository's top README and each record file with its row count.

**Advantages**: Short to read and to review; nothing in it can go stale except the links. Not selected: it passes none of the 4 intent folders, because it shows no coherence paragraph, diagram or solution rows.

**Disadvantages**: The reader must open other files to learn how the solutions fit or what to call.

**Artifacts**:
- [implementations/python/esoi/understanding/readable_records/interface.py::LinksPageReadme](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### readable-records:hand-written-readme

<!-- esoi-base: solution_id=2b26ad7d name=d2cc5b4a description=10983d8f advantages=ccc52949 disadvantages=23d5586f -->

**Solution id**: [readable-records](#readable-records) (Readable Records)

**Name**: README written by hand

**Description**: A person writes a summary of the intent beside the records.

**Advantages**: Can explain what the records do not.

**Disadvantages**: Repeats the records, so it drifts from them, and nothing notices.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### readable-records:records_page

<!-- esoi-base: solution_id=2b26ad7d name=f277dfc8 description=dc5faa86 advantages=3af845c3 disadvantages=ee2d53b5 -->

**Solution id**: [readable-records](#readable-records) (Readable Records)

**Name**: Editable records page per folder

**Description**: Each folder that holds records gets `RECORDS.md`: every record a section named by its id, its fields as `**Name**: text` in template order (empty required fields visible, empty optional ones listed in one line), lists as bullets, and every id that names another record a relative link to its section, so a person navigates the tree on GitHub. An intent page links its parent and sub-intents and shows each solution's approach with the implementation chosen now. A person edits fields on GitHub or locally and `esoi records apply` writes them into the CSV files: each field is compared with the hash the page's hidden comment holds, so a person's edit, a change to the records and a conflict are told apart and neither side is overwritten; a `### new` section becomes a record with an id. `esoi check` reports a page with unapplied edits and a page out of date as two findings.

**Advantages**: Records are read and edited as a document with working links, where a team already reviews work; one format and one parser serve the page, `show` and `edit`; a per-field three-way merge keeps both a person's edit and a change to another field of the record; a change by a person is marked as the person's.

**Disadvantages**: A second generated view of the records beside the README; an editor that reformats a page in an unusual way can give text the parser reports instead of applying; a page changes the records only after `apply`, so an edit not applied is a finding and not a change; the list of links in a field is longer than the cell it comes from.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-readme-fidelity

<!-- esoi-base: name=ab69c77c purpose=f383eee3 record=9c3817fb solution_ids=2b26ad7d command=d1f4a54f parent_metric_ids=087b8f57 run_policy_ids=a8083038 -->

**Name**: README fidelity

**Purpose**: Measures whether the generated page equals what the records say and is reported when it does not.

**Record**: Cases passed out of cases run for each implementation on the same cases, one row per run in the results log pinned to the commit and the case hash.

**Solution ids**:
- [readable-records](#readable-records) (Readable Records)

**Command**: esoi run readable_records --impl live_readme

**Parent metric ids**:
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.

### metric-readme-glanceability

<!-- esoi-base: name=ebbba4bd purpose=8984859a record=b2d23011 limitations=945f0288 cascading_conditionals=342cc190 solution_ids=2b26ad7d command=088e264f parent_metric_ids=087b8f57 run_policy_ids=a8083038 cascading_conditionals_when=38cddb4e -->

**Name**: README glanceability

**Purpose**: Measures whether an intent folder's README tells a person on the first screen what the intent is, how its solutions fit and where to go next.

**Record**: Cases passed out of cases run for each layout on the same cases (one case per intent folder of this repository and of the adopting repositories measured), one row per run in the results log pinned to the commit and the case hash. A case passes when the vision statement, the solution coherence and the diagram end inside the first screen budget, every solution row has its entry call and selected implementation, every link resolves and the page links the sub-intents, the parent and the repository README, the text is finished (no em dash, placeholder marker or machine path), the page is identical when generated again from a fresh read, and the summary above the divider stays within its size budget.

**Limitations**: The first stage cannot say whether a person finds the page clearer; it checks properties a clear page has. The adopting repositories are read from ESOI_GLANCE_ADOPTERS, so a machine without them runs only this repository's cases.

**Cascading conditionals**:
- idea [kind=idea | scale=construct: how many of the folders a proposed page layout's first screen would pass, for one check this metric runs; object: the cases of one kind of this metric, for one proposed page layout, before it is built; domain: the layout's description and the folders it would cover, and not a built page's results; levels because: five levels separate what changes which proposal is worth building: none, some, about half, most and every folder, and a finer split is a precision a reading of a proposal does not support; direction: higher is better; 0 means it would pass on no folder, the first screen as a whole failing the check; 1 means it would pass on some folders, more than none and up to about a third; 2 means it would pass on about half of the folders, from about a third to about two thirds; 3 means it would pass on most folders, more than about two thirds but not all; 4 means it would pass on every folder; questions: case kinds; weights because: each kind of case weighs by its share of the cases, as the metric's own runs count them, and the levels already describe how many of a kind's cases pass, so one question per kind asks what the levels define; pass: 3; floor: 1 ]
- offline [sample=full | real=no | gate=competitive]
  - **When**: the checks pass the selected layout on every folder and fail the page-less baseline
- human [sample=sample:3 | real=yes | gate=competitive]
  - **When**: a person has opened three intent folders in each layout, side by side, and named the layout they would rather open first

**Solution ids**:
- [readable-records](#readable-records) (Readable Records)

**Command**: esoi run readme_at_a_glance --impl at_a_glance; esoi run readme_at_a_glance --impl full_page; esoi run readme_at_a_glance --impl links_page

**Parent metric ids**:
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
