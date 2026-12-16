# leaderboard

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > leaderboard

Part of [ESOI library's optimization tools](../README.md)

## Cascading comparison (`leaderboard`)

Determine the best implementation of each solution by its metric.

- Out of scope: The results themselves; this solution compares the results it is given and produces none. It's also not a judgement beyond the metric: what the metric does not weigh, the comparison does not see, and a determination puts nothing into use.
- Delegates to: measurement-harness, promote-the-winner
- Entry call: `esoi.run("leaderboard", '.')`
- Selected implementation: Highest result, with exact tests of its lead (`margin-leaderboard`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/optimization/leaderboard/archived.py`](archived.py), [`implementations/python/esoi/optimization/leaderboard/arm_kinds.py`](arm_kinds.py), [`implementations/python/esoi/optimization/leaderboard/arm_selection.py`](arm_selection.py), [`implementations/python/esoi/optimization/leaderboard/board_report.py`](board_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_report.py`](cascade_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_stages.py`](cascade_stages.py) and 41 more

### Top implementations of Cascading comparison

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_leaderboard` | 100% (57 of 57 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Determination accuracy. Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Determination accuracy (`measure-ranking-correctness`)

Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## One level below

- [Parent confirmation](parent_confirmation/README.md) (solution with implementations): Holds a part to the whole it serves, so a part's gain that costs the whole is never selected.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Cascading comparison<br/><i>leaderboard</i>"]
    s1["Parent confirmation<br/><i>parent-confirmation</i>"]
    s1 -->|"Each implementation's parent result; how often the part's own measure and the parent rank the leaders differently"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Highest result, with exact tests of its lead | `leaderboard:margin-leaderboard` | The implementation with the highest result at the latest tier run is determined best; the implementation in use, unless archived, is kept where it scored higher at an earlier tier and is not yet measured at that latest tier, until it is measured there, and any other implementation that leads only at an earlier tier is named as the next worth measuring. A caller, or the metric by default, may state the tier that is sufficient for switching. The certainty of a lead is stated through exact statistical tests on the cases two implementations share: a paired test where the outcome of each case is kept, a test on totals where it is not, and a labelled best guess where no test is possible. Repeated measurements of one implementation on the same cases are pooled, results on unlike cases are never compared, and a metric may require a significant lead, on all of its cases or on a named part of them, before the selected implementation is replaced. Ideas are compared before they are built, through the intent owner's ratings on a scale whose every value is defined. | [`interface.py`](interface.py) | selected |
| Lead stated as a probability | `leaderboard:posterior-ranking` | The implementation with the highest result at the latest tier run is determined best, and the one in use is kept as the solution's approach says; what differs is how the certainty of a lead is stated. From the outcome of each case, the probability that each implementation is truly the best of those compared is estimated and updated as each tier adds cases, so what early tiers showed carries into later ones, and how much the probabilities could still change says what further measurement is worth. | no code yet |  |

## Metrics

- Determination accuracy (`metric-ranking-correctness`): Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results. (leader `live_leaderboard`, 57 of 57 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Down: [implementations/python/esoi/optimization/leaderboard/parent_confirmation](parent_confirmation/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
