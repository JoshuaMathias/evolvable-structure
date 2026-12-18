# Calibrated likelihood

**Vision statement:** Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement quality](../README.md) > Calibrated likelihood

This sub-intent is an implementation of the solution `measure-rating` of its parent intent [`measurement-quality`](../README.md). Opportunities: What people did with a result (kept it, edited it, undid it, asked again) is real-use ground truth that no stated level gives, and it arrives with every use; reading it could show which results drift from what happened and recalibrate them, for every metric alike.

## How the solutions fit together

Likelihood calibration makes a metric's result a probability in the statistical sense: it starts from a stated prior (the base rate), updates on the metric's own results and on recorded outcomes, and reports the result with its uncertainty and base rate, so results mean the same chance across metrics. Likelihood calibration calibrates results against what people did with them by reading Outcome observation.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Likelihood calibration<br/>(likelihood-calibration)"]
    s1["Outcome observation<br/>(outcome-observation)"]
    s1 -->|"Outcome class, Share replaced, Amount added"| s0
```

## Problems and ideals

**Problems**

- **[Results that are not likelihoods](SPECS.md#prob-result-not-a-likelihood):** A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.

**Ideals**

- **[Calibrated likelihood](SPECS.md#ideal-calibrated-likelihood):** A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.

## Solutions

### [Likelihood calibration](SPECS.md#likelihood-calibration) (`likelihood-calibration`)

**Purpose:** Make every metric's result mean the chance that the solution measured fulfills its role, with how sure that chance is.

**Approach:** Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows.

**Application question:** How will you know, later, whether the solution actually fulfilled its role?

**Out of scope:** Choosing what a solution's role is (the intent owner's), and the cascade's decision rule for switching implementations (the parent intent's cascading comparison), which reads these probabilities.

- **Entry call:** No entry declared
- **Selected implementation:** **[Stated prior, updated on evidence](SPECS.md#likelihood-calibrationprior-and-update):** Each level of a scale states the probability it stands for and where that comes from (a base rate, public evidence, or the owner's judgement), and the probability is updated as results and outcomes are recorded (a Beta-binomial update per level), with an interval. Selected because: it works from the first rating, when outcomes are still few. **Uses:** [Outcome observation](SPECS.md#outcome-observation).
- **Metric:** **[Likelihood calibration](SPECS.md#metric-for-likelihood-calibration):** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Likelihood calibration](SPECS.md#measure-likelihood-calibration):** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

### [Likelihood calibration](SPECS.md#measure-likelihood-calibration) (`measure-likelihood-calibration`)

**Purpose:** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

**Approach:** Record outcomes beside results, then report each result's Brier score, calibration error and interval.

**Application question:** Which outcome shows, later, that the solution fulfilled its role, and how many outcomes are recorded beside the results?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Outcome observation](SPECS.md#outcome-observation) (`outcome-observation`)

**Purpose:** Give measure designers, and the calibration that tests those measures, a record of how real people treated each result, so a measure is judged against what happened and not against opinion.

**Approach:** Link each result to the later actions on it and classify every linked action as kept, edited, undone or asked again.

**Application question:** Which later actions of a person show that a result served them?

**Out of scope:** Adjusting results to match outcomes, and deciding which outcome classes count as the result having served the person (the metric's pass rule decides that).

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measurement quality](SPECS.md#metric-for-outcome-observation):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
      - **Parameters:** object: the Outcome observation method as specified

### Not yet measured

*No implementation of Likelihood calibration, Outcome observation has a recorded result yet, so those choices are not backed by a measurement.*

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper. A link to SPECS.md goes to a solution with no page of its own: its full specification, with its implementations, is there.

- **[Likelihood calibration](SPECS.md#likelihood-calibration)**: Make every metric's result mean the chance that the solution measured fulfills its role, with how sure that chance is.
- **[Likelihood calibration](SPECS.md#measure-likelihood-calibration)**: Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
- **[Outcome observation](SPECS.md#outcome-observation)**: Give measure designers, and the calibration that tests those measures, a record of how real people treated each result, so a measure is judged against what happened and not against opinion.

## Where to go next

- Parent intent: [Measurement quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
