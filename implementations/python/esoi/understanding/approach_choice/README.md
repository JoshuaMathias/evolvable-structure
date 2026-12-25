# Choose approaches by likelihood

**Purpose:** Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Choose approaches by likelihood

Part of [Pragmatic Understanding](../README.md)

## [Choose approaches by likelihood](README.md) ([`approach-choice`](SPECS.md#approach-choice))

**Approach:** Rate each candidate on the three parts with a level and a reason, combine them with approach_forecast into a likelihood with a stated prior, and compare candidates by it; record outcomes as they come and update the prior by calibration.

**Out of scope:** Whether the intent is fulfilled, which its containing solution's metric measures from outcomes; and the people who carry an approach, whose evidence is rated but who are not.

**Normally carried out by:** the intent's owner (human)

- **Problems:**
  - **[Approaches chosen by impression](SPECS.md#prob-approaches-chosen-by-impression):** When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.
  - **[Best alternative unknown](../../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- **Ideals:**
  - **[Reasoned approach choice](SPECS.md#ideal-reasoned-approach-choice):** Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.
- **Uses:** [Define rating scales](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/README.md), [Evolve code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Communicate intent](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Foundation Scales and Forecast](SPECS.md#approach-choicefoundation-scales):** Two named scales: the critical-thinking foundation (Evidence, read in the intent's context, and Perspectives; each level a stated likelihood that a judgement holds), and approach-choice, which builds on it for one approach for one intent with three parts (Effectiveness, Perspectives, and the Skill of whatever carries the approach). approach_forecast combines the answers, leaves out n/a parts, maps the number onto the stated priors and updates it as a Beta-binomial on recorded outcomes. An application gives its own object and meanings in a scale file that builds on approach-choice, and may rate only the parts it can.
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-choose-approaches-by-likelihood):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 0.5), (measure-likelihood-calibration, 0.5)]
  - **Measured by:**
    - **[Rate a measure's specification](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the approach-choice scale and the scale of each application. Intended measurement: how likely an approach is to fulfil its role. Scale: rating-quality. Before outcomes: the reasons behind each forecast of an approach are rated on the scale, and a second rater who did not write them checks the rating. Was the solution Approach choice quality (measure-approach-choice), now only these parameters. Purpose: Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded. Approach: Rate the reasons behind each forecast of an approach on its scale, and once outcomes are recorded compare the share fulfilled among approaches forecast at each level with the prior stated for it. Measures of success: Before outcomes, the agreement of a second rater with the first on the rating of reasons; after outcomes, how close the share fulfilled at each forecast level is to its stated prior. Limitations: Until outcomes are recorded it checks the reasoning, not whether the forecast is right.
    - **[Measure likelihood calibration](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/SPECS.md#measure-likelihood-calibration):** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
      - **Parameters:** Results: the forecasts of approaches, by level. After outcomes are recorded: the share fulfilled among approaches forecast at each level is set against the prior stated for that level.
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/rating_scale.py`](../../optimization/leaderboard/rating_scale.py), [`implementations/python/tests/test_approach_scales.py`](../../../tests/test_approach_scales.py)

### Top implementations of Choose approaches by likelihood

| Implementation | Result | In use |
|---|---|---|
| Foundation Scales and Forecast (`foundation-scales`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](SPECS.md#metric-for-choose-approaches-by-likelihood)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Foundation Scales and Forecast](SPECS.md#approach-choicefoundation-scales)** | `approach-choice:foundation-scales` | Two named scales: the critical-thinking foundation (Evidence, read in the intent's context, and Perspectives; each level a stated likelihood that a judgement holds), and approach-choice, which builds on it for one approach for one intent with three parts (Effectiveness, Perspectives, and the Skill of whatever carries the approach). approach_forecast combines the answers, leaves out n/a parts, maps the number onto the stated priors and updates it as a Beta-binomial on recorded outcomes. An application gives its own object and meanings in a scale file that builds on approach-choice, and may rate only the parts it can. | [`rating_scale.py`](../../optimization/leaderboard/rating_scale.py) | selected | [Define rating scales](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/README.md), [Evolve code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) |

## Metrics

- **[Rate a measure's specification](SPECS.md#metric-for-choose-approaches-by-likelihood):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

## Problems

- **[Approaches chosen by impression](SPECS.md#prob-approaches-chosen-by-impression):** When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.

## Ideals

- **[Reasoned approach choice](SPECS.md#ideal-reasoned-approach-choice):** Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
