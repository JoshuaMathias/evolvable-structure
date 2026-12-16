# Measurement quality

**Vision statement:** All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > Measurement quality

This sub-intent arises as the implementation `metric-refinement:metric-hierarchy` of its parent intent [`optimization`](../../README.md). Opportunities: A measure of one role (does this writing convey what its owner means?) could serve every intent where content plays that role, so a refinement made for one reaches the rest; a person could judge their own practice records with the same defined levels an AI uses.

## How the solutions fit together

Measure rating holds every measure to the vision, and is the intent's authoritative metric; Measure rating makes its result a probability in the statistical sense, with its uncertainty, through the sub-intent Calibrated likelihood. Measure rating rates a measure on levels that Rating scales make a stated degree of that likelihood a rater can check. Rating scales check that two raters reach the same level through the Second reading; Measure rating also puts its own rating to the Second reading, to count how far that rating repeats. Rating scales let one measure serve every intent where a solution plays the same role by calling Metric application, each application saying what each level means for its own role and ideals. Content representation is the first measure built this way. Whether a measure splits is decided only when a role shows a different definition of best. Measurement philosophy decides how strongly each of a solution's measures counts and how certain each stage of its cascade must be, by taking the evidence standard that Epistemology decides from the owner's four values. Weighing takes the priorities that Measurement philosophy decides and turns them into the weights, level meanings and pass bars of metrics. Contextual knowledge stores each knowledge row together with the perspective and context in which it holds.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measure rating<br/><i>measure-rating</i>"]
    s1["Rating scales<br/><i>rating-scales</i>"]
    s2["Metric application<br/><i>metric-application</i>"]
    s3["Second reading<br/><i>second-reading</i>"]
    s4["epistemology"]
    s5["Measurement philosophy<br/><i>measurement-philosophy</i>"]
    s1 -->|"Form problems: the list of ways the scale's structure fails. Rating quality: a value from 0 to 1 for how well the scale is defined"| s0
    s2 -->|"A scale that rates on the measure's values with the application's meanings"| s1
    s3 -->|"Agreement: 1 minus the disagreement rate between the two readers, from 0 to 1, higher is better. Agreement range: The lower and upper ends of the 95 percent bootstrap interval (a range found by resampling the readings) of the agreement, each from 0 to 1. It covers one fixed sample; a range valid however often it is checked is not yet built. Disagreed cases: The cases the two readers disagreed on, as a list. Kappa: The quadratic-weighted kappa of the two readers' levels, which corrects for chance: 1 is perfect agreement, 0 is what chance gives, and it can go below 0. Kappa range: The 95 percent bootstrap interval of the kappa, with a fixed seed so it is the same every run. It covers one fixed sample"| s0
    s3 -->|"Agreement: 1 minus the disagreement rate between the two readers, from 0 to 1, higher is better. Agreement range: The lower and upper ends of the 95 percent bootstrap interval (a range found by resampling the readings) of the agreement, each from 0 to 1. It covers one fixed sample; a range valid however often it is checked is not yet built. Disagreed cases: The cases the two readers disagreed on, as a list. Kappa: The quadratic-weighted kappa of the two readers' levels, which corrects for chance: 1 is perfect agreement, 0 is what chance gives, and it can go below 0. Kappa range: The 95 percent bootstrap interval of the kappa, with a fixed seed so it is the same every run. It covers one fixed sample"| s1
    s4 -->|"Data bound: How much data is enough, set by the cost of data against the cost of a wrong decision. Comparison: Which comparison of alternatives is made, one that stays valid however often results are examined. Confidence: How sure the comparison must be, set by the stakes (95 percent when the stakes are neutral). Error spent per look: The share of the permitted error a comparison may spend each time results are examined (a look), falling with each later look. Switching tier: The first level of evidence (a tier of the metric's cascade) at which a lead is enough to switch the selected alternative. Finest difference: The smallest difference between results the evidence can tell apart, which limits how many levels a rating scale can hold. Pass certainty: How certain a result must be before it counts as passing. Perspectives: The views that would disagree, each ideal's stakeholders plus one that would disagree. Context: The cases, raters and intent a result is objective for. Share reasons: For each share of weight, the stated meaning of its node (its place in the hierarchy) and why that meaning is worth as much as its sibling. Bias offsets: Each bias the owner named, with the way that offsets it"| s5
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper. A solution without a link has no page of its own; its implementations are in this intent's specifications.

