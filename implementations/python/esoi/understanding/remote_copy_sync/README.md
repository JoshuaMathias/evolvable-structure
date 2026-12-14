# Remote Copy Sync

**Purpose:** Let people correct an intent specification in the system where they already work.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Remote Copy Sync

Part of [ESOI library's understanding tools](../README.md)

## Remote Copy Sync (`remote-copy-sync`)

- Out of scope: Deciding between two people's conflicting corrections; both are shown and a person decides. It's also not the connection to any particular system, which belongs to whoever uses that system.
- Delegates to: intent-registry, review-tracker
- Entry call: `esoi.run("remote-copy-sync", '.')`
- Selected implementation: Two-way sync through an adapter (`adapter_sync`)
- Metric: Sync fidelity
- Implemented by: [`implementations/python/esoi/understanding/remote_copy_sync/interface.py`](interface.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_adapter.py`](remote_adapter.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_commands.py`](remote_commands.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_sync.py`](remote_sync.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_values.py`](remote_values.py), [`implementations/python/esoi/understanding/review_tracker/field_merge.py`](../review_tracker/field_merge.py)

### Top implementations of Remote Copy Sync

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Sync fidelity. Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Two-way sync through an adapter | `remote-copy-sync:adapter_sync` | The specifications of one intent are kept in step, both ways, with a copy in another system that people edit. Each specification is matched with its copy through a kept map of identifiers, each field is merged against what both sides held at the last sync, connections between specifications are translated through the map, and a specification added on either side is created on the other; a removal is only reported unless it is asked for. When the same field changed on both sides, the other system's text takes effect by default and the local text is kept in a report of conflicts. Everything particular to the other system is behind an adapter that the repository names in its configuration, and an adapter that keeps the copy in a file serves as the worked example. | [`interface.py`](interface.py) | selected |
| One-way export | `remote-copy-sync:export_only` | A copy of the specifications that can only be read is written to the other system at each change. People read and comment there, and a person applies what the comments say to the specifications. | no code yet |  |

## Metrics

- Sync fidelity (`metric-remote-sync-fidelity`): Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.

## Problems

- Copies of an intent drift apart (`prob-remote-copy-drifts`): An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
