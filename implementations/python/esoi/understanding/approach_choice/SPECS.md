# Specifications of approach_choice

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../SPECS.md#understanding)

## Problems

### prob-approaches-chosen-by-impression

<!-- esoi-base: name=786020f1 description=2ccfa6ca who_has_it=bc8efa77 significance=57a939d0 impediment=dd2bd2c2 constraints=9c9401c1 workarounds=9613403c solution_ids=496cfc30 ideal_ids=d91731aa parent_problem_ids=aae851f8 -->

**Name**: Approaches chosen by impression

**Description**: When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.

**Who has it**: Intent owners, and the people and AI who propose solutions for them.

**Significance**: On one extreme, an intent runs an approach whose evidence was against it from the start, and learns so only after its runs; on the other, a likely approach goes untried because it was presented poorly. Between them, nothing records why a candidate was chosen, so a choice that failed teaches nothing about how the next is made.

**Impediment**: Before an approach has runs of its own, its likelihood can be read only from evidence about approaches of its kind, its fit to this context, the perspectives on it and the skill of what carries it. These sit in different sources and are weighed in different terms, and no measure turns them into one likelihood that its outcomes can later check.

**Constraints**: Judge an approach before it has runs, from public evidence and the intent's own context. Rate evidence, not people. Never add a forecast to an intent's own score, which only outcomes decide.

**Workarounds**: Star ratings and reviews, testimonials, the reputation of whoever offers an approach, a list of pros and cons, or trying whatever is at hand first.

