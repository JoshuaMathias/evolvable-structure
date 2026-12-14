# Records of review_tracker

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-review-needs-implementations

<!-- esoi-base: name=43311251 description=d33e2406 who_has_it=45e8d1e5 significance=65ef0900 impediment=66098646 constraints=741a0edb workarounds=9aa58ff0 solution_ids=ea8b5c0f ideal_ids=a7913531 parent_problem_ids=38c8dced -->

**Name**: Review needs implementations

**Description**: An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.

**Who has it**: Intent owners, and those who wait on their review.

**Significance**: On one extreme, review consumes the time it was meant to save, and the owner's attention goes to implementations, where it has the least effect; on the other extreme, review doesn't happen, and the owner's judgement doesn't reach the metrics that define what is best.

**Impediment**: Specifications and results are produced in different places at different times, a result means little apart from the ideal and metric it belongs to, and a review made on a gathered view is lost unless it returns to the source.

**Constraints**: Gather every specification with its latest result in one view that an intent owner can review without knowing how either is kept. Return what the reviewer notes to the source of truth, and keep it when the view is gathered again. Welcome review of implementations without requiring it.

**Workarounds**: Dashboards, status reports, meetings, and reviewing a sample of the work itself.

**Solution ids**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [review-tracker](#review-tracker) (Review Tracker)

**Ideal ids**:
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)

