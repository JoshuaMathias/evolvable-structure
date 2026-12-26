# Assess how a structure divides work

**Purpose:** Show those who shape a structure how well it divides its work, and where to improve it next.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Structure Tools](../README.md) > Assess how a structure divides work

Part of [Structure Tools](../README.md)

## [Assess how a structure divides work](README.md) ([`structure-quality`](SPECS.md#structure-quality))

**Approach:** Measure how well a structure divides its work as one number, by qualities and weights fixed beforehand, and name where the division is worst.

**Application question:** What part of your work has become hard to change?

**Out of scope:** Whether any one part does its work correctly, and whether a solution's purpose is worth having. It's also not a rule that stops a change: the number informs those who decide.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Scope and modularity drift](SPECS.md#prob-scope-and-modularity-drift):** A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.
- **Ideals:**
  - **[Well-divided work](SPECS.md#ideal-well-divided-work):** A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.
- **Uses:** [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](../structure_check/README.md), [Ensure structure](../../README.md)
- **Entry call:** `esoi.run("structure-quality", 'docs')`
- **Selected implementation:** **[Balanced Read-Only Scorer](SPECS.md#structure-qualitybalanced_static):** The structure is read as it stands, without running it and without AI. Seven measures of its division are taken: scope (one purpose for each part), size, coupling (what parts depend on beyond what is declared), reuse (repetition between parts), flow (whether parts call each other as the specifications say), public surface (whether what a part offers to others is used) and kept behavior. Each is scored against limits fixed beforehand, graded by how far a part exceeds its limit, and folded into one number by weights fixed before any structure was scored, so that no single measure can win it. A second stage adds what the history of changes shows: parts that change together without declaring a connection. Each measure comes with its worst places named, and one that cannot be taken is reported as not measured, never as perfect.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-assess-how-a-structure-divides-work):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: structures of known quality, sound and faulty, from samples read statically, from history and from experts' reading. Pass rule: a structure passes when the scorer judges it as its known quality; a scorer's result is the share passed, combined with its cost and time by the weights fixed before any scorer was run (rightness 0.7, cost 0.15, time 0.15). Ensures: Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another. Limits: The sample structures show that a scorer sees each known kind of fault, not how often real structures have it. Reading a structure cannot show behavior that was removed; only running what depends on it can. The samples hold faults of form, so a division that is well formed and wrong for its subject is first met in the restructurings their owners judged.
    - **[Check answers against labels](../../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The structures and the known quality of each, labelled before any scorer is run, with each restructuring from history labelled by its owner's judgement; a scorer that learns is scored only on structures it did not learn from.
- **Metric:** **[Rate a measure's specification](../../understanding/solution_consideration/SPECS.md#metric-for-consider-existing-solutions-fit):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the metric of a solution whose implementations may call an AI, one at a time (the metrics named under Measures metric ids). Role: what its solution needs. Rater: the intent owner. Scale: the metric-fit scale (the measure-rating arm metric-fit), one question of validity, a level from 0 to 1. Was the solution Metric fit (measure-solution-consideration-fit), now only these parameters. Purpose: Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it. Approach: Rate one metric at a time on one question of validity, from the intent owner's judgement of its design and of what its runs have covered, as a level from 0 to 1. Measures of success: The share of the listed metrics rated by their intent owner, and the agreement of a second rater with the owner on the level given to a sample of them. Limitations: It is one judgement at one time, of the metric's design and of what its runs have covered. It runs no case itself, so a fault that shows only when implementations are scored is not seen.
- Implemented by: [`implementations/python/esoi/structure/structure_quality/adopted.py`](adopted.py), [`implementations/python/esoi/structure/structure_quality/assess.py`](assess.py), [`implementations/python/esoi/structure/structure_quality/balance.py`](balance.py), [`implementations/python/esoi/structure/structure_quality/behavior.py`](behavior.py), [`implementations/python/esoi/structure/structure_quality/cochange.py`](cochange.py), [`implementations/python/esoi/structure/structure_quality/compare.py`](compare.py), [`implementations/python/esoi/structure/structure_quality/complexity.py`](complexity.py), [`implementations/python/esoi/structure/structure_quality/conformance.py`](conformance.py) and 24 more

### Top implementations of Assess how a structure divides work

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Balanced Read-Only Scorer (`balanced_static`) | score 1.00 (49 of 49 cases) | free | selected |
| 2 | Size Only (`file_size_only`) | score 0.44 (10 of 49 cases) | free |  |

How sure: the lead of `balanced_static` is large enough to expect it on other cases like these.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-assess-how-a-structure-divides-work)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Balanced Read-Only Scorer](SPECS.md#structure-qualitybalanced_static)** | `structure-quality:balanced_static` | The structure is read as it stands, without running it and without AI. Seven measures of its division are taken: scope (one purpose for each part), size, coupling (what parts depend on beyond what is declared), reuse (repetition between parts), flow (whether parts call each other as the specifications say), public surface (whether what a part offers to others is used) and kept behavior. Each is scored against limits fixed beforehand, graded by how far a part exceeds its limit, and folded into one number by weights fixed before any structure was scored, so that no single measure can win it. A second stage adds what the history of changes shows: parts that change together without declaring a connection. Each measure comes with its worst places named, and one that cannot be taken is reported as not measured, never as perfect. | [`interface.py`](interface.py) | selected | [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Size Only](SPECS.md#structure-qualityfile_size_only)** | `structure-quality:file_size_only` | The structure is read as it stands and scored on one quality, size, which is given the whole weight beforehand: whether each part, and each group of parts, stays within a budget fixed beforehand. | [`interface.py`](interface.py) |  | none |
| **[Expert AI Review](SPECS.md#structure-qualityexpert_review)** | `structure-quality:expert_review` | An AI model with expert knowledge of design reads an outline of the structure (its solutions, its parts, their sizes and what each depends on) and judges each quality of its division, naming the worst places in the same form as any other scorer. | [`interface.py`](interface.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-assess-how-a-structure-divides-work):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `balanced_static`, 49 of 49 cases)

## Problems

- **[Scope and modularity drift](SPECS.md#prob-scope-and-modularity-drift):** A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.

## Ideals

- **[Well-divided work](SPECS.md#ideal-well-divided-work):** A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Structure Tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
