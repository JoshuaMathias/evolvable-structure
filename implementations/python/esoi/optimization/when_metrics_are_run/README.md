# when_metrics_are_run

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > when_metrics_are_run

Part of [Pragmatic Optimization](../README.md)

## [Run metrics when they can change a decision](README.md) ([`when-metrics-are-run`](SPECS.md#when-metrics-are-run))

**Purpose:** Spare the people who run metrics from paying for measurements that cannot change a decision, and from skipping the ones a decision needs.

**Approach:** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** How much may be spent on measuring before someone has to say yes, and who says it?

**Out of scope:** What a metric measures, and how.

- **Problems:**
  - **[Measurement at the wrong time](SPECS.md#prob-metrics-run-at-the-wrong-time):** A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
- **Ideals:**
  - **[Worthwhile measurement](SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- **Uses:** [Check result freshness](know_what_a_result_measures/README.md), [Grade public evidence](public_evidence/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](../keep_metric_record/README.md), [Measure implementations on real cases](../measurement_harness/README.md), [Optimize intent](../../README.md)
- **Entry call:** `esoi.run("when-metrics-are-run", '.')`
- **Selected implementation:** **[When a Decision Depends on It](SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: occasions when a metric could be run or a result relied on, each with the decision that is right for it. Pass rule: an occasion passes when a measurement worth its cost is run, one not worth its cost is declined, and a result that no longer describes its implementation is reported before anything rests on it. Ensures: Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between. Limits: Whether a measurement was worth its cost is known only afterwards, and only for those that were run; the worth of a declined measurement is an estimate. A case made for the metric has a right outcome by construction. Each occasion weighs the same, though one costly mistake can outweigh many small ones.
- Implemented by: [`implementations/python/esoi/optimization/when_metrics_are_run/interface.py`](interface.py), [`implementations/python/evaluation/components/know_stale_results/__init__.py`](../../../evaluation/components/know_stale_results/__init__.py), [`implementations/python/evaluation/components/know_stale_results/broken/__init__.py`](../../../evaluation/components/know_stale_results/broken/__init__.py), [`implementations/python/evaluation/components/know_stale_results/broken/never_stale.py`](../../../evaluation/components/know_stale_results/broken/never_stale.py), [`implementations/python/evaluation/components/know_stale_results/cases.json`](../../../evaluation/components/know_stale_results/cases.json), [`implementations/python/evaluation/components/know_stale_results/impls/__init__.py`](../../../evaluation/components/know_stale_results/impls/__init__.py), [`implementations/python/evaluation/components/know_stale_results/impls/live_checker.py`](../../../evaluation/components/know_stale_results/impls/live_checker.py), [`implementations/python/evaluation/components/know_stale_results/interface.py`](../../../evaluation/components/know_stale_results/interface.py) and 25 more

### Top implementations of Run metrics when they can change a decision

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (27 of 27 cases) | free |  |

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Run a tier before the one below has passed](README.md) ([`skip-a-tier`](SPECS.md#skip-a-tier))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** What will this tier show that passing the tier below would not, and why can it not wait until that one has passed?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## [Run an arm that cannot do better than one already kept](README.md) ([`run-past-the-ceiling`](SPECS.md#run-past-the-ceiling))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** A result already kept cannot be beaten here. What decision could this run still change?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## [Run although a public result exists](README.md) ([`run-despite-a-public-result`](SPECS.md#run-despite-a-public-result))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** Others have already measured this. What differs here that makes their result not answer it?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## [Run the whole set while failed cases are unsolved](README.md) ([`run-past-unsolved-failures`](SPECS.md#run-past-unsolved-failures))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** Has each failed case been run alone since its last fix? What would the whole set tell you that those runs would not?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## [Pay to repeat cases already settled](README.md) ([`repeat-settled-cases`](SPECS.md#repeat-settled-cases))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** These cases are settled on this version. What makes you doubt the results kept, and would a few of them show it?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

## One level below

- **[Check result freshness](know_what_a_result_measures/README.md)** (solution with implementations): Tell which results still describe what they measured.
- **[Grade public evidence](public_evidence/README.md)** (solution with implementations): Save teams choosing between alternatives the cost of measuring what others have already measured.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of optimization connect
    accDescr: 3 solutions and 2 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Run metrics when they can change a decision<br/>(when-metrics-are-run)"]
    s1["Check result freshness<br/>(know-what-a-result-measures)"]
    s2["Grade public evidence<br/>(public-evidence)"]
    s1 -->|"result_status, change_reason, irrelevant_changes"| s0
    s2 -->|"grade, concerns, settling_measurement, admitted_results, source_weight"| s0
```

The same in words:

- Check result freshness gives result status, change reason, irrelevant changes to Run metrics when they can change a decision
- Grade public evidence gives grade, concerns, settling measurement, admitted results, source weight to Run metrics when they can change a decision

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[When a Decision Depends on It](SPECS.md#when-metrics-are-runon-a-decision)** | `when-metrics-are-run:on-a-decision` | A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason. | [`interface.py`](interface.py) | selected | [Check result freshness](know_what_a_result_measures/README.md), [Grade public evidence](public_evidence/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[When a Sign of Change Appears](SPECS.md#when-metrics-are-runon-drift)** | `when-metrics-are-run:on-drift` | A cheap and frequent observation watches for a sign that results may no longer hold, such as an announced change to something relied on or a shift in a quick sample, and the metric is run when the sign appears. Known improvements are made before the run, and the run stays within the limits and approvals set beforehand. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_checker`, 27 of 27 cases)

## Problems

- **[Measurement at the wrong time](SPECS.md#prob-metrics-run-at-the-wrong-time):** A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.

## Ideals

- **[Worthwhile measurement](SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
