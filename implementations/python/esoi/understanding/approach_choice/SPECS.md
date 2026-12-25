# Specifications of approach_choice

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-approaches-chosen-by-impression

<!-- esoi-base: name=786020f1 description=2ccfa6ca who_has_it=bc8efa77 significance=9fbcf0e0 impediment=f71e25d2 constraints=9c9401c1 workarounds=9613403c solution_ids=496cfc30 ideal_ids=d91731aa parent_problem_ids=aae851f8 -->

**Name:** Approaches chosen by impression

**Description:** When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.

**Who has it:** Intent owners, and the people and AI who propose solutions for them.

**Significance:** An intent can run an approach whose evidence was against it from the start and learn so only after its runs, or leave a likely approach untried because it was presented poorly; and since nothing records why a candidate was chosen, a choice that failed teaches nothing about how the next is made.

**Impediment:** Before an approach has runs of its own, its likelihood can be read only from the general evidence for approaches of its kind, read in this intent's context, from the perspectives on it and from the skill of whatever carries it. These sit in different sources and are weighed in different terms, and no measure turns them into one likelihood that its outcomes can later check.

**Constraints:** Judge an approach before it has runs, from public evidence and the intent's own context. Rate evidence, not people. Never add a forecast to an intent's own score, which only outcomes decide.

**Workarounds:** Star ratings and reviews, testimonials, the reputation of whoever offers an approach, a list of pros and cons, or trying whatever is at hand first.