- [Calibrated likelihood](likelihood_calibration/README.md) (sub-intent): Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.
- Rating scales: Show readers how likely each rated thing is to fulfill its role, in a form a rater can see and a reader can dispute.
- Metric application: Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.
- Content representation: Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
- Contextual knowledge: Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.
- Measurement quality: Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Rating quality: Give people who rely on a rating scale levels they can trust to guide their decisions.
- Second reading: Give metric owners and anyone choosing between options evidence that a label, grade or verdict does not depend on which reader gave it.
- Epistemology: Settle what counts as enough evidence, and what counts as the best alternative, for an intent's owner and for every solution that measures on the owner's behalf.
- Measurement philosophy: Make a solution's measure priorities and each stage's required certainty follow what its ideals ask, so that no priority or stage threshold is set by hand.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| **Measure rating:** Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently. | `measure-rating` | no entry declared | measurement-quality scale (`measurement-quality-scale`) | none yet |
| **Rating scales:** Define each scale by what it rates, the fewest levels that separate decisions, and a phrase and meaning for every level and area, then rate the scale on rating quality. | `rating-scales` | no entry declared | rating_scale.py form check and rating-quality (`defined-levels-and-rating-quality`) | none yet |
| **Metric application:** An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words. | `metric-application` | no entry declared | Scale adaptation in rating_scale.py (`scale-adaptation`) | none yet |
| **Content representation:** One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations. | `content-representation` | no entry declared | One measure, medium as a parameter (`one-measure-medium-parameter`) | none yet |
| **Contextual knowledge:** Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective. | `contextual-knowledge` | no entry declared | A context column in knowledge.csv (`context-field`) | none yet |
| **Measurement quality:** Rate each measure's validity, reliability and economy, each with a reason, and combine the three ratings into one weighted number that passes or fails. | `measure-measurement-quality` | no entry declared | none selected | none yet |
| **Rating quality:** Improve a scale by rating its levels with a reason for each and checking them against how two raters rate the same items. | `measure-rating-quality` | no entry declared | none selected | none yet |
| **Second reading:** Compare each reading in a sample with an independent second reading, and report how often the two differ. | `second-reading` | `esoi.run("second-reading", ...)` | Weighted kappa with a bootstrap interval (`kappa-bootstrap`) | none yet |
| **Epistemology:** Judge on all the evidence reasonably reachable, compare alternatives by number and say how sure the comparison is, hear the views that would disagree, and name the context a result holds in. | `epistemology` | no entry declared | Value of information from the four values (`value-of-information`) | none yet |
| **Measurement philosophy:** Count each measure as much as the ideals it serves, and raise the certainty each stage requires with the stage's cost, up to a last stage set by the cost of a wrong result. | `measurement-philosophy` | no entry declared | Ideals-derived priorities with certainty by stage (`ideals-derived-priorities`) | none yet |

### Not yet measured

*No implementation of Rating scales, Metric application, Content representation, Contextual knowledge, Second reading, Epistemology, Measurement philosophy has a recorded result yet, so those choices are not backed by a measurement.*

## Problems and ideals

**Problems**

- Role left out of the metric (`prob-role-left-out`): A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
- Judgement defined per use (`prob-judgement-defined-per-use`): Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.
- Level meaning misfits (`prob-level-meaning-misfits`): A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
- Measures not judged as measures (`prob-measure-quality-unjudged`): A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
- Knowledge without its context (`prob-knowledge-context-unstated`): A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.
- Data coverage unchecked (`prob-data-coverage-unchecked`): Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
- Perspectives unrecorded (`prob-perspectives-unrecorded`): Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
- Evidence standard left unsettled (`prob-evidence-standard-decided-by-no-one`): How much data is enough, how sure a comparison must be, whose views count and what context a result holds in are settled separately for each measure, or left unsettled, instead of following from how the owner judges what is true.
- Measure priorities invented (`prob-priorities-invented-per-metric`): How much each part of a solution's measures counts, and how sure each check must be before a costlier one is run, are set without the reasons the solution's ideals would give.

**Ideals**

- Role reflected (`ideal-role-reflected`): What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- Defined once, applied everywhere (`ideal-defined-once-applied-everywhere`): A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
- Checkable levels (`ideal-checkable-levels`): Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
- Whole evidence in context (`ideal-whole-evidence`): A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.

## Metrics and their leaders

