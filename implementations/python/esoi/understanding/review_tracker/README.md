# Review Tracker

**Purpose:** Give an intent owner the whole intent and its latest results to review in one place.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Review Tracker

Part of [ESOI library's understanding tools](../README.md)

## Review Tracker (`review-tracker`)

- Out of scope: Deciding a verdict; this solution shows each verdict and keeps the reviewer's response to it. It's also not where a specification is written or corrected: only the reviewer's own notes return from the view.
- Delegates to: intent-registry, leaderboard
- Entry call: `esoi.run("review-tracker", '.')`
- Selected implementation: Review tables and a synced sheet (`tracker-and-sheet`)
- Metric: Review coverage
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/structure/structure_check/rules/generated.py`](../../structure/structure_check/rules/generated.py), [`implementations/python/esoi/understanding/review_tracker/field_merge.py`](field_merge.py), [`implementations/python/esoi/understanding/review_tracker/interface.py`](interface.py), [`implementations/python/esoi/understanding/review_tracker/sheets.py`](sheets.py), [`implementations/python/esoi/understanding/review_tracker/tracker.py`](tracker.py), [`implementations/python/evaluation/components/review_tracker/__init__.py`](../../../evaluation/components/review_tracker/__init__.py) and 7 more

### Top implementations of Review Tracker

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_tracker` | 100% (10 of 10 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Review coverage. Ensures an intent owner can review every specification of an intent with its latest result in one place, and that every note they make there is kept.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Review tables and a synced sheet | `review-tracker:tracker-and-sheet` | The whole network of an intent is generated as five tables (problems, ideals, solutions, implementations and metrics), each row with its latest result and verdict, and kept beside the specifications. The tables are kept in step with a spreadsheet, row by row through each specification's id, where the reviewer reads, sorts and writes in columns of their own. Those columns are kept each time the tables are generated and return to the repository; every other column is generated again. | [`interface.py`](interface.py) | selected |
| Review where changes are proposed | `review-tracker:pull-request-review` | Each change proposed to a system is shown with a generated summary of the specifications and results it changes, and the reviewer responds there. | no code yet |  |

## Metrics

- Review coverage (`metric-review-coverage`): Ensures an intent owner can review every specification of an intent with its latest result in one place, and that every note they make there is kept. (leader `live_tracker`, 10 of 10 cases)

## Problems

- Review needs implementations (`prob-review-needs-implementations`): An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
