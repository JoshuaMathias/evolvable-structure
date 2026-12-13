# Review Tracker

**Purpose:** Put the whole intent network and its current results in front of a reviewer, carry their edits back to the records, and keep a copy of an intent's records that people edit elsewhere in step with them.

Breadcrumb: [Top](../../../../../esoi/README.md) > [How People and Agents Come to Apply ESOI](../README.md) > Review Tracker

Part of [How People and Agents Come to Apply ESOI](../README.md)

## Review Tracker (`review-tracker`)

- Out of scope: Holding truth beyond the review columns; calling verdicts.
- Delegates to: intent-registry, leaderboard
- Entry call: `esoi.run("review-tracker", '.')`
- Selected implementation: Tracker and sheet (`tracker-and-sheet`)
- Metric: Review coverage, Record editability
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/structure/structure_check/rules/generated.py`](../../structure/structure_check/rules/generated.py), [`implementations/python/esoi/understanding/review_tracker/field_merge.py`](field_merge.py), [`implementations/python/esoi/understanding/review_tracker/interface.py`](interface.py), [`implementations/python/esoi/understanding/review_tracker/remote_adapter.py`](remote_adapter.py), [`implementations/python/esoi/understanding/review_tracker/remote_commands.py`](remote_commands.py), [`implementations/python/esoi/understanding/review_tracker/remote_sync.py`](remote_sync.py) and 11 more

### Top implementations of Review Tracker

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Record editability. Measures whether a person can change a field of a record, or add a record, where they already work and have the change reach the records alone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Tracker and sheet | `review-tracker:tracker-and-sheet` | `esoi tracker build` generates the tracker tables from the registry and results; `esoi sheet-sync` merges them two-way with the Google Sheet by record id, keeping reviewer columns. | [`interface.py`](interface.py) | selected |
| Review in the pull request | `review-tracker:pull-request-review` | Shows a generated summary of the changed records and results as a comment on each pull request, and the reviewer answers there. | no code yet |  |
| Remote copy through an adapter | `review-tracker:remote_copy_sync` | `esoi remote status/pull/push/sync` keeps the records of one intent in step, both ways, with a copy another system holds and people edit, through an adapter the repository names in `[remote]` of esoi.toml (a `module:factory` and its options). The library holds the stages: match records by a map of local and remote ids, merge per field against the last sync, translate link columns through the map, create and delete (a deletion is a dry run unless `--delete`). A folder adapter is the worked example and no adapter for a product lives in the library. The remote's edit wins a conflict by default, and the local text is kept in a conflicts report. | no code yet |  |

## Metrics

- Review coverage (`metric-review-coverage`): Share of records and verdicts present in the sheet, and share of reviewer edits that survive a rebuild and reach the repository. (leader `live_tracker`, 10 of 10 cases)

## Problems

- Review needs implementations (`prob-review-needs-implementations`): A person who wants to steer quality has to read implementations, because ideals, metrics and current results are not gathered anywhere they can read and correct.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [How People and Agents Come to Apply ESOI](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
