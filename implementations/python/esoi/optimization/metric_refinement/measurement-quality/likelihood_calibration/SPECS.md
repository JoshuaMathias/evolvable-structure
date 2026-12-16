# Specifications of likelihood_calibration

**Calibrated likelihood**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Measurement quality](../SPECS.md#measurement-quality)

## Intent

### likelihood_calibration

<!-- esoi-base: name=9a079939 vision_statement=5db2cded implements=4cab97d8 opportunities=fdb51ee6 owner=e6545957 description=b620bf93 advantages=03fce2d1 disadvantages=7953b525 uses_solution_ids=85355e49 solution_coherence=1fc7db97 -->

**Name**: Calibrated likelihood

**Vision statement**: Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.

**Implements**: [measure-rating](../SPECS.md#measure-rating) (Measure rating)

**Opportunities**: What people did with a result (kept it, edited it, undid it, asked again) is real-use ground truth that no stated level gives, and it arrives with every use; reading it could show which results drift from what happened and recalibrate them, for every metric alike.

**Owner**: Joshua Mathias

**Description**: Turns each metric's result into a calibrated probability that the measured solution fulfills its role, with its uncertainty, starting from a stated prior and updating on the metric's own results and on recorded outcomes of use.

**Advantages**: Results mean the same chance across metrics, so they can be compared and combined, and a result shows how sure it is.

**Disadvantages**: Outcomes arrive late and rarely, so until enough are recorded a result rests on its stated prior.

**Uses solution ids**:
- [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)

**Solution coherence**: Likelihood calibration makes a metric's result a probability in the statistical sense: it starts from a stated prior (the base rate), updates on the metric's own results and on recorded outcomes, and reports the result with its uncertainty and base rate, so results mean the same chance across metrics. Likelihood calibration calibrates results against what people did with them by reading Outcome observation.

> Not filled in (add a line such as `**Background**: text` to fill one): Background, Artifacts, Solution diagram.

## Problems

### prob-result-not-a-likelihood

<!-- esoi-base: name=8abb5a46 description=e11af272 who_has_it=316e7d33 significance=1fdab02a impediment=70846cff constraints=a18cecc7 workarounds=41c5355d solution_ids=4416fc9c ideal_ids=fe66f66c parent_problem_ids=ddb7fa8e -->

**Name**: Results that are not likelihoods

**Description**: A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.

**Who has it**: Intent owners and automatic selection, which compare results across metrics and decide on them as if they were probabilities.

**Significance**: A confident number without calibration or uncertainty selects on noise, hides how little is known, and cannot be compared or combined across metrics.

**Impediment**: Outcomes that show whether a solution fulfilled its role arrive late and rarely; ordinal levels are judgements, not frequencies; and few metrics have enough cases to estimate a probability.

**Constraints**: Use the evidence that exists (recorded outcomes, owner judgements, public results) rather than waiting for large samples; state the uncertainty instead of hiding it.

**Workarounds**: Bootstrap intervals and weighted kappa for agreement between raters (rating_scale); the parent intent's cascading comparison states how certain a lead is; no metric is calibrated against outcomes.

**Solution ids**:
- [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)
- [outcome-observation](#outcome-observation) (Outcome observation)

**Ideal ids**:
- [ideal-calibrated-likelihood](#ideal-calibrated-likelihood) (Calibrated likelihood)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Parent problem ids**:
- [prob-one-run-decides-a-ranking](../../../SPECS.md#prob-one-run-decides-a-ranking) (One measurement decides)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-calibrated-likelihood

<!-- esoi-base: name=9a079939 principle=a394a46d state_description=46237781 hints_of_measurement=142efb09 problem_ids=511123ad solution_ids=4416fc9c parent_ideal_ids=bb0687e8 -->

**Name**: Calibrated likelihood

**Principle**: A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.

**State description**: An owner reads a result such as 0.75 beside its interval and takes it as a plain chance: about three in four such solutions do their job. The evidence behind each result is visible, results from different metrics sit side by side and combine because each means the same chance, and a result that drifts from what happened is recalibrated before it misleads.

**Hints of measurement**: Calibration error (Brier score, reliability diagram) of results against recorded outcomes; interval coverage; share of results shown with their uncertainty.

**Problem ids**:
- [prob-result-not-a-likelihood](#prob-result-not-a-likelihood) (Results that are not likelihoods)

**Solution ids**:
- [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)
- [outcome-observation](#outcome-observation) (Outcome observation)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](../../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [likelihood-calibration](#likelihood-calibration): Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows. Chosen now: [Stated prior, updated on evidence](#likelihood-calibrationprior-and-update) (it is the one selected).
> - [measure-likelihood-calibration](#measure-likelihood-calibration): Record outcomes beside results, then report each result's Brier score, calibration error and interval. No implementation is selected yet.
> - [outcome-observation](#outcome-observation): Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again. No implementation is selected yet.

### likelihood-calibration

<!-- esoi-base: name=49c580ed description=0b90d69a purpose=19e5f52b approach=53eaea15 out_of_scope=a6b336b8 measures_of_success=951c4cd4 milestones=204f4c43 knowledge=a4d9c9d0 parameters=0eb516a3 inputs=d7893248 outputs=a0516c89 application_question=d6e8c005 problem_ids=511123ad ideal_ids=fe66f66c metric_ids=60f64720 interface_name=c6f1858c implementations=cd4111f8 selected=9dda9f3b parent_problem_ids=ddb7fa8e authoritative_metric_id=60f64720 -->

> Chosen now: [Stated prior, updated on evidence](#likelihood-calibrationprior-and-update) (it is the one selected).

**Name**: Likelihood calibration

**Description**: Turn each metric's result into a calibrated probability that the solution fulfills its role, with its uncertainty: start from a stated prior (the base rate, or public evidence), update on the metric's own results and on recorded outcomes, and check calibration as outcomes arrive.

**Purpose**: Make every metric's result mean the chance that the solution measured fulfills its role, with how sure that chance is.

**Approach**: Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows.

**Out of scope**: Choosing what a solution's role is (the intent owner's), and the cascade's decision rule for switching implementations (the parent intent's cascading comparison), which reads these probabilities.

**Measures of success**: Calibration error of results against outcomes falling; every result shown with its interval.

**Milestones**:
1. Every rating scale's levels carry a stated probability with its basis (prior or calibrated).
2. Outcomes recorded for one solution and its metric's calibration measured (Brier score).
3. Results across two metrics compared as probabilities.

**Knowledge**:
- The likelihood a metric reflects must be a likelihood in the scientific and statistical sense: calibrated against outcomes, with uncertainty from sample size and chance, and with base rates, so results mean the same chance across metrics. *(lesson; person:Joshua, 2026-12-15: "I see no problem that covers the likelihood itself from a scientific (and statistical) perspective".)* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-8 -->

**Parameters**: The metric; its outcome definition (what counts as the role fulfilled); the prior and its source.

**Inputs**: Recorded results, recorded outcomes, owner judgements, public evidence.

**Outputs**: Per result: a probability and its interval; per metric: its calibration error.

**Application question**: How will you know, later, whether the solution actually fulfilled its role?

**Problem ids**:
- [prob-result-not-a-likelihood](#prob-result-not-a-likelihood) (Results that are not likelihoods)

**Ideal ids**:
- [ideal-calibrated-likelihood](#ideal-calibrated-likelihood) (Calibrated likelihood)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Metric ids**:
- [metric-likelihood-calibration](#metric-likelihood-calibration)

**Interface name**: LikelihoodCalibration

**Implementations**:
- [outcome-calibration](#likelihood-calibrationoutcome-calibration) (Calibration against recorded outcomes)
- [prior-and-update](#likelihood-calibrationprior-and-update) (Stated prior, updated on evidence)

**Selected**: [prior-and-update](#likelihood-calibrationprior-and-update) (Stated prior, updated on evidence)

**Parent problem ids**:
- [prob-one-run-decides-a-ranking](../../../SPECS.md#prob-one-run-decides-a-ranking) (One measurement decides)

**Authoritative metric id**: [metric-likelihood-calibration](#metric-likelihood-calibration)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### measure-likelihood-calibration

<!-- esoi-base: name=49c580ed description=a276e4eb purpose=225d3823 approach=1be7ea91 measures_of_success=eded7548 milestones=627dbffa limitations=e8950b9b application_question=679ae84d milestones_sentence=9f5d9aca -->

> No implementation is selected yet.

**Name**: Likelihood calibration

**Description**: Scores a metric's results against what later happened, so an owner can tell whether a result of 0.75 really is a three in four chance.

**Purpose**: Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

**Approach**: Record outcomes beside results, then report each result's Brier score, calibration error and interval.

**Measures of success**: metric-likelihood-calibration is recorded for every implementation of likelihood-calibration.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-likelihood-calibration is carried out and its result recorded.

**Limitations**: Depends on an outcome definition that itself reflects the role; outcomes arrive late and few, so early readings rest on priors.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

### outcome-observation

<!-- esoi-base: name=13e82387 description=ffd511f2 purpose=52526727 approach=c4b54f10 out_of_scope=464be17c measures_of_success=a35a6315 milestones=2c5b6c32 limitations=81fa7654 knowledge=ec353d7d parameters=6b462366 inputs=b28be835 outputs=eb033416 application_question=e691eaf1 problem_ids=511123ad ideal_ids=fe66f66c metric_ids=3fe819ba implementations=d14c45b5 authoritative_metric_id=3fe819ba delegates_to=85355e49 -->

> No implementation is selected yet.

**Name**: Outcome observation

**Description**: Gives every measure a ground truth from real use: what people kept, changed or undid of its results.

**Purpose**: Records what a person actually did with a result (kept it, edited it, undid it, asked again), as the real-use ground truth a measure is tested against.

**Approach**: Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again.

**Out of scope**: Calibrating results against outcomes, which Likelihood calibration does; and which outcome classes count as the result having served the person, which the metric's pass rule says.

**Measures of success**: The share of results whose later actions are recorded within the metric's window.

**Milestones**: 1. A first implementation records outcomes beside the results of one metric, and likelihood calibration reads them.

**Limitations**: A person who keeps a poor result for lack of time looks like a kept one; an action outside what is recorded is not seen.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] [context: the ESOI library, 2026-12-16] <!-- k-measurement-quality-12 -->

**Parameters**: The result types and the actions that count for each; the unit in which an edit is counted, for both its share removed or replaced and the amount added (words, lines, items); the window; and the privacy terms under which actions may be linked.

**Inputs**: The results and the later actions of the people who received them.

**Outputs**: Per result, its outcome class and, for an edit, the share of the result removed or replaced and the amount added.

**Application question**: Which of a person's later actions show whether a result served them, and how long after the result do they count?

**Problem ids**:
- [prob-result-not-a-likelihood](#prob-result-not-a-likelihood) (Results that are not likelihoods)

**Ideal ids**:
- [ideal-calibrated-likelihood](#ideal-calibrated-likelihood) (Calibrated likelihood)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Metric ids**:
- [metric-outcome-observation](#metric-outcome-observation)

**Implementations**:
- [linked-actions](#outcome-observationlinked-actions) (Later actions linked to each result)

**Authoritative metric id**: [metric-outcome-observation](#metric-outcome-observation)

**Delegates to**:
- [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### likelihood-calibration:prior-and-update

<!-- esoi-base: solution_id=85355e49 name=38cacfcf description=8224360b advantages=db171f47 disadvantages=49ff537a uses_solution_ids=60f0b309 -->

**Solution id**: [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)

**Name**: Stated prior, updated on evidence

**Description**: Each level of a scale states the probability it stands for and where that comes from (a base rate, public evidence, or the owner's judgement), and the probability is updated as results and outcomes are recorded (a Beta-binomial update per level), with an interval. Selected because: it works from the first rating, when outcomes are still few.

**Advantages**: Usable now; the uncertainty is explicit and shrinks as evidence comes in.

**Disadvantages**: Early probabilities are only as good as the prior; needs an outcome definition per metric.

**Uses solution ids**:
- [outcome-observation](#outcome-observation) (Outcome observation)

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent.

### likelihood-calibration:outcome-calibration

<!-- esoi-base: solution_id=85355e49 name=5dd20099 description=1c5e796e advantages=39db0f6d disadvantages=bef503c6 uses_solution_ids=60f0b309 -->

**Solution id**: [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)

**Name**: Calibration against recorded outcomes

**Description**: Fit the mapping from results to probabilities on recorded outcomes (isotonic or logistic calibration), measured by Brier score and a reliability diagram.

**Advantages**: The most objective: probabilities match observed frequencies.

**Disadvantages**: Needs many recorded outcomes per metric, which most solutions do not have yet.

**Uses solution ids**:
- [outcome-observation](#outcome-observation) (Outcome observation)

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent.

### outcome-observation:linked-actions

<!-- esoi-base: solution_id=60f0b309 name=e65cb94c description=1f8d7625 advantages=58e82988 disadvantages=d6cbc12a -->

**Solution id**: [outcome-observation](#outcome-observation) (Outcome observation)

**Name**: Later actions linked to each result

**Description**: Not yet built. Each result is linked to the person's next actions on it within the metric's window and classified as kept, edited, undone or asked again; the outcomes feed likelihood calibration.

**Advantages**: Real use is recorded as it happens, so a measure is tested against what people did and not against a judgement.

**Disadvantages**: It needs the privacy terms under which a person's actions may be linked, and an action outside what is recorded is not seen.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-likelihood-calibration

<!-- esoi-base: record=3b8c0bcf cascading_conditionals=a7cc3f8a solution_ids=85355e49 measuring_solution_ids=f918669e parent_metric_ids=15b06dda cascading_conditionals_instruction=839a6d17 -->

**Record**: Per metric: Brier score and calibration error of its results against recorded outcomes, interval coverage, and the share of results reported with an interval; before outcomes exist, whether every level states its probability and basis.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- outcomes [real=yes | sample=full | tier=final | by=either]
  - **Instruction**: Once outcomes are recorded beside the results, compute the Brier score and calibration error of the metric's results against them, the coverage of its intervals, and the share of results reported with an interval, and record these with the number of outcomes behind them.

**Solution ids**:
- [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)

**Measuring solution ids**:
- [measure-likelihood-calibration](#measure-likelihood-calibration) (Likelihood calibration)

**Parent metric ids**:
- [metric-measurement-quality](../SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Parameters, Command, Run policy ids.

### metric-outcome-observation

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=60f0b309 measuring_solution_ids=2b88aaea parameters=e5552fb7 parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [outcome-observation](#outcome-observation) (Outcome observation)

**Measuring solution ids**:
- [measure-measurement-quality](../SPECS.md#measure-measurement-quality) (Measurement quality)

**Parameters**: object: the Outcome observation method as specified

**Parent metric ids**:
- [metric-measurement-quality](../SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