**Solution ids:**
- [approach-choice](#approach-choice) (Choose approaches by likelihood)

**Ideal ids:**
- [ideal-reasoned-approach-choice](#ideal-reasoned-approach-choice) (Reasoned approach choice)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-reasoned-approach-choice

<!-- esoi-base: name=c4ff0c6a principle=6fa038c9 state_description=f9809880 hints_of_measurement=b790d6ba problem_ids=e63712f9 solution_ids=496cfc30 parent_ideal_ids=618e054c -->

**Name:** Reasoned approach choice

**Principle:** Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.

**State description:** Every candidate approach for an intent carries a forecast before it runs, from three parts, each with a level and a reason: its effectiveness (the general evidence for approaches of its kind, read in this intent's context), the perspectives weighed, and the demonstrated skill of whatever carries it. They combine into one likelihood with a stated prior, and the approach's reach is shown beside it as a data point. The intent owner sees which candidates are worth creating, among them which versions of a sub-intent, and where one more is most worth trying. Once outcomes are recorded, forecasts and outcomes agree within their stated uncertainty, and where they do not, the gap is traced to the reasoning or to the metric that recorded the outcome.

**Hints of measurement:** Among approaches forecast at a likelihood p, the share later found to fulfill their role approaches p (calibration), and the forecasts rank candidates in the order their outcomes do.

**Problem ids:**
- [prob-approaches-chosen-by-impression](#prob-approaches-chosen-by-impression) (Approaches chosen by impression)

**Solution ids:**
- [approach-choice](#approach-choice) (Choose approaches by likelihood)

**Parent ideal ids:**
- [ideal-calibrated-likelihood](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/SPECS.md#ideal-calibrated-likelihood) (Calibrated likelihood)
- [ideal-whole-evidence](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#ideal-whole-evidence) (Whole evidence in context)

## Solutions

### approach-choice

<!-- esoi-base: name=35a8e0a9 approach=29f4810b purpose=27bf3959 description=41f52852 out_of_scope=2f23c633 measures_of_success=10cea0ce milestones=aac57d78 limitations=485d2fa7 knowledge=2024c5b7 parameters=27c81691 inputs=f272cfec outputs=6595bd6c effects=bfef5465 usage_notes=85921bd1 operator=49a7caaf problem_ids=e63712f9 ideal_ids=d91731aa metric_ids=05544357 implementations=8047af4f selected=8047af4f parent_problem_ids=aae851f8 authoritative_metric_id=05544357 milestones_sentence=0e6fd1b1 -->

> Chosen now: [Foundation Scales and Forecast](#approach-choicefoundation-scales) (it is the one selected).

**Name:** Choose approaches by likelihood

**Approach:** Rate each candidate on the three parts with a level and a reason, combine them with approach_forecast into a likelihood with a stated prior, and compare candidates by it; record outcomes as they come and update the prior by calibration.

**Purpose:** Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.

**Description:** Critical thinking at the step of applying ESOI where problems and ideals become solutions. Its parent, the critical-thinking measure, rates any judgement made in applying ESOI on its evidence, read in the intent's context, and on the perspectives considered. Here each candidate approach (a solution's Approach, or one way of carrying it out, such as one version of a sub-intent) is rated before it has runs on three parts: its effectiveness, the general scientific evidence for approaches of its kind read in the intent's context; the perspectives considered; and the demonstrated skill of whatever carries it. Its reach is shown beside it as a data point, a straightforward heuristic for people and AI, not a part. The weighted levels give one forecast with a stated prior, which recorded outcomes later test by calibration. It is a separate job from any solution's own metric: the forecast never enters an intent's score.

**Out of scope:** Whether the intent is fulfilled, which its containing solution's metric measures from outcomes; and the people who carry an approach, whose evidence is rated but who are not.

**Measures of success:** Forecasts that match outcomes within their stated uncertainty, and candidate choices whose reasons an intent owner accepts.

**Milestones:**
- scales-registered
  - **Sentence:** The critical-thinking and approach-choice foundations are registered and tested.
- first-application
  - **Sentence:** An application rates real candidates and its ratings pass review.
- outcomes-calibrate
  - **Sentence:** Recorded outcomes of rated approaches calibrate the stated priors.

**Limitations:** A forecast is only as good as the evidence found and the rater who reads it; public evidence favours approaches that are studied and visible, so a new or private approach can be rated low for lack of evidence rather than against it, which the n/a level and the reasons make visible but do not correct. Its weights and stated priors are drafted judgement until the owner confirms them and outcomes calibrate them.

**Knowledge:**
- "This could finally close the gap on how to decide what solutions to have given problems and ideals." *(perspective; Joshua, the intent owner)* <!-- k-approach-choice-1 -->
- Decided: critical thinking is the parent and this is its child for choosing approaches, a separate job from any solution's metric. In his words: "this is to improve the critical thinking process when creating intent solutions it's not the intent itself or its parent, so separate job from solution metric. Like a critical thinking metric"; "critical thinking would be a parent"; "In other words it's about applying ESOI"; "choosing approaches has to be in esoi library". The forecast is a prior that outcomes test by calibration; it never enters an intent's score. *(perspective; Joshua, the intent owner)* <!-- k-approach-choice-2 -->
- Versions of a sub-intent are alternatives approach choice helps choose between (the owner). Claude's reading of how: before runs, a forecast decides which versions are worth creating; after runs, the parent solution's metric compares them and calibration updates each forecast; another version is most worth trying where a forecast is uncertain or two are close (Alternative exploration, Choosing by metric). *(theory; Joshua, the intent owner (first sentence); Claude, 2026-12-16 (the rest))* <!-- k-approach-choice-3 -->
- Effectiveness carries 0.5 and perspectives and skill 0.25 each, because "effectiveness matters more" is known, so it is written into the structure as Effectiveness beside the group of the other two, and equal sharing applies at each named node (Weighing's D3, the owner's judgement of D4 on 2026-12-17: every split is explicit, and the framework-judged arm computes it in code, checked live in tests/test_framework.py); in the parent, evidence 0.75 and perspectives 0.25 hold by the two-option convention (k-weighing-metric-parts-18); the levels stand for 1, 3, 5, 7 and 9 in 10; all are stated priors, recalibrated once twenty outcomes are recorded. *(assumption; Claude, 2026-12-16, drafted for the owner to confirm; weights changed from 0.6, 0.2 and 0.2 to 0.5, 0.25 and 0.25 on 2026-12-17 by applying D4)* <!-- k-approach-choice-4 -->
- The parts, in his words: "approach effectiveness is about scientific perspective/likelihood in general (which then needs to be contextuated to the individual they're applied to), demonstrated ability is about their skill in what they're mentoring, and most students is just a data point that's a straightforward heuristic for human and AI to understand"; the third part is perspectives; "show three parts, one calibrated likelihood". Its object is a solution's Approach ("Approach works cleanly to tie to the solution's Approach field"), and the root measure is not about people, so skill is that of whatever carries the approach and reach (how many it has served) is the data point. *(perspective; Joshua, the intent owner)* <!-- k-approach-choice-5 -->

**Parameters:** rating_scale (The scale to rate on (approach-choice, or an application of it in its own words); approach-choice by default), prior_strength (How many recorded outcomes the stated prior counts as; 4 by default)

**Inputs:** candidate_approach (One candidate approach), intent (The intent it is weighed for (ideals, problems and context)), public_evidence (The public evidence found about it)

**Outputs:** part_ratings (A level and a reason for each of the three parts), forecast_likelihood (The forecast likelihood with its interval and basis), reach (The reach shown beside it)

**Effects:** records_ratings (Records the ratings), records_outcomes (Records, later, the outcomes that calibrate them)

**Usage notes:** Rate when a solution or implementation is proposed, before it is built or tried; compare candidates whose forecasts are close or uncertain by creating each, which is where another version is most worth trying (Alternative exploration).

**Operator:** the intent's owner (human)

**Problem ids:**
- [prob-approaches-chosen-by-impression](#prob-approaches-chosen-by-impression) (Approaches chosen by impression)

**Ideal ids:**
- [ideal-reasoned-approach-choice](#ideal-reasoned-approach-choice) (Reasoned approach choice)

**Metric ids:**
- [metric-approach-choice](#metric-for-choose-approaches-by-likelihood)

**Implementations:**
- [foundation-scales](#approach-choicefoundation-scales) (Foundation Scales and Forecast)

**Selected:** [foundation-scales](#approach-choicefoundation-scales) (Foundation Scales and Forecast)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

**Authoritative metric id:** [metric-approach-choice](#metric-for-choose-approaches-by-likelihood)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Application question, Specializes, Interface name, Parent ideal ids, Governs metric ids.

## Implementations

### approach-choice:foundation-scales

<!-- esoi-base: name=dba25366 description=aff9ff69 advantages=b9390ee3 disadvantages=6db9db3a artifacts=a06ea373 solution_id=496cfc30 uses_solution_ids=42be8084 -->

**Name:** Foundation Scales and Forecast

**Description:** Two named scales: the critical-thinking foundation (Evidence, read in the intent's context, and Perspectives; each level a stated likelihood that a judgement holds), and approach-choice, which builds on it for one approach for one intent with three parts (Effectiveness, Perspectives, and the Skill of whatever carries the approach). approach_forecast combines the answers, leaves out n/a parts, maps the number onto the stated priors and updates it as a Beta-binomial on recorded outcomes. An application gives its own object and meanings in a scale file that builds on approach-choice, and may rate only the parts it can.

**Advantages:** Every application shares one value set and one forecast, so forecasts from different intents are comparable and one calibration serves them all.

**Disadvantages:** Rating three parts with reasons costs a model call or a person's attention per candidate.

**Artifacts:**
- [implementations/python/esoi/optimization/leaderboard/rating_scale.py::approach_forecast](../../optimization/leaderboard/rating_scale.py)
- [implementations/python/tests/test_approach_scales.py](../../../tests/test_approach_scales.py)

**Solution id:** [approach-choice](#approach-choice) (Choose approaches by likelihood)

**Uses solution ids:**
- [rating-scales](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [evolve-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Choose approaches by likelihood

<!-- esoi-base: purpose=9ec20e7d cascading_conditionals=ae19cc0e formula=dad4c31f expiration=06b6c403 solution_ids=496cfc30 measuring_solution_ids=7479e71d cascading_conditionals_instruction=205e06ca cascading_conditionals_pass=9668256d cascading_conditionals_when=149b14c3 parameters=057f5935 -->

**Metric id:** metric-approach-choice · **Measures:** [approach-choice](#approach-choice)

**Formula:** [(measure-rating, 0.5), (measure-likelihood-calibration, 0.5)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
> - **Measure likelihood calibration** ([measure-likelihood-calibration](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/SPECS.md#measure-likelihood-calibration)): Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

**Purpose:** Before outcomes, the rating quality of the approach-choice scale and of each application's scale; once outcomes are recorded, calibration: the share fulfilled among approaches forecast at each level, against its stated prior.

**Cascading conditionals:**
- self-rating [kind=idea | scale=rating-quality | tier=1 | by=either]
  - **Instruction:** The writer of the scale, or of an application of it, rates that scale on rating quality.
  - **Pass:** Sound or better.
  - **When:** On every change to a scale text.
- review [kind=idea | scale=rating-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the scale rates it blind on rating quality.
  - **Pass:** Sound or better.
  - **When:** When an application is first used, and after each change to a scale text.
- tests [real=no | gate=all-pass | tier=3]
  - **Instruction:** The foundation scales meet the standard, and the forecast combines, leaves out n/a and updates as tested.
  - **Pass:** All pass.
  - **When:** On every change to the scales.
- calibration [sample=full | real=yes | tier=final | by=either]
  - **Instruction:** Recorded outcomes of rated approaches are compared with their forecasts, level by level.
  - **Pass:** Each level's observed share lies within the 90% interval of its stated prior.
  - **When:** Once twenty outcomes of rated approaches are recorded, and on each twenty after.

**Expiration:** Per forecast, when its evidence or the intent's context changes; the calibration, when outcomes are added.

**Solution ids:**
- [approach-choice](#approach-choice) (Choose approaches by likelihood)

**Measuring solution ids:**
- [measure-rating](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)
- [measure-likelihood-calibration](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/SPECS.md#measure-likelihood-calibration) (Measure likelihood calibration)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: the approach-choice scale and the scale of each application. Intended measurement: how likely an approach is to fulfil its role. Scale: rating-quality. Before outcomes: the reasons behind each forecast of an approach are rated on the scale, and a second rater who did not write them checks the rating. Was the solution Approach choice quality (measure-approach-choice), now only these parameters. Purpose: Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded. Approach: Rate the reasons behind each forecast of an approach on its scale, and once outcomes are recorded compare the share fulfilled among approaches forecast at each level with the prior stated for it. Measures of success: Before outcomes, the agreement of a second rater with the first on the rating of reasons; after outcomes, how close the share fulfilled at each forecast level is to its stated prior. Limitations: Until outcomes are recorded it checks the reasoning, not whether the forecast is right.
- **Measure likelihood calibration** ([measure-likelihood-calibration](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/SPECS.md#measure-likelihood-calibration))
  - **Question:** What shows, later, that it really did its job?
  - **Answer:** Results: the forecasts of approaches, by level. After outcomes are recorded: the share fulfilled among approaches forecast at each level is set against the prior stated for that level.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