**Parent problem ids**:
- [prob-progress-waits-on-people](../../RECORDS.md#prob-progress-waits-on-people) (Progress waits on people)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### review-tracker

<!-- esoi-base: name=f4738d01 description=ef09f2e0 purpose=4bc5c83b approach=4d4ea3a3 application_question=e14f04cf out_of_scope=12223ce5 measures_of_success=e715de24 milestones=5b69e413 knowledge=48cc7dbf parameters=4c6a3d06 inputs=63b3b16a outputs=86609a17 effects=6fcf0e7b usage_notes=7360e221 problem_ids=1e2748a9 ideal_ids=a7913531 metric_ids=e224f0fc interface_name=5ee84c19 implementations=ba094735 selected=4e9f6192 authoritative_metric_id=e224f0fc delegates_to=9ef33d0f change_driver=59e094f3 -->

> Chosen now: [Review tables and a synced sheet](#review-trackertracker-and-sheet) (it is the one selected). The metric's leader is `live_tracker`.

**Name**: Review Tracker

**Description**: An intent owner's review has the most value at metrics and their results, and it reaches them only when they can be seen together. The whole network of an intent (its problems, ideals, solutions, implementations and metrics) is gathered into one view, with the latest result and verdict beside each, in a medium where the reviewer already works. The reviewer's notes are kept with the view, survive every time it is gathered again, and return to the source. The view holds nothing of its own beyond the review, so it can't become a second source of truth.

**Purpose**: Give an intent owner the whole intent and its latest results to review in one place.

**Approach**: Gather every specification and its latest result into one view for review, keep the reviewer's notes each time the view is gathered again, and return them to the source.

**Application question**: Where do you review your intent and its latest results?

**Out of scope**: Deciding a verdict; this solution shows each verdict and keeps the reviewer's response to it. It's also not where a specification is written or corrected: only the reviewer's own notes return from the view.

**Measures of success**: The share of an intent's specifications and latest results that its owner can review in one place, with every note they make kept.

**Milestones**:
1. Every specification and its latest verdict is present in the view, and every note a reviewer makes survives the view being gathered again and reaches the source, in every case tested. [met: 2026-10-26]
2. For all of 5 simulated AI intent owners, every review decision on a representative intent is made from the view alone, with less attention than from the best available baseline.
3. All of 3 intent owners make thirty review decisions between them from the view without opening an implementation, and any decision that needed more has improved the view and been re-evaluated on the same person if available.

**Knowledge**:
- A reviewer needs the whole before its parts, so the view shows the entire network of an intent at once and details on demand. *(perspective; Overview first, zoom and filter, then details on demand: Shneiderman, The Eyes Have It, 1996)* <!-- k-review-tracker-1 -->
- Matching rows by a lasting identifier lets a view that is generated again keep what a person added to it, so a reviewer's notes are kept by the id of the specification they concern. *(best guess; Chosen in this library's design; not drawn from a published source)* <!-- k-review-tracker-2 -->
- People review most readily in a medium they already use and can sort and annotate, so the view is tables that open in a spreadsheet. *(assumption; Chosen by the author, from reviewing with a team; not drawn from a published source)* <!-- k-review-tracker-3 -->

**Parameters**: Which tables are gathered, and which columns a reviewer may write in.

**Inputs**: The specifications of the intent and the log of results.

**Outputs**: The review tables, and a sheet kept in step with them.

**Effects**: Writes the review tables and, on request, the sheet.

**Usage notes**: Gather the view again with `esoi tracker build` after specifications or results change; the check reports a view that is out of date. `esoi sheet-sync` keeps the sheet in step.

**Problem ids**:
- [prob-review-needs-implementations](#prob-review-needs-implementations) (Review needs implementations)

**Ideal ids**:
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)

**Metric ids**:
- [metric-review-coverage](#metric-review-coverage) (Review coverage)

**Interface name**: ReviewTracking

**Implementations**:
- [tracker-and-sheet](#review-trackertracker-and-sheet) (Review tables and a synced sheet)
- [pull-request-review](#review-trackerpull-request-review) (Review where changes are proposed)

**Selected**: [tracker-and-sheet](#review-trackertracker-and-sheet) (Review tables and a synced sheet)

**Authoritative metric id**: [metric-review-coverage](#metric-review-coverage) (Review coverage)

**Delegates to**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### review-tracker:tracker-and-sheet

<!-- esoi-base: solution_id=c6305e42 name=be25375d description=ecafe89a advantages=f9e2ba1f disadvantages=8f22c9aa artifacts=a920d2c9 -->

**Solution id**: [review-tracker](#review-tracker) (Review Tracker)

**Name**: Review tables and a synced sheet

**Description**: The whole network of an intent is generated as five tables (problems, ideals, solutions, implementations and metrics), each row with its latest result and verdict, and kept beside the specifications. The tables are kept in step with a spreadsheet, row by row through each specification's id, where the reviewer reads, sorts and writes in columns of their own. Those columns are kept each time the tables are generated and return to the repository; every other column is generated again.

**Advantages**: The reviewer works in a spreadsheet they already know, with the whole network in view at once, while the repository remains the source of truth. Because only the reviewer's own columns return, the view can't alter a specification by accident.

**Disadvantages**: Whatever a reviewer changes outside their own columns is overwritten at the next sync, so a correction to a specification must be made elsewhere. It depends on one spreadsheet service and the access it requires.

**Artifacts**:
- [implementations/python/esoi/understanding/review_tracker/interface.py::TrackerAndSheet](interface.py)
- $ esoi tracker build | gathers the review tables
- $ esoi sheet-sync | keeps the sheet in step with the tables

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### review-tracker:pull-request-review

<!-- esoi-base: solution_id=c6305e42 name=23be93c7 description=e54a9577 advantages=608aa7ec disadvantages=ac83394f -->

**Solution id**: [review-tracker](#review-tracker) (Review Tracker)

**Name**: Review where changes are proposed

**Description**: Each change proposed to a system is shown with a generated summary of the specifications and results it changes, and the reviewer responds there.

**Advantages**: There's no separate view to keep, and review happens at the moment of change, where a team already reviews work.

**Disadvantages**: The reviewer sees only what changed and never the whole network at once, so what has gone unreviewed stays unseen. It requires the reviewer to hold an account where the code is kept.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-review-coverage

<!-- esoi-base: name=b7e8dee8 purpose=677095cd record=e595bfdf limitations=e99f5853 cascading_conditionals=18d09a4d solution_ids=c6305e42 command=c86e0960 parent_metric_ids=2a427e16 run_policy_ids=a8083038 cascading_conditionals_instruction=5d7c6d51 cascading_conditionals_rating=44136fa3 cascading_conditionals_pass=edb7ac2b cascading_conditionals_when=458bb4c6 expiration=a46e1ec8 -->

**Name**: Review coverage

**Purpose**: Ensures an intent owner can review every specification of an intent with its latest result in one place, and that every note they make there is kept.

**Record**: The share of cases passed: a case passes when a specification and its latest verdict are present in the view, or when a reviewer's note survives the view being gathered again and reaches the source.

**Limitations**: It sees that everything is present and kept, not whether a reviewer can decide from what is shown, nor whether their review moves from implementations toward metrics.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Cases over a constructed intent are run: every specification and verdict is looked for in the view, and a reviewer's notes are written, the view is gathered again, and the notes are looked for in the view and at the source.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and when how the view is gathered changes.
- one-review [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated AI intent owner makes the review decisions of one representative intent from the view alone, and names each decision for which the view was not enough.
  - **Pass**: Every decision is made from the view alone.
  - **When**: After the offline tier passes.
- five-reviews [sample=sample:5 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Five simulated AI intent owners of differing intents do the same, and the attention each spends is compared with reviewing from the best available baseline.
  - **Pass**: All five decide from the view alone, with less attention than their baseline.
  - **When**: After one review passes.
- three-owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Three intent owners make thirty review decisions on their own intents between them from the view and indicate each decision that required opening an implementation; each such decision improves the view and is re-evaluated with the same person where available.
  - **When**: After five reviews pass.

**Solution ids**:
- [review-tracker](#review-tracker) (Review Tracker)

**Command**: esoi run review_tracker --impl live_tracker

**Parent metric ids**:
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)
- [metric-promotion-correctness](../../optimization/promote_the_winner/RECORDS.md#metric-promotion-correctness) (Promotion correctness)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

**Expiration**: Results expire when how the view is gathered or what it shows changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
