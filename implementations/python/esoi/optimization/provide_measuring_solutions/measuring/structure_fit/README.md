# Measure structure fit

**Purpose:** Ensures a metric prefers the work that later progress can build on.

Breadcrumb: [Top](../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../README.md) > [Measuring Solutions](../README.md) > Measure structure fit

Part of [Measuring Solutions](../README.md)

## [Measure structure fit](README.md) ([`measure-structure-fit`](SPECS.md#measure-structure-fit))

**Approach:** Judge each change to a structure by whether it belongs where it is and whether it makes later progress easier, after every check that needs no judgement.

**Application question:** What are the places a change can go in your project, and what is each one for?

**Out of scope:** Whether the change works. How well a whole structure divides its work, which is read from the code without a rating. How clearly a specification is written.

- **Problems:**
  - **[Progress lost behind a good result](SPECS.md#prob-metric-blind-to-structure):** A metric reads what an implementation does now, so work that passes can sit in the wrong place, repeat what exists or have to be redone for the next change, and nothing in its result shows it.
- **Ideals:**
  - **[Foresighted measurement](SPECS.md#ideal-metric-sees-the-next-change):** A result is worth more when the next one can be built on it, and a measure that sees only the first rewards work that has to be done again.
- **Uses:** [Define rating scales](../metric_refinement/measurement-quality/rating_scales/README.md), [Check the structure rules](../../../../structure/structure_check/README.md), [Evolve Python code](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Measure change quality](../change_quality/README.md), [Provide measuring solutions](../../README.md)
- **Entry call:** `esoi.run("measure-structure-fit", ...)`
- **Selected implementation:** **[Two Questions in One Reading](SPECS.md#measure-structure-fittwo-questions-one-call):** A table says how each of the thirteen principles is applied: by rules the structure check already runs, by the ratings of metrics and specifications that already exist, or by one of two questions, Belongs and Builds. Free checks come first and a brief that lacks a part is not rated. Both questions are asked in one short prompt that says what each level means in a few words. The number orders by Belongs, and by Builds only among equals.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-measure-structure-fit):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Labelled cases: changes to a structure whose mistake is known because it was later mended or was written with one fault. Accepted answers: whether the change passes, and which question finds the fault. Parts: cases the wording was adjusted on, and cases held out. Limits: a mistake is described by someone who knows it is one, so the brief states what the author may not have seen.
- Implemented by: [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/structure_fit/__init__.py`](__init__.py), [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/structure_fit/interface.py`](interface.py), [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/structure_fit/principles.py`](principles.py), [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/structure_fit/rate_implementation.py`](rate_implementation.py), [`implementations/python/esoi/optimization/leaderboard/structure_fit_scale.py`](../../../leaderboard/structure_fit_scale.py), [`implementations/python/esoi/optimization/leaderboard/structure_tie.py`](../../../leaderboard/structure_tie.py), [`implementations/python/esoi/structure/structure_check/rules/structure_fit_rules.py`](../../../../structure/structure_check/rules/structure_fit_rules.py), [`implementations/python/evaluation/components/measure_structure_fit/__init__.py`](../../../../../evaluation/components/measure_structure_fit/__init__.py) and 8 more

### Top implementations of Measure structure fit

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `two_questions` | 88% (23 of 26 cases), may not be adopted | $0.0001 |  |
| 2 | `defined_levels` | 88% (21 of 24 cases), may not be adopted | 1.1 calls |  |
| 3 | `one_open_question` | 88% (21 of 24 cases), may not be adopted | 1.1 calls |  |

`two_questions` may not be adopted, whatever its result: its pass rate is below the stage's minimum of 0.9.

`defined_levels` may not be adopted, whatever its result: its pass rate is below the stage's minimum of 0.9.

`one_open_question` may not be adopted, whatever its result: its pass rate is below the stage's minimum of 0.9.

How sure: not yet. The lead of `refuses_everything` over `defined_levels`, `one_open_question`, `two_questions` could be chance, and more cases would settle it.

1 more compared; the full list is in the results log.

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-measure-structure-fit)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Two Questions in One Reading](SPECS.md#measure-structure-fittwo-questions-one-call)** | `measure-structure-fit:two-questions-one-call` | A table says how each of the thirteen principles is applied: by rules the structure check already runs, by the ratings of metrics and specifications that already exist, or by one of two questions, Belongs and Builds. Free checks come first and a brief that lacks a part is not rated. Both questions are asked in one short prompt that says what each level means in a few words. The number orders by Belongs, and by Builds only among equals. | [`interface.py`](interface.py) | selected | [Define rating scales](../metric_refinement/measurement-quality/rating_scales/README.md), [Check the structure rules](../../../../structure/structure_check/README.md), [Evolve Python code](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Every Level Defined for Each Question](SPECS.md#measure-structure-fitdefined-levels)** | `measure-structure-fit:defined-levels` | The table, the checks and the brief are the same. The prompt defines each of the five levels separately for Belongs and for Builds, has the reader name each part of the change and its place before giving a level, and asks for the lower level when in doubt. | [`interface.py`](interface.py) |  | [Define rating scales](../metric_refinement/measurement-quality/rating_scales/README.md) |
| **[One Open Question](SPECS.md#measure-structure-fitone-open-question)** | `measure-structure-fit:one-open-question` | The same brief is read with one question, whether the change is good structure that enables progress over time, answered yes or no with no levels. | [`one_open_question.py`](../../../../../evaluation/components/measure_structure_fit/impls/one_open_question.py) |  | none |

## Metrics

- **[Check answers against labels](SPECS.md#metric-for-measure-structure-fit):** Show the people who rely on an implementation's answers how well it does on cases it has not seen. (leader `two_questions`, 23 of 26 cases)

## Problems

- **[Progress lost behind a good result](SPECS.md#prob-metric-blind-to-structure):** A metric reads what an implementation does now, so work that passes can sit in the wrong place, repeat what exists or have to be redone for the next change, and nothing in its result shows it.

## Ideals

- **[Foresighted measurement](SPECS.md#ideal-metric-sees-the-next-change):** A result is worth more when the next one can be built on it, and a measure that sees only the first rewards work that has to be done again.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions](../../README.md)
- Intent: [Measuring Solutions](../README.md)
- Repository: [top README](../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
