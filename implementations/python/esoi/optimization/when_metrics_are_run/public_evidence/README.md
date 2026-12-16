# public_evidence

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [when_metrics_are_run](../README.md) > public_evidence

Part of [when_metrics_are_run](../README.md)

## Public evidence (`public-evidence`)

Leverage what others have measured before paying to measure it again.

- Out of scope: Finding what others have published; this solution weighs evidence that has been gathered, and seeks none. It's also not a replacement for one's own results: where the two disagree, the disagreement is reported and one's own measurement decides.
- Delegates to: leaderboard
- Entry call: `esoi.run("public-evidence", {'evidence': []})`
- Selected implementation: Grades by visible weights (`graded`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py`](evidence_grading.py), [`implementations/python/evaluation/components/public_evidence/__init__.py`](../../../../evaluation/components/public_evidence/__init__.py), [`implementations/python/evaluation/components/public_evidence/broken/__init__.py`](../../../../evaluation/components/public_evidence/broken/__init__.py), [`implementations/python/evaluation/components/public_evidence/broken/trust_the_number.py`](../../../../evaluation/components/public_evidence/broken/trust_the_number.py), [`implementations/python/evaluation/components/public_evidence/cases.json`](../../../../evaluation/components/public_evidence/cases.json), [`implementations/python/evaluation/components/public_evidence/impls/__init__.py`](../../../../evaluation/components/public_evidence/impls/__init__.py), [`implementations/python/evaluation/components/public_evidence/impls/graded.py`](../../../../evaluation/components/public_evidence/impls/graded.py), [`implementations/python/evaluation/components/public_evidence/impls/live.py`](../../../../evaluation/components/public_evidence/impls/live.py) and 2 more

### Top implementations of Public evidence

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Grades by visible weights (`graded`) | 100% (11 of 11 cases) | free | selected |

**How it is scored:** Evidence grading accuracy. Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Evidence grading accuracy (`measure-public-evidence`)

Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Grades by visible weights | `public-evidence:graded` | Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called. | [`evidence_grading.py`](evidence_grading.py) | selected |
| A model's reading of the sources | `public-evidence:model-summary` | A model reads what others have published about an alternative, in whatever form it was published, and states in words how far each claim can be trusted and what remains to be measured. | no code yet |  |
| Outside results pooled by past agreement | `public-evidence:pooled` | Not yet built. An outside result is admitted only when it measures the same kind of work with the same scoring, the test is stated as kept out of what the candidate was built or tuned on, and the candidate's maker did not publish it. Each admitted source is weighted by the lower end of the 95 percent interval of the share of candidate pairs, measured by the source and by us, that it ranked the same way as our cases (zero until there are such pairs), and its results are added at that weight, rescaled to the size of our case set. The output is each candidate's pooled result with its interval, a source's weight, and the order in which to run candidates our cases have not yet measured (highest share of admitted items passed first, candidates with no outside result after them in the order proposed). | no code yet |  |

## Metrics

- Evidence grading accuracy (`metric-public-evidence`): Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new. (leader `graded`, 11 of 11 cases)

## Where to go next

- Up: [implementations/python/esoi/optimization/when_metrics_are_run](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
