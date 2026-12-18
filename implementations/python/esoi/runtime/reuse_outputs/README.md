# Reuse unchanged outputs

**Purpose:** Spare callers the cost of recomputing outputs that would come out the same, such as derived assumptions.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Runtime](../README.md) > Reuse unchanged outputs

Part of [ESOI Runtime](../README.md)

## [Reuse unchanged outputs](README.md) (`reuse-outputs`)

**Approach:** Keep each output under the implementation version, inputs and parameters that produced it, and recompute it when any of these changes.

**Application question:** May this solution's outputs be reused, and for how long?

**Out of scope:** Judging whether an output is correct.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Scripted check](SPECS.md#metric-for-reuse-unchanged-outputs):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 0.5), (resource-metering, 0.5)]
  - **Measured by:**
    - **[Scripted check](../../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
    - **[Resource metering](../../optimization/measurement_harness/resource_metering/README.md):** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.

### Top implementations of Reuse unchanged outputs

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Scripted check](SPECS.md#metric-for-reuse-unchanged-outputs)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Metrics

- **[Scripted check](SPECS.md#metric-for-reuse-unchanged-outputs):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Runtime](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
