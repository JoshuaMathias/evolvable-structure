# Records of review_tracker

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-review-needs-implementations

<!-- esoi-base: name=43311251 description=9d5e0ff6 who_has_it=d7a370ad significance=eed517c5 impediment=016bd1f4 workarounds=2c0f658b solution_ids=ea8b5c0f ideal_ids=a7913531 parent_problem_ids=4013cee1 -->

**Name**: Review needs implementations

**Description**: A person who wants to steer quality has to read implementations, because ideals, metrics and current results are not gathered anywhere they can read and correct.

**Who has it**: Joshua and the people who direct the work, who should be able to steer by reviewing metrics without having to read implementations.

**Significance**: Review either does not happen or consumes the time it was meant to save, and human judgment rarely reaches the definition of "best".

**Impediment**: Results live across folders and repositories, a metric is only worth reviewing if it measures its ideal, and edits made in a review must flow back to the source.

**Workarounds**: Dashboards, shared spreadsheets, pull-request review, status reports.

**Solution ids**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [review-tracker](#review-tracker) (Review Tracker)

**Ideal ids**:
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Solutions

### review-tracker

<!-- esoi-base: name=f4738d01 description=06138f34 purpose=e230758c approach=4351f674 out_of_scope=de719a89 measures_of_success=91aa90e0 milestones=1a6c5716 knowledge=3b085b9a parameters=f2c7d5f8 inputs=175b60fe outputs=469969b9 effects=3db77562 usage_notes=f18eb8c8 problem_ids=1e2748a9 ideal_ids=a7913531 metric_ids=e224f0fc interface_name=5ee84c19 implementations=ba094735 selected=4e9f6192 delegates_to=9ef33d0f change_driver=59e094f3 -->

> Chosen now: [Tracker and sheet](#review-trackertracker-and-sheet) (it is the one selected). The metric's leader is `live_tracker`.

**Name**: Review Tracker

**Description**: Lets a reviewer see the whole intent network and its latest results in one place and make decisions there, without learning the repository layout.

**Purpose**: Put the whole intent network and its current results in front of a reviewer, and carry their edits back to the records.

**Approach**: Build one review view from the records and results, and return the reviewer's edits to the records so that rebuilds keep them.

**Out of scope**: Holding truth beyond the review columns; calling verdicts.

**Measures of success**: Joshua can make and record every review decision from the sheet. Standing conditions: Every record and its latest verdict appears in one sheet; reviewer edits survive rebuilds and flow back to the repository.

**Milestones**: 1. Review coverage: every record and verdict is present in the sheet and every reviewer edit survives a rebuild and reaches the repository, and all tracker cases pass. [met: 2026-10-26]

**Knowledge**:
- Spreadsheets as the team's review medium. *(best guess; the solution's knowledge field of review-tracker, migrated 2026-11-08)* <!-- k-review-tracker-1 -->
- two-way sync keyed by record id. *(best guess; the solution's knowledge field of review-tracker, migrated 2026-11-08)* <!-- k-review-tracker-2 -->

**Parameters**: Which tabs, which columns a reviewer may edit.

**Inputs**: The registry and the results log.

**Outputs**: Generated tracker tables and the synced sheet.

**Effects**: Writes the sheet.

**Usage notes**: Rebuild after any registry or result change; the check fails when the tracker is stale.

**Problem ids**:
- [prob-review-needs-implementations](#prob-review-needs-implementations) (Review needs implementations)

**Ideal ids**:
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)

**Metric ids**:
- [metric-review-coverage](#metric-review-coverage) (Review coverage)

**Interface name**: ReviewTracking

**Implementations**:
- [tracker-and-sheet](#review-trackertracker-and-sheet) (Tracker and sheet)
- [pull-request-review](#review-trackerpull-request-review) (Review in the pull request)

**Selected**: [tracker-and-sheet](#review-trackertracker-and-sheet) (Tracker and sheet)

**Delegates to**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### review-tracker:tracker-and-sheet

<!-- esoi-base: solution_id=c6305e42 name=d2396af8 description=0ab55825 advantages=279d92c2 disadvantages=2ba48b66 artifacts=bf291e46 -->

**Solution id**: [review-tracker](#review-tracker) (Review Tracker)

**Name**: Tracker and sheet

**Description**: `esoi tracker build` generates the tracker tables from the registry and results; `esoi sheet-sync` merges them two-way with the Google Sheet by record id, keeping reviewer columns.

**Advantages**: The reviewer works in a sheet while the repository stays the source. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: Only review columns flow back, so other edits in the sheet are overwritten.

**Artifacts**:
- [implementations/python/esoi/understanding/review_tracker/interface.py::TrackerAndSheet](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### review-tracker:pull-request-review

<!-- esoi-base: solution_id=c6305e42 name=98fd2114 description=e495819a advantages=722fb615 disadvantages=63d98619 -->

**Solution id**: [review-tracker](#review-tracker) (Review Tracker)

**Name**: Review in the pull request

**Description**: Shows a generated summary of the changed records and results as a comment on each pull request, and the reviewer answers there.

**Advantages**: No sheet to keep, and review happens where code review already happens.

**Disadvantages**: The reviewer sees only what changed, never the whole network in one view, and needs a repository account.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-review-coverage

<!-- esoi-base: name=b7e8dee8 purpose=febf40d6 record=f48fb182 solution_ids=c6305e42 command=c86e0960 parent_metric_ids=2a427e16 run_policy_ids=a8083038 -->

**Name**: Review coverage

**Purpose**: Share of records and verdicts present in the sheet, and share of reviewer edits that survive a rebuild and reach the repository.

**Record**: The share of records and verdicts present in the sheet, and the share of reviewer edits that survive a rebuild and reach the repository, per sync.

**Solution ids**:
- [review-tracker](#review-tracker) (Review Tracker)

**Command**: esoi run review_tracker --impl live_tracker

**Parent metric ids**:
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)
- [metric-promotion-correctness](../../optimization/promote_the_winner/RECORDS.md#metric-promotion-correctness) (Promotion correctness)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
