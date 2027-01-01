# Specifications of measurement-quality

**Measurement Quality**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Measuring Solutions](../../SPECS.md#measuring)

**Sub-intents**:
- [likelihood_calibration](likelihood_calibration/SPECS.md#likelihood_calibration) (Calibrated Likelihood)

## Intent

### measurement-quality

<!-- esoi-base: name=e5b784ed vision_statement=885e25cf opportunities=f67bb484 owner=e6545957 background=db6c9c9c solution_coherence=d43d0619 implements=a6517f66 description=505de1ed -->

**Name:** Measurement Quality

**Vision statement [human]:** All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.

**Opportunities:** A measure of one role (does this writing convey what its owner means?) could serve every intent where content plays that role, so a refinement made for one reaches the rest; a person could judge their own practice records with the same defined levels an AI uses.

**Owner [human]:** Joshua Mathias

**Background [human]:** From Joshua's dissertation proposal, researcher positionality (2026): "My personal epistemological values directly influenced the study's methods. These values were influenced by my life experience and define how I evaluate objective truth (I consider objectivity to be relative and contextual). My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives. The greatest transformation of my life resulted in these values, when I realized I had dedicated my life towards a mistaken, biased spiritual belief. When this realization hit, I turned to my experience with machine learning experiments, which taught me the value of statistical comparisons to make decisions. I found myself dissatisfied with bias in scientific research and existing methods for evaluating theories and paradigms." The same proposal names his bias and mitigates it through method: experience "enables effective qualitative coding through subjective understanding and comparison, but experience also introduces bias", offset by quantitative ranking across cases and by letting participants propose what is counted.

**Solution coherence:** Rate a measure's specification holds every measure to the vision and is the intent's authoritative metric, and it makes its result a probability in the statistical sense, with its uncertainty, through the sub-intent Calibrated Likelihood. Define rating scales gives a rater levels that each state a degree of that likelihood the rater can check. It checks that two raters reach the same level through Compare second readings, and the rating of a measure is also put to a second reading, to count how far that rating repeats. Define rating scales lets one measure serve every intent where a solution plays the same role, by calling Apply a measure across intents, each application saying what each level means for its own role and ideals. Measure content representation is the first measure built this way. Whether a measure splits is decided only when a role shows a different definition of best. Set measure priorities from ideals decides how strongly each of a solution's measures counts and how certain each stage of its cascade must be, from the evidence standard set by Settle what counts as evidence and the owner's four values. Weigh metric parts turns what Set measure priorities from ideals decides into the weights, level meanings and pass bars of metrics. Hold knowledge in context stores each knowledge row together with the perspective and context in which it holds.

**Implements:** [metric-refinement:metric-hierarchy](../SPECS.md#metric-refinementmetric-hierarchy) (Metrics as Solutions in a Hierarchy of Their Own)

**Description:** The root intent for metrics: each metric is a solution here, separate from the intent of the solution it serves, refined until its result reflects how likely that solution fulfills its role toward its intent's ideals, and reused through its parameters.

> Not filled in (add a line such as `**Solution diagram:** text` to fill one): Solution diagram, Definitions, Advantages, Disadvantages, Artifacts, Uses solution ids.

## Problems

### prob-role-left-out

<!-- esoi-base: name=b35fca72 description=453e5243 who_has_it=fae54426 significance=60e24e86 impediment=8a2e3abd workarounds=125a600f solution_ids=c5e43d50 ideal_ids=b0f22626 parent_problem_ids=afa12281 -->

**Name:** Role left out of the metric

**Description:** A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.

**Who has it:** Intent owners relying on automatic selection, and every solution that depends on the one measured.

**Significance:** Selection optimizes the count instead of the intent, and nobody sees the drift because the number keeps improving.

**Impediment:** A solution's role and its ideals are written in words; turning them into something measurable tempts a stand-in.

**Workarounds:** Metric fit asks whether a metric covers its solution's purpose; owner representation compares a metric's order with the owner's.

**Solution ids:**
- [measure-rating](measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)
- [rating-scales](rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [measurement-philosophy](measurement_philosophy/SPECS.md#measurement-philosophy) (Set measure priorities from ideals)

**Ideal ids:**
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent ideal ids.

### prob-judgement-defined-per-use

<!-- esoi-base: name=4b24d9b8 description=8af2dbe8 who_has_it=7828336c significance=73c1f2c9 impediment=89f8eead workarounds=1bafeee0 solution_ids=b3fb4cfe ideal_ids=82776a0b parent_problem_ids=afa12281 -->

**Name:** Judgement defined per use

**Description:** Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.

**Who has it:** Intent owners and the AIs that rate for them; readers comparing ratings across projects.

**Significance:** Ratings cannot be compared across intents, and every correction an owner makes is learned once instead of everywhere.

**Impediment:** Each use needs the judgement in its own terms, so copying a metric unchanged misdescribes it and writing a new one loses what the first learned.

**Workarounds:** Specification quality exists for specifications; the Super Psychic Academy site, the content-quality skill (piece fit, 0 to 2 per check) and others wrote their own (2026-12-15).

**Solution ids:**
- [metric-application](metric_application/SPECS.md#metric-application) (Apply a measure across intents)
- [content-representation](content_representation/SPECS.md#content-representation) (Measure content representation)

**Ideal ids:**
- [ideal-defined-once-applied-everywhere](#ideal-defined-once-applied-everywhere) (Defined once, applied everywhere)
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent ideal ids.

### prob-level-meaning-misfits

<!-- esoi-base: name=ad1dfb5f description=23b1eaea who_has_it=11255d63 significance=3a763521 impediment=154230c3 workarounds=2de8f924 solution_ids=c22a2ee6 ideal_ids=286fdb9d parent_problem_ids=afa12281 -->

**Name:** Level meaning misfits

**Description:** A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.

**Who has it:** Raters, human or AI, and the owner reading their ratings.

**Significance:** Two raters of the same thing reach different levels, and a level cannot be disputed against what it says.

**Impediment:** A shared meaning must stay comparable across uses while saying something checkable in each.

**Workarounds:** Each area of a scale describes every value in its own terms (rating_scale standard, 2026-12-12).

**Solution ids:**
- [metric-application](metric_application/SPECS.md#metric-application) (Apply a measure across intents)
- [rating-scales](rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [weighing-metric-parts](../../../../measurement_harness/weighing/SPECS.md#weighing-metric-parts) (Weigh metric parts)

**Ideal ids:**
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent ideal ids.

### prob-measure-quality-unjudged

<!-- esoi-base: name=66797670 description=fa2464a8 who_has_it=c8806e83 significance=6e86c2a0 impediment=d6178903 constraints=f1760947 workarounds=14f60f81 solution_ids=817d94b2 ideal_ids=b7b0a040 parent_problem_ids=afa12281 -->

**Name:** Measures not judged as measures

**Description:** A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.

**Who has it:** Intent owners who rely on automatic selection.

**Significance:** A measure of the wrong thing, or one that does not repeat, selects wrongly with full confidence.

**Impediment:** Judging a measure needs its own defined levels, and the judgement must stop somewhere.

**Constraints:** Judging a measure needs levels defined for its own role. The judging must end at a check that needs no further rater, such as scale form checked in code.

**Workarounds:** Metric fit rates whole metrics, on four levels where measurement quality has five; scale form is checked in code.

**Solution ids:**
- [measure-rating](measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)
- [rating-scales](rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [second-reading](second_reading/SPECS.md#second-reading) (Compare second readings)

**Ideal ids:**
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-knowledge-context-unstated

<!-- esoi-base: name=1338aa43 description=fa5abfaf who_has_it=cd3cb212 significance=fc694c4e impediment=be034d3d workarounds=7a6f76c8 solution_ids=0e0a0a4e ideal_ids=7260319a parent_problem_ids=97efeebd -->

**Name:** Knowledge without its context

**Description:** A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.

**Who has it:** Anyone weighing knowledge for a solution, human or AI.

**Significance:** Objectivity is relative and contextual; knowledge stripped of its context is treated as universal and misapplied.

**Impediment:** Context is rarely written down where a claim is first recorded, and stating it for every row costs attention.

**Workarounds:** The source field sometimes implies the context (a person's words, a study's population).

**Solution ids:**
- [contextual-knowledge](contextual_knowledge/SPECS.md#contextual-knowledge) (Hold knowledge in context)

**Ideal ids:**
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Parent problem ids:**
- [prob-measurements-untrusted](../../../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent ideal ids.

### prob-data-coverage-unchecked

<!-- esoi-base: name=24e8104e description=223e81dc who_has_it=d13bafcd significance=382a4047 impediment=63f12a4f workarounds=49126bb8 solution_ids=d2404943 ideal_ids=7260319a parent_problem_ids=afa12281 -->

**Name:** Data coverage unchecked

**Description:** Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.

**Who has it:** Intent owners and raters relying on a measure's result.

**Significance:** A judgement on a convenient slice can reverse when the rest of the data is counted, and no one can tell how much was left out.

**Impediment:** What is reachable is open-ended; coverage needs a stated list of reachable sources before it can be a share.

**Workarounds:** The research standard asks for public evidence before own runs; metrics ask for cases that mix the kinds that occur.

**Solution ids:**
- [measure-rating](measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)
- [epistemology](epistemology/SPECS.md#epistemology) (Settle what counts as evidence)

**Ideal ids:**
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent ideal ids.

### prob-perspectives-unrecorded

<!-- esoi-base: name=f5fa30fc description=cb16a8ac who_has_it=a01a5f25 significance=cf6d6d60 impediment=cef41b0f workarounds=ef561887 solution_ids=41b5f0a1 ideal_ids=7260319a parent_problem_ids=afa12281 -->

**Name:** Perspectives unrecorded

**Description:** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.

**Who has it:** Intent owners, and the people whose perspective a solution affects but who were never considered.

**Significance:** An unexamined position becomes the measure's hidden bias; the owner's positionality is stated but never checked against others.

**Impediment:** Perspectives that were never considered are invisible by definition; naming them takes deliberate search.

**Workarounds:** Alternative exploration in the optimization intent; blind raters; principle 7.

**Solution ids:**
- [measure-rating](measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)
- [contextual-knowledge](contextual_knowledge/SPECS.md#contextual-knowledge) (Hold knowledge in context)
- [epistemology](epistemology/SPECS.md#epistemology) (Settle what counts as evidence)
- [measure-perspective-coverage](../../SPECS.md#measure-perspective-coverage) (Measure perspective coverage)
- [measure-diverse-perspectives](../../SPECS.md#measure-diverse-perspectives) (Measure diverse perspectives)
- [measure-comprehensive-perspectives](../../SPECS.md#measure-comprehensive-perspectives) (Measure comprehensive perspectives)

**Ideal ids:**
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Constraints, Parent ideal ids.

### prob-evidence-standard-decided-by-no-one

<!-- esoi-base: name=49d74142 description=7d0da161 who_has_it=6b4df39b significance=fc0a4934 impediment=4549d946 constraints=cb0785c5 workarounds=0fa52019 solution_ids=0d2d5972 ideal_ids=7260319a parent_problem_ids=97efeebd -->

**Name:** Evidence standard left unsettled

**Description:** How much data is enough, how sure a comparison must be, whose views count and what context a result holds in are settled separately for each measure, or left unsettled, instead of following from how the owner judges what is true.

**Who has it:** Intent owners who rely on measured results to decide, and everyone comparing the results of different measures.

**Significance:** Two measures of the same intent disagree on whether the same evidence is enough, for reasons nobody chose, and a decision whose error is costly is held to the same bar as a cheap one, or the reverse.

**Impediment:** How the owner judges what is true lives in prose, which no measure can apply, and the cost of a wrong decision is rarely written down.

**Constraints:** The standard must be decided from the intent and not asked of a person each time, and an owner's own standard for a decision must be able to replace the decided one.

**Workarounds:** Each measure states its own number of cases and level of confidence; one common level of confidence for every decision; a principles page saying where each of the owner's values applies.

**Solution ids:**
- [epistemology](epistemology/SPECS.md#epistemology) (Settle what counts as evidence)

**Ideal ids:**
- [ideal-whole-evidence](#ideal-whole-evidence) (Whole evidence in context)

**Parent problem ids:**
- [prob-measurements-untrusted](../../../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-priorities-invented-per-metric

<!-- esoi-base: name=40ed567a description=5eaf3f44 who_has_it=d49b36e7 significance=8fb2c15a impediment=f0cb4fde constraints=2c674517 workarounds=026f1e1a solution_ids=01b08cf1 ideal_ids=b0f22626 parent_problem_ids=afa12281 -->

**Name:** Measure priorities invented

**Description:** How much each part of a solution's measures counts, and how sure each check must be before a costlier one is run, are set without the reasons the solution's ideals would give.

**Who has it:** Intent owners who rely on a measure's one number, and the people who depend on the solution it measures.

**Significance:** The one number moves with figures nobody can justify, so an implementation can win on an invented weight, and a threshold set too low passes what the ideals would refuse while one set too high pays for checks that were not needed.

**Impediment:** A solution's ideals and measures of success are written in words, and turning words into numbers invites a guess that then looks like a decision.

**Constraints:** Every priority keeps its reason in the solution's own ideals, and a solution whose ideals are too thin to decide says so in its output instead of guessing.

**Workarounds:** The owner states weights once for each metric; equal weights; one fixed pass threshold for every check.

**Solution ids:**
- [measurement-philosophy](measurement_philosophy/SPECS.md#measurement-philosophy) (Set measure priorities from ideals)
- [weighing-metric-parts](../../../../measurement_harness/weighing/SPECS.md#weighing-metric-parts) (Weigh metric parts)

**Ideal ids:**
- [ideal-role-reflected](#ideal-role-reflected) (Role reflected)

**Parent problem ids:**
- [prob-metric-measures-a-stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-role-reflected

<!-- esoi-base: name=dfe09da1 principle=a0a89b7a state_description=d263eb05 hints_of_measurement=3eb6f8a8 problem_ids=3f2dfebd solution_ids=884b4f50 parent_ideal_ids=a7e324b5 -->

**Name:** Role reflected

**Principle:** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.

**State description:** An owner reading a metric's result knows how likely the solution is to do what the intent needs of it, for every ideal it serves, and acts on it without wondering what else it measures. A higher result never hides a lower chance, so no result needs a second look before it is believed.

**Hints of measurement:** Validity on the measurement-quality scale; how often a metric's order matches the owner's direct judgement (owner representation).

**Problem ids:**
- [prob-role-left-out](#prob-role-left-out) (Role left out of the metric)
- [prob-judgement-defined-per-use](#prob-judgement-defined-per-use) (Judgement defined per use)
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)
- [prob-result-not-a-likelihood](likelihood_calibration/SPECS.md#prob-result-not-a-likelihood) (Results that are not likelihoods)
- [prob-priorities-invented-per-metric](#prob-priorities-invented-per-metric) (Measure priorities invented)

**Solution ids:**
- [measure-rating](measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)
- [rating-scales](rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [metric-application](metric_application/SPECS.md#metric-application) (Apply a measure across intents)
- [content-representation](content_representation/SPECS.md#content-representation) (Measure content representation)
- [likelihood-calibration](likelihood_calibration/SPECS.md#likelihood-calibration) (Calibrate likelihoods)
- [outcome-observation](likelihood_calibration/SPECS.md#outcome-observation) (Observe outcomes of results)
- [measurement-philosophy](measurement_philosophy/SPECS.md#measurement-philosophy) (Set measure priorities from ideals)
- [weighing-metric-parts](../../../../measurement_harness/weighing/SPECS.md#weighing-metric-parts) (Weigh metric parts)

**Parent ideal ids:**
- [ideal-faithful-measurement](../../../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

### ideal-defined-once-applied-everywhere

<!-- esoi-base: name=94d3b885 principle=88e8f04c state_description=504956eb hints_of_measurement=d2847089 problem_ids=f197b156 solution_ids=b3fb4cfe parent_ideal_ids=a7e324b5 -->

**Name:** Defined once, applied everywhere

**Principle:** A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.

**State description:** An intent needing a rating finds the measure that makes that judgement, answers its Application Question, and its ratings are comparable with every other application's.

**Hints of measurement:** Measures that make the same judgement in two intents without one applying the other: none.

**Problem ids:**
- [prob-judgement-defined-per-use](#prob-judgement-defined-per-use) (Judgement defined per use)

**Solution ids:**
- [metric-application](metric_application/SPECS.md#metric-application) (Apply a measure across intents)
- [content-representation](content_representation/SPECS.md#content-representation) (Measure content representation)

**Parent ideal ids:**
- [ideal-faithful-measurement](../../../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

### ideal-checkable-levels

<!-- esoi-base: name=557d22be principle=91b93df0 state_description=974546d1 hints_of_measurement=9aec1d2f problem_ids=cab387bb solution_ids=0bdea79e parent_ideal_ids=bb0687e8 -->

**Name:** Checkable levels

**Principle:** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.

**State description:** An owner who disputes a rating finds the answer in the words of its level and settles it there, without arguing over what the level meant. When two raters differ, the difference points to the one level to rewrite.

**Hints of measurement:** Agreement between raters on the same items; levels a rater asks about.

**Problem ids:**
- [prob-level-meaning-misfits](#prob-level-meaning-misfits) (Level meaning misfits)
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)

**Solution ids:**
- [rating-scales](rating_scales/SPECS.md#rating-scales) (Define rating scales)
- [measure-rating](measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)
- [metric-application](metric_application/SPECS.md#metric-application) (Apply a measure across intents)
- [second-reading](second_reading/SPECS.md#second-reading) (Compare second readings)
- [weighing-metric-parts](../../../../measurement_harness/weighing/SPECS.md#weighing-metric-parts) (Weigh metric parts)

**Parent ideal ids:**
- [ideal-trustworthy-evidence](../../../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

### ideal-whole-evidence

<!-- esoi-base: name=657216a4 principle=4c3cecf3 state_description=83605c9c hints_of_measurement=c21c29b5 problem_ids=b2117b1c solution_ids=41b5f0a1 parent_ideal_ids=bb0687e8 -->

**Name:** Whole evidence in context

**Principle:** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.

**State description:** For any result or knowledge row, a reader sees what share of the reachable data it used, which perspectives were considered and which were missing, and the context each claim holds in.

**Hints of measurement:** Data coverage share per measure; perspectives considered vs. named as missing; share of knowledge rows with a stated context.

**Problem ids:**
- [prob-knowledge-context-unstated](#prob-knowledge-context-unstated) (Knowledge without its context)
- [prob-data-coverage-unchecked](#prob-data-coverage-unchecked) (Data coverage unchecked)
- [prob-perspectives-unrecorded](#prob-perspectives-unrecorded) (Perspectives unrecorded)
- [prob-evidence-standard-decided-by-no-one](#prob-evidence-standard-decided-by-no-one) (Evidence standard left unsettled)

**Solution ids:**
- [measure-rating](measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)
- [contextual-knowledge](contextual_knowledge/SPECS.md#contextual-knowledge) (Hold knowledge in context)
- [epistemology](epistemology/SPECS.md#epistemology) (Settle what counts as evidence)
- [measure-perspective-coverage](../../SPECS.md#measure-perspective-coverage) (Measure perspective coverage)
- [measure-diverse-perspectives](../../SPECS.md#measure-diverse-perspectives) (Measure diverse perspectives)
- [measure-comprehensive-perspectives](../../SPECS.md#measure-comprehensive-perspectives) (Measure comprehensive perspectives)

**Parent ideal ids:**
- [ideal-trustworthy-evidence](../../../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
