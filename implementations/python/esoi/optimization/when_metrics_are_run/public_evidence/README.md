# Grade public evidence

**Purpose:** Save teams choosing between alternatives the cost of measuring what others have already measured.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Run metrics when they can change a decision](../README.md) > Grade public evidence

Part of [Run metrics when they can change a decision](../README.md)

## [Grade public evidence](README.md) ([`public-evidence`](SPECS.md#public-evidence))

**Approach:** Grade each reported result about an alternative by how far its source can be trusted and how nearly its conditions match ours, state the reason for each grade, and measure only what the graded evidence cannot settle.

**Application question:** Who outside measures the same work as your alternatives, and on what cases of yours can they be compared?

**Out of scope:** Finding what others have published: this solution weighs evidence already gathered and seeks none. Where outside evidence and our own measurement disagree, the disagreement is reported and our own measurement decides.

- **Problems:**
  - **[Measurement at the wrong time](../SPECS.md#prob-metrics-run-at-the-wrong-time):** A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
  - **[Results untrusted](../../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- **Ideals:**
  - **[Worthwhile measurement](../SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
  - **[Trustworthy evidence](../../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- **Uses:** [Compare implementations by metric](../../leaderboard/README.md), [Evolve research](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-research)
- **Used by:** [Run metrics when they can change a decision](../README.md), [Optimize intent](../../../README.md)
- **Entry call:** `esoi.run("public-evidence")`
- **Selected implementation:** **[Grades by Visible Weights](SPECS.md#public-evidencegraded):** Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-grade-public-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: alternatives with outside evidence on a question, graded as settling it or not, each with one's own later measurement. Pass rule: a conclusion holds when evidence that settles a question agrees with one's own later measurement, or evidence that does not settle it differs from what it reported; the value is the share that hold. Ensures: Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new. Limits: It grades only evidence that someone has gathered, and cannot see what was never found. Evidence rightly judged unsettled can still prove right in what it reported, and that counts against the grading though the caution was sound. A conclusion can be verified only where one's own measurement is eventually made, which happens least where outside evidence was trusted most.
- Implemented by: [`implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py`](evidence_grading.py), [`implementations/python/evaluation/components/public_evidence/__init__.py`](../../../../evaluation/components/public_evidence/__init__.py), [`implementations/python/evaluation/components/public_evidence/broken/__init__.py`](../../../../evaluation/components/public_evidence/broken/__init__.py), [`implementations/python/evaluation/components/public_evidence/broken/trust_the_number.py`](../../../../evaluation/components/public_evidence/broken/trust_the_number.py), [`implementations/python/evaluation/components/public_evidence/cases.json`](../../../../evaluation/components/public_evidence/cases.json), [`implementations/python/evaluation/components/public_evidence/impls/__init__.py`](../../../../evaluation/components/public_evidence/impls/__init__.py), [`implementations/python/evaluation/components/public_evidence/impls/graded.py`](../../../../evaluation/components/public_evidence/impls/graded.py), [`implementations/python/evaluation/components/public_evidence/impls/live.py`](../../../../evaluation/components/public_evidence/impls/live.py) and 2 more

### Top implementations of Grade public evidence

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Grades by Visible Weights (`graded`) | 100% (11 of 11 cases) | free | selected |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-grade-public-evidence)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Grades by Visible Weights](SPECS.md#public-evidencegraded)** | `public-evidence:graded` | Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called. | [`evidence_grading.py`](evidence_grading.py) | selected | [Compare implementations by metric](../../leaderboard/README.md), [Evolve research](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-research) |
| **[A Model's Reading of the Sources](SPECS.md#public-evidencemodel-summary)** | `public-evidence:model-summary` | A model reads what others have published about an alternative, in whatever form it was published, and states in words how far each claim can be trusted and what remains to be measured. | no code yet |  | none |
| **[Outside Results Pooled by Past Agreement](SPECS.md#public-evidencepooled)** | `public-evidence:pooled` | Not yet built. Admits only comparable, independent results: the same kind of work with the same scoring, a test stated as kept out of what the candidate was built or tuned on, and a source other than the candidate's maker. Weights each admitted source by how often it ranked pairs of candidates in the same order as our own cases did (the lower end of the 95 percent interval of that share, zero until there are such pairs), and counts its results as that fraction of our own case set. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-grade-public-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `graded`, 11 of 11 cases)

## Where to go next

- Up: [implementations/python/esoi/optimization/when_metrics_are_run](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
