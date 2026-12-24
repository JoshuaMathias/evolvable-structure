# Specifications of likelihood_calibration

**Calibrated Likelihood**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Intent

### likelihood_calibration

<!-- esoi-base: name=587ff16a vision_statement=5db2cded opportunities=fdb51ee6 owner=e6545957 solution_coherence=1470959a implements=4cab97d8 description=b620bf93 advantages=03fce2d1 disadvantages=7953b525 uses_solution_ids=85355e49 -->

**Name:** Calibrated Likelihood

**Vision statement:** Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.

**Opportunities:** What people did with a result (kept it, edited it, undid it, asked again) is real-use ground truth that no stated level gives, and it arrives with every use; reading it could show which results drift from what happened and recalibrate them, for every metric alike.

**Owner:** Joshua Mathias

**Solution coherence:** Calibrate likelihoods makes a metric's result a probability in the statistical sense. It starts from a stated prior (the base rate), updates on the metric's own results and on recorded outcomes, and reports the result with its uncertainty and base rate, so results mean the same chance across metrics. Calibrate likelihoods checks results against what people did with them by reading Observe outcomes of results.

**Implements:** [measure-rating](../measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Description:** Turns each metric's result into a calibrated probability that the measured solution fulfills its role, with its uncertainty, starting from a stated prior and updating on the metric's own results and on recorded outcomes of use.

**Advantages:** Results mean the same chance across metrics, so they can be compared and combined, and a result shows how sure it is.

**Disadvantages:** Outcomes arrive late and rarely, so until enough are recorded a result rests on its stated prior.

**Uses solution ids:**
- [likelihood-calibration](#likelihood-calibration) (Calibrate likelihoods)

> Not filled in (add a line such as `**Background:** text` to fill one): Background, Solution diagram, Definitions, Artifacts.

## Problems

### prob-result-not-a-likelihood

<!-- esoi-base: name=8abb5a46 description=e11af272 who_has_it=316e7d33 significance=1fdab02a impediment=70846cff constraints=a18cecc7 workarounds=41c5355d solution_ids=4416fc9c ideal_ids=fe66f66c parent_problem_ids=ddb7fa8e -->

**Name:** Results that are not likelihoods

**Description:** A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.

**Who has it:** Intent owners and automatic selection, which compare results across metrics and decide on them as if they were probabilities.

**Significance:** A confident number without calibration or uncertainty selects on noise, hides how little is known, and cannot be compared or combined across metrics.

**Impediment:** Outcomes that show whether a solution fulfilled its role arrive late and rarely; ordinal levels are judgements, not frequencies; and few metrics have enough cases to estimate a probability.

**Constraints:** Use the evidence that exists (recorded outcomes, owner judgements, public results) rather than waiting for large samples; state the uncertainty instead of hiding it.

**Workarounds:** Bootstrap intervals and weighted kappa for agreement between raters (rating_scale); the parent intent's cascading comparison states how certain a lead is; no metric is calibrated against outcomes.

**Solution ids:**
- [likelihood-calibration](#likelihood-calibration) (Calibrate likelihoods)
- [outcome-observation](#outcome-observation) (Observe outcomes of results)

**Ideal ids:**
- [ideal-calibrated-likelihood](#ideal-calibrated-likelihood) (Calibrated likelihood)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Parent problem ids:**
- [prob-one-run-decides-a-ranking](../../../../../SPECS.md#prob-one-run-decides-a-ranking) (One measurement decides)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-calibrated-likelihood

<!-- esoi-base: name=9a079939 principle=a394a46d state_description=46237781 hints_of_measurement=142efb09 problem_ids=511123ad solution_ids=4416fc9c parent_ideal_ids=bb0687e8 -->

**Name:** Calibrated likelihood

**Principle:** A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.

**State description:** An owner reads a result such as 0.75 beside its interval and takes it as a plain chance: about three in four such solutions do their job. The evidence behind each result is visible, results from different metrics sit side by side and combine because each means the same chance, and a result that drifts from what happened is recalibrated before it misleads.

**Hints of measurement:** Calibration error (Brier score, reliability diagram) of results against recorded outcomes; interval coverage; share of results shown with their uncertainty.

**Problem ids:**
- [prob-result-not-a-likelihood](#prob-result-not-a-likelihood) (Results that are not likelihoods)

**Solution ids:**
- [likelihood-calibration](#likelihood-calibration) (Calibrate likelihoods)
- [outcome-observation](#outcome-observation) (Observe outcomes of results)

**Parent ideal ids:**
- [ideal-trustworthy-evidence](../../../../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [likelihood-calibration](#likelihood-calibration): Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows. Chosen now: [Stated Prior, Updated on Evidence](#likelihood-calibrationprior-and-update) (it is the one selected).
> - [measure-likelihood-calibration](#measure-likelihood-calibration): Record outcomes beside results, then report each result's Brier score, calibration error and interval. No implementation is selected yet.
> - [outcome-observation](#outcome-observation): Link each result to the later actions on it and classify every linked action as kept, edited, undone or asked again. Chosen now: [Later Actions Linked to Each Result](#outcome-observationlinked-actions) (it is the one selected).

### likelihood-calibration

<!-- esoi-base: name=14299b97 approach=53eaea15 purpose=19e5f52b description=0b90d69a out_of_scope=a6b336b8 measures_of_success=951c4cd4 milestones=204f4c43 knowledge=a4d9c9d0 parameters=35cfcaed inputs=3f7dd4bc outputs=99929678 application_question=d6e8c005 specializes=585c7005 problem_ids=511123ad ideal_ids=fe66f66c metric_ids=60f64720 interface_name=c6f1858c implementations=cd4111f8 selected=9dda9f3b parent_problem_ids=ddb7fa8e authoritative_metric_id=60f64720 -->

> Chosen now: [Stated Prior, Updated on Evidence](#likelihood-calibrationprior-and-update) (it is the one selected).

> Inherited, and not written here: limitations from measure-by-perspective.

**Name:** Calibrate likelihoods

**Approach:** Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows.

**Purpose:** Make every metric's result mean the chance that the solution measured fulfills its role, with how sure that chance is.

**Description:** Turn each metric's result into a calibrated probability that the solution fulfills its role, with its uncertainty: start from a stated prior (the base rate, or public evidence), update on the metric's own results and on recorded outcomes, and check calibration as outcomes arrive.

**Out of scope:** Choosing what a solution's role is (the intent owner's), and the cascade's decision rule for switching implementations (the parent intent's cascading comparison), which reads these probabilities.

**Measures of success:** Calibration error of results against outcomes falling; every result shown with its interval.

**Milestones:**
1. Every rating scale's levels carry a stated probability with its basis (prior or calibrated).
2. Outcomes recorded for one solution and its metric's calibration measured (Brier score).
3. Results across two metrics compared as probabilities.

**Knowledge:**
- The likelihood a metric reflects must be a likelihood in the scientific and statistical sense: calibrated against outcomes, with uncertainty from sample size and chance, and with base rates, so results mean the same chance across metrics. *(lesson; person:Joshua, 2026-12-15: "I see no problem that covers the likelihood itself from a scientific (and statistical) perspective".)* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-8 -->

**Parameters:** metric (The metric), outcome_definition (Its outcome definition (what counts as the role fulfilled)), prior (The prior and its source)

**Inputs:** recorded_results (Recorded results), recorded_outcomes (Recorded outcomes), owner_judgements (Owner judgements), public_evidence (Public evidence)

**Outputs:** result_probability (Per result: a probability and its interval), calibration_error (Per metric: its calibration error)

**Application question:** How will you know, later, whether the solution actually fulfilled its role?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-result-not-a-likelihood](#prob-result-not-a-likelihood) (Results that are not likelihoods)

**Ideal ids:**
- [ideal-calibrated-likelihood](#ideal-calibrated-likelihood) (Calibrated likelihood)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Metric ids:**
- [metric-likelihood-calibration](#metric-for-calibrate-likelihoods)

**Interface name:** LikelihoodCalibration

**Implementations:**
- [outcome-calibration](#likelihood-calibrationoutcome-calibration) (Calibration against Recorded Outcomes)
- [prior-and-update](#likelihood-calibrationprior-and-update) (Stated Prior, Updated on Evidence)

**Selected:** [prior-and-update](#likelihood-calibrationprior-and-update) (Stated Prior, Updated on Evidence)

**Parent problem ids:**
- [prob-one-run-decides-a-ranking](../../../../../SPECS.md#prob-one-run-decides-a-ranking) (One measurement decides)

**Authoritative metric id:** [metric-likelihood-calibration](#metric-for-calibrate-likelihoods)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids.

### measure-likelihood-calibration

<!-- esoi-base: name=f479a0e5 approach=1be7ea91 purpose=225d3823 description=a276e4eb measures_of_success=7c4ab93d milestones=e643c3dd limitations=e8950b9b parameters=a916da1e application_question=68b677ec specializes=585c7005 milestones_sentence=2274610b -->

> No implementation is selected yet.

> Inherited, and not written here: knowledge from measure-by-perspective.

**Name:** Measure likelihood calibration

**Approach:** Record outcomes beside results, then report each result's Brier score, calibration error and interval.

**Purpose:** Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

**Description:** Scores a metric's results against what later happened, so an owner can tell whether a result of 0.75 really is a three in four chance.

**Measures of success:** Brier score and calibration error of a metric's results against recorded outcomes, the coverage of their intervals, and the share of results reported with an interval; before outcomes exist, whether every level states its probability and basis.

**Milestones:**
- levels-state-probability
  - **Sentence:** Every level of every rating scale states its probability with its basis, a prior or a calibration.
- outcomes-calibrated
  - **Sentence:** Outcomes are recorded for one solution and its metric, and the Brier score and calibration error of its results against them are measured.
- results-compared
  - **Sentence:** The results of two metrics are compared as probabilities, each with its interval.

**Limitations:** Depends on an outcome definition that itself reflects the role; outcomes arrive late and few, so early readings rest on priors.

**Parameters:** outcome (what shows, later, that the solution fulfilled its role), outcome_count (how many outcomes are recorded beside the results), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Application question:** Which outcome shows, later, that the solution fulfilled its role, and how many outcomes are recorded beside the results?

**Specializes:** measure-by-perspective

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### outcome-observation

<!-- esoi-base: name=57c4d212 approach=f4cf95f4 purpose=bfa49b72 description=7f0b8d35 out_of_scope=6db0691e measures_of_success=71f7f270 milestones=df8369bd limitations=65fae254 knowledge=ec353d7d parameters=86715cbd inputs=e8a42a2d outputs=8d5945e0 application_question=e15d1af6 problem_ids=511123ad ideal_ids=fe66f66c metric_ids=3fe819ba implementations=d14c45b5 authoritative_metric_id=3fe819ba -->

> Chosen now: [Later Actions Linked to Each Result](#outcome-observationlinked-actions) (it is the one selected).

**Name:** Observe outcomes of results

**Approach:** Link each result to the later actions on it and classify every linked action as kept, edited, undone or asked again.

**Purpose:** Give measure designers, and the calibration that tests those measures, a record of how real people treated each result, so a measure is judged against what happened and not against opinion.

**Description:** Gives every measure a ground truth from real use by linking each result to what the person did next: kept it, edited it, undid it or asked again. A fixed time window decides which later actions count, one unit decides how much an edit changed, and privacy terms decide whether actions may be linked at all.

**Out of scope:** Adjusting results to match outcomes, and deciding which outcome classes count as the result having served the person (the metric's pass rule decides that).

**Measures of success:** The share of results whose later actions are recorded within the window. The share of recorded actions placed in the correct class, as checked on a sample. The share of edits whose removed, replaced and added amounts match a manual count in the Edit unit.

**Milestones:** 1. The Outcome observation method reaches tier 2 (blind review) on the measurement-quality scale, the scale of the Outcome observation metric.

**Limitations:** A person who keeps a poor result for lack of time looks like one who kept a good result. An action made outside the recorded places is not seen. Privacy terms may stop actions from being linked to results.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] [context: the ESOI library, 2026-12-16] <!-- k-measurement-quality-12 -->

**Parameters:** result_types (The kinds of result whose outcomes are observed), counted_actions (The actions that count for each result type), edit_unit (The unit in which an edit is counted, for both the share removed or replaced and the amount added (words, lines or items)), window (How long after a result its actions are linked to it), privacy_terms (Whether actions may be linked to results, for which people and for how long the link is kept)

**Inputs:** results (The results that were given to people), later_actions (What those people did with each result afterwards)

**Outputs:** outcome_class (Per result, whether the person kept it, edited it, undid it or asked again), share_replaced (For an edit, the share of the result removed or replaced, counted in the Edit unit, from 0 to 1. Higher means more of the result changed, which is worse), amount_added (For an edit, how much was added, counted in the Edit unit. It is a plain count, not a score from 0 to 1)

**Application question:** Which later actions of a person show that a result served them?

**Problem ids:**
- [prob-result-not-a-likelihood](#prob-result-not-a-likelihood) (Results that are not likelihoods)

**Ideal ids:**
- [ideal-calibrated-likelihood](#ideal-calibrated-likelihood) (Calibrated likelihood)
- [ideal-role-reflected](../SPECS.md#ideal-role-reflected) (Role reflected)

**Metric ids:**
- [metric-outcome-observation](#metric-for-observe-outcomes-of-results)

**Implementations:**
- [linked-actions](#outcome-observationlinked-actions) (Later Actions Linked to Each Result)

**Authoritative metric id:** [metric-outcome-observation](#metric-for-observe-outcomes-of-results)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### likelihood-calibration:prior-and-update

<!-- esoi-base: name=716f690e description=8224360b advantages=db171f47 disadvantages=49ff537a solution_id=85355e49 uses_solution_ids=187e2b6f -->

**Name:** Stated Prior, Updated on Evidence

**Description:** Each level of a scale states the probability it stands for and where that comes from (a base rate, public evidence, or the owner's judgement), and the probability is updated as results and outcomes are recorded (a Beta-binomial update per level), with an interval. Selected because: it works from the first rating, when outcomes are still few.

**Advantages:** Usable now; the uncertainty is explicit and shrinks as evidence comes in.

**Disadvantages:** Early probabilities are only as good as the prior; needs an outcome definition per metric.

**Solution id:** [likelihood-calibration](#likelihood-calibration) (Calibrate likelihoods)

**Uses solution ids:**
- [outcome-observation](#outcome-observation) (Observe outcomes of results)
- [evolve-without-breaking-dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### likelihood-calibration:outcome-calibration

<!-- esoi-base: name=f3f9eaf8 description=1c5e796e advantages=39db0f6d disadvantages=bef503c6 solution_id=85355e49 uses_solution_ids=60f0b309 -->

**Name:** Calibration against Recorded Outcomes

**Description:** Fit the mapping from results to probabilities on recorded outcomes (isotonic or logistic calibration), measured by Brier score and a reliability diagram.

**Advantages:** The most objective: probabilities match observed frequencies.

**Disadvantages:** Needs many recorded outcomes per metric, which most solutions do not have yet.

**Solution id:** [likelihood-calibration](#likelihood-calibration) (Calibrate likelihoods)

**Uses solution ids:**
- [outcome-observation](#outcome-observation) (Observe outcomes of results)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### outcome-observation:linked-actions

<!-- esoi-base: name=d7b5d123 description=1f8d7625 advantages=58e82988 disadvantages=d6cbc12a solution_id=60f0b309 uses_solution_ids=623144ea -->

**Name:** Later Actions Linked to Each Result

**Description:** Not yet built. Each result is linked to the person's next actions on it within the metric's window and classified as kept, edited, undone or asked again; the outcomes feed likelihood calibration.

**Advantages:** Real use is recorded as it happens, so a measure is tested against what people did and not against a judgement.

**Disadvantages:** It needs the privacy terms under which a person's actions may be linked, and an action outside what is recorded is not seen.

**Solution id:** [outcome-observation](#outcome-observation) (Observe outcomes of results)

**Uses solution ids:**
- [evolve-data-model](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) (Evolve a data model)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

## Metrics

### Metric for Calibrate likelihoods

<!-- esoi-base: purpose=3b8c0bcf cascading_conditionals=a7cc3f8a formula=bcde57f6 solution_ids=85355e49 measuring_solution_ids=f918669e parent_metric_ids=15b06dda cascading_conditionals_instruction=839a6d17 -->

**Metric id:** metric-likelihood-calibration · **Measures:** [likelihood-calibration](#likelihood-calibration)

**Formula:** [(measure-likelihood-calibration, 1)]

> **Measured by:**
>
> - **Measure likelihood calibration** ([measure-likelihood-calibration](#measure-likelihood-calibration)): Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

**Purpose:** Per metric: Brier score and calibration error of its results against recorded outcomes, interval coverage, and the share of results reported with an interval; before outcomes exist, whether every level states its probability and basis.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- outcomes [real=yes | sample=full | tier=final | by=either]
  - **Instruction:** Once outcomes are recorded beside the results, compute the Brier score and calibration error of the metric's results against them, the coverage of its intervals, and the share of results reported with an interval, and record these with the number of outcomes behind them.

**Solution ids:**
- [likelihood-calibration](#likelihood-calibration) (Calibrate likelihoods)

**Measuring solution ids:**
- [measure-likelihood-calibration](#measure-likelihood-calibration) (Measure likelihood calibration)

**Parent metric ids:**
- [metric-measurement-quality](../measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Parameters, Command, Run policy ids.

### Metric for Observe outcomes of results

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 formula=136ba1f4 solution_ids=60f0b309 measuring_solution_ids=2b88aaea parameters=51b3ccea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Metric id:** metric-outcome-observation · **Measures:** [outcome-observation](#outcome-observation)

**Formula:** [(measure-measurement-quality, 1)]

> **Measured by:**
>
> - **Measure measurement quality** ([measure-measurement-quality](../measure_measurement_quality/SPECS.md#measure-measurement-quality)): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

**Purpose:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction:** The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the method rates it blind on the same scale.

**Solution ids:**
- [outcome-observation](#outcome-observation) (Observe outcomes of results)

**Measuring solution ids:**
- [measure-measurement-quality](../measure_measurement_quality/SPECS.md#measure-measurement-quality) (Measure measurement quality)

**Parameters:**

- **Measure measurement quality** ([measure-measurement-quality](../measure_measurement_quality/SPECS.md#measure-measurement-quality))
  - **Question:** Which measure is being rated?
  - **Answer:** object: the Outcome observation method as specified

**Parent metric ids:**
- [metric-measurement-quality](../measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
