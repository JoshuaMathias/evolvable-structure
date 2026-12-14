# Records of readable_records

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-records-unreadable-at-a-glance

<!-- esoi-base: name=e8052eb8 description=887819f8 who_has_it=45253abb significance=3e431e10 impediment=7b33d415 constraints=602fd3f6 workarounds=95796be1 solution_ids=2b26ad7d ideal_ids=a138da57 parent_problem_ids=4013cee1 -->

**Name**: Specifications unreadable at a glance

**Description**: An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.

**Who has it**: Intent owners, and those who come to an intent for the first time or review it.

**Significance**: On one extreme, the specification goes unread, so its faults last and work proceeds without it; on the other extreme, a summary written beside it reads easily and drifts from what is specified, and its readers are confidently misled.

**Impediment**: The form that keeps a specification exact, complete and connected differs from the order in which a reader comes to understand, and any second account kept for readers must change whenever the specification does.

**Constraints**: Say only what the specifications say, at all times. Give first what a reader needs first, and keep the whole available to one who reads on. Keep a person's own words as theirs. Stay current without a person's effort.

**Workarounds**: Summaries written by hand, diagrams drawn apart from the specification, walkthroughs by those who know the intent, and reading everything.

**Solution ids**:
- [readable-records](#readable-records) (Readable Specifications)

**Ideal ids**:
- [ideal-glanceable-intent](#ideal-glanceable-intent) (Glanceable intent)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-glanceable-intent

<!-- esoi-base: name=64a929d7 principle=46cd7811 state_description=638402d8 hints_of_measurement=70e9fd6b problem_ids=705835ca solution_ids=2b26ad7d parent_ideal_ids=ade3d4a6 -->

**Name**: Glanceable intent

**Principle**: Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.

**State description**: I step into the entrance hall of a large building I've never visited. On the wall facing the door is a single plan: the name of the place, one line saying what it is for, and a drawing of its wings with the passages between them. Within a breath I know where I am and which wing I want. Each wing on the plan is a door I can walk through, and inside I find the same kind of plan for that wing. Once, doubting the plan, I walk a corridor to check it, and the room is where the plan said. Returning, I notice the plan was never painted on the wall. It is a window, and I have been looking at the building itself.

**Hints of measurement**: The share of first-time readers who can say what an intent is, how its solutions fit together and where to go next after one screen approaches one, while differences between what a page says and what is specified stay at none.

**Problem ids**:
- [prob-records-unreadable-at-a-glance](#prob-records-unreadable-at-a-glance) (Specifications unreadable at a glance)

**Solution ids**:
- [readable-records](#readable-records) (Readable Specifications)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### readable-records

<!-- esoi-base: name=ce91f6b2 description=ed1bf2ec purpose=5a17adf9 approach=7a88d05d application_question=71a0931d out_of_scope=4f68cd59 measures_of_success=8019a33d milestones=b40fd5ab knowledge=57549888 parameters=903ea500 inputs=76015d34 outputs=24446efa effects=4bf9f074 usage_notes=cf412845 problem_ids=7ccd33af ideal_ids=68593d88 metric_ids=6cfe277e interface_name=6675f667 implementations=c71faa5c selected=d4c78d5b authoritative_metric_id=b174f121 delegates_to=ea8b5c0f change_driver=59e094f3 ideal_ids_limitations=9979815b -->

> Chosen now: [At a glance, full specification below](#readable-recordsat_a_glance) (it leads the metric, 2 of 4 cases).

**Name**: Readable Specifications

**Description**: A specification serves understanding only when people read it, and it stays true only when its owner can correct it. Every intent is displayed as pages generated from its specifications, so a page can't say anything the specifications don't. A reader sees first what an intent is, how its solutions fit together and where to go next, and each connection between specifications is a link, so understanding proceeds from a glance to whatever depth the task needs. The same pages are where a person corrects a field: the correction is written back to the specification, changes only that field, and is kept beside any change made elsewhere in the meantime. A page that no longer matches its specifications, or holds a correction not yet applied, is reported.

**Purpose**: Display an intent specification for people to understand at a glance and correct in place.

**Approach**: Generate pages from the specifications that give a reader first what they need first, write a person's corrections on a page back to the specifications, and report any page that differs from them.

**Application question**: How is your intent specification displayed for people to read and correct?

**Out of scope**: Holding the specifications; a page is a view, and the source of truth stays where tools read it. It's also not what a person writes about the intent in their own words, which stays theirs.

**Measures of success**: The rate at which first-time readers understand an intent from its page at a glance, with every page saying only what is specified.

**Milestones**:
1. Every generated page says what its specifications say, and a page made to differ is reported, in every case tested. [met: 2026-10-26]
2. The selected page gives what a reader needs within the first screen for every intent measured, where the best available baselines do so for none.
3. A correction made on a page reaches its specification alone for every kind of change tested, and a change made elsewhere in the meantime is never overwritten.
4. For all of 5 simulated first-time readers, each shown one screen of a different intent, what the intent is, how its solutions fit together and where to go next are answered correctly more often from the selected page than from the best available baseline.
5. All of 3 people reading intents that are not their own indicate the same, and each corrects a field on a page at the first attempt.

**Knowledge**:
- A view generated from its source can't drift from it, where one kept by hand does, so pages are generated and only their fields are edited. *(perspective; One authoritative representation of every piece of knowledge: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-readable-records-1 -->
- Readers scan and decide within the first screen whether to read on, so a page gives first what matters most. *(evidence; Nielsen, How Users Read on the Web, 1997)* <!-- k-readable-records-2 -->
- An intent's vision statement, solution coherence and solution diagram say what it is and how its solutions fit together, so a page opens with them. *(assumption; Chosen by the author; the Intent template in the skill)* <!-- k-readable-records-3 -->
- Comparing each side with what both last held tells a person's edit from a change made elsewhere, so neither overwrites the other. *(theory; Three-way merge: Khanna, Kunal and Pierce, A Formal Investigation of Diff3, 2007)* <!-- k-readable-records-4 -->

**Parameters**: None.

**Inputs**: The specifications of one intent, and a person's edits on its pages.

**Outputs**: An overview page and a page of every specification, in each folder that holds specifications.

**Effects**: Writes the pages when they are generated, and writes a person's edits on a page into the specifications when they are applied.

**Usage notes**: Run `esoi check --write-docs` after specifications change. To correct a field, edit it on a RECORDS.md page and run `esoi records apply`; a README.md is generated and never edited.

**Problem ids**:
- [prob-records-unreadable-at-a-glance](#prob-records-unreadable-at-a-glance) (Specifications unreadable at a glance)
- [prob-record-hand-editing-is-hard](../../structure/intent_registry/RECORDS.md#prob-record-hand-editing-is-hard) (Correction out of reach)

**Ideal ids**:
- [ideal-glanceable-intent](#ideal-glanceable-intent) (Glanceable intent)
- [ideal-records-edited-where-people-work](../../structure/intent_registry/RECORDS.md#ideal-records-edited-where-people-work) (Effortless correction)
  - **Limitations**: The authoritative metric measures reading at a glance; correcting on a page is measured by Specification editability.

**Metric ids**:
- [metric-readme-glanceability](#metric-readme-glanceability) (Understanding at a glance)
- [metric-readme-fidelity](#metric-readme-fidelity) (Page fidelity)
- [metric-record-editability](../../structure/intent_registry/RECORDS.md#metric-record-editability) (Specification editability)

**Interface name**: ReadableRecording

**Implementations**:
- [full_page](#readable-recordsfull_page) (Specification tables only)
- [at_a_glance](#readable-recordsat_a_glance) (At a glance, full specification below)
- [links_page](#readable-recordslinks_page) (Compact page of links)
- [hand-written-readme](#readable-recordshand-written-readme) (Page written by hand)
- [records_page](#readable-recordsrecords_page) (Editable specification page per folder)

**Selected**: [at_a_glance](#readable-recordsat_a_glance) (At a glance, full specification below)

**Authoritative metric id**: [metric-readme-glanceability](#metric-readme-glanceability) (Understanding at a glance)

**Delegates to**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [review-tracker](../review_tracker/RECORDS.md#review-tracker) (Review Tracker)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### readable-records:full_page

<!-- esoi-base: solution_id=2b26ad7d name=07d3b3d9 description=aee878b5 advantages=2d9d9e9a disadvantages=113c1154 artifacts=eac854ad -->

**Solution id**: [readable-records](#readable-records) (Readable Specifications)

**Name**: Specification tables only

**Description**: A page in every intent folder holds what the intent is, one paragraph on how its solutions fit together, and then every problem, ideal, solution, implementation and metric by id, in the order they are kept.

**Advantages**: Nothing is left out and nothing is summarized, so the page can't mislead by omission, and it is the simplest to generate.

**Disadvantages**: A reader meets the whole specification before learning what the intent is. There's no diagram, and nothing shows where to go next.

**Artifacts**:
- [implementations/python/esoi/understanding/readable_records/interface.py::FullPageReadme](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### readable-records:at_a_glance

<!-- esoi-base: solution_id=2b26ad7d name=7153f4b2 description=89685fd8 advantages=8217c3a0 disadvantages=2529e12c artifacts=44b73fa1 -->

**Solution id**: [readable-records](#readable-records) (Readable Specifications)

**Name**: At a glance, full specification below

**Description**: The page opens with the intent's name, vision statement and opportunities, the paragraph on how its solutions fit together, and their diagram. Then come each solution with how it is called and its selected implementation, the problems and ideals in a line each, the metrics with their current leader, and links to the sub-intents, the parent intent and the top of the repository. Below a divider, every specification follows in full.

**Advantages**: A reader learns what the intent is, how it fits together and where to go next within the first screen, and loses nothing by reading on. Everything shown comes from the specifications and the code, so nothing is kept by hand.

**Disadvantages**: The page is longer, since its summary repeats what is below it, and a long paragraph of solution coherence pushes the diagram past the first screen.

**Artifacts**:
- [implementations/python/esoi/understanding/readable_records/interface.py::AtAGlanceReadme](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### readable-records:links_page

<!-- esoi-base: solution_id=2b26ad7d name=9f9dc4f0 description=b1ff293b advantages=a32e9723 disadvantages=da2ad99e artifacts=18226200 -->

**Solution id**: [readable-records](#readable-records) (Readable Specifications)

**Name**: Compact page of links

**Description**: The page holds the intent's name, its vision statement and links: to each sub-intent, the parent intent, the top of the repository and each file of specifications with its count.

**Advantages**: It's short to read and to review, and little in it can go out of date.

**Disadvantages**: A reader must open other files to learn how the solutions fit together or which to use.

**Artifacts**:
- [implementations/python/esoi/understanding/readable_records/interface.py::LinksPageReadme](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### readable-records:hand-written-readme

<!-- esoi-base: solution_id=2b26ad7d name=61b8432c description=ebc69807 advantages=1b1255cb disadvantages=3cb7d74b -->

**Solution id**: [readable-records](#readable-records) (Readable Specifications)

**Name**: Page written by hand

**Description**: A person writes an account of the intent beside its specifications, in their own words and order.

**Advantages**: It can say what the specifications don't, in the voice and order that suit its readers.

**Disadvantages**: It repeats the specifications, so it drifts from them as they change, and nothing reports that it did. It costs a person's attention at every change.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### readable-records:records_page

<!-- esoi-base: solution_id=2b26ad7d name=07d106c2 description=4b821c8c advantages=2664a326 disadvantages=287b61c0 artifacts=f494c587 -->

**Solution id**: [readable-records](#readable-records) (Readable Specifications)

**Name**: Editable specification page per folder

**Description**: Each folder that holds specifications gets one page on which every specification is a section named by its id, with its fields in the order of the specification template, lists as bullets, and every connection a link to the section it names. Fields left empty are visible, so what is missing can be seen and filled. A person edits a field on the page where they read it, and applying the page writes the edit into the specification: each field is compared with what the page held when it was generated, so a person's edit, a change made elsewhere and a conflict between the two are told apart, and neither overwrites the other. A new section becomes a new specification. A page with edits not yet applied, and a page out of date, are each reported.

**Advantages**: Specifications are read and corrected as one linked document in the place where a team already reviews work, so a correction takes no knowledge of how specifications are kept. Because fields merge one by one, a person's edit and a change made elsewhere to the same specification both stay. A change by a person is marked as the person's.

**Disadvantages**: An edit takes effect only once the page is applied, so a correction can wait unnoticed until then. An editor that reformats the page unusually can produce text that is reported instead of applied. The page shows everything, so it doesn't serve a reader who wants the intent at a glance.

**Artifacts**:
- $ esoi records pages | writes the page of each folder
- $ esoi records apply | writes a person's edits on a page into the specifications
- $ esoi records show ID | displays one specification as a document

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-readme-fidelity

<!-- esoi-base: name=d05da26d purpose=8c09e826 record=f1684551 limitations=a4099e10 solution_ids=2b26ad7d command=d1f4a54f parent_metric_ids=087b8f57 run_policy_ids=a8083038 -->

**Name**: Page fidelity

**Purpose**: Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.

**Record**: The share of cases passed: a case passes when a page equals what its specifications generate, or when a page made to differ is reported.

**Limitations**: It sees that a page matches its specifications, not that either is right or readable.

**Solution ids**:
- [readable-records](#readable-records) (Readable Specifications)

**Command**: esoi run readable_records --impl live_readme

**Parent metric ids**:
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration.

### metric-readme-glanceability

<!-- esoi-base: name=f7d07850 purpose=e5c49997 record=74cccb8f limitations=ef924009 cascading_conditionals=9b0e1a89 solution_ids=2b26ad7d command=088e264f parent_metric_ids=087b8f57 run_policy_ids=a8083038 cascading_conditionals_instruction=1a518262 cascading_conditionals_rating=7468e123 cascading_conditionals_pass=eec469c3 cascading_conditionals_when=064524ee expiration=7c69d389 -->

**Name**: Understanding at a glance

**Purpose**: Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next, from a page that says only what is specified.

**Record**: The share of intents whose page gives a first-time reader what the intent is, how its solutions fit together and where to go next within the first screen, over all intents evaluated.

**Limitations**: Without a reader, it checks properties that a clear page has, which can't say whether a person finds the page clear. A simulated reader reads differently from a person. The intents of other repositories are evaluated only on a machine that has them.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction**: For each intent folder, the generated page is checked: the vision statement, the solution coherence and the diagram end within the first screen; every solution shows how it is called and its selected implementation; every link resolves, and the page links its sub-intents and its parent; the text is finished; the page is identical when generated again; and the summary stays within its size.
  - **Rating**: An intent passes when every check passes; the value is the share of intents passed.
  - **Pass**: No other layout passes more intents.
  - **When**: After the idea tier passes, and when a layout changes.
- one-reader [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction**: One simulated first-time reader is shown the first screen of one intent's page in each layout and asked what the intent is, how its solutions fit together and where to go next; the intent owner rates each answer.
  - **Rating**: The intent owner rates each answer as what they would have said (1), partly so (0.5) or not so (0); a layout's value is the average over its answers.
  - **Pass**: The value is above every other layout's.
  - **When**: After the offline tier passes.
- five-readers [sample=sample:5 | real=yes | gate=competitive | tier=4]
  - **Instruction**: Five simulated first-time readers of differing background do the same, each on a different intent.
  - **Pass**: The value is above every other layout's.
  - **When**: After one reader passes.
- human [sample=sample:9 | real=yes | tier=final | by=human]
  - **Instruction**: Three people each open three intents that are not their own in each layout, side by side, answer the same questions and name the layout they would open first.
  - **When**: After five readers pass.

**Solution ids**:
- [readable-records](#readable-records) (Readable Specifications)

**Command**: esoi run readme_at_a_glance --impl at_a_glance; esoi run readme_at_a_glance --impl full_page; esoi run readme_at_a_glance --impl links_page

**Parent metric ids**:
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

**Expiration**: Results expire when a page's layout or the specification templates change; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
