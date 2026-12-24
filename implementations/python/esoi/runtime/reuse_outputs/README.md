# Reuse unchanged outputs

**Purpose:** Spare callers the cost of recomputing outputs that would come out the same, such as derived assumptions.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Runtime](../README.md) > Reuse unchanged outputs

Part of [ESOI Runtime](../README.md)

## [Reuse unchanged outputs](README.md) ([`reuse-outputs`](SPECS.md#reuse-outputs))

**Approach:** Keep each output under the implementation version, inputs and parameters that produced it, and recompute it when any of these changes.

**Application question:** How long does an answer stay good here?

**Out of scope:** Judging whether an output is correct.

- **Problems:**
  - **[Unseen dependencies](../../SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
  - **[Dependence unverified](../consumer_check/SPECS.md#prob-embedding-soundness-unknown):** A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.
- **Ideals:**
  - **[Leveraged structure](../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Apply philosophy](../../standards/apply_philosophy/README.md), [Interpret philosophy](../../standards/interpret_philosophy/README.md), [Operate ESOI](../../README.md)
- **Entry call:** `esoi.run("reuse-outputs", ...)`
- **Selected implementation:** **[Kept Outputs in Project Files](SPECS.md#reuse-outputsjson-file-store):** Each output is a JSON file of its own under the project (.esoi_cache/outputs, or in the folder ESOI_REUSE_DIR names), named by a digest of the solution, its inputs and its parameters, with the implementation version that produced it (a digest of the implementation's source). A lookup returns the output only when the version matches and it has not expired. Recording an output made by a new version replaces the old one and tells the dependents registered for the solution.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-reuse-unchanged-outputs):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (resource-metering, 0.5)]
  - **Measured by:**
    - **[Check promises with scripts](../../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: no kept output is returned after the implementation that produced it changed, and a kept output equals a fresh run.
    - **[Meter case resources](../../optimization/measurement_harness/resource_metering/README.md):** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.
      - **Parameters:** Time bound: the seconds of a fresh run of the same case. Cost bound: the dollars of a fresh run of the same case.
- Implemented by: [`implementations/python/esoi/runtime/reuse_outputs/interface.py`](interface.py), [`implementations/python/esoi/runtime/reuse_outputs/reuse.py`](reuse.py)

### Top implementations of Reuse unchanged outputs

| Implementation | Result | In use |
|---|---|---|
| Kept Outputs in Project Files (`json-file-store`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-reuse-unchanged-outputs)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Kept Outputs in Project Files](SPECS.md#reuse-outputsjson-file-store)** | `reuse-outputs:json-file-store` | Each output is a JSON file of its own under the project (.esoi_cache/outputs, or in the folder ESOI_REUSE_DIR names), named by a digest of the solution, its inputs and its parameters, with the implementation version that produced it (a digest of the implementation's source). A lookup returns the output only when the version matches and it has not expired. Recording an output made by a new version replaces the old one and tells the dependents registered for the solution. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Check promises with scripts](SPECS.md#metric-for-reuse-unchanged-outputs):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Runtime](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
