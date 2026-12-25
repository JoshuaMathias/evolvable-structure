# Weigh metric parts

**Purpose:** Give every value between 0 and 1 in a metric a meaning and a source.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Measure implementations on real cases](../README.md) > Weigh metric parts

Part of [Measure implementations on real cases](../README.md)

## [Weigh metric parts](README.md) ([`weighing-metric-parts`](SPECS.md#weighing-metric-parts))

**Approach:** Decide each value from the evidence its metric names (the solution's priorities, the owner's pairwise comparisons or recorded outcomes) and from the evidence standard, and keep no weight, step or bar without a recorded reason.

**Application question:** What tells you how much each thing should count?

**Out of scope:** Whether a metric built from these values picks the better implementation.

- **Problems:**
  - **[Metric measures a stand-in](../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
  - **[Measure priorities invented](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#prob-priorities-invented-per-metric):** How much each part of a solution's measures counts, and how sure each check must be before a costlier one is run, are set without the reasons the solution's ideals would give.
  - **[Level meaning misfits](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#prob-level-meaning-misfits):** A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
- **Ideals:**
  - **[Faithful measurement](../../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
  - **[Trustworthy evidence](../../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Role reflected](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
  - **[Checkable levels](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
- **Uses:** [Set measure priorities from ideals](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy/README.md), [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code), [Apply philosophy](../../../standards/apply_philosophy/README.md)
- **Used by:** [Rate a measure's specification](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md), [Optimize intent](../../../README.md)
- **Entry call:** `esoi.run("weighing-metric-parts", ...)`
- **Selected implementation:** **[Stated Pairwise Priorities](SPECS.md#weighing-metric-partsstated-priorities):** The owner states how many times more one part is worth than another for each pair of parts, or ranks the parts. The weights are the geometric mean of each part's row of those comparisons, normalized to sum to 1 (a rank gives the rank-order centroid). The geometric consistency index measures whether the comparisons agree with each other. Comparisons beyond its limit (0.31 for three parts, 0.35 for four and 0.37 for more) are refused, naming the pair that disagrees most. The owner's statement replaces any priorities taken from elsewhere. The level meanings, the pass bar and the normalization are then decided from these weights.
  - **Who chose it:** promoted 2026-12-25 by esoi select --promote on the solution's metric cascade: stated-priorities is chosen over priorities-to-weights by the latest stage run; at their latest shared stage (cases_sha 6bcd6820) stated-priorities 9/9 run 2026-12-23 at 64f22ee1; priorities-to-weights 8/9 run 2026-12-23 at 64f22ee1; rule: two-sided paired test: best guess, not yet significant: stated-priorities leads priorities-to-weights (stated-priorities 1 (95% 0.70 to 1.00) against priorities-to-weights 0.889 (95% 0.57 to 0.98), difference +0.111; two-sided exact McNemar test, Holm-adjusted p=1, 1 of 9 cases disagree); more cases would settle it
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-weigh-metric-parts):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: comparisons of parts that the owner has stated for imagined solutions (this part is worth more than that one) and cases whose evidence decides nothing, as cases made for the metric; then the owner's recorded corrections of a weight; then decisions judged by intent owners. Each case holds the parts, the evidence for them and the order the owner chose. Pass rule: a comparison passes when the implementation's weights reproduce it, a case whose evidence decides nothing passes only by a refusal that names why, and for stated pairwise priorities the geometric consistency index is within its limit for that number of parts. Ensures: the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing. Limits: The cases made for the metric are the order an owner states for imagined solutions, so a result shows that an implementation recovers a stated order and not that an owner's stated order is right for their solution. The owner's recorded corrections of a weight are too few to run the thirty-case tier (fewer than thirty are recorded so far). The built implementations run through `esoi run weigh_metric_parts`, and priorities to weights joins them when it is built.
    - **[Check answers against labels](../labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The labelled cases are the owner's corrections of a weight, each labelled with the order and worth the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's weights within the range the owner states, and a refusal where the owner states that the evidence decides nothing. No implementation learns from the cases, so there are no splits.
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/weighing/derived_judgements.json`](derived_judgements.json), [`implementations/python/esoi/optimization/measurement_harness/weighing/framework_judged.py`](framework_judged.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/interface.py`](interface.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/outcome_fitted.py`](outcome_fitted.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/priorities_to_weights.py`](priorities_to_weights.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/shares.py`](shares.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/stated_priorities.py`](stated_priorities.py), [`implementations/python/evaluation/components/weigh_metric_parts/__init__.py`](../../../../evaluation/components/weigh_metric_parts/__init__.py) and 3 more

### Top implementations of Weigh metric parts

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Stated Pairwise Priorities (`stated-priorities`) | 100% (9 of 9 cases) | free | selected |
| 2 | Outcome-Fitted Weights (`outcome-fitted`) | 89% (8 of 9 cases) | free |  |
| 3 | Priorities to Weights (`priorities-to-weights`) | 89% (8 of 9 cases) | free |  |

How sure: not yet. The lead of `stated-priorities` over `outcome-fitted`, `priorities-to-weights` could be chance, and more cases would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-weigh-metric-parts)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Stated Pairwise Priorities](SPECS.md#weighing-metric-partsstated-priorities)** | `weighing-metric-parts:stated-priorities` | The owner states how many times more one part is worth than another for each pair of parts, or ranks the parts. The weights are the geometric mean of each part's row of those comparisons, normalized to sum to 1 (a rank gives the rank-order centroid). The geometric consistency index measures whether the comparisons agree with each other. Comparisons beyond its limit (0.31 for three parts, 0.35 for four and 0.37 for more) are refused, naming the pair that disagrees most. The owner's statement replaces any priorities taken from elsewhere. The level meanings, the pass bar and the normalization are then decided from these weights. | [`interface.py`](interface.py) | selected | none |
| **[Outcome-Fitted Weights](SPECS.md#weighing-metric-partsoutcome-fitted)** | `weighing-metric-parts:outcome-fitted` | Recorded results, each with the score of every part and the outcome observed for it in real use (a value from 0 to 1), are fitted by non-negative least squares, and the weights are the fitted values normalized to sum to 1. Each weight has a 95 percent interval from resampling the rows with a fixed seed. With no more rows than parts, or an outcome that moves with no part, it refuses with that reason. The level meanings, the pass bar and the normalization are decided from the fitted weights as for every implementation. | [`interface.py`](interface.py) |  | none |
| **[Priorities to Weights](SPECS.md#weighing-metric-partspriorities-to-weights)** | `weighing-metric-parts:priorities-to-weights` | Turns the priorities of the solution into weights in proportion to their strength, the positive weights summing to 1 and a cost taking a negative weight, and writes each weight's reason, which is its priority's own, once in the weights record. It takes the level meanings and the pass bar from what the evidence standard supports (the finest difference between results and the certainty a result needs to pass) and normalizes each output by the bounds that output names. Nothing is asked of the owner. | [`interface.py`](interface.py) |  | [Set measure priorities from ideals](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy/README.md), [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Weights Judged by the Framework](SPECS.md#weighing-metric-partsframework-judged)** | `weighing-metric-parts:framework-judged` | The parts, and what is known about each with its basis (evidence, the intent owner's own priority, or anyone else's perspective), go to Apply philosophy as a decision about structure only: which parts stand as their own node, which are grouped, and which differences count as known under the framework of the call. The model writes no weight. Code then shares weight equally among the siblings at each node (D2 and D3), so a part known to matter more is a node beside the group of the rest (0.5, 0.25, 0.25 for three parts) and parts with no known difference get equal shares. The root judgements the structure follows (D2 to D5) are the recorded ones under the author's framework and are recomputed on the stronger model, kept under the new fingerprint, under any other. The assumptions that decided are recorded beside the weights. | [`interface.py`](interface.py) |  | [Apply philosophy](../../../standards/apply_philosophy/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-weigh-metric-parts):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `stated-priorities`, 9 of 9 cases)

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
