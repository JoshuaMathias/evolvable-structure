# Settle what counts as evidence

**Purpose:** Settle what counts as enough evidence, and what counts as the best alternative, for an intent's owner and for every solution that measures on the owner's behalf.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement Quality](../README.md) > Settle what counts as evidence

Part of [Measurement Quality](../README.md)

## [Settle what counts as evidence](README.md) ([`epistemology`](SPECS.md#epistemology))

**Approach:** Judge on all the evidence reasonably reachable, compare alternatives by number and say how sure the comparison is, hear the views that would disagree, and name the context a result holds in.

**Application question:** Is there a cost to a wrong decision here that the intent's ideals do not already show?

**Out of scope:** What is true in an intent's own subject matter.

- **Problems:**
  - **[Evidence standard left unsettled](../SPECS.md#prob-evidence-standard-decided-by-no-one):** How much data is enough, how sure a comparison must be, whose views count and what context a result holds in are settled separately for each measure, or left unsettled, instead of following from how the owner judges what is true.
  - **[Data coverage unchecked](../SPECS.md#prob-data-coverage-unchecked):** Nothing records how much of the reachable data a judgement used (cases, sources, recorded outcomes, public results), so a metric or rating can rest on the data at hand while far more was reachable at reasonable cost.
  - **[Perspectives unrecorded](../SPECS.md#prob-perspectives-unrecorded):** Which perspectives were considered in specifying a solution or judging a measure, and which that would judge differently were missing, is not recorded, so a measure can reflect one position while appearing neutral.
- **Ideals:**
  - **[Whole evidence in context](../SPECS.md#ideal-whole-evidence):** A judgement rests on as much of the reachable data as is reasonable, from every perspective that would judge differently, with each claim held in the context it was seen from.
  - **[Worthwhile measurement](../../../../../when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- **Uses:** [Evolve a philosophy](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy)
- **Used by:** [Set measure priorities from ideals](../measurement_philosophy/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Value of Information from the Four Values](SPECS.md#epistemologyvalue-of-information):** Decides the evidence standard by rule from the intent. Data is enough when collecting more would cost more than the loss expected from deciding wrongly. That loss comes from the stakes: derived from the priority of the ideals the decision serves and from how far up the intent hierarchy the solution sits, marked as estimated until a person gives them, and replaced by an override. The comparison is a paired sequential test that stays valid however often it is looked at, at a confidence set by the stakes. The perspectives are those of each ideal's stakeholders plus one that would disagree, drafted by a model for a person to correct. The context is the cases and raters recorded with the result.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-settle-what-counts-as-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../../../../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: decisions whose right standard is known: first cases made for the metric (an intent whose right standard is known by construction), then the owner's recorded corrections of a selection, a rating or a weight, then decisions judged by their intent owners. Each case holds the intent, the decision and the standard the owner chose. Pass rule: a case passes when the standard the implementation decides is the one the owner chose. Two standards are the same when they bound the data, compare and set confidence, pick perspectives and set context the same way. A repeat of the case must also decide the same standard. Ensures: Ensures the evidence standard the implementation decides is the one the intent's owner would have chosen for the same decision, and that it is the same each time. Limits: The owner's recorded corrections are too few to run the thirty-correction tier (see the milestone owner-corrections-fixture). A case made for the metric has a right answer by construction, which a real decision lacks. A correction records what the owner chose and not the standard that produced the choice.
    - **[Check answers against labels](../../../../../measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The labelled cases are the owner's corrections of a selection, a rating or a weight, each labelled with the standard the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's choice and any standard the owner states would have done as well. No implementation learns from the cases, so there are no splits.

### Top implementations of Settle what counts as evidence

| Implementation | Result | In use |
|---|---|---|
| Value of Information from the Four Values (`value-of-information`) | not measured | selected |
| Model-Drafted Standard, Owner Reviewed (`model-drafted-standard`) | not measured |  |
| One House Standard (`house-standard`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-settle-what-counts-as-evidence)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Value of Information from the Four Values](SPECS.md#epistemologyvalue-of-information)** | `epistemology:value-of-information` | Decides the evidence standard by rule from the intent. Data is enough when collecting more would cost more than the loss expected from deciding wrongly. That loss comes from the stakes: derived from the priority of the ideals the decision serves and from how far up the intent hierarchy the solution sits, marked as estimated until a person gives them, and replaced by an override. The comparison is a paired sequential test that stays valid however often it is looked at, at a confidence set by the stakes. The perspectives are those of each ideal's stakeholders plus one that would disagree, drafted by a model for a person to correct. The context is the cases and raters recorded with the result. | no code yet | selected | [Evolve a philosophy](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy) |
| **[Model-Drafted Standard, Owner Reviewed](SPECS.md#epistemologymodel-drafted-standard)** | `epistemology:model-drafted-standard` | A model reads the intent (its vision, ideals and the owner's Background) and writes each part of the evidence standard as prose with numbers: how much data is enough, the comparison and how sure it must be, the perspectives that would disagree and the context a result holds in. The owner reviews it and keeps or changes it. No rule derives any part, so each decision is the model's reading of the intent at the time it is asked. | no code yet |  | none |
| **[One House Standard](SPECS.md#epistemologyhouse-standard)** | `epistemology:house-standard` | One evidence standard written once and applied to every decision of every intent, whatever the stakes: a fixed amount of data, one comparison at one confidence, a fixed set of perspectives and a fixed record of context. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-settle-what-counts-as-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement Quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
