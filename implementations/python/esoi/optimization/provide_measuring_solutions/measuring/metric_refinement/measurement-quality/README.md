# Measurement Quality

**Vision statement [human]:** All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.

Breadcrumb: [Top](../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../README.md) > [Measuring Solutions](../../README.md) > Measurement Quality

This sub-intent arises as the implementation `metric-refinement:metric-hierarchy` of its parent intent [`measuring`](../../README.md).

**Opportunities:** A measure of one role (does this writing convey what its owner means?) could serve every intent where content plays that role, so a refinement made for one reaches the rest; a person could judge their own practice records with the same defined levels an AI uses.

**Owner [human]:** Joshua Mathias

**Background [human]:** From Joshua's dissertation proposal, researcher positionality (2026): "My personal epistemological values directly influenced the study's methods. These values were influenced by my life experience and define how I evaluate objective truth (I consider objectivity to be relative and contextual). My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives. The greatest transformation of my life resulted in these values, when I realized I had dedicated my life towards a mistaken, biased spiritual belief. When this realization hit, I turned to my experience with machine learning experiments, which taught me the value of statistical comparisons to make decisions. I found myself dissatisfied with bias in scientific research and existing methods for evaluating theories and paradigms." The same proposal names his bias and mitigates it through method: experience "enables effective qualitative coding through subjective understanding and comparison, but experience also introduces bias", offset by quantitative ranking across cases and by letting participants propose what is counted.

**Description:** The root intent for metrics: each metric is a solution here, separate from the intent of the solution it serves, refined until its result reflects how likely that solution fulfills its role toward its intent's ideals, and reused through its parameters.

## How the solutions fit together

Rate a measure's specification holds every measure to the vision and is the intent's authoritative metric, and it makes its result a probability in the statistical sense, with its uncertainty, through the sub-intent Calibrated Likelihood. Define rating scales gives a rater levels that each state a degree of that likelihood the rater can check. It checks that two raters reach the same level through Compare second readings, and the rating of a measure is also put to a second reading, to count how far that rating repeats. Define rating scales lets one measure serve every intent where a solution plays the same role, by calling Apply a measure across intents, each application saying what each level means for its own role and ideals. Measure content representation is the first measure built this way. Whether a measure splits is decided only when a role shows a different definition of best. Set measure priorities from ideals decides how strongly each of a solution's measures counts and how certain each stage of its cascade must be, from the evidence standard set by Settle what counts as evidence and the owner's four values. Weigh metric parts turns what Set measure priorities from ideals decides into the weights, level meanings and pass bars of metrics. Hold knowledge in context stores each knowledge row together with the perspective and context in which it holds.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Measurement Quality connect
    accDescr: 6 solutions and 5 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Settle what counts as evidence<br/>(epistemology)"]
    s1["Rate a measure's specification<br/>(measure-rating)"]
    s2["Set measure priorities from ideals<br/>(measurement-philosophy)"]
    s3["Apply a measure across intents<br/>(metric-application)"]
    s4["Define rating scales<br/>(rating-scales)"]
    s5["Compare second readings<br/>(second-reading)"]
    s0 -->|"data_bound, comparison, confidence, error_spent_per_look, switching_tier, finest_difference, pass_certainty, perspectives, context, share_reasons, bias_offsets"| s2
    s3 -->|"applied_scale"| s4
    s4 -->|"form_problems, rating_quality"| s1
    s5 -->|"agreement, agreement_range, disagreed_cases, kappa, kappa_range"| s1
    s5 -->|"agreement, agreement_range, disagreed_cases, kappa, kappa_range"| s4
