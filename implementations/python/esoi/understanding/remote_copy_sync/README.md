# Remote Copy Sync

**Purpose:** Keep the records of one intent in step, both ways, with a copy that people edit in another system.

Breadcrumb: [Top](../../../../../esoi/README.md) > [How People and Agents Come to Apply ESOI](../README.md) > Remote Copy Sync

Part of [How People and Agents Come to Apply ESOI](../README.md)

## Remote Copy Sync (`remote-copy-sync`)

- Out of scope: Holding the records, which stay in the CSV files for code to read; any one outside system, whose adapter belongs to the application that uses it; choosing between two people's conflicting edits.
- Delegates to: intent-registry, review-tracker
- Entry call: `esoi.run("remote-copy-sync", '.')`
- Selected implementation: Sync through an adapter (`adapter_sync`)
- Metric: Remote sync fidelity
- Implemented by: [`implementations/python/esoi/understanding/remote_copy_sync/interface.py`](interface.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_adapter.py`](remote_adapter.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_commands.py`](remote_commands.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_sync.py`](remote_sync.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_values.py`](remote_values.py), [`implementations/python/esoi/understanding/review_tracker/field_merge.py`](../review_tracker/field_merge.py)

### Top implementations of Remote Copy Sync

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Remote sync fidelity. Measures whether an edit made in the remote copy and a change made here both reach the other side whole, and whether a conflict or a lost map of ids loses either text.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Sync through an adapter | `remote-copy-sync:adapter_sync` | `esoi remote status/pull/push/sync` keeps the records of one intent in step, both ways, with a copy another system holds and people edit, through an adapter the repository names in `[remote]` of esoi.toml (a `module:factory` and its options). The library holds the stages: match records by a map of local and remote ids, merge per field against the last sync, translate link columns through the map, create and delete (a deletion is a dry run unless `--delete`). A folder adapter, which keeps the copy in one JSON file, is the worked example and the test double and no adapter for a product lives in the library. The remote's edit wins a conflict by default, and the local text is kept in a conflicts report. | [`interface.py`](interface.py) | selected |
| One-way export | `remote-copy-sync:export_only` | The repository writes a read-only copy of its records to the other system on each change; people comment there and a person applies what they say by hand. | no code yet |  |

## Metrics

- Remote sync fidelity (`metric-remote-sync-fidelity`): Measures whether an edit made in the remote copy and a change made here both reach the other side whole, and whether a conflict or a lost map of ids loses either text.

## Problems

- A remote copy of the records drifts (`prob-remote-copy-drifts`): A copy of an intent's records that people edit in another system drifts from the repository: edits made there do not reach the records, and changes made here overwrite them, so two versions of one intent are kept and reconciled by hand.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [How People and Agents Come to Apply ESOI](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
