# Specifications of measurement-quality

**Measurement quality**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Intent

### measurement-quality

<!-- esoi-base: name=4f5ab429 vision_statement=885e25cf implements=a6517f66 opportunities=f67bb484 background=db6c9c9c owner=e6545957 description=505de1ed solution_coherence=ae9684a4 -->

**Name**: Measurement quality

**Vision statement [human]**: All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.

**Implements**: [metric-refinement:metric-hierarchy](../SPECS.md#metric-refinementmetric-hierarchy) (Metrics as solutions in a hierarchy of their own)

**Opportunities**: A measure of one role (does this writing convey what its owner means?) could serve every intent where content plays that role, so a refinement made for one reaches the rest; a person could judge their own practice records with the same defined levels an AI uses.

**Background [human]**: From Joshua's dissertation proposal, researcher positionality (2026): "My personal epistemological values directly influenced the study's methods. These values were influenced by my life experience and define how I evaluate objective truth (I consider objectivity to be relative and contextual). My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives. The greatest transformation of my life resulted in these values, when I realized I had dedicated my life towards a mistaken, biased spiritual belief. When this realization hit, I turned to my experience with machine learning experiments, which taught me the value of statistical comparisons to make decisions. I found myself dissatisfied with bias in scientific research and existing methods for evaluating theories and paradigms." The same proposal names his bias and mitigates it through method: experience "enables effective qualitative coding through subjective understanding and comparison, but experience also introduces bias", offset by quantitative ranking across cases and by letting participants propose what is counted.

**Owner [human]**: Joshua Mathias

**Description**: The root intent for metrics: each metric is a solution here, separate from the intent of the solution it serves, refined until its result reflects how likely that solution fulfills its role toward its intent's ideals, and reused through its parameters.

**Solution coherence**: Measure rating holds every measure to the vision: does its result reflect how likely the measured solution fulfills its role toward its intent's ideals, repeatably and at a cost that buys a distinction; it is the intent's authoritative metric. Likelihood calibration makes that result a probability in the statistical sense: calibrated against recorded outcomes, with its uncertainty and base rate, so results mean the same chance across metrics. Rating scales make each rated level a stated degree of that likelihood a rater can check. Metric application lets one measure serve every intent where a solution plays the same role, each application saying what each level means for its own role and ideals. Content representation is the first measure built this way: how likely a piece of content fulfills its role of conveying its owner's meaning to its audience. Whether a measure splits (per medium, per problem) is decided only when a role shows a different definition of best. Measure rating counts how far a rating repeats by asking Second reading whether another reader agrees. Rating scales check that two raters reach the same level through Second reading. Likelihood calibration calibrates results against what people did with them by reading Outcome observation.

> Not filled in (add a line such as `**Advantages**: text` to fill one): Advantages, Disadvantages, Artifacts, Uses solution ids, Solution diagram.

## Problems

### prob-role-left-out

<!-- esoi-base: name=b35fca72 description=453e5243 who_has_it=fae54426 significance=60e24e86 impediment=8a2e3abd workarounds=125a600f solution_ids=a023f736 ideal_ids=b0f22626 parent_problem_ids=afa12281 -->

**Name**: Role left out of the metric

**Description**: A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.

**Who has it**: Intent owners relying on automatic selection, and every solution that depends on the one measured.

**Significance**: Selection optimizes the count instead of the intent, and nobody sees the drift because the number keeps improving.

**Impediment**: A solution's role and its ideals are written in words; turning them into something measurable tempts a stand-in.

**Workarounds**: Metric fit asks whether a metric covers its solution's purpose; owner representation compares a metric's order with the owner's.

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)
- [rating-scales](#rating-scales) (Rating scales)

**Ideal ids**:
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-judgement-defined-per-use

<!-- esoi-base: name=4b24d9b8 description=8af2dbe8 who_has_it=7828336c significance=73c1f2c9 impediment=89f8eead workarounds=1bafeee0 solution_ids=b3fb4cfe ideal_ids=82776a0b parent_problem_ids=afa12281 -->

**Name**: Judgement defined per use

**Description**: Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.

**Who has it**: Intent owners and the AIs that rate for them; readers comparing ratings across projects.

**Significance**: Ratings cannot be compared across intents, and every correction an owner makes is learned once instead of everywhere.

**Impediment**: Each use needs the judgement in its own terms, so copying a metric unchanged misdescribes it and writing a new one loses what the first learned.

**Workarounds**: Specification quality exists for specifications; the Super Psychic Academy site, the content-quality skill (piece fit, 0 to 2 per check) and others wrote their own (2026-12-15).

**Solution ids**:
- [metric-application](#metric-application) (Metric application)
- [content-representation](#content-representation) (Content representation)

**Ideal ids**:
- [ideal-defined-once-applied-everywhere](#ideal-defined-once-applied-everywhere) (Defined once, applied everywhere)
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-level-meaning-misfits

<!-- esoi-base: name=ad1dfb5f description=23b1eaea who_has_it=11255d63 significance=3a763521 impediment=154230c3 workarounds=2de8f924 solution_ids=eff1cff5 ideal_ids=286fdb9d parent_problem_ids=afa12281 -->

**Name**: Level meaning misfits

**Description**: A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.

**Who has it**: Raters, human or AI, and the owner reading their ratings.

**Significance**: Two raters of the same thing reach different levels, and a level cannot be disputed against what it says.

**Impediment**: A shared meaning must stay comparable across uses while saying something checkable in each.

**Workarounds**: Each area of a scale describes every value in its own terms (rating_scale standard, 2026-12-12).

**Solution ids**:
- [metric-application](#metric-application) (Metric application)
- [rating-scales](#rating-scales) (Rating scales)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-measure-quality-unjudged

<!-- esoi-base: name=66797670 description=fa2464a8 who_has_it=c8806e83 significance=6e86c2a0 impediment=d6178903 workarounds=de4e5e12 solution_ids=817d94b2 ideal_ids=b7b0a040 parent_problem_ids=afa12281 -->

**Name**: Measures not judged as measures

**Description**: A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.

**Who has it**: Intent owners who rely on automatic selection.

**Significance**: A measure of the wrong thing, or one that does not repeat, selects wrongly with full confidence.

**Impediment**: Judging a measure needs its own defined levels, and the judgement must stop somewhere.

**Workarounds**: Metric fit rates whole metrics on four levels; scale form is checked in code.

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)
- [rating-scales](#rating-scales) (Rating scales)
- [second-reading](#second-reading) (Second reading)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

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
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Parent problem ids**:
- [prob-one-run-decides-a-ranking](../../SPECS.md#prob-one-run-decides-a-ranking) (One measurement decides)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-knowledge-context-unstated

<!-- esoi-base: name=1338aa43 description=fa5abfaf who_has_it=cd3cb212 significance=fc694c4e impediment=be034d3d workarounds=7a6f76c8 solution_ids=0e0a0a4e ideal_ids=7260319a parent_problem_ids=97efeebd -->

**Name**: Knowledge without its context

**Description**: A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.

**Who has it**: Anyone weighing knowledge for a solution, human or AI.

**Significance**: Objectivity is relative and contextual; knowledge stripped of its context is treated as universal and misapplied.

**Impediment**: Context is rarely written down where a claim is first recorded, and stating it for every row costs attention.

**Workarounds**: The source field sometimes implies the context (a person's words, a study's population).

**Solution ids**:
- [contextual-knowledge](#contextual-knowledge) (Contextual knowledge)

**Ideal ids**:
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Parent problem ids**:
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-data-coverage-unchecked

<!-- esoi-base: name=24e8104e description=223e81dc who_has_it=d13bafcd significance=382a4047 impediment=63f12a4f workarounds=49126bb8 solution_ids=4cab97d8 ideal_ids=7260319a parent_problem_ids=afa12281 -->

**Name**: Data coverage unchecked

**Description**: Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.

**Who has it**: Intent owners and raters relying on a measure's result.

**Significance**: A judgement on a convenient slice can reverse when the rest of the data is counted, and no one can tell how much was left out.

**Impediment**: What is reachable is open-ended; coverage needs a stated list of reachable sources before it can be a share.

**Workarounds**: The research standard asks for public evidence before own runs; metrics ask for cases that mix the kinds that occur.

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)

**Ideal ids**:
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-perspectives-unrecorded

<!-- esoi-base: name=f5fa30fc description=cb16a8ac who_has_it=a01a5f25 significance=cf6d6d60 impediment=cef41b0f workarounds=ef561887 solution_ids=d2be70e8 ideal_ids=7260319a parent_problem_ids=afa12281 -->

**Name**: Perspectives unrecorded

**Description**: Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.

**Who has it**: Intent owners, and the people whose perspective a solution affects but who were never considered.

**Significance**: An unexamined position becomes the measure's hidden bias; the owner's positionality is stated but never checked against others.

**Impediment**: Perspectives that were never considered are invisible by definition; naming them takes deliberate search.

**Workarounds**: Alternative exploration in the optimization intent; blind raters; principle 7.

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)
- [contextual-knowledge](#contextual-knowledge) (Contextual knowledge)

**Ideal ids**:
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-role-reflected

<!-- esoi-base: name=dfe09da1 principle=b3844f1e state_description=d62e1152 hints_of_measurement=3eb6f8a8 problem_ids=b85257e3 solution_ids=5d7e1bb5 parent_ideal_ids=a7e324b5 -->

**Name**: Role reflected

**Principle**: Every metric's result is the likelihood that the solution measured fulfills its role to bring about its intent's ideals.

**State description**: Reading a metric's result tells an owner how likely the solution is to do what the intent needs of it, for every ideal it serves; a higher result never comes without a higher likelihood.

**Hints of measurement**: Validity on the measurement-quality scale; how often a metric's order matches the owner's direct judgement (owner representation).

**Problem ids**:
- [prob-role-left-out](#prob-role-left-out) (Role left out of the metric)
- [prob-judgement-defined-per-use](#prob-judgement-defined-per-use) (Judgement defined per use)
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)
- [prob-result-not-a-likelihood](#prob-result-not-a-likelihood) (Results that are not likelihoods)

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)
- [rating-scales](#rating-scales) (Rating scales)
- [metric-application](#metric-application) (Metric application)
- [content-representation](#content-representation) (Content representation)
- [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)
- [outcome-observation](#outcome-observation) (Outcome observation)

**Parent ideal ids**:
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

### ideal-defined-once-applied-everywhere

<!-- esoi-base: name=94d3b885 principle=88e8f04c state_description=504956eb hints_of_measurement=d2847089 problem_ids=f197b156 solution_ids=b3fb4cfe parent_ideal_ids=a7e324b5 -->

**Name**: Defined once, applied everywhere

**Principle**: A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.

**State description**: An intent needing a rating finds the measure that makes that judgement, answers its Application Question, and its ratings are comparable with every other application's.

**Hints of measurement**: Measures that make the same judgement in two intents without one applying the other: none.

**Problem ids**:
- [prob-judgement-defined-per-use](#prob-judgement-defined-per-use) (Judgement defined per use)

**Solution ids**:
- [metric-application](#metric-application) (Metric application)
- [content-representation](#content-representation) (Content representation)

**Parent ideal ids**:
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

### ideal-checkable-levels

<!-- esoi-base: name=557d22be principle=91b93df0 state_description=89b5275e hints_of_measurement=9aec1d2f problem_ids=cab387bb solution_ids=60f22e06 parent_ideal_ids=bb0687e8 -->

**Name**: Checkable levels

**Principle**: Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.

**State description**: A rating can be disputed against the words of its level, and a disagreement between raters points to a level to rewrite.

**Hints of measurement**: Agreement between raters on the same items; levels a rater asks about.

**Problem ids**:
- [prob-level-meaning-misfits](#prob-level-meaning-misfits) (Level meaning misfits)
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)

**Solution ids**:
- [rating-scales](#rating-scales) (Rating scales)
- [measure-rating](#measure-rating) (Measure rating)
- [metric-application](#metric-application) (Metric application)
- [second-reading](#second-reading) (Second reading)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

### ideal-calibrated-likelihood

<!-- esoi-base: name=9a079939 principle=a394a46d state_description=5e37b411 hints_of_measurement=142efb09 problem_ids=511123ad solution_ids=4416fc9c parent_ideal_ids=bb0687e8 -->

**Name**: Calibrated likelihood

**Principle**: A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.

**State description**: An owner reads a result with its interval, knows how much evidence stands behind it, and can compare and combine results from different metrics because each means the same chance; results that drift from observed outcomes are recalibrated.

**Hints of measurement**: Calibration error (Brier score, reliability diagram) of results against recorded outcomes; interval coverage; share of results shown with their uncertainty.

**Problem ids**:
- [prob-result-not-a-likelihood](#prob-result-not-a-likelihood) (Results that are not likelihoods)

**Solution ids**:
- [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)
- [outcome-observation](#outcome-observation) (Outcome observation)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

### ideal-whole-evidence

<!-- esoi-base: name=657216a4 principle=4c3cecf3 state_description=83605c9c hints_of_measurement=c21c29b5 problem_ids=924cff1f solution_ids=d2be70e8 parent_ideal_ids=bb0687e8 -->

**Name**: Whole evidence in context

**Principle**: A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.

**State description**: For any result or knowledge row, a reader sees what share of the reachable data it used, which perspectives were considered and which were missing, and the context each claim holds in.

**Hints of measurement**: Data coverage share per measure; perspectives considered vs. named as missing; share of knowledge rows with a stated context.

**Problem ids**:
- [prob-knowledge-context-unstated](#prob-knowledge-context-unstated) (Knowledge without its context)
- [prob-data-coverage-unchecked](#prob-data-coverage-unchecked) (Data coverage unchecked)
- [prob-perspectives-unrecorded](#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)
- [contextual-knowledge](#contextual-knowledge) (Contextual knowledge)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [measure-rating](#measure-rating): Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently. Chosen now: [measurement-quality scale](#measure-ratingmeasurement-quality-scale) (it is the one selected).
> - [rating-scales](#rating-scales): Write each scale with its construct, object, domain, the fewest levels that separate decisions, a phrase and meaning per level and per area; check its form in code and rate it on rating quality. Chosen now: [rating_scale.py form check and rating-quality](#rating-scalesdefined-levels-and-rating-quality) (it is the one selected).
> - [metric-application](#metric-application): An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words. Chosen now: [Scale adaptation in rating_scale.py](#metric-applicationscale-adaptation) (it is the one selected).
> - [content-representation](#content-representation): One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations. Chosen now: [One measure, medium as a parameter](#content-representationone-measure-medium-parameter) (it is the one selected).
> - [likelihood-calibration](#likelihood-calibration): Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows. Chosen now: [Stated prior, updated on evidence](#likelihood-calibrationprior-and-update) (it is the one selected).
> - [contextual-knowledge](#contextual-knowledge): Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective. Chosen now: [A context column in knowledge.csv](#contextual-knowledgecontext-field) (it is the one selected).
> - [measure-measurement-quality](#measure-measurement-quality): See the metric's record and cascading conditionals. No implementation is selected yet.
> - [measure-rating-quality](#measure-rating-quality): See the metric's record and cascading conditionals. No implementation is selected yet.
> - [measure-likelihood-calibration](#measure-likelihood-calibration): See the metric's record and cascading conditionals. No implementation is selected yet.
> - [second-reading](#second-reading): Have a sample read again by a second person, or by a person where the first reader is a model, and report how often the two disagree. Chosen now: [Weighted kappa with a bootstrap interval](#second-readingkappa-bootstrap) (it is the one selected).
> - [outcome-observation](#outcome-observation): Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again. No implementation is selected yet.

### measure-rating

<!-- esoi-base: name=363f2efc description=24267ce9 purpose=260b2d2b approach=cac26836 out_of_scope=3d5ee508 measures_of_success=0b8e3e14 milestones=2ad96221 knowledge=18ba6ccf parameters=70600a5f inputs=146411ec outputs=5f6c5601 application_question=1f36b7eb problem_ids=265c1877 ideal_ids=ae9eb81c metric_ids=15b06dda interface_name=cde9a222 implementations=328e7b98 selected=678d10ef parent_problem_ids=afa12281 authoritative_metric_id=15b06dda -->

> Chosen now: [measurement-quality scale](#measure-ratingmeasurement-quality-scale) (it is the one selected).

**Name**: Measure rating

**Description**: Any measure (a metric, a rating scale, a set of cases, a check) is rated on whether its result reflects how likely the measured solution fulfills its role toward its intent's ideals (validity), whether that result repeats (reliability), and whether its cost buys a distinction a decision needs (economy).

**Purpose**: Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Approach**: Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently.

**Out of scope**: Ranking the implementations the measure is for; that is the measure's own job.

**Measures of success**: Measures of this intent passing measurement quality, and how often a measure's selection matches the owner's (owner representation).

**Milestones**:
1. Every measure of this intent passes (Sound in all three areas).
2. Metric fit is rated on five levels and becomes an application of this one.

**Knowledge**:
- ESOI's specification structure carries Joshua's epistemology (objectivity relative and contextual; as much data as reasonably possible; quantitative comparison of alternatives; alternative perspectives) through the intent as context, knowledge and cascades, the solution and implementation split with one metric, and perspectives as implementations; three gaps were found and specified: knowledge context, data coverage, perspectives considered. *(assumption; person:Joshua, 2026-12-15: "Explain how my epistemology is applied to the ESOI spec structure", then "Specify all three" for the gaps.)* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-9 -->

**Parameters**: The measure, what it is meant to measure, and who rates.

**Inputs**: The measure's specification and recorded runs.

**Outputs**: A level and a reason in each area, the computed number, and whether it passes.

**Application question**: What measure do you rely on, and what is it meant to measure?

**Problem ids**:
- [prob-role-left-out](#prob-role-left-out) (Role left out of the metric)
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)
- [prob-data-coverage-unchecked](#prob-data-coverage-unchecked) (Data coverage unchecked)
- [prob-perspectives-unrecorded](#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Metric ids**:
- [metric-measurement-quality](#metric-measurement-quality)

**Interface name**: MeasureRating

**Implementations**:
- [measurement-quality-scale](#measure-ratingmeasurement-quality-scale) (measurement-quality scale)
- [metric-fit](#measure-ratingmetric-fit) (metric-fit scale)
- [coverage-record](#measure-ratingcoverage-record) (Coverage record beside each rating)

**Selected**: [measurement-quality-scale](#measure-ratingmeasurement-quality-scale) (measurement-quality scale)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id**: [metric-measurement-quality](#metric-measurement-quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### rating-scales

<!-- esoi-base: name=ef23ed14 description=c3f04c64 purpose=f9ea827b approach=074cfbca out_of_scope=38f83387 measures_of_success=6684a629 milestones=c355b34b parameters=e76a8796 inputs=e72c389c outputs=69f193ee application_question=8c4e605d problem_ids=7876da2d ideal_ids=b7b0a040 metric_ids=24648696 interface_name=f7d36577 implementations=a8f07ade selected=a8f07ade parent_problem_ids=afa12281 authoritative_metric_id=24648696 -->

> Chosen now: [rating_scale.py form check and rating-quality](#rating-scalesdefined-levels-and-rating-quality) (it is the one selected).

**Name**: Rating scales

**Description**: A rating is one level of a scale whose every value is defined, with a reason; a scale is judged for whether its levels describe the quality, separate the decisions, and can be applied the same way by two raters.

**Purpose**: Make every rating a stated degree of how likely the rated thing fulfills its role, which a rater can see and a reader can dispute.

**Approach**: Write each scale with its construct, object, domain, the fewest levels that separate decisions, a phrase and meaning per level and per area; check its form in code and rate it on rating quality.

**Out of scope**: What the rated thing is worth; the scale only makes the judgement repeatable.

**Measures of success**: Scales passing rating quality before their ratings are shown; agreement between raters on the same items.

**Milestones**: 1. Every scale an ESOI user publishes passes rating quality before its ratings are shown to others (first: the Super Psychic Academy mentor scales).

**Parameters**: The scale text or CSV.

**Inputs**: The scale and the metric that uses it.

**Outputs**: Form problems from the check; a rating-quality rating.

**Application question**: What do you rate, and what must each level tell the person who reads it?

**Problem ids**:
- [prob-role-left-out](#prob-role-left-out) (Role left out of the metric)
- [prob-level-meaning-misfits](#prob-level-meaning-misfits) (Level meaning misfits)
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Metric ids**:
- [metric-rating-quality](#metric-rating-quality)

**Interface name**: rating_scale

**Implementations**:
- [defined-levels-and-rating-quality](#rating-scalesdefined-levels-and-rating-quality) (rating_scale.py form check and rating-quality)

**Selected**: [defined-levels-and-rating-quality](#rating-scalesdefined-levels-and-rating-quality) (rating_scale.py form check and rating-quality)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id**: [metric-rating-quality](#metric-rating-quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Knowledge, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### metric-application

<!-- esoi-base: name=cfc96886 description=65b02ce3 purpose=a371d563 approach=696c4129 out_of_scope=22c8dab6 measures_of_success=28763dd5 milestones=4bfb499e knowledge=0f7c234f parameters=8a940a79 inputs=ef893c78 outputs=c3df3d05 application_question=d4ab2462 problem_ids=079044e6 ideal_ids=de4adef8 metric_ids=6dbdeb0c interface_name=f7d36577 implementations=4855ff6c selected=4855ff6c parent_problem_ids=afa12281 authoritative_metric_id=6dbdeb0c -->

> Chosen now: [Scale adaptation in rating_scale.py](#metric-applicationscale-adaptation) (it is the one selected).

**Name**: Metric application

**Description**: A measure is reused by answering its Application Question: what one rating is of, whose meaning counts, for which audience, and each area's own meaning for every value; its values, weights and pass stay as they are, and a pass may only be tightened.

**Purpose**: Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.

**Approach**: An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words.

**Out of scope**: Changing the measure itself: a change every application needs is made in the measure.

**Measures of success**: Judgements defined in more than one intent without one applying the other (target none); applications leaving an area on the measure's own words (target none).

**Milestones**:
1. Specification quality, the Super Psychic Academy site language and the content-quality skill apply one measure (2026-12-15, provisional).
2. The link is named for what it is (an application) in code and specifications.

**Knowledge**: Joshua, 2026-12-15: every application of the metric specifies its own version of meaning for each rating value; interface and application question fields help with this. The skill's metric-refinement:metric-hierarchy: one metric serves many solutions through its parameters.

**Parameters**: The applied measure; object; owner; audience; each area's meaning per value; a tighter pass if wanted.

**Inputs**: The application text or CSV.

**Outputs**: A scale that rates on the measure's values with the application's meanings.

**Application question**: What will you rate, for whom, and what does each level mean for it?

**Problem ids**:
- [prob-judgement-defined-per-use](#prob-judgement-defined-per-use) (Judgement defined per use)
- [prob-level-meaning-misfits](#prob-level-meaning-misfits) (Level meaning misfits)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)
- [ideal-defined-once-applied-everywhere](#ideal-defined-once-applied-everywhere) (Defined once, applied everywhere)
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Metric ids**:
- [metric-metric-application](#metric-metric-application)

**Interface name**: rating_scale

**Implementations**:
- [scale-adaptation](#metric-applicationscale-adaptation) (Scale adaptation in rating_scale.py)

**Selected**: [scale-adaptation](#metric-applicationscale-adaptation) (Scale adaptation in rating_scale.py)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id**: [metric-metric-application](#metric-metric-application)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### content-representation

<!-- esoi-base: name=a1adecba description=abd9e2ca purpose=6079dc4c approach=b6f50c3f out_of_scope=bc0db6b3 measures_of_success=cc4f5550 milestones=f3ae9779 knowledge=5fa01a1d parameters=afb6054c inputs=017ab02a outputs=fbbae079 application_question=35343038 problem_ids=f197b156 ideal_ids=82776a0b metric_ids=69771a1a interface_name=f7d36577 implementations=ef727053 selected=92b3d9f1 parent_problem_ids=afa12281 authoritative_metric_id=69771a1a -->

> Chosen now: [One measure, medium as a parameter](#content-representationone-measure-medium-parameter) (it is the one selected).

**Name**: Content representation

**Description**: How likely a piece of content fulfills its role of conveying what its owner means to its audience, judged for precision, efficiency and clarity (the skill's principle 13).

**Purpose**: Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.

**Approach**: One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations.

**Out of scope**: Reach and results of the content, which each channel measures.

**Measures of success**: Applications of the measure passing their own ratings, and the owner's edits shrinking where it is applied (edit share).

**Milestones**:
1. Every application gives its own meaning per value.
2. A second medium (video or image) is rated, and its ratings show whether one measure serves it or it needs its own.

**Knowledge**: Joshua, 2026-12-15: content quality is the root, with writing quality and specification quality under it; the three areas do not depend on words. Also: a metric per content medium, or separate ones at the level of each problem, are both possible solutions, a strategic choice.

**Parameters**: Medium; owner; audience and the background they bring; each area's meaning per value.

**Inputs**: The content and its owner's stated purpose.

**Outputs**: A level and reason per area, the number, whether it passes.

**Application question**: What content do you make, for whom, and what must it convey?

**Problem ids**:
- [prob-judgement-defined-per-use](#prob-judgement-defined-per-use) (Judgement defined per use)

**Ideal ids**:
- [ideal-defined-once-applied-everywhere](#ideal-defined-once-applied-everywhere) (Defined once, applied everywhere)
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Metric ids**:
- [metric-content-representation](#metric-content-representation)

**Interface name**: rating_scale

**Implementations**:
- [one-measure-medium-parameter](#content-representationone-measure-medium-parameter) (One measure, medium as a parameter)
- [measure-per-medium](#content-representationmeasure-per-medium) (A measure per medium)
- [measure-per-problem](#content-representationmeasure-per-problem) (Separate measures per problem)

**Selected**: [one-measure-medium-parameter](#content-representationone-measure-medium-parameter) (One measure, medium as a parameter)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id**: [metric-content-representation](#metric-content-representation)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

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
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Metric ids**:
- [metric-likelihood-calibration](#metric-likelihood-calibration)

**Interface name**: LikelihoodCalibration

**Implementations**:
- [outcome-calibration](#likelihood-calibrationoutcome-calibration) (Calibration against recorded outcomes)
- [prior-and-update](#likelihood-calibrationprior-and-update) (Stated prior, updated on evidence)

**Selected**: [prior-and-update](#likelihood-calibrationprior-and-update) (Stated prior, updated on evidence)

**Parent problem ids**:
- [prob-one-run-decides-a-ranking](../../SPECS.md#prob-one-run-decides-a-ranking) (One measurement decides)

**Authoritative metric id**: [metric-likelihood-calibration](#metric-likelihood-calibration)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### contextual-knowledge

<!-- esoi-base: name=d6e7abe0 description=012d1c50 purpose=aa7c195b approach=e6464fb4 out_of_scope=1db87ea3 measures_of_success=a819c911 milestones=30bc208d knowledge=dfe8c8db parameters=53c795f9 inputs=d4a2a000 outputs=be2bea32 application_question=1fd9e232 problem_ids=af20471b ideal_ids=7260319a metric_ids=c633076f interface_name=e0f89587 implementations=da717c0c selected=da717c0c parent_problem_ids=97efeebd authoritative_metric_id=c633076f -->

> Chosen now: [A context column in knowledge.csv](#contextual-knowledgecontext-field) (it is the one selected).

**Name**: Contextual knowledge

**Description**: Every knowledge row can state the perspective (whose view) and the context (which population, conditions or time) in which its claim holds, as two separate fields, so conflicting rows are weighed by perspective and context and a claim is applied only where it holds.

**Purpose**: Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.

**Approach**: Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective.

**Out of scope**: Deciding which context is right; contexts are compared by the solution's metric.

**Measures of success**: Share of knowledge rows with a stated perspective and context; conflicts resolved by context rather than discarded.

**Milestones**:
1. The knowledge reader carries optional perspective and context columns (2026-12-15, met).
2. Conflicting knowledge rows are compared by context before source.

**Knowledge**:
- ESOI's specification structure carries Joshua's epistemology (objectivity relative and contextual; as much data as reasonably possible; quantitative comparison of alternatives; alternative perspectives) through the intent as context, knowledge and cascades, the solution and implementation split with one metric, and perspectives as implementations; three gaps were found and specified: knowledge context, data coverage, perspectives considered. *(assumption; person:Joshua, 2026-12-15: "Explain how my epistemology is applied to the ESOI spec structure", then "Specify all three" for the gaps.)* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-9 -->
- Knowledge specification fields are defined by the library, not the template; context is one of them. *(assumption; person:Joshua, 2026-12-15: "Keep it AI-defined")* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-10 -->
- Each knowledge item holds one perspective, a person's or a domain's; similar claims from distinct perspectives are separate items, each written from its own perspective. *(lesson; person:Joshua, 2026-12-15: "each knowledge item represents the perspective, so if there are multiple perspectives saying something similar they can be separate knowledge items written from the distinct perspective. Also in many cases it's a specific person but in other cases it may be a domain as with my dissertation and concept AI")* [perspective: Joshua, as ESOI's author] [context: the ESOI library, 2026-12-15] <!-- k-measurement-quality-11 -->

**Parameters**: The knowledge row and its context.

**Inputs**: A claim, its kind, its source.

**Outputs**: The row with its context.

**Application question**: From whose perspective, and in what context, does this hold?

**Problem ids**:
- [prob-knowledge-context-unstated](#prob-knowledge-context-unstated) (Knowledge without its context)
- [prob-perspectives-unrecorded](#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Ideal ids**:
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Metric ids**:
- [metric-contextual-knowledge](#metric-contextual-knowledge)

**Interface name**: knowledge

**Implementations**:
- [context-field](#contextual-knowledgecontext-field) (A context column in knowledge.csv)

**Selected**: [context-field](#contextual-knowledgecontext-field) (A context column in knowledge.csv)

**Parent problem ids**:
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

**Authoritative metric id**: [metric-contextual-knowledge](#metric-contextual-knowledge)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### measure-measurement-quality

<!-- esoi-base: name=4f5ab429 description=d98a4bdb purpose=105142d0 approach=256dd452 measures_of_success=8b5f3431 milestones=627dbffa limitations=5a6de4c1 application_question=679ae84d milestones_sentence=7def55cf -->

> No implementation is selected yet.

**Name**: Measurement quality

**Description**: Carries out metric-measurement-quality for measure-rating.

**Purpose**: Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-measurement-quality is recorded for every implementation of measure-rating.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-measurement-quality is carried out and its result recorded.

**Limitations**: A judgement of a specification; how a measure orders real implementations is owner representation's record (metric-owner-representation).

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

### measure-rating-quality

<!-- esoi-base: name=330de83a description=4344048e purpose=ed81a918 approach=256dd452 measures_of_success=55323522 milestones=627dbffa limitations=5827c11a application_question=679ae84d milestones_sentence=804a22f6 -->

> No implementation is selected yet.

**Name**: Rating quality

**Description**: Carries out metric-rating-quality for rating-scales.

**Purpose**: Ensures a rating scale's levels are degrees of the likelihood that the rated thing fulfills its role, separate the decisions its ratings feed, and lead two raters to the same level.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-rating-quality is recorded for every implementation of rating-scales.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-rating-quality is carried out and its result recorded.

**Limitations**: Rates the scale's text; rater agreement on real items is the stronger evidence when it exists.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

### measure-likelihood-calibration

<!-- esoi-base: name=49c580ed description=871f9bb0 purpose=225d3823 approach=256dd452 measures_of_success=eded7548 milestones=627dbffa limitations=e8950b9b application_question=679ae84d milestones_sentence=9f5d9aca -->

> No implementation is selected yet.

**Name**: Likelihood calibration

**Description**: Carries out metric-likelihood-calibration for likelihood-calibration.

**Purpose**: Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-likelihood-calibration is recorded for every implementation of likelihood-calibration.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-likelihood-calibration is carried out and its result recorded.

**Limitations**: Depends on an outcome definition that itself reflects the role; outcomes arrive late and few, so early readings rest on priors.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

### second-reading

<!-- esoi-base: name=9e5ebb1e description=e5276c96 purpose=465f5619 approach=c7c39083 out_of_scope=6d0981e3 measures_of_success=ced1b437 milestones=e7b9d380 limitations=42ad7fa4 knowledge=ec353d7d parameters=618c96b0 inputs=088cfbf8 outputs=1d20d608 application_question=c108f791 problem_ids=fea6f6de ideal_ids=6f674623 metric_ids=a97becb3 interface_name=5abd6891 implementations=189481a4 selected=189481a4 authoritative_metric_id=a97becb3 delegates_to=a8083038 -->

> Chosen now: [Weighted kappa with a bootstrap interval](#second-readingkappa-bootstrap) (it is the one selected).

**Name**: Second reading

**Description**: Shows how far a reading (a label, a grade, a verdict) repeats, by how often a second, independent reader gives the same one. Have a sample read again by a second person, or by a person where the first reader is a model, and report how often the two disagree.

**Purpose**: Shows how far a reading (a label, a grade, a verdict) repeats, by how often a second, independent reader gives the same one.

**Approach**: Have a sample read again by a second person, or by a person where the first reader is a model, and report how often the two disagree.

**Out of scope**: What the readings mean, which the metric that uses them decides; and sizing the sample, which Measurement policy does by sequential stopping.

**Measures of success**: Disagreement rates reported with an interval valid at every look, for every reading a selection rests on.

**Milestones**: 1. rating_scale.bootstrap_interval is a 90 percent interval; the method uses 95 percent, valid at every look.

**Limitations**: Two readers who share a blind spot agree on it.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] [context: the ESOI library, 2026-12-16] <!-- k-measurement-quality-12 -->

**Parameters**: The first reader and the second; and the sample, sized by sequential stopping.

**Inputs**: The readings to check.

**Outputs**: The disagreement rate with its interval, valid at every look when sequential stopping is used; the cases they disagreed on.

**Application question**: Who reads first, who reads second, and on what?

**Problem ids**:
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

**Metric ids**:
- [metric-second-reading](#metric-second-reading)

**Interface name**: SecondReading

**Implementations**:
- [kappa-bootstrap](#second-readingkappa-bootstrap) (Weighted kappa with a bootstrap interval)

**Selected**: [kappa-bootstrap](#second-readingkappa-bootstrap) (Weighted kappa with a bootstrap interval)

**Authoritative metric id**: [metric-second-reading](#metric-second-reading)

**Delegates to**:
- [when-metrics-are-run](../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

### outcome-observation

<!-- esoi-base: name=13e82387 description=087fc6b3 purpose=52526727 approach=c4b54f10 out_of_scope=464be17c measures_of_success=a35a6315 milestones=2c5b6c32 limitations=f07431fe knowledge=ec353d7d parameters=6b462366 inputs=b28be835 outputs=eb033416 application_question=e691eaf1 problem_ids=511123ad ideal_ids=fe66f66c metric_ids=3fe819ba implementations=d14c45b5 authoritative_metric_id=3fe819ba delegates_to=85355e49 -->

> No implementation is selected yet.

**Name**: Outcome observation

**Description**: Records what a person actually did with a result (kept it, edited it, undid it, asked again), as the real-use ground truth a measure is tested against. Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again.

**Purpose**: Records what a person actually did with a result (kept it, edited it, undid it, asked again), as the real-use ground truth a measure is tested against.

**Approach**: Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again.

**Out of scope**: Calibrating results against outcomes, which Likelihood calibration does; and which outcome classes count as the result having served the person, which the metric's pass rule says.

**Measures of success**: The share of results whose later actions are recorded within the metric's window.

**Milestones**: 1. A first implementation records outcomes beside the results of one metric, and likelihood calibration reads them.

**Limitations**: A person who keeps a poor result for lack of time looks like a kept one; an action outside what is recorded is not seen; the metric's pass rule says which outcome classes count as the result having served the person.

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
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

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

### measure-rating:measurement-quality-scale

<!-- esoi-base: solution_id=4cab97d8 name=e4cf33a8 description=7e051e18 advantages=ce9b6163 disadvantages=b7afcc87 artifacts=d91f4e56 uses_solution_ids=9b7c4222 -->

**Solution id**: [measure-rating](#measure-rating) (Measure rating)

**Name**: measurement-quality scale

**Description**: The named scale measurement-quality (validity 0.5, reliability 0.25, economy 0.25; five levels; pass and floor Sound), commit 1f5bdaa. Selected because: the only one with five defined levels in three areas.

**Advantages**: Same five values as content and specification ratings, so levels read alike everywhere.

**Disadvantages**: Not yet rated against itself; metric fit's recorded ratings are on another scale.

**Artifacts**:
- `esoi.named_scale('measurement-quality')`

**Uses solution ids**:
- [rating-scales](#rating-scales) (Rating scales)
- [second-reading](#second-reading) (Second reading)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### measure-rating:metric-fit

<!-- esoi-base: solution_id=4cab97d8 name=970a9934 description=c9dc18b0 advantages=b4511dde disadvantages=ba11a124 -->

**Solution id**: [measure-rating](#measure-rating) (Measure rating)

**Name**: metric-fit scale

**Description**: The existing four-level metric-fit scale for whole metrics, with recorded ratings.

**Advantages**: In use; ratings exist.

**Disadvantages**: Four levels on one question; not comparable with the five-level scales.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### rating-scales:defined-levels-and-rating-quality

<!-- esoi-base: solution_id=732bf004 name=c815756f description=c58050ea advantages=c610fe94 disadvantages=44bce998 artifacts=af091c08 uses_solution_ids=0bbe7c96 -->

**Solution id**: [rating-scales](#rating-scales) (Rating scales)

**Name**: rating_scale.py form check and rating-quality

**Description**: The parser refuses undefined parts; problem() reports a missing area meaning; rating-quality applies measurement-quality to a scale; esoi.rate_scale records a rating. Selected because: the only implementation.

**Advantages**: Form is checked free; judgement is on defined levels.

**Disadvantages**: A writer rating its own scale is lenient.

**Artifacts**:
- `esoi.rate_scale(scale, ratings)`

**Uses solution ids**:
- [metric-application](#metric-application) (Metric application)
- [second-reading](#second-reading) (Second reading)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### metric-application:scale-adaptation

<!-- esoi-base: solution_id=18e3400a name=ebdedc1a description=09f7773e advantages=46894280 disadvantages=ba1921ba -->

**Solution id**: [metric-application](#metric-application) (Metric application)

**Name**: Scale adaptation in rating_scale.py

**Description**: A scale text or CSV that starts with a named measure (`writing-quality; ...`, or a `builds on` row) replaces that measure's parts; values fixed, pass only raised; commits 82da7c1, 66e9d3f. Selected because: the only implementation.

**Advantages**: One mechanism for every application; equality tests keep specification quality unchanged.

**Disadvantages**: The code calls the link builds_on, a word for inheritance, not application; to rename once this intent's solutions are settled.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### content-representation:one-measure-medium-parameter

<!-- esoi-base: solution_id=130eea87 name=cd72901c description=201c12e7 advantages=2de6dc5e disadvantages=a7b3f0bf -->

**Solution id**: [content-representation](#content-representation) (Content representation)

**Name**: One measure, medium as a parameter

**Description**: content-quality is the measure; writing-quality is its application for words, shared by its own applications (specification quality, site language, public pieces). Selected because: the simplest that serves every current use (principle 12); only words are rated today.

**Advantages**: One set of meanings to refine; a new medium needs only an application.

**Disadvantages**: If what makes a video good differs in kind from words, its application will strain the three areas.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### content-representation:measure-per-medium

<!-- esoi-base: solution_id=130eea87 name=8110c949 description=0540bf5b advantages=c6982224 disadvantages=4990abcf -->

**Solution id**: [content-representation](#content-representation) (Content representation)

**Name**: A measure per medium

**Description**: A sub-intent with one solution per medium (writing, video, image), each with its own measure and areas.

**Advantages**: Each medium's definition of best in its own terms.

**Disadvantages**: More structure before a second medium is rated; meanings drift apart.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### content-representation:measure-per-problem

<!-- esoi-base: solution_id=130eea87 name=d93ce5e0 description=5a5feb99 advantages=d6a02db0 disadvantages=3b0c087f -->

**Solution id**: [content-representation](#content-representation) (Content representation)

**Name**: Separate measures per problem

**Description**: No shared content measure: each problem that needs content judged (specifications lose intent, a site loses a skeptical visitor) gets its own measure beside the others.

**Advantages**: Each measure fits its problem exactly.

**Disadvantages**: The judgement is defined per use, the problem this intent exists to solve.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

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

### measure-rating:coverage-record

<!-- esoi-base: solution_id=4cab97d8 name=f31fd14f description=fa2b56b1 advantages=3f1acf72 disadvantages=0ab7b5ed -->

**Solution id**: [measure-rating](#measure-rating) (Measure rating)

**Name**: Coverage record beside each rating

**Description**: With each measure rating, a short record: reachable data listed with the share used, and perspectives considered and named as missing. Not yet built.

**Advantages**: Makes the first two epistemological values checkable for any measure.

**Disadvantages**: Listing what is reachable is itself a judgement; the record can be gamed by listing little.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### contextual-knowledge:context-field

<!-- esoi-base: solution_id=0e0a0a4e name=97190db0 description=36eb7eab advantages=63ff8daf disadvantages=69365624 -->

**Solution id**: [contextual-knowledge](#contextual-knowledge) (Contextual knowledge)

**Name**: A context column in knowledge.csv

**Description**: `perspective` and `context` columns read by the knowledge reader and shown in generated pages. Built (2026-12-15): the reader, the SPECS.md bullets, `esoi knowledge add --perspective/--context` and the library's knowledge template carry it; a row without it stays valid, with no finding yet. Selected because: the only implementation.

**Advantages**: One field, read everywhere knowledge is read.

**Disadvantages**: Adds a field to every knowledge row; old rows start without it.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### second-reading:kappa-bootstrap

<!-- esoi-base: solution_id=e3b121c9 name=0e905750 description=f5ce650d advantages=f12ce284 disadvantages=fef8e087 artifacts=c286996d -->

**Solution id**: [second-reading](#second-reading) (Second reading)

**Name**: Weighted kappa with a bootstrap interval

**Description**: weighted_kappa measures agreement between two raters' levels on a scale, and bootstrap_interval gives a 90 percent bootstrap interval of it with a fixed seed, so it is the same every time.

**Advantages**: The same agreement and interval every time it is computed, with no model called.

**Disadvantages**: The interval is 90 percent and not valid at every look, where the method uses 95 percent valid at every look; it reads agreement between levels of a scale, not the rate at which two readers' verdicts differ.

**Artifacts**:
- [implementations/python/esoi/optimization/leaderboard/second_reading/interface.py::KappaBootstrap](../../leaderboard/second_reading/interface.py)
- [implementations/python/esoi/optimization/leaderboard/rating_scale.py::bootstrap_interval](../../leaderboard/rating_scale.py)
- [implementations/python/esoi/optimization/leaderboard/rating_scale.py::weighted_kappa](../../leaderboard/rating_scale.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### outcome-observation:linked-actions

<!-- esoi-base: solution_id=60f0b309 name=e65cb94c description=1f8d7625 advantages=58e82988 disadvantages=d6cbc12a -->

**Solution id**: [outcome-observation](#outcome-observation) (Outcome observation)

**Name**: Later actions linked to each result

**Description**: Not yet built. Each result is linked to the person's next actions on it within the metric's window and classified as kept, edited, undone or asked again; the outcomes feed likelihood calibration.

**Advantages**: Real use is recorded as it happens, so a measure is tested against what people did and not against a judgement.

**Disadvantages**: It needs the privacy terms under which a person's actions may be linked, and an action outside what is recorded is not seen.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-measurement-quality

<!-- esoi-base: record=1cc3cdd7 cascading_conditionals=275d6f14 solution_ids=4cab97d8 measuring_solution_ids=2b88aaea parent_metric_ids=2d3a7ac8 -->

**Record**: Per measure: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)

**Measuring solution ids**:
- [measure-measurement-quality](#measure-measurement-quality) (Measurement quality)

**Parent metric ids**:
- [metric-owner-representation](../SPECS.md#metric-owner-representation)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Parameters, Command, Run policy ids.

### metric-rating-quality

<!-- esoi-base: record=6fb083fa cascading_conditionals=bbb72a52 solution_ids=732bf004 measuring_solution_ids=2e3a8cb2 parent_metric_ids=15b06dda -->

**Record**: Per scale: a level and reason for validity, reliability and economy on the rating-quality scale (an application of measurement-quality); the number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=rating-quality | tier=1 | by=either]
- review [kind=idea | scale=rating-quality | tier=2 | by=either]
- agreement [real=yes | sample=sample:1 | gate=all-pass | tier=3 | by=either]

**Solution ids**:
- [rating-scales](#rating-scales) (Rating scales)

**Measuring solution ids**:
- [measure-rating-quality](#measure-rating-quality) (Rating quality)

**Parent metric ids**:
- [metric-measurement-quality](#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Parameters, Command, Run policy ids.

### metric-likelihood-calibration

<!-- esoi-base: record=3b8c0bcf cascading_conditionals=a7cc3f8a solution_ids=85355e49 measuring_solution_ids=f918669e parent_metric_ids=15b06dda -->

**Record**: Per metric: Brier score and calibration error of its results against recorded outcomes, interval coverage, and the share of results reported with an interval; before outcomes exist, whether every level states its probability and basis.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- outcomes [real=yes | sample=full | tier=final | by=either]

**Solution ids**:
- [likelihood-calibration](#likelihood-calibration) (Likelihood calibration)

**Measuring solution ids**:
- [measure-likelihood-calibration](#measure-likelihood-calibration) (Likelihood calibration)

**Parent metric ids**:
- [metric-measurement-quality](#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Parameters, Command, Run policy ids.

### metric-content-representation

<!-- esoi-base: record=8ab2bb6f cascading_conditionals=275d6f14 solution_ids=130eea87 measuring_solution_ids=2b88aaea parameters=9df1b2de parent_metric_ids=2d3a7ac8 -->

**Record**: Per application of the content-quality measure: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]

**Solution ids**:
- [content-representation](#content-representation) (Content representation)

**Measuring solution ids**:
- [measure-measurement-quality](#measure-measurement-quality) (Measurement quality)

**Parameters**: object: the content-quality measure and its applications (writing-quality, specification-quality, site language)

**Parent metric ids**:
- [metric-owner-representation](../SPECS.md#metric-owner-representation)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.

### metric-contextual-knowledge

<!-- esoi-base: record=d719a782 cascading_conditionals=275d6f14 solution_ids=0e0a0a4e measuring_solution_ids=2b88aaea parameters=671b4045 parent_metric_ids=2d3a7ac8 -->

**Record**: Per intent: a level and reason for validity, reliability and economy on the measurement-quality scale for how well its knowledge rows' perspective and context let conflicting rows be weighed; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]

**Solution ids**:
- [contextual-knowledge](#contextual-knowledge) (Contextual knowledge)

**Measuring solution ids**:
- [measure-measurement-quality](#measure-measurement-quality) (Measurement quality)

**Parameters**: object: the knowledge rows of an intent, through their perspective and context fields

**Parent metric ids**:
- [metric-owner-representation](../SPECS.md#metric-owner-representation)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.

### metric-metric-application

<!-- esoi-base: record=834e00ad cascading_conditionals=bbb72a52 solution_ids=18e3400a measuring_solution_ids=2e3a8cb2 parameters=9ce9d13e parent_metric_ids=15b06dda -->

**Record**: Per application: a level and reason for validity, reliability and economy on the rating-quality scale; the number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=rating-quality | tier=1 | by=either]
- review [kind=idea | scale=rating-quality | tier=2 | by=either]
- agreement [real=yes | sample=sample:1 | gate=all-pass | tier=3 | by=either]

**Solution ids**:
- [metric-application](#metric-application) (Metric application)

**Measuring solution ids**:
- [measure-rating-quality](#measure-rating-quality) (Rating quality)

**Parameters**: object: one application of a measure (its scale text or CSV with the meanings it gives each level)

**Parent metric ids**:
- [metric-measurement-quality](#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.

### metric-second-reading

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=e3b121c9 measuring_solution_ids=2b88aaea parameters=b1436dd1 parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [second-reading](#second-reading) (Second reading)

**Measuring solution ids**:
- [measure-measurement-quality](#measure-measurement-quality) (Measurement quality)

**Parameters**: object: the Second reading method as specified

**Parent metric ids**:
- [metric-measurement-quality](#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.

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
- [measure-measurement-quality](#measure-measurement-quality) (Measurement quality)

**Parameters**: object: the Outcome observation method as specified

**Parent metric ids**:
- [metric-measurement-quality](#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
