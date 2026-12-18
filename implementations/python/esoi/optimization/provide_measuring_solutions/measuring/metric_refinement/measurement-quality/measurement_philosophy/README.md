# Measurement philosophy

**Purpose:** Make a solution's measure priorities and each stage's required certainty follow what its ideals ask, so that no priority or stage threshold is set by hand.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement quality](../README.md) > Measurement philosophy

Part of [Measurement quality](../README.md)

## [Measurement philosophy](README.md) (`measurement-philosophy`)

**Approach:** Count each measure as much as the ideals it serves, and raise the certainty each stage requires with the stage's cost, up to a last stage set by the cost of a wrong result.

**Application question:** What do you rank above what this solution's ideals and Measures of success already say, if anything?

**Out of scope:** What a solution's ideals should be, how much data a decision needs, and whose views count. The certainty itself is not decided here: it is read from the evidence standard.

- **Entry call:** No entry declared
- **Selected implementation:** **[Ideals-derived priorities with certainty by stage](SPECS.md#measurement-philosophyideals-derived-priorities):** Each measure of success counts as strongly as the ideals it serves, in proportion to how much of each ideal it covers (read from the problem, ideal and solution links already specified), and a cost counts against the solution. Each stage of the cascade (an ordered check, cheapest first) requires more certainty than the one before, in step with its cost, and the last requires the certainty the evidence standard sets from the cost of a wrong result. When the ideals are too thin to rank the measures, the priorities are flat and the output says so. **Uses:** [Epistemology](../epistemology/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-measurement-philosophy):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Real measurement](../../../../../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: solutions whose measures have a right order. Three sources, in this order. First, cases made for the metric. Second, the owner's recorded corrections of a weight or a ranking. Third, solutions whose owners judge the order. Each case holds the solution, its ideals and measures, and the order the owner chose. The made cases cover four situations. A measure serving two ideals counts more than one serving one. A cost counts against a measure. A solution with thin ideals gets flat priorities, marked as flat. Stage certainty rises with the stage's cost and reaches the evidence standard's at the last stage. Pass rule: a case passes when the priorities the implementation decides put the measures in the owner's order. A thin-ideals case must be reported as flat, not given a guessed order. Every stage's certainty must be at least the previous stage's, and the last must equal the evidence standard's. Ensures: the priorities and stage certainties the implementation decides are the ones the solution's owner would have chosen from the solution's own ideals. Limits: the owner's recorded corrections of a weight are still too few to fill the thirty-correction tier. A case made for the metric has a right order by construction, which a real solution lacks. A correction records the order the owner chose, not the ideals that produced it.
    - **[Labelled-answer check](../../../../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The labelled cases are the owner's corrections of a weight or a ranking of measures, each labelled with the order the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's order and any order the owner states would have done as well. No implementation learns from the cases, so there are no splits.

### Top implementations of Measurement philosophy

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Real measurement](SPECS.md#metric-for-measurement-philosophy)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Ideals-derived priorities with certainty by stage](SPECS.md#measurement-philosophyideals-derived-priorities)** | `measurement-philosophy:ideals-derived-priorities` | Each measure of success counts as strongly as the ideals it serves, in proportion to how much of each ideal it covers (read from the problem, ideal and solution links already specified), and a cost counts against the solution. Each stage of the cascade (an ordered check, cheapest first) requires more certainty than the one before, in step with its cost, and the last requires the certainty the evidence standard sets from the cost of a wrong result. When the ideals are too thin to rank the measures, the priorities are flat and the output says so. | no code yet | selected | [Epistemology](../epistemology/README.md) |
| **[Owner-ranked measures](SPECS.md#measurement-philosophyowner-ranked-measures)** | `measurement-philosophy:owner-ranked-measures` | The owner ranks the solution's measures once, and the ranking is kept as the priorities with the owner's reason for each rank, a cost ranked as counting against the solution. Each stage of the cascade (an ordered check, cheapest first) requires more certainty than the one before, in step with its cost, and the last requires the certainty the evidence standard sets from the cost of a wrong result. | no code yet |  | [Epistemology](../epistemology/README.md) |
| **[Fitted from outcomes](SPECS.md#measurement-philosophyfitted-from-outcomes)** | `measurement-philosophy:fitted-from-outcomes` | Priorities are fitted from how well each measure predicts a real outcome recorded later, each with its fitted strength and the interval of that strength as its reason. Each stage of the cascade (an ordered check, cheapest first) requires more certainty than the one before, in step with its cost, and the last requires the certainty the evidence standard sets from the cost of a wrong result. Where too few outcomes are recorded it decides no priorities and says so. | no code yet |  | [Epistemology](../epistemology/README.md) |

## Metrics

- **[Real measurement](SPECS.md#metric-for-measurement-philosophy):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
