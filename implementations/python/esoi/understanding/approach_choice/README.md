# approach_choice

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > approach_choice

Part of [ESOI library's understanding tools](../README.md)

## [Approach choice](README.md) (`approach-choice`)

**Purpose:** Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.

**Approach:** Rate each candidate on the three parts with a level and a reason, combine them with approach_forecast into a likelihood with a stated prior, and compare candidates by it; record outcomes as they come and update the prior by calibration.

**Application question:** What approach are you weighing, toward what ideals and problems, and in what context?

**Out of scope:** Whether the intent is fulfilled, which its containing solution's metric measures from outcomes; and the people who carry an approach, whose evidence is rated but who are not.

- **Entry call:** No entry declared
- **Selected implementation:** **[Foundation scales and forecast](SPECS.md#approach-choicefoundation-scales):** Two named scales: the critical-thinking foundation (Evidence, read in the intent's context, and Perspectives; each level a stated likelihood that a judgement holds), and approach-choice, which builds on it for one approach for one intent with three parts (Effectiveness, Perspectives, and the Skill of whatever carries the approach). approach_forecast combines the answers, leaves out n/a parts, maps the number onto the stated priors and updates it as a Beta-binomial on recorded outcomes. An application gives its own object and meanings in a scale file that builds on approach-choice, and may rate only the parts it can. **Uses:** [Cascading comparison](../../optimization/leaderboard/README.md).
- **Metric:** **[Approach choice quality](SPECS.md#metric-for-approach-choice):** Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Approach choice quality](README.md):** Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/rating_scale.py`](../../optimization/leaderboard/rating_scale.py), [`implementations/python/tests/test_approach_scales.py`](../../../tests/test_approach_scales.py)

### Top implementations of Approach choice

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Approach choice quality](SPECS.md#metric-for-approach-choice)**. Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Approach choice quality](README.md) (`measure-approach-choice`)

**Purpose:** Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.

**Approach:** Rate the reasons behind each forecast of an approach on its scale, and once outcomes are recorded compare the share fulfilled among approaches forecast at each level with the prior stated for it.

**Application question:** Which approaches are forecast, at which levels, and against which prior?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Foundation scales and forecast](SPECS.md#approach-choicefoundation-scales)** | `approach-choice:foundation-scales` | Two named scales: the critical-thinking foundation (Evidence, read in the intent's context, and Perspectives; each level a stated likelihood that a judgement holds), and approach-choice, which builds on it for one approach for one intent with three parts (Effectiveness, Perspectives, and the Skill of whatever carries the approach). approach_forecast combines the answers, leaves out n/a parts, maps the number onto the stated priors and updates it as a Beta-binomial on recorded outcomes. An application gives its own object and meanings in a scale file that builds on approach-choice, and may rate only the parts it can. | [`rating_scale.py`](../../optimization/leaderboard/rating_scale.py) | selected | [Cascading comparison](../../optimization/leaderboard/README.md) |

## Metrics

- **[Approach choice quality](SPECS.md#metric-for-approach-choice):** Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.

## Problems

- **[Approaches chosen by impression](SPECS.md#prob-approaches-chosen-by-impression):** When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.

## Ideals

- **[Reasoned approach choice](SPECS.md#ideal-reasoned-approach-choice):** Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
