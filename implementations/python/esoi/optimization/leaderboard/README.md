# Compare implementations by metric

**Purpose:** Determine the best implementation of each solution by its metric.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > Compare implementations by metric

Part of [Pragmatic Optimization](../README.md)

## [Compare implementations by metric](README.md) ([`leaderboard`](SPECS.md#leaderboard))

**Approach:** Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, determine as best the one with the highest result at the latest tier run, keep the one in use where it led earlier until it too is measured at that tier, and state how certain the lead is.

**Application question:** How sure do you need to be that an implementation is best before switching to it, and how thoroughly must it have been tested?

**Out of scope:** The results themselves; this solution compares the results it is given and produces none. It's also not a judgement beyond the metric: what the metric does not weigh, the comparison does not see, and a determination puts nothing into use.

- **Problems:**
  - **[Selection follows any lead](../SPECS.md#prob-any-lead-replaces-the-selected-arm):** The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
  - **[Best alternative unknown](../../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
  - **[Results untrusted](../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[One measurement decides](../SPECS.md#prob-one-run-decides-a-ranking):** A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
  - **[Simulation compared as real](../SPECS.md#prob-simulated-arm-false-loss):** A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.
- **Ideals:**
  - **[Humble selection](../SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
  - **[Trustworthy evidence](../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Realized improvement](../SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Hold intent specifications](../../structure/intent_registry/README.md), [Confirm against the parent metric](parent_confirmation/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](../keep_metric_record/README.md), [Measure implementations on real cases](../measurement_harness/README.md), [Promote the best implementation](../promote_the_winner/README.md), [Verify dependent systems](../../runtime/consumer_check/README.md), [Select implementations by context](../../runtime/implementation_selection/README.md), [Check the structure rules](../../structure/structure_check/README.md), [Choose approaches by likelihood](../../understanding/approach_choice/README.md), [Write specifications](../../understanding/specification_writing/README.md), [Grade public evidence](../when_metrics_are_run/public_evidence/README.md), [Refine metrics toward owner value](../provide_measuring_solutions/measuring/metric_refinement/README.md), [Optimize intent](../../README.md), [Operate ESOI](../../README.md), [Ensure structure](../../README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("leaderboard", '.')`
- **Selected implementation:** **[Highest Result, with Exact Tests of Its Lead](SPECS.md#leaderboardmargin-leaderboard):** Determines as best the implementation with the highest result at the latest tier run, and names any other implementation that leads only at an earlier tier as the next worth measuring. The certainty of a lead is stated through exact statistical tests on the cases two implementations share: a paired test where the outcome of each case is kept, a test on totals where it is not, and a labelled best guess where no test is possible. Repeated measurements of one implementation on the same cases are pooled, and results on unlike cases are never compared. Ideas are compared before they are built, through the intent owner's ratings on a scale whose every value is defined.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-compare-implementations-by-metric):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: comparisons of implementations with their results and how each was produced, each with the choice an intent owner who knows that would make and how sure that owner is. Pass rule: a comparison passes when the implementation determined best is the owner's choice and the certainty stated for its lead agrees with how sure the owner is. Ensures: Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results. Limits: The intent owner's choice is itself a judgement, and a mismatch may reveal a metric that lacks a factor more than a fault in the comparison. A case made for the metric has a right answer by construction, which a real comparison lacks. Alternatives that were never measured are not seen.
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/archived.py`](archived.py), [`implementations/python/esoi/optimization/leaderboard/arm_kinds.py`](arm_kinds.py), [`implementations/python/esoi/optimization/leaderboard/arm_selection.py`](arm_selection.py), [`implementations/python/esoi/optimization/leaderboard/board_report.py`](board_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_report.py`](cascade_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_stages.py`](cascade_stages.py), [`implementations/python/esoi/optimization/leaderboard/case_identity.py`](case_identity.py), [`implementations/python/esoi/optimization/leaderboard/declared_choice.py`](declared_choice.py) and 51 more

### Top implementations of Compare implementations by metric

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_leaderboard` | 100% (57 of 57 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-compare-implementations-by-metric)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Confirm against the parent metric](parent_confirmation/README.md)** (solution with implementations): Protect the whole a part serves by ensuring no implementation of the part is chosen on a gain that lowers the whole's result.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of optimization connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Compare implementations by metric<br/>(leaderboard)"]
    s1["Confirm against the parent metric<br/>(parent-confirmation)"]
    s1 -->|"parent_result, parent_passed_share, confirmed, confirmed_reason, rank_agreement"| s0
```

The same in words:

- Confirm against the parent metric gives parent result, parent passed share, confirmed, confirmed reason, rank agreement to Compare implementations by metric

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Highest Result, with Exact Tests of Its Lead](SPECS.md#leaderboardmargin-leaderboard)** | `leaderboard:margin-leaderboard` | Determines as best the implementation with the highest result at the latest tier run, and names any other implementation that leads only at an earlier tier as the next worth measuring. The certainty of a lead is stated through exact statistical tests on the cases two implementations share: a paired test where the outcome of each case is kept, a test on totals where it is not, and a labelled best guess where no test is possible. Repeated measurements of one implementation on the same cases are pooled, and results on unlike cases are never compared. Ideas are compared before they are built, through the intent owner's ratings on a scale whose every value is defined. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../../structure/intent_registry/README.md), [Confirm against the parent metric](parent_confirmation/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Lead Stated as a Probability](SPECS.md#leaderboardposterior-ranking)** | `leaderboard:posterior-ranking` | The implementation with the highest result at the latest tier run is determined best, and the one in use is kept as the solution's approach says; what differs is how the certainty of a lead is stated. From the outcome of each case, the probability that each implementation is truly the best of those compared is estimated and updated as each tier adds cases, so what early tiers showed carries into later ones, and how much the probabilities could still change says what further measurement is worth. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-compare-implementations-by-metric):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_leaderboard`, 57 of 57 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
