# Provide measuring solutions

**Purpose:** Give every metric a measuring solution to apply, found in one place apart from the solution it measures.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > Provide measuring solutions

Part of [Pragmatic Optimization](../README.md)

## [Provide measuring solutions](README.md) (`provide-measuring-solutions`)

**Approach:** Hold every measuring solution in one hierarchy, and have each metric apply one with its own parameters instead of writing a measure of its own.

**Application question:** Which measuring solution does the metric apply, and with which parameters?

**Out of scope:** Deciding whether a measure is good, which belongs to the measures of the measuring solutions, and running a metric.

- **Entry call:** No entry declared
- **Selected implementation:** **Measuring Solutions:** Every measuring solution is held in this one hierarchy, with Measurement quality as the sub-intent that refines them. A metric of any intent names one of its solutions and gives parameters, and the solution's own specification says what each parameter means. **Uses:** [Metric refinement](measuring/metric_refinement/README.md), [Exploration yield](measuring/SPECS.md#measure-exploration-yield), [Metric discrimination](measuring/SPECS.md#measure-case-discrimination), [Measurement fidelity](measuring/SPECS.md#measure-provenance-completeness), [Application effort](measuring/SPECS.md#measure-adoption-effort), [Intent fidelity](measuring/SPECS.md#measure-intent-fidelity), [Evolvability](measuring/SPECS.md#measure-evolvability), [Intent owner value efficiency](measuring/SPECS.md#measure-intent-owner-value-efficiency), [Contribution reach](measuring/SPECS.md#measure-contribution-reach), [Structure return for cost](measuring/SPECS.md#measure-structure-cost-against-catches), [Steps followed](measuring/SPECS.md#measure-steps-followed).
- **Metric:** **[Scripted check](SPECS.md#metric-for-provide-measuring-solutions):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Scripted check](../measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every metric names a measuring solution that exists; every measuring solution is in the measuring hierarchy. Scripts: one script reads every metrics file.

### Top implementations of Provide measuring solutions

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Scripted check](SPECS.md#metric-for-provide-measuring-solutions)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Measuring Solutions](measuring/README.md)** (sub-intent): Every metric applies a measuring solution with its own parameters, and no measure is written twice.
- **[Metric refinement](measuring/metric_refinement/README.md)** (solution with implementations and parts below it): Refine each metric toward what its intent owner values.

## Metrics

- **[Scripted check](SPECS.md#metric-for-provide-measuring-solutions):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Down: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](measuring/metric_refinement/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