```

The same in words:

- Settle what counts as evidence gives data bound, comparison, confidence, error spent per look, switching tier, finest difference, pass certainty, perspectives, context, share reasons, bias offsets to Set measure priorities from ideals
- Apply a measure across intents gives applied scale to Define rating scales
- Define rating scales gives form problems, rating quality to Rate a measure's specification
- Compare second readings gives agreement, agreement range, disagreed cases, kappa, kappa range to Rate a measure's specification
- Compare second readings gives agreement, agreement range, disagreed cases, kappa, kappa range to Define rating scales

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
area_ratings, number, passes = content_representation(content, stated_purpose, medium=medium, owner=owner, audience=audience, area_meanings=area_meanings)
row_with_context = contextual_knowledge(claim, kind, source, knowledge_row=knowledge_row, context=context)
data_bound, comparison, confidence, error_spent_per_look, switching_tier, finest_difference, pass_certainty, perspectives, context, share_reasons, bias_offsets = epistemology(intent, decision, stakes=stakes, override=override)
measure_measurement_quality(rated_measure=rated_measure, perspective=perspective, holder=holder)
area_ratings, computed_number, passes = measure_rating(measure_specification, recorded_runs, measure=measure, intended_measurement=intended_measurement, rater=rater, scale=scale, perspective=perspective, holder=holder)
measure_rating_quality(rated_scale=rated_scale, perspective=perspective, holder=holder)
priorities, required_certainty = measurement_philosophy(solution, decision, evidence_standard, override=override, meanings=meanings)
applied_scale = metric_application(application_text, applied_measure=applied_measure, object=object, owner=owner, audience=audience, area_meanings=area_meanings, tighter_pass=tighter_pass)
form_problems, rating_quality = rating_scales(metric, scale=scale, rated_object=rated_object)
agreement, agreement_range, disagreed_cases, kappa, kappa_range = second_reading(readings, levels, first_reader=first_reader, second_reader=second_reader, sample=sample)
```

## Problems and ideals

**Problems**

