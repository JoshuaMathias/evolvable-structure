# Measurement quality

**Vision statement:** Every metric, in any intent, selects what its owner would select, at the least cost, and a judgement measured well once serves every intent that needs one like it.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > Measurement quality

This sub-intent arises as the implementation `metric-refinement:metric-hierarchy` of its parent intent [`optimization`](../../README.md). Opportunities: A rating defined once (does this writing say what its owner means?) could serve specifications, websites, posts and grant drafts, and each refinement made for one would reach the rest; a person could judge their own practice records with the same defined levels an AI uses.

## How the solutions fit together

Draft (2026-12-15), for Joshua: Measure rating judges any measure for validity, reliability and economy, and is the intent's authoritative metric. Rating scales and Metric application are the two ways a measure is made reusable: a scale whose every level is defined, and an application that answers the measure's parameters with its own meaning per value. Content representation is the first measure built on them. Which measures split into separate solutions (per medium, per problem) is decided here only when a problem shows a different definition of best.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measure rating<br/><i>measure-rating</i>"]
    s1["Rating scales<br/><i>rating-scales</i>"]
    s2["Metric application<br/><i>metric-application</i>"]
    s1 -->|"Form problems from the check; a rating-quality rating"| s0
    s2 -->|"A scale that rates on the measure's values with the application's meanings"| s1
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- Measure rating (solution with no page of its own, its implementations are in this intent's specifications): Hold every measure to what its owner would select.
- Rating scales (solution with no page of its own, its implementations are in this intent's specifications): Make every rating a level a rater can see and a reader can dispute.
- Metric application (solution with no page of its own, its implementations are in this intent's specifications): Let one judgement serve every intent that needs it, in each one's own terms.
- Content representation (solution with no page of its own, its implementations are in this intent's specifications): Give every intent that makes content one judgement of whether it says what its owner means.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Measure rating: Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. | `measure-rating` | no entry declared | measurement-quality scale (`measurement-quality-scale`) | Measurement quality |
| Rating scales: Write each scale with its construct, object, domain, the fewest levels that separate decisions, a phrase and meaning per level and per area; check its form in code and rate it on rating quality. | `rating-scales` | no entry declared | rating_scale.py form check and rating-quality (`defined-levels-and-rating-quality`) | Rating quality |
| Metric application: An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words. | `metric-application` | no entry declared | Scale adaptation in rating_scale.py (`scale-adaptation`) | Rating quality |
| Content representation: One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations. | `content-representation` | no entry declared | One measure, medium as a parameter (`one-measure-medium-parameter`) | Measurement quality |

### Top implementations of Measure rating

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure is valid, reliable and economical, so that what it selects is what its owner would select.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Rating scales

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Rating quality. Ensures a rating scale's levels describe the quality, separate the decisions its ratings feed, and lead two raters to the same level.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Metric application

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Rating quality. Ensures a rating scale's levels describe the quality, separate the decisions its ratings feed, and lead two raters to the same level.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### Top implementations of Content representation

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure is valid, reliable and economical, so that what it selects is what its owner would select.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Problems and ideals

**Problems**

- Judgement defined per use (`prob-judgement-defined-per-use`): Each intent writes its own metric for a judgement another intent has already defined, so the same judgement has levels that mean different things in each place, and a refinement made in one never reaches the others.
- Level meaning misfits (`prob-level-meaning-misfits`): A level written for one kind of thing is applied to another, so it describes the wrong thing and raters guess what it means there.
- Measures not judged as measures (`prob-measure-quality-unjudged`): A metric or scale is used without anyone judging whether it measures what it is meant to, whether its results repeat, and whether its cost buys a distinction a decision needs.

**Ideals**

- Defined once, applied everywhere (`ideal-defined-once-applied-everywhere`): A judgement is defined once and applied wherever it is needed through its parameters, and each application says what every value means for what it rates.
- Checkable levels (`ideal-checkable-levels`): Every value of every scale names what a rater can see in what it rates, so two raters with the same evidence reach the same level.

## Metrics and their leaders

- Measurement quality (`metric-measurement-quality`): Ensures a measure is valid, reliable and economical, so that what it selects is what its owner would select.
- Rating quality (`metric-rating-quality`): Ensures a rating scale's levels describe the quality, separate the decisions its ratings feed, and lead two raters to the same level.

## Where to go next

- Parent intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Judgement defined per use (`prob-judgement-defined-per-use`): Each intent writes its own metric for a judgement another intent has already defined, so the same judgement has levels that mean different things in each place, and a refinement made in one never reaches the others.
- Level meaning misfits (`prob-level-meaning-misfits`): A level written for one kind of thing is applied to another, so it describes the wrong thing and raters guess what it means there.
- Measures not judged as measures (`prob-measure-quality-unjudged`): A metric or scale is used without anyone judging whether it measures what it is meant to, whether its results repeat, and whether its cost buys a distinction a decision needs.

### Ideals

- Defined once, applied everywhere (`ideal-defined-once-applied-everywhere`): A judgement is defined once and applied wherever it is needed through its parameters, and each application says what every value means for what it rates.
- Checkable levels (`ideal-checkable-levels`): Every value of every scale names what a rater can see in what it rates, so two raters with the same evidence reach the same level.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Measure rating: Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. | `measure-rating` | measurement-quality scale (`measurement-quality-scale`) | Measurement quality |
| Rating scales: Write each scale with its construct, object, domain, the fewest levels that separate decisions, a phrase and meaning per level and per area; check its form in code and rate it on rating quality. | `rating-scales` | rating_scale.py form check and rating-quality (`defined-levels-and-rating-quality`) | Rating quality |
| Metric application: An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words. | `metric-application` | Scale adaptation in rating_scale.py (`scale-adaptation`) | Rating quality |
| Content representation: One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations. | `content-representation` | One measure, medium as a parameter (`one-measure-medium-parameter`) | Measurement quality |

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

### Metrics

- Measurement quality (`metric-measurement-quality`): Ensures a measure is valid, reliable and economical, so that what it selects is what its owner would select.; `none`
- Rating quality (`metric-rating-quality`): Ensures a rating scale's levels describe the quality, separate the decisions its ratings feed, and lead two raters to the same level.; `none`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
