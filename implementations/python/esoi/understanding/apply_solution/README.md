# Apply a solution to an intent

**Purpose:** Let an intent use a solution that already exists, in its own terms, instead of writing a new one.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Apply a solution to an intent

Part of [Pragmatic Understanding](../README.md)

## [Apply a solution to an intent](README.md) ([`apply-solution`](SPECS.md#apply-solution))

**Approach:** Present the solution's application question and parameters once, when it is added to the intent, and keep the answer, the values it chooses and the solution's origin.

**Out of scope:** Deciding whether the solution applies.

**Normally carried out by:** the intent's owner (human)

- **Problems:**
  - **[Duplicate solution](../../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
  - **[Applicable solution unfound](../find_applicable_solution/SPECS.md#prob-applicable-solution-unfound):** Someone about to create a solution or implement a job does not learn that an existing solution, perhaps with a parameter, could already do it.
- **Ideals:**
  - **[Leveraged structure](../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Brainstorm specifications](../brainstorm_specifications/README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("apply-solution", '.')`
- **Selected implementation:** **[Applied Row Read Through to Its Origin](SPECS.md#apply-solutionapplied-row):** The intent keeps one row for each solution it applies. The row names the solution it uses (its origin) and the version policy, and holds the parameter values the intent binds, its answer to the solution's application question and the problems and ideals of its own that the use serves. Everything the solution itself says is read from the origin each time, so an improvement to the origin reaches every intent that applies it. The structure check (rule S70) reports an origin that does not resolve, a binding that names nothing in the solution's interface, a required parameter left unbound and any text copied from the origin. `esoi apply` shows the solution's question and parameters, takes an answer or a draft, or a whole drafted set, and writes the rows after a preview. Steps, each with what it takes and gives: (1) say what is on your mind (gives the person's words as they are; operator: the intent's owner (human, required)); (2) fill in what the words answer (takes the words, what is open and the solutions there are; gives lines with their values, each stated, implied or suggested); (3) confirm, change or add (takes all of it, shown together; gives one reply; operator: the intent's owner (human, required)); (4) take the reply apart (takes the reply and what is drafted or open; gives every change it means, written together, and a contradiction with both answers); (5) carry the line out (takes its values, how and the inputs of this time; gives how it went; operator: the solution's own); (6) look at what didn't work (takes what happened; gives another value, another way or something to know next time). A step without an operator can be worked out by anyone from what it takes. `esoi answer` does steps 2, 4 and 6 in one call each. A draft has no certainty until the intent's owner has seen it. No model is called: whoever fills in says which values the words choose.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-apply-a-solution-to-an-intent):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the owner of the intent that applies the solution. Specification: the intent's specifications with the applied solution. Decisions: how the applied solution serves the intent, rated by the owner against a solution written for it.
- Implemented by: [`implementations/python/esoi/understanding/apply_solution/interface.py`](interface.py), [`implementations/python/esoi/structure/library_adoption/answers_in_project.py`](../../structure/library_adoption/answers_in_project.py), [`implementations/python/esoi/structure/library_adoption/applied.py`](../../structure/library_adoption/applied.py), [`implementations/python/esoi/structure/library_adoption/applied_repo.py`](../../structure/library_adoption/applied_repo.py), [`implementations/python/esoi/structure/library_adoption/apply_in_project.py`](../../structure/library_adoption/apply_in_project.py), [`implementations/python/esoi/structure/library_adoption/apply_to_intent.py`](../../structure/library_adoption/apply_to_intent.py), [`implementations/python/esoi/structure/library_adoption/carry_out.py`](../../structure/library_adoption/carry_out.py), [`implementations/python/esoi/structure/library_adoption/choose_screen.py`](../../structure/library_adoption/choose_screen.py) and 9 more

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
| **[Applied Row Read Through to Its Origin](SPECS.md#apply-solutionapplied-row)** | `apply-solution:applied-row` | The intent keeps one row for each solution it applies. The row names the solution it uses (its origin) and the version policy, and holds the parameter values the intent binds, its answer to the solution's application question and the problems and ideals of its own that the use serves. Everything the solution itself says is read from the origin each time, so an improvement to the origin reaches every intent that applies it. The structure check (rule S70) reports an origin that does not resolve, a binding that names nothing in the solution's interface, a required parameter left unbound and any text copied from the origin. `esoi apply` shows the solution's question and parameters, takes an answer or a draft, or a whole drafted set, and writes the rows after a preview. Steps, each with what it takes and gives: (1) say what is on your mind (gives the person's words as they are; operator: the intent's owner (human, required)); (2) fill in what the words answer (takes the words, what is open and the solutions there are; gives lines with their values, each stated, implied or suggested); (3) confirm, change or add (takes all of it, shown together; gives one reply; operator: the intent's owner (human, required)); (4) take the reply apart (takes the reply and what is drafted or open; gives every change it means, written together, and a contradiction with both answers); (5) carry the line out (takes its values, how and the inputs of this time; gives how it went; operator: the solution's own); (6) look at what didn't work (takes what happened; gives another value, another way or something to know next time). A step without an operator can be worked out by anyone from what it takes. `esoi answer` does steps 2, 4 and 6 in one call each. A draft has no certainty until the intent's owner has seen it. No model is called: whoever fills in says which values the words choose. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Copied Solution in the Intent](SPECS.md#apply-solutioncopy-into-intent)** | `apply-solution:copy-into-intent` | The intent receives a copy of the solution's fields and edits them to fit, so it holds its own definition of the solution. | no code yet |  | none |

## Metrics

- **[Measure intent fidelity](SPECS.md#metric-for-apply-a-solution-to-an-intent):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
