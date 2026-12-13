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
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Review by metric)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Solutions

### review-tracker

<!-- esoi-base: name=f4738d01 description=06138f34 purpose=f4773b45 approach=4ddf2ae9 out_of_scope=de719a89 milestones=634826f2 knowledge=12437390 measures_of_success=91aa90e0 parameters=f2c7d5f8 inputs=175b60fe outputs=469969b9 effects=3db77562 usage_notes=f18eb8c8 problem_ids=b328b84a ideal_ids=5db55a09 metric_ids=4e308e11 interface_name=5ee84c19 implementations=4f2bea9f selected=4e9f6192 authoritative_metric_id=e224f0fc delegates_to=9ef33d0f change_driver=59e094f3 -->

> Chosen now: [Tracker and sheet](#review-trackertracker-and-sheet) (it is the one selected). The metric's leader is `live_tracker`.

**Name**: Review Tracker

**Description**: Lets a reviewer see the whole intent network and its latest results in one place and make decisions there, without learning the repository layout.

**Purpose**: Put the whole intent network and its current results in front of a reviewer, carry their edits back to the records, and keep a copy of an intent's records that people edit elsewhere in step with them.

**Approach**: Build one review view from the records and results, and return the reviewer's edits to the records so that rebuilds keep them, merging field by field against what both sides held at the last sync.

**Out of scope**: Holding truth beyond the review columns; calling verdicts.

**Milestones**:
1. Review coverage: every record and verdict is present in the sheet and every reviewer edit survives a rebuild and reaches the repository, and all tracker cases pass. [met: 2026-10-26]
2. Record editability: a field edited in a remote copy and another edited here both reach the other side, a field changed on both sides loses neither text, and the focused sync tests pass.

**Knowledge**: knowledge.csv: k-review-tracker-1;k-review-tracker-2

**Measures of success**: Joshua can make and record every review decision from the sheet. Standing conditions: Every record and its latest verdict appears in one sheet; reviewer edits survive rebuilds and flow back to the repository.

**Parameters**: Which tabs, which columns a reviewer may edit.

**Inputs**: The registry and the results log.

**Outputs**: Generated tracker tables and the synced sheet.

**Effects**: Writes the sheet.

**Usage notes**: Rebuild after any registry or result change; the check fails when the tracker is stale.

**Problem ids**:
- [prob-review-needs-implementations](#prob-review-needs-implementations) (Review needs implementations)
- [prob-record-hand-editing-is-hard](../../structure/intent_registry/RECORDS.md#prob-record-hand-editing-is-hard) (Editing one record by hand is hard)

**Ideal ids**:
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Review by metric)
- [ideal-records-edited-where-people-work](../../structure/intent_registry/RECORDS.md#ideal-records-edited-where-people-work) (Records edited where people work)

**Metric ids**:
- [metric-review-coverage](#metric-review-coverage) (Review coverage)
- [metric-record-editability](../../structure/intent_registry/RECORDS.md#metric-record-editability) (Record editability)

**Interface name**: ReviewTracking

**Implementations**:
- [tracker-and-sheet](#review-trackertracker-and-sheet) (Tracker and sheet)
- [pull-request-review](#review-trackerpull-request-review) (Review in the pull request)
- [remote_copy_sync](#review-trackerremote_copy_sync) (Remote copy through an adapter)

**Selected**: [tracker-and-sheet](#review-trackertracker-and-sheet) (Tracker and sheet)

**Authoritative metric id**: [metric-review-coverage](#metric-review-coverage) (Review coverage)

**Delegates to**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Change driver**: alignment with humans or policies

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### review-tracker:tracker-and-sheet

<!-- esoi-base: solution_id=c6305e42 filepath=bf291e46 name=d2396af8 description=0ab55825 advantages=279d92c2 disadvantages=2ba48b66 -->

**Solution id**: [review-tracker](#review-tracker) (Review Tracker)

**Filepath**: implementations/python/esoi/understanding/review_tracker/interface.py::TrackerAndSheet

**Name**: Tracker and sheet

**Description**: `esoi tracker build` generates the tracker tables from the registry and results; `esoi sheet-sync` merges them two-way with the Google Sheet by record id, keeping reviewer columns.

**Advantages**: The reviewer works in a sheet while the repository stays the source. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: Only review columns flow back, so other edits in the sheet are overwritten.

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### review-tracker:pull-request-review

<!-- esoi-base: solution_id=c6305e42 name=98fd2114 description=e495819a advantages=722fb615 disadvantages=63d98619 -->

**Solution id**: [review-tracker](#review-tracker) (Review Tracker)

**Name**: Review in the pull request

**Description**: Shows a generated summary of the changed records and results as a comment on each pull request, and the reviewer answers there.

**Advantages**: No sheet to keep, and review happens where code review already happens.

**Disadvantages**: The reviewer sees only what changed, never the whole network in one view, and needs a repository account.

> Not filled in (add a line such as `**Filepath**: text` to fill one): Filepath, Sub intent, Uses solution ids.

### review-tracker:remote_copy_sync

<!-- esoi-base: solution_id=c6305e42 name=9d7748cb description=c927e31d advantages=155c7dd8 disadvantages=d6f37fb2 -->

**Solution id**: [review-tracker](#review-tracker) (Review Tracker)

**Name**: Remote copy through an adapter

**Description**: `esoi remote status|pull|push|sync` keeps the records of one intent in step, both ways, with a copy another system holds and people edit, through an adapter the repository names in `[remote]` of esoi.toml (a `module:factory` and its options). The library holds the stages: match records by a map of local and remote ids, merge per field against the last sync, translate link columns through the map, create and delete (a deletion is a dry run unless `--delete`). A folder adapter is the worked example and no adapter for a product lives in the library. The remote's edit wins a conflict by default, and the local text is kept in a conflicts report.

**Advantages**: People edit where they already work, in any system an adapter can read, without the library learning that system; a field edited there and another edited here both survive; the remote may hold fewer columns; the state file is kept out of git; an adopter writes its adapter in its own repository.

**Disadvantages**: An adapter is code each adopter writes and keeps; the id map and base hashes in the state file are one more thing to lose (a first sync matches by the recorded local id, then by name, and reports before writing); two places to edit one set of fields invite disagreement that only the conflicts report shows.

> Not filled in (add a line such as `**Filepath**: text` to fill one): Filepath, Sub intent, Uses solution ids.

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

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
