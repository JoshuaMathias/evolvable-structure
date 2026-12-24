# Measure implementations on real cases

**Purpose:** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > Measure implementations on real cases

Part of [Pragmatic Optimization](../README.md)

## [Measure implementations on real cases](README.md) ([`measurement-harness`](SPECS.md#measurement-harness))

**Approach:** Run every implementation on the same cases, drawn in the shares users meet them and run through the path users take. Fail the run on any must-never-fail case, check against cases held out from tuning, and keep each result with what produced it.

**Application question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?

**Out of scope:** What a metric should value, which the intent owner sets in the metric's specification. Also what should follow from a result: a result says how an implementation performed, and nothing more.

- **Problems:**
  - **[Best alternative unknown](../../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
  - **[Results untrusted](../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Measurement of a copy](SPECS.md#prob-evaluation-detached-from-shipped-code):** What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.
  - **[Simulation compared as real](../SPECS.md#prob-simulated-arm-false-loss):** A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.
  - **[Metric measures a stand-in](../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Compare implementations by metric](../leaderboard/README.md), [Run metrics when they can change a decision](../when_metrics_are_run/README.md), [Test metrics with known-worse implementations](discriminating_cases/README.md), [Check promises with scripts](scripted_check/README.md), [Meter case resources](resource_metering/README.md), [Check returned sets against references](reference_set_check/README.md), [Check answers against labels](labelled_answer_check/README.md), [Prefer outputs pairwise](pairwise_preference/README.md), [Replay real use](real_use_replay/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](../keep_metric_record/README.md), [Promote the best implementation](../promote_the_winner/README.md), [Verify dependent systems](../../runtime/consumer_check/README.md), [Optimize intent](../../README.md), [Operate ESOI](../../README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("measurement-harness", '.')`
- **Selected implementation:** **[Cases Kept beside the Implementation](SPECS.md#measurement-harnesscomponent-harness):** Each solution's metric is kept in the same repository as its implementations: its cases, its scorer, and for each implementation the call by which its dependents use it. Because cases and implementation are versioned together, a result is tied to the exact form of both. What a run spends is counted as it runs and enters the one number by the weights written beforehand. A run declared offline is refused any call to a model or connection to a network, and a model's earlier answers can be replayed, so measuring again need not spend again. People's corrections to cases are kept apart from what AI wrote.
- **Metric:** **[Reproduce results from kept records](SPECS.md#metric-for-measure-implementations-on-real-cases):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
  - **Formula:** [(measure-provenance-completeness, 1)]
  - **Measured by:**
    - **[Reproduce results from kept records](../provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/agent_trial.py`](agent_trial.py), [`implementations/python/esoi/optimization/measurement_harness/arm_loading.py`](arm_loading.py), [`implementations/python/esoi/optimization/measurement_harness/balance.py`](balance.py), [`implementations/python/esoi/optimization/measurement_harness/case_choice.py`](case_choice.py), [`implementations/python/esoi/optimization/measurement_harness/case_corrections.py`](case_corrections.py), [`implementations/python/esoi/optimization/measurement_harness/case_count.py`](case_count.py), [`implementations/python/esoi/optimization/measurement_harness/case_loading.py`](case_loading.py), [`implementations/python/esoi/optimization/measurement_harness/check_guards.py`](check_guards.py) and 62 more

### Top implementations of Measure implementations on real cases

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_harness` | 100% (33 of 33 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Reproduce results from kept records](SPECS.md#metric-for-measure-implementations-on-real-cases)**. Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Test metrics with known-worse implementations](discriminating_cases/README.md)** (solution with implementations): Show that a metric can tell a better implementation from a worse one.
- **[Check answers against labels](labelled_answer_check/README.md)** (solution with implementations): Show the people who rely on an implementation's answers how well it does on cases it has not seen.
- **[Prefer outputs pairwise](pairwise_preference/README.md)** (solution with implementations): Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.
- **[Replay real use](real_use_replay/README.md)** (solution with implementations): Show developers and reviewers whether a system serves what people actually asked, rather than what its authors imagined.
- **[Check returned sets against references](reference_set_check/README.md)** (solution with implementations): Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.
- **[Meter case resources](resource_metering/README.md)** (solution with implementations): Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.
- **[Check promises with scripts](scripted_check/README.md)** (solution with implementations): Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
- **[Weigh metric parts](weighing/README.md)** (solution with implementations): Give every value between 0 and 1 in a metric a meaning and a source.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of optimization connect
    accDescr: 8 solutions and 7 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Measure implementations on real cases<br/>(measurement-harness)"]
    s1["Test metrics with known-worse implementations<br/>(discriminating-cases)"]
    s2["Check answers against labels<br/>(labelled-answer-check)"]
    s3["Prefer outputs pairwise<br/>(pairwise-preference)"]
    s4["Replay real use<br/>(real-use-replay)"]
    s5["Check returned sets against references<br/>(reference-set-check)"]
    s6["Meter case resources<br/>(resource-metering)"]
    s7["Check promises with scripts<br/>(scripted-check)"]
    s1 -->|"rated_lower"| s0
    s2 -->|"case_answers, accepted_share, confusions"| s0
    s3 -->|"case_preferences, win_share, order_agreement"| s0
    s4 -->|"verdicts, tag_agreement, model_agreement_with_a_person"| s0
    s5 -->|"case_verdicts, passed_share, missed_items, forbidden_items_returned, share_of_needed_items_returned, share_of_returned_items_that_were_needed, lists_agreement"| s0
    s6 -->|"seconds, model_calls, money, time_kept, cost_kept, within_bounds_share, cases_over_a_bound, unstable_cases"| s0
    s7 -->|"script_results, passed_share, clause_coverage, unscripted_clauses, regressions, disagreeing_scripts"| s0
```

The same in words:

- Test metrics with known-worse implementations gives rated lower to Measure implementations on real cases
- Check answers against labels gives case answers, accepted share, confusions to Measure implementations on real cases
- Prefer outputs pairwise gives case preferences, win share, order agreement to Measure implementations on real cases
- Replay real use gives verdicts, tag agreement, model agreement with a person to Measure implementations on real cases
- Check returned sets against references gives case verdicts, passed share, missed items, forbidden items returned, share of needed items returned, share of returned items that were needed, lists agreement to Measure implementations on real cases
- Meter case resources gives seconds, model calls, money, time kept, cost kept, within bounds share, cases over a bound, unstable cases to Measure implementations on real cases
- Check promises with scripts gives script results, passed share, clause coverage, unscripted clauses, regressions, disagreeing scripts to Measure implementations on real cases

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Cases Kept beside the Implementation](SPECS.md#measurement-harnesscomponent-harness)** | `measurement-harness:component-harness` | Each solution's metric is kept in the same repository as its implementations: its cases, its scorer, and for each implementation the call by which its dependents use it. Because cases and implementation are versioned together, a result is tied to the exact form of both. What a run spends is counted as it runs and enters the one number by the weights written beforehand. A run declared offline is refused any call to a model or connection to a network, and a model's earlier answers can be replayed, so measuring again need not spend again. People's corrections to cases are kept apart from what AI wrote. | [`interface.py`](interface.py) | selected | [Compare implementations by metric](../leaderboard/README.md), [Run metrics when they can change a decision](../when_metrics_are_run/README.md), [Test metrics with known-worse implementations](discriminating_cases/README.md), [Check promises with scripts](scripted_check/README.md), [Meter case resources](resource_metering/README.md), [Check returned sets against references](reference_set_check/README.md), [Check answers against labels](labelled_answer_check/README.md), [Prefer outputs pairwise](pairwise_preference/README.md), [Replay real use](real_use_replay/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[A Service Made for Evaluation](SPECS.md#measurement-harnessexternal-eval-platform)** | `measurement-harness:external-eval-platform` | A service made for evaluation holds the cases and keeps and displays the results. Each implementation is run from within its project, through the same path its dependents use, and reports each case's outcome to the service. The weights that combine what is valued are fixed in the solution's specification before any run, and each result is stored in the service with the form of the implementation and the cases that produced it. | no code yet |  | none |

## Metrics

- **[Reproduce results from kept records](SPECS.md#metric-for-measure-implementations-on-real-cases):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone. (leader `live_harness`, 33 of 33 cases)

## Problems

- **[Measurement of a copy](SPECS.md#prob-evaluation-detached-from-shipped-code):** What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