- **[Role left out of the metric](SPECS.md#prob-role-left-out):** A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
- **[Judgement defined per use](SPECS.md#prob-judgement-defined-per-use):** Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.
- **[Level meaning misfits](SPECS.md#prob-level-meaning-misfits):** A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
- **[Measures not judged as measures](SPECS.md#prob-measure-quality-unjudged):** A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
- **[Knowledge without its context](SPECS.md#prob-knowledge-context-unstated):** A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.
- **[Data coverage unchecked](SPECS.md#prob-data-coverage-unchecked):** Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
- **[Perspectives unrecorded](SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
- **[Evidence standard left unsettled](SPECS.md#prob-evidence-standard-decided-by-no-one):** How much data is enough, how sure a comparison must be, whose views count and what context a result holds in are settled separately for each measure, or left unsettled, instead of following from how the owner judges what is true.
- **[Measure priorities invented](SPECS.md#prob-priorities-invented-per-metric):** How much each part of a solution's measures counts, and how sure each check must be before a costlier one is run, are set without the reasons the solution's ideals would give.

**Ideals**

- **[Role reflected](SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **[Defined once, applied everywhere](SPECS.md#ideal-defined-once-applied-everywhere):** A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
- **[Checkable levels](SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
- **[Whole evidence in context](SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.

## Solutions

### [Measure content representation](content_representation/README.md) ([`content-representation`](content_representation/SPECS.md#content-representation))

**Purpose:** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.

**Approach:** One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations.

**Application question:** What content do you make, for whom, and what must it convey?

**Out of scope:** Reach and results of the content, which each channel measures.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Judgement defined per use](SPECS.md#prob-judgement-defined-per-use):** Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.
  - **[Metric measures a stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Defined once, applied everywhere](SPECS.md#ideal-defined-once-applied-everywhere):** A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
  - **[Role reflected](SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **Uses:** [Evolve without breaking dependents](../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Entry call:** No entry declared
- **Selected implementation:** **[One Measure, Medium as a Parameter](content_representation/SPECS.md#content-representationone-measure-medium-parameter):** content-quality is the measure; writing-quality is its application for words, shared by its own applications (specification quality, site language, public pieces). Selected because: the simplest that serves every current use (principle 12); only words are rated today.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](content_representation/SPECS.md#metric-for-measure-content-representation):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the content-quality measure and its applications (writing-quality, specification-quality, site language). Intended measurement: how likely content conveys its meaning to its audience. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Hold knowledge in context](contextual_knowledge/README.md) ([`contextual-knowledge`](contextual_knowledge/SPECS.md#contextual-knowledge))

**Purpose:** Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.

**Approach:** Add a perspective and a context to each knowledge row; when two rows conflict, compare their contexts before their sources; carry both into any metric case or rating that uses the row; each knowledge item holds one perspective, a person's or a domain's, and similar claims from distinct perspectives are separate items, each written from its own perspective.

**Application question:** Where, and for whom, has this held true?

**Out of scope:** Deciding which context is right; contexts are compared by the solution's metric.

- **Problems:**
  - **[Knowledge without its context](SPECS.md#prob-knowledge-context-unstated):** A knowledge row states a claim, its kind and its source, but not the perspective and context in which it holds, so when two rows conflict nothing says whether they disagree or hold in different contexts, and a claim true in one context is applied in another.
  - **[Perspectives unrecorded](SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
  - **[Results untrusted](../../../../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- **Ideals:**
  - **[Whole evidence in context](SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
- **Uses:** [Evolve a data model](../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Entry call:** No entry declared
- **Selected implementation:** **[A Context Column in knowledge.csv](contextual_knowledge/SPECS.md#contextual-knowledgecontext-field):** `perspective` and `context` columns read by the knowledge reader and shown in generated pages. Built (2026-12-15): the reader, the SPECS.md bullets, `esoi knowledge add --perspective/--context` and the library's knowledge template carry it; a row without it stays valid, with no finding yet. Selected because: the only implementation.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](contextual_knowledge/SPECS.md#metric-for-hold-knowledge-in-context):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the knowledge rows of an intent, through their perspective and context fields. Intended measurement: which of two conflicting rows holds here. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Settle what counts as evidence](epistemology/README.md) ([`epistemology`](epistemology/SPECS.md#epistemology))

**Purpose:** Settle what counts as enough evidence, and what counts as the best alternative, for an intent's owner and for every solution that measures on the owner's behalf.

**Approach:** Judge on all the evidence reasonably reachable, compare alternatives by number and say how sure the comparison is, hear the views that would disagree, and name the context a result holds in.

**Application question:** What would a wrong decision cost here?

**Out of scope:** What is true in an intent's own subject matter.

- **Problems:**
  - **[Evidence standard left unsettled](SPECS.md#prob-evidence-standard-decided-by-no-one):** How much data is enough, how sure a comparison must be, whose views count and what context a result holds in are settled separately for each measure, or left unsettled, instead of following from how the owner judges what is true.
  - **[Data coverage unchecked](SPECS.md#prob-data-coverage-unchecked):** Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
  - **[Perspectives unrecorded](SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
- **Ideals:**
  - **[Whole evidence in context](SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
  - **[Worthwhile measurement](../../../../when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- **Uses:** [Evolve a philosophy](../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy)
- **Used by:** [Set measure priorities from ideals](measurement_philosophy/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Value of Information from the Four Values](epistemology/SPECS.md#epistemologyvalue-of-information):** Decides the evidence standard by rule from the intent. Data is enough when collecting more would cost more than the loss expected from deciding wrongly. That loss comes from the stakes: derived from the priority of the ideals the decision serves and from how far up the intent hierarchy the solution sits, marked as estimated until a person gives them, and replaced by an override. The comparison is a paired sequential test that stays valid however often it is looked at, at a confidence set by the stakes. The perspectives are those of each ideal's stakeholders plus one that would disagree, drafted by a model for a person to correct. The context is the cases and raters recorded with the result.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](epistemology/SPECS.md#metric-for-settle-what-counts-as-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../../../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: decisions whose right standard is known: first cases made for the metric (an intent whose right standard is known by construction), then the owner's recorded corrections of a selection, a rating or a weight, then decisions judged by their intent owners. Each case holds the intent, the decision and the standard the owner chose. Pass rule: a case passes when the standard the implementation decides is the one the owner chose. Two standards are the same when they bound the data, compare and set confidence, pick perspectives and set context the same way. A repeat of the case must also decide the same standard. Ensures: Ensures the evidence standard the implementation decides is the one the intent's owner would have chosen for the same decision, and that it is the same each time. Limits: The owner's recorded corrections are too few to run the thirty-correction tier (see the milestone owner-corrections-fixture). A case made for the metric has a right answer by construction, which a real decision lacks. A correction records what the owner chose and not the standard that produced the choice.
    - **[Check answers against labels](../../../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The labelled cases are the owner's corrections of a selection, a rating or a weight, each labelled with the standard the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's choice and any standard the owner states would have done as well. No implementation learns from the cases, so there are no splits.

### [Measure measurement quality](measure_measurement_quality/README.md) ([`measure-measurement-quality`](measure_measurement_quality/SPECS.md#measure-measurement-quality))

**Purpose:** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

**Approach:** Rate each measure's validity, reliability and economy, each with a reason, and combine the three ratings into one weighted number that passes or fails.

**Application question:** Which measure is being rated?

**Out of scope:** Judging a measure from the results of running it.

**Inherited:** knowledge, metrics from measure-by-perspective

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Latest result:** not measured yet
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](../../SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Rate a measure's specification](measure_rating/README.md) ([`measure-rating`](measure_rating/SPECS.md#measure-rating))

**Purpose:** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Approach:** Rate the measure's specification, and its recorded runs where they exist, on the measurement-quality scale; fix what the reasons name before measuring with it. Alongside the three areas, record the measure's coverage: the reachable data (cases, sources, outcomes, public results) and the share used, and the perspectives considered and those named as missing that would judge differently.

**Application question:** What measure do you rely on, and what is it meant to measure?

**Out of scope:** Ranking the implementations the measure is for; that is the measure's own job.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Role left out of the metric](SPECS.md#prob-role-left-out):** A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
  - **[Measures not judged as measures](SPECS.md#prob-measure-quality-unjudged):** A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
  - **[Data coverage unchecked](SPECS.md#prob-data-coverage-unchecked):** Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
  - **[Perspectives unrecorded](SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
  - **[Metric measures a stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Checkable levels](SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
  - **[Role reflected](SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
  - **[Whole evidence in context](SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
- **Uses:** [Define rating scales](rating_scales/README.md), [Compare second readings](second_reading/README.md), [Weigh metric parts](../../../../measurement_harness/weighing/README.md), [Evolve without breaking dependents](../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents), [Calibrate likelihoods](likelihood_calibration/SPECS.md#likelihood-calibration), [Measure likelihood calibration](likelihood_calibration/SPECS.md#measure-likelihood-calibration), [Observe outcomes of results](likelihood_calibration/SPECS.md#outcome-observation)
- **Entry call:** No entry declared
- **Selected implementation:** **[Measurement-Quality Scale](measure_rating/SPECS.md#measure-ratingmeasurement-quality-scale):** The named scale measurement-quality (validity 0.5, reliability 0.25, economy 0.25; five levels; pass and floor Sound). Selected because: the only one with five defined levels in three areas.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](measure_rating/SPECS.md#metric-for-rate-a-measures-specification):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: each measure of the intent. Intended measurement: whether its result shows that the solution measured fulfils its role. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Rate scale levels](measure_rating_quality/README.md) ([`measure-rating-quality`](measure_rating_quality/SPECS.md#measure-rating-quality))

**Purpose:** Give people who rely on a rating scale levels they can trust to guide their decisions.

**Approach:** Improve a scale by rating its levels with a reason for each and checking them against how two raters rate the same items.

**Application question:** Which rating scale do you want rated?

**Inherited:** knowledge, metrics from measure-by-perspective

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Latest result:** not measured yet
- **Metric (inherited from measure-by-perspective):** **[Measure the share of tries that turned out right](../../SPECS.md#metric-for-measure-from-a-perspective):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Set measure priorities from ideals](measurement_philosophy/README.md) ([`measurement-philosophy`](measurement_philosophy/SPECS.md#measurement-philosophy))

**Purpose:** Make a solution's measure priorities and each stage's required certainty follow what its ideals ask, so that no priority or stage threshold is set by hand.

**Approach:** Count each measure as much as the ideals it serves, and raise the certainty each stage requires with the stage's cost, up to a last stage set by the cost of a wrong result.

**Application question:** What matters to you here that hasn't been said yet?

**Out of scope:** What a solution's ideals should be, how much data a decision needs, and whose views count. The certainty itself is not decided here: it is read from the evidence standard.

- **Problems:**
  - **[Measure priorities invented](SPECS.md#prob-priorities-invented-per-metric):** How much each part of a solution's measures counts, and how sure each check must be before a costlier one is run, are set without the reasons the solution's ideals would give.
  - **[Role left out of the metric](SPECS.md#prob-role-left-out):** A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
- **Ideals:**
  - **[Role reflected](SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
  - **[Worthwhile measurement](../../../../when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- **Uses:** [Settle what counts as evidence](epistemology/README.md), [Evolve a philosophy](../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy)
- **Used by:** [Weigh metric parts](../../../../measurement_harness/weighing/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Ideals-Derived Priorities with Certainty by Stage](measurement_philosophy/SPECS.md#measurement-philosophyideals-derived-priorities):** Each measure of success counts as strongly as the ideals it serves, in proportion to how much of each ideal it covers (read from the problem, ideal and solution links already specified), and a cost counts against the solution. Each stage of the cascade (an ordered check, cheapest first) requires more certainty than the one before, in step with its cost, and the last requires the certainty the evidence standard sets from the cost of a wrong result. When the ideals are too thin to rank the measures, the priorities are flat and the output says so.
- **Latest result:** not measured yet
- **Metric:** **[Measure implementations on real cases](measurement_philosophy/SPECS.md#metric-for-set-measure-priorities-from-ideals):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../../../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: solutions whose measures have a right order. Three sources, in this order. First, cases made for the metric. Second, the owner's recorded corrections of a weight or a ranking. Third, solutions whose owners judge the order. Each case holds the solution, its ideals and measures, and the order the owner chose. The made cases cover four situations. A measure serving two ideals counts more than one serving one. A cost counts against a measure. A solution with thin ideals gets flat priorities, marked as flat. Stage certainty rises with the stage's cost and reaches the evidence standard's at the last stage. Pass rule: a case passes when the priorities the implementation decides put the measures in the owner's order. A thin-ideals case must be reported as flat, not given a guessed order. Every stage's certainty must be at least the previous stage's, and the last must equal the evidence standard's. Ensures: the priorities and stage certainties the implementation decides are the ones the solution's owner would have chosen from the solution's own ideals. Limits: the owner's recorded corrections of a weight are still too few to fill the thirty-correction tier. A case made for the metric has a right order by construction, which a real solution lacks. A correction records the order the owner chose, not the ideals that produced it.
    - **[Check answers against labels](../../../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The labelled cases are the owner's corrections of a weight or a ranking of measures, each labelled with the order the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's order and any order the owner states would have done as well. No implementation learns from the cases, so there are no splits.

### [Apply a measure across intents](metric_application/README.md) ([`metric-application`](metric_application/SPECS.md#metric-application))

**Purpose:** Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.

**Approach:** An application names the measure it applies and gives only what differs; the library merges them and reports an area left on the measure's own words.

**Application question:** What do you want to rate, and for whom does it have to be good?

**Out of scope:** Changing the measure itself: a change every application needs is made in the measure.

- **Problems:**
  - **[Judgement defined per use](SPECS.md#prob-judgement-defined-per-use):** Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.
  - **[Level meaning misfits](SPECS.md#prob-level-meaning-misfits):** A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
  - **[Metric measures a stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Checkable levels](SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
  - **[Defined once, applied everywhere](SPECS.md#ideal-defined-once-applied-everywhere):** A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
  - **[Role reflected](SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **Uses:** [Evolve without breaking dependents](../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Define rating scales](rating_scales/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Scale Adaptation in rating_scale.py](metric_application/SPECS.md#metric-applicationscale-adaptation):** A scale text or CSV that starts with a named measure (`writing-quality; ...`, or a `builds on` row) replaces that measure's parts; values fixed, pass only raised; commits 82da7c1, 66e9d3f. Selected because: the only implementation.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](metric_application/SPECS.md#metric-for-apply-a-measure-across-intents):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: one application of a measure (its scale text or CSV with the meanings it gives each level). Intended measurement: what the measure applied rates. Scale: rating-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Define rating scales](rating_scales/README.md) ([`rating-scales`](rating_scales/SPECS.md#rating-scales))

**Purpose:** Show readers how likely each rated thing is to fulfill its role, in a form a rater can see and a reader can dispute.

**Approach:** Define each scale by what it rates, the fewest levels that separate decisions, and a phrase and meaning for every level and area, then rate the scale on rating quality.

**Application question:** What do you want to rate?

**Out of scope:** Deciding what the rated thing is worth; scoring anything that has no defined levels.

- **Problems:**
  - **[Role left out of the metric](SPECS.md#prob-role-left-out):** A metric is written from what is easy to count rather than from the solution's role and the ideals that role serves, so its result can rise while the likelihood that the solution fulfills its role does not.
  - **[Level meaning misfits](SPECS.md#prob-level-meaning-misfits):** A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
  - **[Measures not judged as measures](SPECS.md#prob-measure-quality-unjudged):** A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
  - **[Metric measures a stand-in](../../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Checkable levels](SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
  - **[Role reflected](SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **Uses:** [Apply a measure across intents](metric_application/README.md), [Compare second readings](second_reading/README.md), [Evolve without breaking dependents](../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Choose approaches by likelihood](../../../../../understanding/approach_choice/README.md), [Write specifications](../../../../../understanding/specification_writing/README.md), [Measure leverage](../../leverage/README.md), [Refine metrics toward owner value](../README.md), [Measure screen quality](../../screen_quality/README.md), [Measure structure fit](../../structure_fit/README.md), [Rate a measure's specification](measure_rating/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[rating_scale.py Form Check and Rating-Quality](rating_scales/SPECS.md#rating-scalesdefined-levels-and-rating-quality):** Checks a scale's form in code (the parser refuses an undefined part, and problem() reports a missing area meaning) and leaves judgement to rating-quality, which applies measurement-quality to the scale, so rating effort goes only to what code cannot check. Selected because: the only implementation.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](rating_scales/SPECS.md#metric-for-define-rating-scales):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: each rating scale. Intended measurement: what the scale rates. Scale: rating-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human. Agreement of two raters on the same items is Second reading.

### [Compare second readings](second_reading/README.md) ([`second-reading`](second_reading/SPECS.md#second-reading))

**Purpose:** Give metric owners and anyone choosing between options evidence that a label, grade or verdict does not depend on which reader gave it.

**Approach:** Compare each reading in a sample with an independent second reading, and report how often the two differ.

**Application question:** Who else could judge this without knowing what the first person said?

**Out of scope:** What the readings mean, which the metric that uses them decides; and how many readings to sample, which is settled elsewhere by stopping once the range is narrow enough.

- **Problems:**
  - **[Measures not judged as measures](SPECS.md#prob-measure-quality-unjudged):** A metric or scale is used without anyone judging whether its result reflects how likely the measured solution fulfills its role toward its ideals, whether its results repeat, and whether its cost buys a distinction a decision needs.
  - **[Results untrusted](../../../../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- **Ideals:**
  - **[Checkable levels](SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
  - **[Trustworthy evidence](../../../../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- **Uses:** [Evolve Python code](../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Rate a measure's specification](measure_rating/README.md), [Define rating scales](rating_scales/README.md)
- **Entry call:** `esoi.run("second-reading", ...)`
- **Selected implementation:** **[Weighted Kappa with a Bootstrap Interval](second_reading/SPECS.md#second-readingkappa-bootstrap):** weighted_kappa measures agreement between two raters' levels on a scale, and bootstrap_interval gives its percentile bootstrap interval at stats.CONFIDENCE (95 percent, the one level every interval of the library shares) with a fixed seed, so it is the same every time.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](second_reading/SPECS.md#metric-for-compare-second-readings):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the Second reading method as specified. Intended measurement: whether two readers agree beyond chance. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Calibrated Likelihood](likelihood_calibration/README.md)** (sub-intent): Every metric's result is a probability in the statistical sense, with its uncertainty, so results mean the same chance across metrics.
- **[Measure content representation](content_representation/README.md)** (solution with implementations): Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
- **[Hold knowledge in context](contextual_knowledge/README.md)** (solution with implementations): Hold each piece of knowledge in the context it was seen from, so objectivity stays relative and contextual.
- **[Settle what counts as evidence](epistemology/README.md)** (solution with implementations): Settle what counts as enough evidence, and what counts as the best alternative, for an intent's owner and for every solution that measures on the owner's behalf.
- **[Measure measurement quality](measure_measurement_quality/README.md)** (solution with implementations): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- **[Rate scale levels](measure_rating_quality/README.md)** (solution with implementations): Give people who rely on a rating scale levels they can trust to guide their decisions.
- **[Set measure priorities from ideals](measurement_philosophy/README.md)** (solution with implementations): Make a solution's measure priorities and each stage's required certainty follow what its ideals ask, so that no priority or stage threshold is set by hand.
- **[Apply a measure across intents](metric_application/README.md)** (solution with implementations): Let one measure of a role serve every intent where a solution plays that role, in each one's own terms.
- **[Define rating scales](rating_scales/README.md)** (solution with implementations): Show readers how likely each rated thing is to fulfill its role, in a form a rater can see and a reader can dispute.
- **[Compare second readings](second_reading/README.md)** (solution with implementations): Give metric owners and anyone choosing between options evidence that a label, grade or verdict does not depend on which reader gave it.

## Specification files

- Specifications beside the code: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation](content_representation/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/contextual_knowledge](contextual_knowledge/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/epistemology](epistemology/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality](measure_measurement_quality/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating](measure_rating/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating_quality](measure_rating_quality/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy](measurement_philosophy/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/metric_application](metric_application/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales](rating_scales/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/second_reading](second_reading/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
