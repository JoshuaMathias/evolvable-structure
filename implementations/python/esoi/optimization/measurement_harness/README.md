# measurement_harness

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > measurement_harness

Part of [ESOI library's optimization tools](../README.md)

## [Real measurement](README.md) (`measurement-harness`)

**Purpose:** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Approach:** Run every implementation on the same cases, drawn in the shares users meet them and run through the path users take. Fail the run on any must-never-fail case, check against cases held out from tuning, and keep each result with what produced it.

**Application question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?

**Out of scope:** What a metric should value, which the intent owner sets in the metric's specification. Also what should follow from a result: a result says how an implementation performed, and nothing more.

- **Entry call:** `esoi.run("measurement-harness", '.')`
- **Selected implementation:** **[Cases kept beside the implementation](SPECS.md#measurement-harnesscomponent-harness):** Each solution's metric is kept in the same repository as its implementations: its cases, its scorer, and for each implementation the call by which its dependents use it. Because cases and implementation are versioned together, a result is tied to the exact form of both. What a run spends is counted as it runs and enters the one number by the weights written beforehand. A run declared offline is refused any call to a model or connection to a network, and a model's earlier answers can be replayed, so measuring again need not spend again. People's corrections to cases are kept apart from what AI wrote. **Uses:** [Cascading comparison](../leaderboard/README.md), [Measurement policy](../when_metrics_are_run/README.md), [Known-worse implementations](discriminating_cases/README.md), [Scripted check](scripted_check/README.md), [Resource metering](resource_metering/README.md), [Reference-set check](reference_set_check/README.md), [Labelled-answer check](labelled_answer_check/README.md), [Pairwise preference](pairwise_preference/README.md), [Real-use replay](real_use_replay/README.md).
- **Metric:** **[Measurement fidelity](SPECS.md#metric-for-real-measurement):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement fidelity](README.md):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/optimization/leaderboard/inherited_gate.py`](../leaderboard/inherited_gate.py), [`implementations/python/esoi/optimization/measurement_harness/arm_loading.py`](arm_loading.py), [`implementations/python/esoi/optimization/measurement_harness/balance.py`](balance.py), [`implementations/python/esoi/optimization/measurement_harness/case_corrections.py`](case_corrections.py), [`implementations/python/esoi/optimization/measurement_harness/case_count.py`](case_count.py), [`implementations/python/esoi/optimization/measurement_harness/case_loading.py`](case_loading.py) and 54 more

### Top implementations of Real measurement

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_harness` | 100% (29 of 29 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measurement fidelity](SPECS.md#metric-for-real-measurement)**. Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Measurement fidelity](README.md) (`measure-provenance-completeness`)

**Purpose:** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

**Approach:** Produce each result again from what was kept with it, by someone who did not make the first, and compare both with the outcome observed where the implementation is used.

**Application question:** Which results are produced again, by whom, and against which observed outcome?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## One level below

- **[Known-worse implementations](discriminating_cases/README.md)** (solution with implementations): Show that a metric can tell a better implementation from a worse one.
- **[Metric discrimination](discriminating_cases/README.md)** (solution with implementations): Ensures a metric's result falls when the implementation it measures is worse in a way that matters to the intent owner.
- **[Labelled-answer check](labelled_answer_check/README.md)** (solution with implementations): Show the people who rely on an implementation's answers how well it does on cases it has not seen.
- **[Pairwise preference](pairwise_preference/README.md)** (solution with implementations): Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.
- **[Real-use replay](real_use_replay/README.md)** (solution with implementations): Show developers and reviewers whether a system serves what people actually asked, rather than what its authors imagined.
- **[Reference-set check](reference_set_check/README.md)** (solution with implementations): Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.
- **[Resource metering](resource_metering/README.md)** (solution with implementations): Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.
- **[Scripted check](scripted_check/README.md)** (solution with implementations): Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
- **[Weighing](weighing/README.md)** (solution with implementations): Give every value between 0 and 1 in a metric a meaning and a source.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Real measurement<br/>(measurement-harness)"]
    s1["Known-worse implementations<br/>(discriminating-cases)"]
    s2["Labelled-answer check<br/>(labelled-answer-check)"]
    s3["Pairwise preference<br/>(pairwise-preference)"]
    s4["Real-use replay<br/>(real-use-replay)"]
    s5["Reference-set check<br/>(reference-set-check)"]
    s6["Resource metering<br/>(resource-metering)"]
    s7["Scripted check<br/>(scripted-check)"]
    s1 -->|"For each worse implementation, whether the metric rated it lower"| s0
    s2 -->|"Case answers, Accepted share, Confusions"| s0
    s3 -->|"Case preferences, Win share, Order agreement"| s0
    s4 -->|"Verdicts, Tag agreement, Model agreement with a person"| s0
    s5 -->|"Case verdicts, Passed share, Missed items, Forbidden items returned, Share of needed items returned, Share of returned items that were needed, Lists agreement"| s0
    s6 -->|"Seconds, Model calls, Money, Time kept, Cost kept, Within bounds share, Cases over a bound, Unstable cases"| s0
    s7 -->|"Script results, Passed share, Clause coverage, Unscripted clauses, Regressions, Disagreeing scripts"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Cases kept beside the implementation](SPECS.md#measurement-harnesscomponent-harness)** | `measurement-harness:component-harness` | Each solution's metric is kept in the same repository as its implementations: its cases, its scorer, and for each implementation the call by which its dependents use it. Because cases and implementation are versioned together, a result is tied to the exact form of both. What a run spends is counted as it runs and enters the one number by the weights written beforehand. A run declared offline is refused any call to a model or connection to a network, and a model's earlier answers can be replayed, so measuring again need not spend again. People's corrections to cases are kept apart from what AI wrote. | [`interface.py`](interface.py) | selected | [Cascading comparison](../leaderboard/README.md), [Measurement policy](../when_metrics_are_run/README.md), [Known-worse implementations](discriminating_cases/README.md), [Scripted check](scripted_check/README.md), [Resource metering](resource_metering/README.md), [Reference-set check](reference_set_check/README.md), [Labelled-answer check](labelled_answer_check/README.md), [Pairwise preference](pairwise_preference/README.md), [Real-use replay](real_use_replay/README.md) |
| **[A service made for evaluation](SPECS.md#measurement-harnessexternal-eval-platform)** | `measurement-harness:external-eval-platform` | A service made for evaluation holds the cases and keeps and displays the results. Each implementation is run from within its project, through the same path its dependents use, and reports each case's outcome to the service. The weights that combine what is valued are fixed in the solution's specification before any run, and each result is stored in the service with the form of the implementation and the cases that produced it. | no code yet |  | none |

## Metrics

- **[Measurement fidelity](SPECS.md#metric-for-real-measurement):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone. (leader `live_harness`, 29 of 29 cases)

## Problems

- **[Measurement of a copy](SPECS.md#prob-evaluation-detached-from-shipped-code):** What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/discriminating_cases](discriminating_cases/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/labelled_answer_check](labelled_answer_check/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/pairwise_preference](pairwise_preference/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/real_use_replay](real_use_replay/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/reference_set_check](reference_set_check/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/resource_metering](resource_metering/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/scripted_check](scripted_check/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness/weighing](weighing/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
