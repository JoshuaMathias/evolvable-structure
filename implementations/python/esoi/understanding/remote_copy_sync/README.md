# remote_copy_sync

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > remote_copy_sync

Part of [ESOI library's understanding tools](../README.md)

## Remote copy sync (`remote-copy-sync`)

Let people correct an intent specification in the system where they already work.

- Out of scope: Judging which of two conflicting corrections is right; a stated preference takes effect, and the other text is kept and shown for a person to judge. It's also not the connection to any particular system, which belongs to whoever uses that system.
- Delegates to: intent-registry
- Entry call: `esoi.run("remote-copy-sync", '.')`
- Selected implementation: Two-way sync through an adapter (`adapter_sync`)
- Metric: none yet
- Implemented by: [`docs/reference/milestones-and-tasks.md`](../../../../../docs/reference/milestones-and-tasks.md), [`docs/reference/remote-sync.md`](../../../../../docs/reference/remote-sync.md), [`docs/reference/specs-page.md`](../../../../../docs/reference/specs-page.md), [`implementations/python/esoi/understanding/remote_copy_sync/interface.py`](interface.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_adapter.py`](remote_adapter.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_commands.py`](remote_commands.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_sync.py`](remote_sync.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_values.py`](remote_values.py) and 1 more

### Top implementations of Remote copy sync

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Sync fidelity. Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Sync fidelity (`measure-remote-sync-fidelity`)

Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Two-way sync through an adapter | `remote-copy-sync:adapter_sync` | Changes travel both ways between the specifications of one intent and a copy that people edit in another system. Each specification is paired with its copy through a kept map between the two systems' identifiers, which also translates the connections between specifications. Each field is merged against what both sides held at the last sync, by a merge that keeps what either side wrote, so changes to different fields both stay. When both sides changed the same field, one side's text takes effect (the other system's, unless stated otherwise) and the text that yields is kept in a report of conflicts. A specification added on either side is created on the other, and a removal is only reported unless it is asked for. Everything particular to the other system sits behind an adapter that whoever uses that system supplies. | [`interface.py`](interface.py) | selected |
| One-way export | `remote-copy-sync:export_only` | A copy of the specifications that can only be read is written to the other system at each change. People read and comment there, and a person applies what the comments say to the specifications. | no code yet |  |

## Metrics

- Sync fidelity (`metric-remote-sync-fidelity`): Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.

## Problems

- Copies of a specification drift apart (`prob-remote-copy-drifts`): An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
