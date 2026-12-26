# Check answers against labels

**Purpose:** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Measure implementations on real cases](../README.md) > Check answers against labels

Part of [Measure implementations on real cases](../README.md)

## [Check answers against labels](README.md) ([`labelled-answer-check`](SPECS.md#labelled-answer-check))

**Approach:** Compare each answer with its case's label and accepted answers. For an implementation that learns, score only cases it did not learn from.

**Application question:** What would you accept as a right answer in each of your cases?

**Out of scope:** How far the labellers disagree with each other.

- **Problems:**
  - **[Results untrusted](../../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](../../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](../../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve without breaking dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Measure implementations on real cases](../README.md), [Optimize intent](../../../README.md)
- **Entry call:** `esoi.run("labelled-answer-check", {'answer': 'CARD', 'label': 'CARD'})`
- **Selected implementation:** **[Labelled Cases Scored against Accepted Answers](SPECS.md#labelled-answer-checklabelled-cases):** Each answer of a function is held against the label of its case and is right, wrong or empty; where the label is empty, an empty answer is right. The cases are a table with one row per case and one column for the label. It compares two functions once, without a project, or measures them again whenever a case is added. What an empty answer is worth beside a wrong one can be set.
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-check-answers-against-labels):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: scoring answers against labelled cases. Intended measurement: how well an implementation answers cases it has not seen. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/labelled_answer_check/compare_functions.py`](compare_functions.py), [`implementations/python/esoi/optimization/measurement_harness/labelled_answer_check/interface.py`](interface.py), [`implementations/python/esoi/optimization/measurement_harness/labelled_answer_check/labelled_cases.py`](labelled_cases.py)

### Top implementations of Check answers against labels

| Implementation | Result | In use |
|---|---|---|
| Labelled Cases Scored against Accepted Answers (`labelled-cases`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](SPECS.md#metric-for-check-answers-against-labels)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Labelled Cases Scored against Accepted Answers](SPECS.md#labelled-answer-checklabelled-cases)** | `labelled-answer-check:labelled-cases` | Each answer of a function is held against the label of its case and is right, wrong or empty; where the label is empty, an empty answer is right. The cases are a table with one row per case and one column for the label. It compares two functions once, without a project, or measures them again whenever a case is added. What an empty answer is worth beside a wrong one can be set. | [`interface.py`](interface.py) | selected | [Evolve without breaking dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |

## Metrics

- **[Rate a measure's specification](SPECS.md#metric-for-check-answers-against-labels):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
