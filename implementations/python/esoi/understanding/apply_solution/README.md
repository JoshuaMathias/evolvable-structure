# Apply a solution to an intent

**Purpose:** Let an intent use a solution that already exists, in its own terms, instead of writing a new one.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Apply a solution to an intent

Part of [Pragmatic Understanding](../README.md)

## [Apply a solution to an intent](README.md) ([`apply-solution`](SPECS.md#apply-solution))

**Approach:** Answer the solution's application question for the intent, and record the solution among the intent's solutions with those parameter values and its origin.

**Application question:** Which solution should this intent use, and how does it answer that solution's question?

**Out of scope:** Deciding whether the solution applies.

- **Problems:**
  - **[Duplicate solution](../../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
  - **[Applicable solution unfound](../find_applicable_solution/SPECS.md#prob-applicable-solution-unfound):** Someone about to create a solution or implement a job does not learn that an existing solution, perhaps with a parameter, could already do it.
- **Ideals:**
  - **[Leveraged structure](../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Brainstorm specifications](../brainstorm_specifications/README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("apply-solution", '.')`
- **Selected implementation:** **[Applied Row Read Through to Its Origin](SPECS.md#apply-solutionapplied-row):** The intent keeps one row for each solution it applies. The row names the solution it uses (its origin) and the version policy, and holds the parameter values the intent binds, its answer to the solution's application question and the problems and ideals of its own that the use serves. Everything the solution itself says is read from the origin each time, so an improvement to the origin reaches every intent that applies it. The structure check (rule S70) reports an origin that does not resolve, a binding that names nothing in the solution's interface, a required parameter left unbound and any text copied from the origin.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-apply-a-solution-to-an-intent):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the owner of the intent that applies the solution. Specification: the intent's specifications with the applied solution. Decisions: how the applied solution serves the intent, rated by the owner against a solution written for it.
- Implemented by: [`implementations/python/esoi/understanding/apply_solution/interface.py`](interface.py), [`implementations/python/esoi/structure/library_adoption/applied.py`](../../structure/library_adoption/applied.py), [`implementations/python/esoi/structure/library_adoption/applied_repo.py`](../../structure/library_adoption/applied_repo.py), [`implementations/python/esoi/structure/structure_check/rules/applied_rules.py`](../../structure/structure_check/rules/applied_rules.py)

### Top implementations of Apply a solution to an intent

| Implementation | Result | In use |
|---|---|---|
| Applied Row Read Through to Its Origin (`applied-row`) | not measured | selected |
| Copied Solution in the Intent (`copy-into-intent`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent fidelity](SPECS.md#metric-for-apply-a-solution-to-an-intent)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Applied Row Read Through to Its Origin](SPECS.md#apply-solutionapplied-row)** | `apply-solution:applied-row` | The intent keeps one row for each solution it applies. The row names the solution it uses (its origin) and the version policy, and holds the parameter values the intent binds, its answer to the solution's application question and the problems and ideals of its own that the use serves. Everything the solution itself says is read from the origin each time, so an improvement to the origin reaches every intent that applies it. The structure check (rule S70) reports an origin that does not resolve, a binding that names nothing in the solution's interface, a required parameter left unbound and any text copied from the origin. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Copied Solution in the Intent](SPECS.md#apply-solutioncopy-into-intent)** | `apply-solution:copy-into-intent` | The intent receives a copy of the solution's fields and edits them to fit, so it holds its own definition of the solution. | no code yet |  | none |

## Metrics

- **[Measure intent fidelity](SPECS.md#metric-for-apply-a-solution-to-an-intent):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
