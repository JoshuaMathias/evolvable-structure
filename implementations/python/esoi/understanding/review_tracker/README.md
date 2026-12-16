# review_tracker

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > review_tracker

Part of [ESOI library's understanding tools](../README.md)

## Review tracker (`review-tracker`)

Bring the whole of an intent and its latest results before its owner for review.

- Out of scope: Judging whether a result passes; this solution shows that judgement and keeps the reviewer's response to it. It's also not where a specification is written or corrected.
- Delegates to: intent-registry, leaderboard
- Entry call: `esoi.run("review-tracker", '.')`
- Selected implementation: Spreadsheet of the whole network (`tracker-and-sheet`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/structure/structure_check/rules/generated.py`](../../structure/structure_check/rules/generated.py), [`implementations/python/esoi/understanding/review_tracker/field_merge.py`](field_merge.py), [`implementations/python/esoi/understanding/review_tracker/interface.py`](interface.py), [`implementations/python/esoi/understanding/review_tracker/sheets.py`](sheets.py), [`implementations/python/esoi/understanding/review_tracker/tracker.py`](tracker.py), [`implementations/python/evaluation/components/review_tracker/__init__.py`](../../../evaluation/components/review_tracker/__init__.py) and 7 more

### Top implementations of Review tracker

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_tracker` | 100% (10 of 10 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Review coverage. Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Review coverage (`measure-review-coverage`)

Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Spreadsheet of the whole network | `review-tracker:tracker-and-sheet` | The whole network of an intent is generated as five tables (problems, ideals, solutions, implementations and metrics), one row for each specification with its latest result and whether it passed, and mirrored to a spreadsheet where the reviewer reads, sorts and writes in columns of their own. Rows are matched by the id of the specification, so the reviewer's columns are kept each time the tables are generated, and are stored beside the specifications; every other column is generated again. | [`interface.py`](interface.py) | selected |
| Review where changes are proposed | `review-tracker:pull-request-review` | Each change proposed to a system is shown with a generated summary of the specifications and results it changes, and the reviewer responds there. | no code yet |  |

## Metrics

- Review coverage (`metric-review-coverage`): Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept. (leader `live_tracker`, 10 of 10 cases)

## Problems

- Review requires reading implementations (`prob-review-needs-implementations`): An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
