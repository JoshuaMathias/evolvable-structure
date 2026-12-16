# Calibrated likelihood

**Vision statement:** Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.

Breadcrumb: [Top](../../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../../README.md) > [Measurement quality](../README.md) > Calibrated likelihood

This sub-intent is an implementation of the solution `measure-rating` of its parent intent [`measurement-quality`](../README.md). Opportunities: What people did with a result (kept it, edited it, undid it, asked again) is real-use ground truth that no stated level gives, and it arrives with every use; reading it could show which results drift from what happened and recalibrate them, for every metric alike.

## How the solutions fit together

Likelihood calibration makes a metric's result a probability in the statistical sense: it starts from a stated prior (the base rate), updates on the metric's own results and on recorded outcomes, and reports the result with its uncertainty and base rate, so results mean the same chance across metrics. Likelihood calibration calibrates results against what people did with them by reading Outcome observation.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Likelihood calibration<br/><i>likelihood-calibration</i>"]
    s1["Outcome observation<br/><i>outcome-observation</i>"]
    s1 -->|"Per result, its outcome class and, for an edit, the share of the result removed or replaced and the amount added"| s0
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- Likelihood calibration (solution with no page of its own, its implementations are in this intent's specifications): Make every metric's result mean the chance that the solution measured fulfills its role, with how sure that chance is.
- Likelihood calibration (solution with no page of its own, its implementations are in this intent's specifications): Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
- Outcome observation (solution with no page of its own, its implementations are in this intent's specifications): Records what a person actually did with a result (kept it, edited it, undid it, asked again), as the real-use ground truth a measure is tested against.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Likelihood calibration: Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows. | `likelihood-calibration` | no entry declared | Stated prior, updated on evidence (`prior-and-update`) | none yet |
| Likelihood calibration: Record outcomes beside results, then report each result's Brier score, calibration error and interval. | `measure-likelihood-calibration` | no entry declared | none selected | none yet |
| Outcome observation: Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again. | `outcome-observation` | no entry declared | none selected | none yet |

### Top implementations of Likelihood calibration

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Likelihood calibration. Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Outcome observation

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Problems and ideals

**Problems**

- Results that are not likelihoods (`prob-result-not-a-likelihood`): A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.

**Ideals**

- Calibrated likelihood (`ideal-calibrated-likelihood`): A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.

## Metrics and their leaders

- Likelihood calibration (`metric-likelihood-calibration`): Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
- Measurement quality (`metric-outcome-observation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Parent intent: [Measurement quality](../README.md)
- Repository: [top README](../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Results that are not likelihoods (`prob-result-not-a-likelihood`): A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.

### Ideals

- Calibrated likelihood (`ideal-calibrated-likelihood`): A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Likelihood calibration: Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows. | `likelihood-calibration` | Stated prior, updated on evidence (`prior-and-update`) | none yet |
| Likelihood calibration: Record outcomes beside results, then report each result's Brier score, calibration error and interval. | `measure-likelihood-calibration` | none selected | none yet |
| Outcome observation: Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again. | `outcome-observation` | none selected | none yet |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Stated prior, updated on evidence | `likelihood-calibration:prior-and-update` |  |  |
| Calibration against recorded outcomes | `likelihood-calibration:outcome-calibration` |  |  |
| Later actions linked to each result | `outcome-observation:linked-actions` |  |  |

### Metrics

- Likelihood calibration (`metric-likelihood-calibration`): Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.; `none`
- Measurement quality (`metric-outcome-observation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
