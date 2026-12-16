# Specifications of measurement-quality

**Measurement quality**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Intent

### measurement-quality

<!-- esoi-base: name=4f5ab429 vision_statement=ed9dea66 implements=a6517f66 opportunities=3df9d654 description=ec149bfd solution_coherence=2d371be2 -->

**Name**: Measurement quality

**Vision statement**: Every metric, in any intent, selects what its owner would select, at the least cost, and a judgement measured well once serves every intent that needs one like it.

**Implements**: [metric-refinement:metric-hierarchy](../SPECS.md#metric-refinementmetric-hierarchy) (Metrics as solutions in a hierarchy of their own)

**Opportunities**: A rating defined once (does this writing say what its owner means?) could serve specifications, websites, posts and grant drafts, and each refinement made for one would reach the rest; a person could judge their own practice records with the same defined levels an AI uses.

**Description**: The root intent for metrics: each metric is a solution here, separate from the intent of the solution it serves, compared and refined like any solution, and reused through its parameters.

**Solution coherence**: Draft (2026-12-15), for Joshua: Measure rating judges any measure for validity, reliability and economy, and is the intent's authoritative metric. Rating scales and Metric application are the two ways a measure is made reusable: a scale whose every level is defined, and an application that answers the measure's parameters with its own meaning per value. Content representation is the first measure built on them. Which measures split into separate solutions (per medium, per problem) is decided here only when a problem shows a different definition of best.

> Not filled in (add a line such as `**Advantages**: text` to fill one): Advantages, Disadvantages, Artifacts, Uses solution ids, Solution diagram.

## Problems

### prob-judgement-defined-per-use

<!-- esoi-base: name=4b24d9b8 description=5ffb3794 who_has_it=7828336c significance=73c1f2c9 impediment=89f8eead workarounds=1bafeee0 solution_ids=b3fb4cfe ideal_ids=72b38aa4 parent_problem_ids=afa12281 -->

**Name**: Judgement defined per use

**Description**: Each intent writes its own metric for a judgement another intent has already defined, so the same judgement has levels that mean different things in each place, and a refinement made in one never reaches the others.

**Who has it**: Intent owners and the AIs that rate for them; readers comparing ratings across projects.

**Significance**: Ratings cannot be compared across intents, and every correction an owner makes is learned once instead of everywhere.

**Impediment**: Each use needs the judgement in its own terms, so copying a metric unchanged misdescribes it and writing a new one loses what the first learned.

**Workarounds**: Specification quality exists for specifications; the Super Psychic Academy site, the content-quality skill (piece fit, 0 to 2 per check) and others wrote their own (2026-12-15).

**Solution ids**:
- [metric-application](#metric-application) (Metric application)
- [content-representation](#content-representation) (Content representation)

**Ideal ids**:
- [ideal-defined-once-applied-everywhere](#ideal-defined-once-applied-everywhere) (Defined once, applied everywhere)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-level-meaning-misfits

<!-- esoi-base: name=ad1dfb5f description=3ef61666 who_has_it=11255d63 significance=3a763521 impediment=154230c3 workarounds=2de8f924 solution_ids=eff1cff5 ideal_ids=286fdb9d parent_problem_ids=afa12281 -->

**Name**: Level meaning misfits

**Description**: A level written for one kind of thing is applied to another, so it describes the wrong thing and raters guess what it means there.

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

<!-- esoi-base: name=66797670 description=10b22fc4 who_has_it=c8806e83 significance=6e86c2a0 impediment=d6178903 workarounds=de4e5e12 solution_ids=a023f736 ideal_ids=286fdb9d parent_problem_ids=afa12281 -->

**Name**: Measures not judged as measures

**Description**: A metric or scale is used without anyone judging whether it measures what it is meant to, whether its results repeat, and whether its cost buys a distinction a decision needs.

**Who has it**: Intent owners who rely on automatic selection.

**Significance**: A measure of the wrong thing, or one that does not repeat, selects wrongly with full confidence.

**Impediment**: Judging a measure needs its own defined levels, and the judgement must stop somewhere.

**Workarounds**: Metric fit rates whole metrics on four levels; scale form is checked in code.

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)
- [rating-scales](#rating-scales) (Rating scales)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-defined-once-applied-everywhere

<!-- esoi-base: name=94d3b885 principle=545a9c6f state_description=504956eb hints_of_measurement=d2847089 problem_ids=f197b156 solution_ids=b3fb4cfe parent_ideal_ids=a7e324b5 -->

**Name**: Defined once, applied everywhere

**Principle**: A judgement is defined once and applied wherever it is needed through its parameters, and each application says what every value means for what it rates.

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

<!-- esoi-base: name=557d22be principle=7a787e3c state_description=89b5275e hints_of_measurement=9aec1d2f problem_ids=cab387bb solution_ids=70bb0376 parent_ideal_ids=bb0687e8 -->

**Name**: Checkable levels

**Principle**: Every value of every scale names what a rater can see in what it rates, so two raters with the same evidence reach the same level.

**State description**: A rating can be disputed against the words of its level, and a disagreement between raters points to a level to rewrite.

**Hints of measurement**: Agreement between raters on the same items; levels a rater asks about.

**Problem ids**:
- [prob-level-meaning-misfits](#prob-level-meaning-misfits) (Level meaning misfits)
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)

**Solution ids**:
- [rating-scales](#rating-scales) (Rating scales)
- [measure-rating](#measure-rating) (Measure rating)
- [metric-application](#metric-application) (Metric application)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [measure-rating](#measure-rating): Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Chosen now: [measurement-quality scale](#measure-ratingmeasurement-quality-scale) (it is the one selected).
> - [rating-scales](#rating-scales): Write each scale with its construct, object, domain, the fewest levels that separate decisions, a phrase and meaning per level and per area; check its form in code and rate it on rating quality. Chosen now: [rating_scale.py form check and rating-quality](#rating-scalesdefined-levels-and-rating-quality) (it is the one selected).
> - [metric-application](#metric-application): An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words. Chosen now: [Scale adaptation in rating_scale.py](#metric-applicationscale-adaptation) (it is the one selected).
> - [content-representation](#content-representation): One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations. Chosen now: [One measure, medium as a parameter](#content-representationone-measure-medium-parameter) (it is the one selected).

### measure-rating

<!-- esoi-base: name=363f2efc description=262ff0f1 purpose=72a924c1 approach=e8e52c75 out_of_scope=3d5ee508 measures_of_success=0b8e3e14 milestones=2ad96221 parameters=70600a5f inputs=146411ec outputs=5f6c5601 application_question=1f36b7eb problem_ids=bf0bb6a2 ideal_ids=286fdb9d metric_ids=15b06dda interface_name=cde9a222 implementations=f9ee98a9 selected=678d10ef parent_problem_ids=afa12281 authoritative_metric_id=15b06dda -->

> Chosen now: [measurement-quality scale](#measure-ratingmeasurement-quality-scale) (it is the one selected).

**Name**: Measure rating

**Description**: Any measure (a metric, a rating scale, a set of cases, a check) is rated for validity, reliability and economy on defined levels, before it is trusted to select.

**Purpose**: Hold every measure to what its owner would select.

**Approach**: Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it.

**Out of scope**: Ranking the implementations the measure is for; that is the measure's own job.

**Measures of success**: Measures of this intent passing measurement quality, and how often a measure's selection matches the owner's (owner representation).

**Milestones**:
1. Every measure of this intent passes (Sound in all three areas).
2. Metric fit is rated on five levels and becomes an application of this one.

**Parameters**: The measure, what it is meant to measure, and who rates.

**Inputs**: The measure's specification and recorded runs.

**Outputs**: A level and a reason in each area, the computed number, and whether it passes.

**Application question**: What measure do you rely on, and what is it meant to measure?

**Problem ids**:
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)

**Metric ids**:
- [metric-measurement-quality](#metric-measurement-quality) (Measurement quality)

**Interface name**: MeasureRating

**Implementations**:
- [measurement-quality-scale](#measure-ratingmeasurement-quality-scale) (measurement-quality scale)
- [metric-fit](#measure-ratingmetric-fit) (metric-fit scale)

**Selected**: [measurement-quality-scale](#measure-ratingmeasurement-quality-scale) (measurement-quality scale)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id**: [metric-measurement-quality](#metric-measurement-quality) (Measurement quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### rating-scales

<!-- esoi-base: name=ef23ed14 description=c3f04c64 purpose=2fdb2669 approach=074cfbca out_of_scope=38f83387 measures_of_success=6684a629 milestones=c355b34b parameters=e76a8796 inputs=e72c389c outputs=69f193ee application_question=8c4e605d problem_ids=cab387bb ideal_ids=286fdb9d metric_ids=24648696 interface_name=f7d36577 implementations=a8f07ade selected=a8f07ade parent_problem_ids=afa12281 authoritative_metric_id=24648696 -->

> Chosen now: [rating_scale.py form check and rating-quality](#rating-scalesdefined-levels-and-rating-quality) (it is the one selected).

**Name**: Rating scales

**Description**: A rating is one level of a scale whose every value is defined, with a reason; a scale is judged for whether its levels describe the quality, separate the decisions, and can be applied the same way by two raters.

**Purpose**: Make every rating a level a rater can see and a reader can dispute.

**Approach**: Write each scale with its construct, object, domain, the fewest levels that separate decisions, a phrase and meaning per level and per area; check its form in code and rate it on rating quality.

**Out of scope**: What the rated thing is worth; the scale only makes the judgement repeatable.

**Measures of success**: Scales passing rating quality before their ratings are shown; agreement between raters on the same items.

**Milestones**: 1. Every scale an ESOI user publishes passes rating quality before its ratings are shown to others (first: the Super Psychic Academy mentor scales).

**Parameters**: The scale text or CSV.

**Inputs**: The scale and the metric that uses it.

**Outputs**: Form problems from the check; a rating-quality rating.

**Application question**: What do you rate, and what must each level tell the person who reads it?

**Problem ids**:
- [prob-level-meaning-misfits](#prob-level-meaning-misfits) (Level meaning misfits)
- [prob-measure-quality-unjudged](#prob-measure-quality-unjudged) (Measures not judged as measures)

**Ideal ids**:
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)

**Metric ids**:
- [metric-rating-quality](#metric-rating-quality) (Rating quality)

**Interface name**: rating_scale

**Implementations**:
- [defined-levels-and-rating-quality](#rating-scalesdefined-levels-and-rating-quality) (rating_scale.py form check and rating-quality)

**Selected**: [defined-levels-and-rating-quality](#rating-scalesdefined-levels-and-rating-quality) (rating_scale.py form check and rating-quality)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id**: [metric-rating-quality](#metric-rating-quality) (Rating quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Knowledge**: text` to fill one): Knowledge, Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### metric-application

<!-- esoi-base: name=cfc96886 description=65b02ce3 purpose=5e0804f9 approach=696c4129 out_of_scope=22c8dab6 measures_of_success=28763dd5 milestones=4bfb499e knowledge=0f7c234f parameters=8a940a79 inputs=ef893c78 outputs=c3df3d05 application_question=d4ab2462 problem_ids=079044e6 ideal_ids=333ec060 metric_ids=24648696 interface_name=f7d36577 implementations=4855ff6c selected=4855ff6c parent_problem_ids=afa12281 authoritative_metric_id=24648696 -->

> Chosen now: [Scale adaptation in rating_scale.py](#metric-applicationscale-adaptation) (it is the one selected).

**Name**: Metric application

**Description**: A measure is reused by answering its Application Question: what one rating is of, whose meaning counts, for which audience, and each area's own meaning for every value; its values, weights and pass stay as they are, and a pass may only be tightened.

**Purpose**: Let one judgement serve every intent that needs it, in each one's own terms.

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
- [ideal-defined-once-applied-everywhere](#ideal-defined-once-applied-everywhere) (Defined once, applied everywhere)
- [ideal-checkable-levels](#ideal-checkable-levels) (Checkable levels)

**Metric ids**:
- [metric-rating-quality](#metric-rating-quality) (Rating quality)

**Interface name**: rating_scale

**Implementations**:
- [scale-adaptation](#metric-applicationscale-adaptation) (Scale adaptation in rating_scale.py)

**Selected**: [scale-adaptation](#metric-applicationscale-adaptation) (Scale adaptation in rating_scale.py)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id**: [metric-rating-quality](#metric-rating-quality) (Rating quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

### content-representation

<!-- esoi-base: name=a1adecba description=98b3f3d0 purpose=20ea6c5d approach=b6f50c3f out_of_scope=bc0db6b3 measures_of_success=cc4f5550 milestones=f3ae9779 knowledge=5fa01a1d parameters=afb6054c inputs=017ab02a outputs=fbbae079 application_question=35343038 problem_ids=f197b156 ideal_ids=72b38aa4 metric_ids=15b06dda interface_name=f7d36577 implementations=ef727053 selected=92b3d9f1 parent_problem_ids=afa12281 authoritative_metric_id=15b06dda -->

> Chosen now: [One measure, medium as a parameter](#content-representationone-measure-medium-parameter) (it is the one selected).

**Name**: Content representation

**Description**: How fully a piece of content conveys what its owner means to its audience, judged for precision, efficiency and clarity (the skill's principle 13).

**Purpose**: Give every intent that makes content one judgement of whether it says what its owner means.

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

**Metric ids**:
- [metric-measurement-quality](#metric-measurement-quality) (Measurement quality)

**Interface name**: rating_scale

**Implementations**:
- [one-measure-medium-parameter](#content-representationone-measure-medium-parameter) (One measure, medium as a parameter)
- [measure-per-medium](#content-representationmeasure-per-medium) (A measure per medium)
- [measure-per-problem](#content-representationmeasure-per-problem) (Separate measures per problem)

**Selected**: [one-measure-medium-parameter](#content-representationone-measure-medium-parameter) (One measure, medium as a parameter)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Authoritative metric id**: [metric-measurement-quality](#metric-measurement-quality) (Measurement quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Parent ideal ids, Governs metric ids, Delegates to, Change driver.

## Implementations

### measure-rating:measurement-quality-scale

<!-- esoi-base: solution_id=4cab97d8 name=e4cf33a8 description=7e051e18 advantages=ce9b6163 disadvantages=b7afcc87 artifacts=d91f4e56 uses_solution_ids=732bf004 -->

**Solution id**: [measure-rating](#measure-rating) (Measure rating)

**Name**: measurement-quality scale

**Description**: The named scale measurement-quality (validity 0.5, reliability 0.25, economy 0.25; five levels; pass and floor Sound), commit 1f5bdaa. Selected because: the only one with five defined levels in three areas.

**Advantages**: Same five values as content and specification ratings, so levels read alike everywhere.

**Disadvantages**: Not yet rated against itself; metric fit's recorded ratings are on another scale.

**Artifacts**:
- `esoi.named_scale('measurement-quality')`

**Uses solution ids**:
- [rating-scales](#rating-scales) (Rating scales)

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

<!-- esoi-base: solution_id=732bf004 name=c815756f description=c58050ea advantages=c610fe94 disadvantages=44bce998 artifacts=af091c08 uses_solution_ids=18e3400a -->

**Solution id**: [rating-scales](#rating-scales) (Rating scales)

**Name**: rating_scale.py form check and rating-quality

**Description**: The parser refuses undefined parts; problem() reports a missing area meaning; rating-quality applies measurement-quality to a scale; esoi.rate_scale records a rating. Selected because: the only implementation.

**Advantages**: Form is checked free; judgement is on defined levels.

**Disadvantages**: A writer rating its own scale is lenient.

**Artifacts**:
- `esoi.rate_scale(scale, ratings)`

**Uses solution ids**:
- [metric-application](#metric-application) (Metric application)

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

## Metrics

### metric-measurement-quality

<!-- esoi-base: name=4f5ab429 purpose=9aa98a6f record=1cc3cdd7 limitations=5a6de4c1 cascading_conditionals=275d6f14 solution_ids=c5eb3681 parent_metric_ids=2d3a7ac8 -->

**Name**: Measurement quality

**Purpose**: Ensures a measure is valid, reliable and economical, so that what it selects is what its owner would select.

**Record**: Per measure: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Limitations**: A judgement of a specification; how a measure orders real implementations is owner representation's record (metric-owner-representation).

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]

**Solution ids**:
- [measure-rating](#measure-rating) (Measure rating)
- [content-representation](#content-representation) (Content representation)

**Parent metric ids**:
- [metric-owner-representation](../SPECS.md#metric-owner-representation) (Owner representation)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.

### metric-rating-quality

<!-- esoi-base: name=330de83a purpose=6db83eb5 record=6fb083fa limitations=5827c11a cascading_conditionals=bbb72a52 solution_ids=6042148c parent_metric_ids=15b06dda -->

**Name**: Rating quality

**Purpose**: Ensures a rating scale's levels describe the quality, separate the decisions its ratings feed, and lead two raters to the same level.

**Record**: Per scale: a level and reason for validity, reliability and economy on the rating-quality scale (an application of measurement-quality); the number and whether it passes.

**Limitations**: Rates the scale's text; rater agreement on real items is the stronger evidence when it exists.

**Cascading conditionals**:
- self-rating [kind=idea | scale=rating-quality | tier=1 | by=either]
- review [kind=idea | scale=rating-quality | tier=2 | by=either]
- agreement [real=yes | sample=sample:1 | gate=all-pass | tier=3 | by=either]

**Solution ids**:
- [rating-scales](#rating-scales) (Rating scales)
- [metric-application](#metric-application) (Metric application)

**Parent metric ids**:
- [metric-measurement-quality](#metric-measurement-quality) (Measurement quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
