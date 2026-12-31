# Calibrated Likelihood

**Vision statement:** Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement Quality](../README.md) > Calibrated Likelihood

This sub-intent is an implementation of the solution `measure-rating` of its parent intent [`measurement-quality`](../README.md).

**Opportunities:** What people did with a result (kept it, edited it, undid it, asked again) is real-use ground truth that no stated level gives, and it arrives with every use; reading it could show which results drift from what happened and recalibrate them, for every metric alike.

**Owner:** Joshua Mathias

**Description:** Turns each metric's result into a calibrated probability that the measured solution fulfills its role, with its uncertainty, starting from a stated prior and updating on the metric's own results and on recorded outcomes of use.

**Advantages:** Results mean the same chance across metrics, so they can be compared and combined, and a result shows how sure it is.

**Disadvantages:** Outcomes arrive late and rarely, so until enough are recorded a result rests on its stated prior.

## How the solutions fit together

Calibrate likelihoods makes a metric's result a probability in the statistical sense. It starts from a stated prior (the base rate), updates on the metric's own results and on recorded outcomes, and reports the result with its uncertainty and base rate, so results mean the same chance across metrics. Calibrate likelihoods checks results against what people did with them by reading Observe outcomes of results.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Calibrated Likelihood connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Calibrate likelihoods<br/>(likelihood-calibration)"]
    s1["Observe outcomes of results<br/>(outcome-observation)"]
    s1 -->|"outcome_class, share_replaced, amount_added"| s0
```

The same in words:

- Observe outcomes of results gives outcome class, share replaced, amount added to Calibrate likelihoods

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
result_probability, calibration_error = likelihood_calibration(recorded_results, recorded_outcomes, owner_judgements, public_evidence, metric=metric, outcome_definition=outcome_definition, prior=prior)
measure_likelihood_calibration(outcome=outcome, outcome_count=outcome_count, perspective=perspective, holder=holder)
outcome_class, share_replaced, amount_added = outcome_observation(results, later_actions, result_types=result_types, counted_actions=counted_actions, edit_unit=edit_unit, window=window, privacy_terms=privacy_terms)
```

## Problems and ideals

**Problems**

- **[Results that are not likelihoods](SPECS.md#prob-result-not-a-likelihood):** A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.

**Ideals**

- **[Calibrated likelihood](SPECS.md#ideal-calibrated-likelihood):** A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.

## Solutions

### [Calibrate likelihoods](SPECS.md#likelihood-calibration) ([`likelihood-calibration`](SPECS.md#likelihood-calibration))

**Purpose:** Make every metric's result mean the chance that the solution measured fulfills its role, with how sure that chance is.

**Approach:** Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows.

**Application question:** How will you know, later, whether the solution actually fulfilled its role?

**Out of scope:** Choosing what a solution's role is (the intent owner's), and the cascade's decision rule for switching implementations (the parent intent's cascading comparison), which reads these probabilities.

- **Problems:**
  - **[Results that are not likelihoods](SPECS.md#prob-result-not-a-likelihood):** A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.
  - **[One measurement decides](../../../../../SPECS.md#prob-one-run-decides-a-ranking):** A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
- **Ideals:**
  - **[Calibrated likelihood](SPECS.md#ideal-calibrated-likelihood):** A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.
  - **[Role reflected](../SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **Uses:** [Observe outcomes of results](SPECS.md#outcome-observation), [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Rate a measure's specification](../measure_rating/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Stated Prior, Updated on Evidence](SPECS.md#likelihood-calibrationprior-and-update):** Each level of a scale states the probability it stands for and where that comes from (a base rate, public evidence, or the owner's judgement), and the probability is updated as results and outcomes are recorded (a Beta-binomial update per level), with an interval. Selected because: it works from the first rating, when outcomes are still few.
- **Metric:** **[Measure likelihood calibration](SPECS.md#metric-for-calibrate-likelihoods):** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
  - **Formula:** [(measure-likelihood-calibration, 1)]
  - **Measured by:**
    - **[Measure likelihood calibration](SPECS.md#measure-likelihood-calibration):** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

#### Top implementations of Calibrate likelihoods

| Implementation | Result | In use |
|---|---|---|
| Stated Prior, Updated on Evidence (`prior-and-update`) | not measured | selected |
| Calibration against Recorded Outcomes (`outcome-calibration`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure likelihood calibration](SPECS.md#metric-for-calibrate-likelihoods)**. Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Measure likelihood calibration](SPECS.md#measure-likelihood-calibration) ([`measure-likelihood-calibration`](SPECS.md#measure-likelihood-calibration))

**Purpose:** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

**Approach:** Record outcomes beside results, then report each result's Brier score, calibration error and interval.

**Application question:** What shows, later, that it really did its job?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Used by:** [Rate a measure's specification](../measure_rating/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](../../../SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Observe outcomes of results](SPECS.md#outcome-observation) ([`outcome-observation`](SPECS.md#outcome-observation))

**Purpose:** Give measure designers, and the calibration that tests those measures, a record of how real people treated each result, so a measure is judged against what happened and not against opinion.

**Approach:** Link each result to the later actions on it and classify every linked action as kept, edited, undone or asked again.

**Application question:** What do people do afterwards when a result served them?

**Out of scope:** Adjusting results to match outcomes, and deciding which outcome classes count as the result having served the person (the metric's pass rule decides that).

- **Problems:**
  - **[Results that are not likelihoods](SPECS.md#prob-result-not-a-likelihood):** A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.
- **Ideals:**
  - **[Calibrated likelihood](SPECS.md#ideal-calibrated-likelihood):** A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.
  - **[Role reflected](../SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **Uses:** [Evolve a data model](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Used by:** [Calibrate likelihoods](SPECS.md#likelihood-calibration), [Rate a measure's specification](../measure_rating/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Later Actions Linked to Each Result](SPECS.md#outcome-observationlinked-actions):** Not yet built. Each result is linked to the person's next actions on it within the metric's window and classified as kept, edited, undone or asked again; the outcomes feed likelihood calibration.
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-observe-outcomes-of-results):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the Outcome observation method as specified. Intended measurement: whether a result served the person it was for. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

#### Top implementations of Observe outcomes of results

| Implementation | Result | In use |
|---|---|---|
| Later Actions Linked to Each Result (`linked-actions`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](SPECS.md#metric-for-observe-outcomes-of-results)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper. A link to SPECS.md goes to a solution with no page of its own: its full specification, with its implementations, is there.

- **[Calibrate likelihoods](SPECS.md#likelihood-calibration)**: Make every metric's result mean the chance that the solution measured fulfills its role, with how sure that chance is.
- **[Measure likelihood calibration](SPECS.md#measure-likelihood-calibration)**: Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
- **[Observe outcomes of results](SPECS.md#outcome-observation)**: Give measure designers, and the calibration that tests those measures, a record of how real people treated each result, so a measure is judged against what happened and not against opinion.

## Specification files

- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