- Measurement quality (`metric-measurement-quality`): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Rating quality (`metric-rating-quality`): Give people who rely on a rating scale levels they can trust to guide their decisions.
- Measurement quality (`metric-content-representation`): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Measurement quality (`metric-contextual-knowledge`): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Rating quality (`metric-metric-application`): Give people who rely on a rating scale levels they can trust to guide their decisions.
- Measurement quality (`metric-second-reading`): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Real measurement (`metric-epistemology`): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- Real measurement (`metric-measurement-philosophy`): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Sub-intent: [Calibrated likelihood](likelihood_calibration/README.md): Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.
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
- Knowledge without its context (`prob-knowledge-context-unstated`): A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.
- Data coverage unchecked (`prob-data-coverage-unchecked`): Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
- Perspectives unrecorded (`prob-perspectives-unrecorded`): Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
- Evidence standard left unsettled (`prob-evidence-standard-decided-by-no-one`): How much data is enough, how sure a comparison must be, whose views count and what context a result holds in are settled separately for each measure, or left unsettled, instead of following from how the owner judges what is true.
- Measure priorities invented (`prob-priorities-invented-per-metric`): How much each part of a solution's measures counts, and how sure each check must be before a costlier one is run, are set without the reasons the solution's ideals would give.

### Ideals

- Role reflected (`ideal-role-reflected`): What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- Defined once, applied everywhere (`ideal-defined-once-applied-everywhere`): A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
- Checkable levels (`ideal-checkable-levels`): Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
- Whole evidence in context (`ideal-whole-evidence`): A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| **Measure rating:** Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently. | `measure-rating` | measurement-quality scale (`measurement-quality-scale`) | none yet |
| **Rating scales:** Define each scale by what it rates, the fewest levels that separate decisions, and a phrase and meaning for every level and area, then rate the scale on rating quality. | `rating-scales` | rating_scale.py form check and rating-quality (`defined-levels-and-rating-quality`) | none yet |
| **Metric application:** An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words. | `metric-application` | Scale adaptation in rating_scale.py (`scale-adaptation`) | none yet |
| **Content representation:** One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations. | `content-representation` | One measure, medium as a parameter (`one-measure-medium-parameter`) | none yet |
| **Contextual knowledge:** Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective. | `contextual-knowledge` | A context column in knowledge.csv (`context-field`) | none yet |
| **Measurement quality:** Rate each measure's validity, reliability and economy, each with a reason, and combine the three ratings into one weighted number that passes or fails. | `measure-measurement-quality` | none selected | none yet |
| **Rating quality:** Improve a scale by rating its levels with a reason for each and checking them against how two raters rate the same items. | `measure-rating-quality` | none selected | none yet |
| **Second reading:** Compare each reading in a sample with an independent second reading, and report how often the two differ. | `second-reading` | Weighted kappa with a bootstrap interval (`kappa-bootstrap`) | none yet |
| **Epistemology:** Judge on all the evidence reasonably reachable, compare alternatives by number and say how sure the comparison is, hear the views that would disagree, and name the context a result holds in. | `epistemology` | Value of information from the four values (`value-of-information`) | none yet |
| **Measurement philosophy:** Count each measure as much as the ideals it serves, and raise the certainty each stage requires with the stage's cost, up to a last stage set by the cost of a wrong result. | `measurement-philosophy` | Ideals-derived priorities with certainty by stage (`ideals-derived-priorities`) | none yet |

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
| Coverage record beside each rating | `measure-rating:coverage-record` |  |  |
| A context column in knowledge.csv | `contextual-knowledge:context-field` |  |  |
| Weighted kappa with a bootstrap interval | `second-reading:kappa-bootstrap` | [implementations/python/esoi/optimization/leaderboard/second_reading/interface.py::KappaBootstrap](../../leaderboard/second_reading/interface.py) |  |
| Value of information from the four values | `epistemology:value-of-information` |  |  |
| Model-drafted standard, owner reviewed | `epistemology:model-drafted-standard` |  |  |
| One house standard | `epistemology:house-standard` |  |  |
| Ideals-derived priorities with certainty by stage | `measurement-philosophy:ideals-derived-priorities` |  |  |
| Owner-ranked measures | `measurement-philosophy:owner-ranked-measures` |  |  |
| Fitted from outcomes | `measurement-philosophy:fitted-from-outcomes` |  |  |
| Calibrated likelihood | `measure-rating:likelihood_calibration` |  | [likelihood_calibration](likelihood_calibration/README.md) |

### Metrics

- Measurement quality (`metric-measurement-quality`): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.; `none`
- Rating quality (`metric-rating-quality`): Give people who rely on a rating scale levels they can trust to guide their decisions.; `none`
- Measurement quality (`metric-content-representation`): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.; `none`
- Measurement quality (`metric-contextual-knowledge`): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.; `none`
- Rating quality (`metric-metric-application`): Give people who rely on a rating scale levels they can trust to guide their decisions.; `none`
- Measurement quality (`metric-second-reading`): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.; `none`
- Real measurement (`metric-epistemology`): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.; `none`
- Real measurement (`metric-measurement-philosophy`): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.; `none`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
