# Public evidence

**Purpose:** Save teams choosing between alternatives the cost of measuring what others have already measured.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [Measurement policy](../README.md) > Public evidence

Part of [Measurement policy](../README.md)

## [Public evidence](README.md) (`public-evidence`)

**Approach:** Grade each reported result about an alternative by how far its source can be trusted and how nearly its conditions match ours, state the reason for each grade, and measure only what the graded evidence cannot settle.

**Application question:** Which outside results report on your alternatives?

**Out of scope:** Finding what others have published: this solution weighs evidence already gathered and seeks none. Where outside evidence and our own measurement disagree, the disagreement is reported and our own measurement decides.

- **Entry call:** `esoi.run("public-evidence")`
- **Selected implementation:** **[Grades by visible weights](SPECS.md#public-evidencegraded):** Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called. **Uses:** [Cascading comparison](../../leaderboard/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-public-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: alternatives with outside evidence on a question, graded as settling it or not, each with one's own later measurement. Pass rule: a conclusion holds when evidence that settles a question agrees with one's own later measurement, or evidence that does not settle it differs from what it reported; the value is the share that hold. Ensures: Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new. Limits: It grades only evidence that someone has gathered, and cannot see what was never found. Evidence rightly judged unsettled can still prove right in what it reported, and that counts against the grading though the caution was sound. A conclusion can be verified only where one's own measurement is eventually made, which happens least where outside evidence was trusted most.
- Implemented by: [`implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py`](evidence_grading.py), [`implementations/python/evaluation/components/public_evidence/__init__.py`](../../../../evaluation/components/public_evidence/__init__.py), [`implementations/python/evaluation/components/public_evidence/broken/__init__.py`](../../../../evaluation/components/public_evidence/broken/__init__.py), [`implementations/python/evaluation/components/public_evidence/broken/trust_the_number.py`](../../../../evaluation/components/public_evidence/broken/trust_the_number.py), [`implementations/python/evaluation/components/public_evidence/cases.json`](../../../../evaluation/components/public_evidence/cases.json), [`implementations/python/evaluation/components/public_evidence/impls/__init__.py`](../../../../evaluation/components/public_evidence/impls/__init__.py), [`implementations/python/evaluation/components/public_evidence/impls/graded.py`](../../../../evaluation/components/public_evidence/impls/graded.py), [`implementations/python/evaluation/components/public_evidence/impls/live.py`](../../../../evaluation/components/public_evidence/impls/live.py) and 2 more

### Top implementations of Public evidence

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Grades by visible weights (`graded`) | 100% (11 of 11 cases) | free | selected |

**How it is scored:** **[Real measurement](SPECS.md#metric-for-public-evidence)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Grades by visible weights](SPECS.md#public-evidencegraded)** | `public-evidence:graded` | Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called. | [`evidence_grading.py`](evidence_grading.py) | selected | [Cascading comparison](../../leaderboard/README.md) |
| **[A model's reading of the sources](SPECS.md#public-evidencemodel-summary)** | `public-evidence:model-summary` | A model reads what others have published about an alternative, in whatever form it was published, and states in words how far each claim can be trusted and what remains to be measured. | no code yet |  | none |
| **[Outside results pooled by past agreement](SPECS.md#public-evidencepooled)** | `public-evidence:pooled` | Not yet built. Admits only comparable, independent results: the same kind of work with the same scoring, a test stated as kept out of what the candidate was built or tuned on, and a source other than the candidate's maker. Weights each admitted source by how often it ranked pairs of candidates in the same order as our own cases did (the lower end of the 95 percent interval of that share, zero until there are such pairs), and counts its results as that fraction of our own case set. | no code yet |  | none |

## Metrics

- **[Real measurement](SPECS.md#metric-for-public-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `graded`, 11 of 11 cases)

## Where to go next

- Up: [implementations/python/esoi/optimization/when_metrics_are_run](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
