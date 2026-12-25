# Find an applicable solution

**Purpose:** Let anyone about to create a solution, or to implement a job, find the existing solution that could do it instead.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Find an applicable solution

Part of [Pragmatic Understanding](../README.md)

## [Find an applicable solution](README.md) ([`find-applicable-solution`](SPECS.md#find-applicable-solution))

**Approach:** Search from the purpose of the job, narrowed by its approach, problems and ideals when given, and return the solutions most likely to apply, each with how to adapt it.

**Application question:** Where might you have solved something like this before?

**Out of scope:** Creating the new solution when nothing applies.

- **Problems:**
  - **[Applicable solution unfound](SPECS.md#prob-applicable-solution-unfound):** Someone about to create a solution or implement a job does not learn that an existing solution, perhaps with a parameter, could already do it.
  - **[Duplicate solution](../../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Leveraged structure](../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Used by:** [Brainstorm specifications](../brainstorm_specifications/README.md), [Communicate intent](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure solution applicability](SPECS.md#metric-for-find-an-applicable-solution):** Tell those about to create something whether an existing solution could already do the job.
  - **Formula:** [(measure-solution-applicability, 1)]
  - **Measured by:**
    - **[Measure solution applicability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability):** Tell those about to create something whether an existing solution could already do the job.
      - **Parameters:** Judges: two independent judges on each job's candidate pool, to check the judgement itself. Inputs: the job's purpose, and for each candidate returned its purpose with the problems and ideals connected to it. Weighted by rank: each rank's weight is that of a standard discounted gain, 1 over log2 of the rank plus one.
- Implemented by: [`implementations/python/esoi/understanding/readable_specs/already_decided.py`](../readable_specs/already_decided.py)

### Top implementations of Find an applicable solution


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure solution applicability](SPECS.md#metric-for-find-an-applicable-solution)**. Tell those about to create something whether an existing solution could already do the job.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Metrics

- **[Measure solution applicability](SPECS.md#metric-for-find-an-applicable-solution):** Tell those about to create something whether an existing solution could already do the job.

## Problems

- **[Applicable solution unfound](SPECS.md#prob-applicable-solution-unfound):** Someone about to create a solution or implement a job does not learn that an existing solution, perhaps with a parameter, could already do it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