**Solution ids**:
- [approach-choice](#approach-choice) (Approach choice)

**Ideal ids**:
- [ideal-reasoned-approach-choice](#ideal-reasoned-approach-choice) (Reasoned approach choice)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-reasoned-approach-choice

<!-- esoi-base: name=c4ff0c6a principle=6fa038c9 state_description=9a87d256 hints_of_measurement=b790d6ba problem_ids=e63712f9 solution_ids=496cfc30 parent_ideal_ids=618e054c -->

**Name**: Reasoned approach choice

**Principle**: Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.

**State description**: Every candidate approach for an intent carries a forecast before it runs: the general evidence for approaches of its kind, its fit to this intent, the perspectives weighed and the skill of what carries it, each with a level and a reason, combined into one likelihood with a stated prior. The intent owner sees which candidates are worth creating, and where one more is most worth trying. Once outcomes are recorded, forecasts and outcomes agree within their stated uncertainty, and where they do not, the gap is traced to the reasoning or to the metric.

**Hints of measurement**: Among approaches forecast at a likelihood p, the share later found to fulfill their role approaches p (calibration), and the forecasts rank candidates in the order their outcomes do.

**Problem ids**:
- [prob-approaches-chosen-by-impression](#prob-approaches-chosen-by-impression) (Approaches chosen by impression)

**Solution ids**:
- [approach-choice](#approach-choice) (Approach choice)

**Parent ideal ids**:
- [ideal-calibrated-likelihood](../../optimization/metric_refinement/measurement-quality/SPECS.md#ideal-calibrated-likelihood) (Calibrated likelihood)
- [ideal-whole-evidence](../../optimization/metric_refinement/measurement-quality/SPECS.md#ideal-whole-evidence) (Whole evidence in context)

## Solutions

### approach-choice

<!-- esoi-base: name=6de0fd96 description=9594992b purpose=27bf3959 approach=7bde1b83 out_of_scope=2f23c633 measures_of_success=10cea0ce milestones=aac57d78 limitations=5e2f505f knowledge=e0bb634a parameters=e73894b1 inputs=66d62af8 outputs=a0f4439c effects=18a062ba usage_notes=85921bd1 application_question=085b63df problem_ids=e63712f9 ideal_ids=d91731aa metric_ids=05544357 implementations=8047af4f selected=8047af4f parent_problem_ids=aae851f8 authoritative_metric_id=05544357 delegates_to=6a86dd61 change_driver=59e094f3 milestones_sentence=0e6fd1b1 -->

> Chosen now: [Foundation scales and forecast](#approach-choicefoundation-scales) (it is the one selected).

**Name**: Approach choice

**Description**: Critical thinking at the step of applying ESOI where problems and ideals become solutions. Each candidate approach, or one way of carrying it out, is rated before it has runs on four parts of the approach-choice scale, which builds on the critical-thinking foundation: the general scientific evidence for approaches of its kind, its fit to the intent's context, the perspectives considered and the demonstrated skill of whatever carries it. Its reach is shown beside it as a data point. The weighted levels give one forecast with a stated prior, and recorded outcomes later test the reasoning by calibration. The forecast is never part of the intent's own score.

**Purpose**: Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.

**Approach**: Rate each candidate on the four parts with a level and a reason, combine them with approach_forecast into a likelihood with a stated prior, and compare candidates by it; record outcomes as they come and update the prior by calibration.

**Out of scope**: Whether the intent is fulfilled, which its containing solution's metric measures from outcomes; and the people who carry an approach, whose evidence is rated but who are not.

**Measures of success**: Forecasts that match outcomes within their stated uncertainty, and candidate choices whose reasons an intent owner accepts.

**Milestones**:
- scales-registered
  - **Sentence**: The critical-thinking and approach-choice foundations are registered and tested.
- first-application
  - **Sentence**: An application rates real candidates and its ratings pass review.
- outcomes-calibrate
  - **Sentence**: Recorded outcomes of rated approaches calibrate the stated priors.

**Limitations**: A forecast is only as good as the evidence found and the rater who reads it; public evidence favours approaches that are studied and visible, so a new or private approach can be rated low for lack of evidence rather than against it, which the n/a level and the reasons make visible but do not correct. Its stated priors are the owner's judgement until outcomes calibrate them.

**Knowledge**:
- "This could finally close the gap on how to decide what solutions to have given problems and ideals." *(perspective; Joshua, the intent owner)* <!-- k-approach-choice-1 -->
- Decided: critical thinking is the parent and this is its child for choosing approaches, a separate job from any solution's metric. In his words: "this is to improve the critical thinking process when creating intent solutions; it's not the intent itself or its parent, so a separate job from the solution metric. Like a critical thinking metric."; "critical thinking would be a parent"; "In other words it's about applying ESOI."; "choosing approaches has to be in the esoi library". The forecast is a prior that outcomes test by calibration; it never enters an intent's score. The parts are general scientific likelihood, fit to context, perspectives considered and demonstrated skill of whatever carries the approach; reach is a data point beside it. Written process: skill steps.md. A known carrier is AHOHS's Critical Thinking solution. *(perspective; Joshua, the intent owner)* <!-- k-approach-choice-2 -->
- Claude's reading, open for Joshua: versions of a sub-intent compete to implement one parent solution. Before runs, a forecast from the parent's view decides which versions are worth creating; after runs, the parent's metric compares them and calibration updates each forecast. Another version is most worth trying where a forecast is uncertain or two are close (Alternative exploration, Choosing by metric). *(theory; Claude, 2026-12-16)* <!-- k-approach-choice-3 -->
- Evidence carries 0.4 and fit, perspectives and skill 0.2 each, and the levels stand for 1, 3, 5, 7 and 9 in 10; both are stated priors to be recalibrated once twenty outcomes are recorded. *(assumption; the foundation's weights because)* <!-- k-approach-choice-4 -->

**Parameters**: The scale to rate on (approach-choice, or an application of it in its own words), and the prior strength of the calibration.

**Inputs**: One candidate approach, the intent it is weighed for (ideals, problems and context), and the public evidence found about it.

**Outputs**: A level and a reason for each part, the forecast likelihood with its interval and basis, and the reach shown beside it.

**Effects**: Records the ratings and, later, the outcomes that calibrate them.

**Usage notes**: Rate when a solution or implementation is proposed, before it is built or tried; compare candidates whose forecasts are close or uncertain by creating each, which is where another version is most worth trying (Alternative exploration).

**Application question**: What approach are you weighing, toward what ideals and problems, and in what context?

**Problem ids**:
- [prob-approaches-chosen-by-impression](#prob-approaches-chosen-by-impression) (Approaches chosen by impression)

**Ideal ids**:
- [ideal-reasoned-approach-choice](#ideal-reasoned-approach-choice) (Reasoned approach choice)

**Metric ids**:
- [metric-approach-choice](#metric-approach-choice)

**Implementations**:
- [foundation-scales](#approach-choicefoundation-scales) (Foundation scales and forecast)

**Selected**: [foundation-scales](#approach-choicefoundation-scales) (Foundation scales and forecast)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

**Authoritative metric id**: [metric-approach-choice](#metric-approach-choice)

**Delegates to**:
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Interface name, Parent ideal ids, Governs metric ids.

### measure-approach-choice

<!-- esoi-base: name=b41e6a7a description=d943e58b purpose=3a31e342 approach=256dd452 measures_of_success=15ac29ba milestones=627dbffa limitations=e9f69450 application_question=679ae84d milestones_sentence=885f52a2 -->

> No implementation is selected yet.

**Name [human]**: Approach choice quality

**Description**: Carries out metric-approach-choice for approach-choice.

**Purpose [human]**: Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-approach-choice is recorded for every application of approach-choice.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-approach-choice is carried out and its result recorded.

**Limitations [human]**: Until outcomes are recorded it checks the reasoning, not whether the forecast is right.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### approach-choice:foundation-scales

<!-- esoi-base: solution_id=496cfc30 name=ad941616 description=079d4446 advantages=b9390ee3 disadvantages=db6bbe04 artifacts=a06ea373 uses_solution_ids=6a86dd61 -->

**Solution id**: [approach-choice](#approach-choice) (Approach choice)

**Name**: Foundation scales and forecast

**Description**: The critical-thinking foundation (Evidence, Fit, Perspectives, Skill, each level a stated likelihood that a judgement holds) and approach-choice, which builds on it for one approach for one intent, registered as named scales; approach_forecast scores the answers, leaves out n/a parts, maps the number onto the stated priors and updates it as a Beta-binomial on recorded outcomes. An application states its own object and meanings in a CSV that begins builds on,approach-choice, and may rate only the parts it can.

**Advantages**: Every application shares one value set and one forecast, so forecasts from different intents are comparable and one calibration serves them all.

**Disadvantages**: Rating four parts with reasons costs a model call or a person's attention per candidate.

**Artifacts**:
- [implementations/python/esoi/optimization/leaderboard/rating_scale.py::approach_forecast](../../optimization/leaderboard/rating_scale.py)
- [implementations/python/tests/test_approach_scales.py](../../../tests/test_approach_scales.py)

**Uses solution ids**:
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

## Metrics

### metric-approach-choice

<!-- esoi-base: record=2a344ab4 cascading_conditionals=ae19cc0e expiration=06b6c403 solution_ids=496cfc30 measuring_solution_ids=77e9845c cascading_conditionals_instruction=fc693bbe cascading_conditionals_pass=9668256d cascading_conditionals_when=4e3df78b -->

**Record**: Before outcomes, the rating quality of each forecast's reasons; once outcomes are recorded, the calibration of forecasts against them (the share fulfilled among approaches forecast at each level, against its stated prior).

**Cascading conditionals**:
- self-rating [kind=idea | scale=rating-quality | tier=1 | by=either]
  - **Instruction**: The rater rates their own ratings on the rating quality scale.
  - **Pass**: Sound or better.
  - **When**: Each time a candidate is rated.
- review [kind=idea | scale=rating-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the ratings rates them blind on the same scale, from the public evidence alone.
  - **Pass**: Sound or better.
  - **When**: When an application is first used, and for a sample after.
- tests [real=no | gate=all-pass | tier=3]
  - **Instruction**: The foundation scales meet the standard and the forecast combines, leaves out n/a and updates as tested.
  - **Pass**: All pass.
  - **When**: On every change to the scales.
- calibration [sample=full | real=yes | tier=final | by=either]
  - **Instruction**: Recorded outcomes of rated approaches are compared with their forecasts, level by level.
  - **Pass**: Each level's observed share lies within the 90% interval of its stated prior.
  - **When**: Once twenty outcomes of rated approaches are recorded, and on each twenty after.

**Expiration**: Per forecast, when its evidence or the intent's context changes; the calibration, when outcomes are added.

**Solution ids**:
- [approach-choice](#approach-choice) (Approach choice)

**Measuring solution ids**:
- [measure-approach-choice](#measure-approach-choice) (Approach choice quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Parent metric ids, Run policy ids.
