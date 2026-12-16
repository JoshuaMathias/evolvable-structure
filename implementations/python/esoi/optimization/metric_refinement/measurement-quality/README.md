# Measurement quality

**Vision statement:** All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > Measurement quality

This sub-intent arises as the implementation `metric-refinement:metric-hierarchy` of its parent intent [`optimization`](../../README.md). Opportunities: A measure of one role (does this writing convey what its owner means?) could serve every intent where content plays that role, so a refinement made for one reaches the rest; a person could judge their own practice records with the same defined levels an AI uses.

## How the solutions fit together

Measure rating holds every measure to the vision: does its result reflect how likely the measured solution fulfills its role toward its intent's ideals, repeatably and at a cost that buys a distinction; it is the intent's authoritative metric. Likelihood calibration makes that result a probability in the statistical sense: calibrated against recorded outcomes, with its uncertainty and base rate, so results mean the same chance across metrics. Rating scales make each rated level a stated degree of that likelihood a rater can check. Metric application lets one measure serve every intent where a solution plays the same role, each application saying what each level means for its own role and ideals. Content representation is the first measure built this way: how likely a piece of content fulfills its role of conveying its owner's meaning to its audience. Whether a measure splits (per medium, per problem) is decided only when a role shows a different definition of best. Measure rating counts how far a rating repeats by asking Second reading whether another reader agrees. Rating scales check that two raters reach the same level through Second reading. Likelihood calibration calibrates results against what people did with them by reading Outcome observation.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measure rating<br/><i>measure-rating</i>"]
    s1["Rating scales<br/><i>rating-scales</i>"]
    s2["Metric application<br/><i>metric-application</i>"]
    s3["Likelihood calibration<br/><i>likelihood-calibration</i>"]
    s4["Second reading<br/><i>second-reading</i>"]
    s5["Outcome observation<br/><i>outcome-observation</i>"]
    s1 -->|"Form problems from the check; a rating-quality rating"| s0
    s2 -->|"A scale that rates on the measure's values with the application's meanings"| s1
    s4 -->|"The disagreement rate with its interval, valid at every look when sequential stopping is used; the cases they disagreed on"| s0
    s4 -->|"The disagreement rate with its interval, valid at every look when sequential stopping is used; the cases they disagreed on"| s1
    s5 -->|"Per result, its outcome class and, for an edit, the share of the result removed or replaced and the amount added"| s3
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- Measure rating (solution with no page of its own, its implementations are in this intent's specifications): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
- Rating scales (solution with no page of its own, its implementations are in this intent's specifications): Make every rating a stated degree of how likely the rated thing fulfills its role, which a rater can see and a reader can dispute.
- Metric application (solution with no page of its own, its implementations are in this intent's specifications): Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.
- Content representation (solution with no page of its own, its implementations are in this intent's specifications): Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
- Likelihood calibration (solution with no page of its own, its implementations are in this intent's specifications): Make every metric's result mean the chance that the solution measured fulfills its role, with how sure that chance is.
- Contextual knowledge (solution with no page of its own, its implementations are in this intent's specifications): Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.
- Measurement quality (solution with no page of its own, its implementations are in this intent's specifications): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
- Rating quality (solution with no page of its own, its implementations are in this intent's specifications): Ensures a rating scale's levels are degrees of the likelihood that the rated thing fulfills its role, separate the decisions its ratings feed, and lead two raters to the same level.
- Likelihood calibration (solution with no page of its own, its implementations are in this intent's specifications): Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
- Second reading (solution with no page of its own, its implementations are in this intent's specifications): Shows how far a reading (a label, a grade, a verdict) repeats, by how often a second, independent reader gives the same one.
- Outcome observation (solution with no page of its own, its implementations are in this intent's specifications): Records what a person actually did with a result (kept it, edited it, undid it, asked again), as the real-use ground truth a measure is tested against.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Measure rating: Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently. | `measure-rating` | no entry declared | measurement-quality scale (`measurement-quality-scale`) | none yet |
| Rating scales: Write each scale with its construct, object, domain, the fewest levels that separate decisions, a phrase and meaning per level and per area; check its form in code and rate it on rating quality. | `rating-scales` | no entry declared | rating_scale.py form check and rating-quality (`defined-levels-and-rating-quality`) | none yet |
| Metric application: An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words. | `metric-application` | no entry declared | Scale adaptation in rating_scale.py (`scale-adaptation`) | none yet |
| Content representation: One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations. | `content-representation` | no entry declared | One measure, medium as a parameter (`one-measure-medium-parameter`) | none yet |
| Likelihood calibration: Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows. | `likelihood-calibration` | no entry declared | Stated prior, updated on evidence (`prior-and-update`) | none yet |
| Contextual knowledge: Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective. | `contextual-knowledge` | no entry declared | A context column in knowledge.csv (`context-field`) | none yet |
| Measurement quality: See the metric's record and cascading conditionals. | `measure-measurement-quality` | no entry declared | none selected | none yet |
| Rating quality: See the metric's record and cascading conditionals. | `measure-rating-quality` | no entry declared | none selected | none yet |
| Likelihood calibration: See the metric's record and cascading conditionals. | `measure-likelihood-calibration` | no entry declared | none selected | none yet |
| Second reading: Have a sample read again by a second person, or by a person where the first reader is a model, and report how often the two disagree. | `second-reading` | `esoi.run("second-reading", ...)` | Weighted kappa with a bootstrap interval (`kappa-bootstrap`) | none yet |
| Outcome observation: Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again. | `outcome-observation` | no entry declared | none selected | none yet |

### Top implementations of Measure rating

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Rating scales

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Rating quality. Ensures a rating scale's levels are degrees of the likelihood that the rated thing fulfills its role, separate the decisions its ratings feed, and lead two raters to the same level.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Metric application

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Rating quality. Ensures a rating scale's levels are degrees of the likelihood that the rated thing fulfills its role, separate the decisions its ratings feed, and lead two raters to the same level.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Content representation

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Likelihood calibration

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Likelihood calibration. Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Contextual knowledge

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Second reading

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Outcome observation

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Problems and ideals

**Problems**

- Role left out of the metric (`prob-role-left-out`): A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
- Judgement defined per use (`prob-judgement-defined-per-use`): Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.
- Level meaning misfits (`prob-level-meaning-misfits`): A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
- Measures not judged as measures (`prob-measure-quality-unjudged`): A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
- Results that are not likelihoods (`prob-result-not-a-likelihood`): A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.
- Knowledge without its context (`prob-knowledge-context-unstated`): A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.
- Data coverage unchecked (`prob-data-coverage-unchecked`): Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
- Perspectives unrecorded (`prob-perspectives-unrecorded`): Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.

**Ideals**

- Role reflected (`ideal-role-reflected`): Every metric's result is the likelihood that the solution measured fulfills its role to bring about its intent's ideals.
- Defined once, applied everywhere (`ideal-defined-once-applied-everywhere`): A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
- Checkable levels (`ideal-checkable-levels`): Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
- Calibrated likelihood (`ideal-calibrated-likelihood`): A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.
- Whole evidence in context (`ideal-whole-evidence`): A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.

## Metrics and their leaders

- Measurement quality (`metric-measurement-quality`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
- Rating quality (`metric-rating-quality`): Ensures a rating scale's levels are degrees of the likelihood that the rated thing fulfills its role, separate the decisions its ratings feed, and lead two raters to the same level.
- Likelihood calibration (`metric-likelihood-calibration`): Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.
- Measurement quality (`metric-content-representation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
- Measurement quality (`metric-contextual-knowledge`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
- Rating quality (`metric-metric-application`): Ensures a rating scale's levels are degrees of the likelihood that the rated thing fulfills its role, separate the decisions its ratings feed, and lead two raters to the same level.
- Measurement quality (`metric-second-reading`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
- Measurement quality (`metric-outcome-observation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Parent intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Role left out of the metric (`prob-role-left-out`): A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
- Judgement defined per use (`prob-judgement-defined-per-use`): Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.
- Level meaning misfits (`prob-level-meaning-misfits`): A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
- Measures not judged as measures (`prob-measure-quality-unjudged`): A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
- Results that are not likelihoods (`prob-result-not-a-likelihood`): A metric reports a score (weighted levels, a pass rate, a rank) and treats it as a likelihood without the science that would make it one: it is never checked against how often solutions with that result went on to fulfill their role, it carries no stated uncertainty from sample size, chance or correlated cases, and it ignores the base rate of success, so 0.75 on one metric and 0.75 on another do not mean the same chance.
- Knowledge without its context (`prob-knowledge-context-unstated`): A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.
- Data coverage unchecked (`prob-data-coverage-unchecked`): Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
- Perspectives unrecorded (`prob-perspectives-unrecorded`): Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.

### Ideals

- Role reflected (`ideal-role-reflected`): Every metric's result is the likelihood that the solution measured fulfills its role to bring about its intent's ideals.
- Defined once, applied everywhere (`ideal-defined-once-applied-everywhere`): A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
- Checkable levels (`ideal-checkable-levels`): Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
- Calibrated likelihood (`ideal-calibrated-likelihood`): A metric's result is a probability in the statistical sense: of the solutions given a result of 0.75, about three in four fulfill their role, and every result carries its uncertainty.
- Whole evidence in context (`ideal-whole-evidence`): A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Measure rating: Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently. | `measure-rating` | measurement-quality scale (`measurement-quality-scale`) | none yet |
| Rating scales: Write each scale with its construct, object, domain, the fewest levels that separate decisions, a phrase and meaning per level and per area; check its form in code and rate it on rating quality. | `rating-scales` | rating_scale.py form check and rating-quality (`defined-levels-and-rating-quality`) | none yet |
| Metric application: An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words. | `metric-application` | Scale adaptation in rating_scale.py (`scale-adaptation`) | none yet |
| Content representation: One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations. | `content-representation` | One measure, medium as a parameter (`one-measure-medium-parameter`) | none yet |
| Likelihood calibration: Record outcomes beside results; map levels or scores to probabilities by calibration against those outcomes (falling back to a stated prior when outcomes are few); report each result with an interval; recalibrate when calibration error grows. | `likelihood-calibration` | Stated prior, updated on evidence (`prior-and-update`) | none yet |
| Contextual knowledge: Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective. | `contextual-knowledge` | A context column in knowledge.csv (`context-field`) | none yet |
| Measurement quality: See the metric's record and cascading conditionals. | `measure-measurement-quality` | none selected | none yet |
| Rating quality: See the metric's record and cascading conditionals. | `measure-rating-quality` | none selected | none yet |
| Likelihood calibration: See the metric's record and cascading conditionals. | `measure-likelihood-calibration` | none selected | none yet |
| Second reading: Have a sample read again by a second person, or by a person where the first reader is a model, and report how often the two disagree. | `second-reading` | Weighted kappa with a bootstrap interval (`kappa-bootstrap`) | none yet |
| Outcome observation: Link each result to the person's next actions on it within a window the metric names, and classify each as kept, edited (the share of the result removed or replaced, and the amount added, in the unit the metric names), undone or asked again. | `outcome-observation` | none selected | none yet |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| measurement-quality scale | `measure-rating:measurement-quality-scale` |  |  |
| metric-fit scale | `measure-rating:metric-fit` |  |  |
| rating_scale.py form check and rating-quality | `rating-scales:defined-levels-and-rating-quality` |  |  |
| Scale adaptation in rating_scale.py | `metric-application:scale-adaptation` |  |  |
| One measure, medium as a parameter | `content-representation:one-measure-medium-parameter` |  |  |
| A measure per medium | `content-representation:measure-per-medium` |  |  |
| Separate measures per problem | `content-representation:measure-per-problem` |  |  |
| Stated prior, updated on evidence | `likelihood-calibration:prior-and-update` |  |  |
| Calibration against recorded outcomes | `likelihood-calibration:outcome-calibration` |  |  |
| Coverage record beside each rating | `measure-rating:coverage-record` |  |  |
| A context column in knowledge.csv | `contextual-knowledge:context-field` |  |  |
| Weighted kappa with a bootstrap interval | `second-reading:kappa-bootstrap` | [implementations/python/esoi/optimization/leaderboard/second_reading/interface.py::KappaBootstrap](../../leaderboard/second_reading/interface.py) |  |
| Later actions linked to each result | `outcome-observation:linked-actions` |  |  |

### Metrics

- Measurement quality (`metric-measurement-quality`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Rating quality (`metric-rating-quality`): Ensures a rating scale's levels are degrees of the likelihood that the rated thing fulfills its role, separate the decisions its ratings feed, and lead two raters to the same level.; `none`
- Likelihood calibration (`metric-likelihood-calibration`): Ensures a metric's results are probabilities that match how often the solutions measured fulfill their role, each with its uncertainty.; `none`
- Measurement quality (`metric-content-representation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Measurement quality (`metric-contextual-knowledge`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Rating quality (`metric-metric-application`): Ensures a rating scale's levels are degrees of the likelihood that the rated thing fulfills its role, separate the decisions its ratings feed, and lead two raters to the same level.; `none`
- Measurement quality (`metric-second-reading`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`
- Measurement quality (`metric-outcome-observation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.; `none`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
