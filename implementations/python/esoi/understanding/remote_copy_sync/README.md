# Sync remote copies

**Purpose:** Let people correct an intent specification in the system where they already work.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Sync remote copies

Part of [Pragmatic Understanding](../README.md)

## [Sync remote copies](README.md) ([`remote-copy-sync`](SPECS.md#remote-copy-sync))

**Approach:** Keep a copy of an intent's specification in the system where people already work, and bring each correction made there to the source of truth, and each change at the source to the copy, with no text lost.

**Application question:** Where do people correct your intent's specification, and whose words should stand when both sides changed the same field?

**Out of scope:** Judging which of two conflicting corrections is right; a stated preference takes effect, and the other text is kept and shown for a person to judge. It's also not the connection to any particular system, which belongs to whoever uses that system.

- **Problems:**
  - **[Copies of a specification drift apart](SPECS.md#prob-remote-copy-drifts):** An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.
  - **[Correction out of reach](../specification_correction/SPECS.md#prob-spec-hand-editing-is-hard):** An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.
- **Ideals:**
  - **[Effortless correction](../specification_correction/SPECS.md#ideal-specs-edited-where-people-work):** A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- **Uses:** [Hold intent specifications](../../structure/intent_registry/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Hold intent specifications](../../structure/intent_registry/README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("remote-copy-sync", '.')`
- **Selected implementation:** **[Two-Way Sync through an Adapter](SPECS.md#remote-copy-syncadapter_sync):** Changes travel both ways between the specifications of one intent and a copy that people edit in another system. Each specification is paired with its copy through a kept map between the two systems' identifiers, which also translates the connections between specifications. Each field is merged against what both sides held at the last sync, by a merge that keeps what either side wrote, so changes to different fields both stay. When both sides changed the same field, one side's text takes effect (the other system's, unless stated otherwise) and the text that yields is kept in a report of conflicts. A specification added on either side is created on the other, and a removal is only reported unless it is asked for. Everything particular to the other system sits behind an adapter that whoever uses that system supplies.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-sync-remote-copies):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](../../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every change reaches the other side whole and no text is lost, in each situation (a change on one side, changes to different fields on each side, the same field changed on both, a specification added or removed, the pairing between a specification and its copy lost). Scripts: python -m pytest implementations/python/tests/test_remote_sync.py -q, against a stand-in copy until a real system is paired. Ensures: Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost. Limits: Without a real system the copy is a stand-in, so the limits of a real system (how often it may be called, the types of its fields, removals it makes itself) are not seen. It sees that text arrives, not whether people then correct more where they work.
- Implemented by: [`implementations/python/esoi/understanding/remote_copy_sync/interface.py`](interface.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_adapter.py`](remote_adapter.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_commands.py`](remote_commands.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_sync.py`](remote_sync.py), [`implementations/python/esoi/understanding/remote_copy_sync/remote_values.py`](remote_values.py), [`docs/reference/milestones-and-tasks.md`](../../../../../docs/reference/milestones-and-tasks.md), [`docs/reference/remote-sync.md`](../../../../../docs/reference/remote-sync.md), [`docs/reference/specs-page.md`](../../../../../docs/reference/specs-page.md) and 1 more

### Top implementations of Sync remote copies

| Implementation | Result | In use |
|---|---|---|
| Two-Way Sync through an Adapter (`adapter_sync`) | not measured | selected |
| One-Way Export (`export_only`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-sync-remote-copies)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Two-Way Sync through an Adapter](SPECS.md#remote-copy-syncadapter_sync)** | `remote-copy-sync:adapter_sync` | Changes travel both ways between the specifications of one intent and a copy that people edit in another system. Each specification is paired with its copy through a kept map between the two systems' identifiers, which also translates the connections between specifications. Each field is merged against what both sides held at the last sync, by a merge that keeps what either side wrote, so changes to different fields both stay. When both sides changed the same field, one side's text takes effect (the other system's, unless stated otherwise) and the text that yields is kept in a report of conflicts. A specification added on either side is created on the other, and a removal is only reported unless it is asked for. Everything particular to the other system sits behind an adapter that whoever uses that system supplies. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../../structure/intent_registry/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[One-Way Export](SPECS.md#remote-copy-syncexport_only)** | `remote-copy-sync:export_only` | A copy of the specifications that can only be read is written to the other system at each change. People read and comment there, and a person applies what the comments say to the specifications. | no code yet |  | none |

## Metrics

- **[Check promises with scripts](SPECS.md#metric-for-sync-remote-copies):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

## Problems

- **[Copies of a specification drift apart](SPECS.md#prob-remote-copy-drifts):** An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
