# Cascading comparison

**Purpose:** Determine the best implementation of each solution by its metric.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > Cascading comparison

Part of [ESOI library's optimization tools](../README.md)

## [Cascading comparison](README.md) (`leaderboard`)

**Approach:** Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, determine as best the one with the highest result at the latest tier run, keep the one in use where it led earlier until it too is measured at that tier, and state how certain the lead is.

**Application question:** How sure do you need to be that an implementation is best before switching to it, and how thoroughly must it have been tested?

**Out of scope:** The results themselves; this solution compares the results it is given and produces none. It's also not a judgement beyond the metric: what the metric does not weigh, the comparison does not see, and a determination puts nothing into use.

- **Entry call:** `esoi.run("leaderboard", '.')`
- **Selected implementation:** **[Highest result, with exact tests of its lead](SPECS.md#leaderboardmargin-leaderboard):** Determines as best the implementation with the highest result at the latest tier run, and names any other implementation that leads only at an earlier tier as the next worth measuring. The certainty of a lead is stated through exact statistical tests on the cases two implementations share: a paired test where the outcome of each case is kept, a test on totals where it is not, and a labelled best guess where no test is possible. Repeated measurements of one implementation on the same cases are pooled, and results on unlike cases are never compared. Ideas are compared before they are built, through the intent owner's ratings on a scale whose every value is defined. **Uses:** [Intent registry](../../structure/intent_registry/README.md), [Parent confirmation](parent_confirmation/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-cascading-comparison):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: comparisons of implementations with their results and how each was produced, each with the choice an intent owner who knows that would make and how sure that owner is. Pass rule: a comparison passes when the implementation determined best is the owner's choice and the certainty stated for its lead agrees with how sure the owner is. Ensures: Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results. Limits: The intent owner's choice is itself a judgement, and a mismatch may reveal a metric that lacks a factor more than a fault in the comparison. A case made for the metric has a right answer by construction, which a real comparison lacks. Alternatives that were never measured are not seen.
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/optimization/leaderboard/archived.py`](archived.py), [`implementations/python/esoi/optimization/leaderboard/arm_kinds.py`](arm_kinds.py), [`implementations/python/esoi/optimization/leaderboard/arm_selection.py`](arm_selection.py), [`implementations/python/esoi/optimization/leaderboard/board_report.py`](board_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_report.py`](cascade_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_stages.py`](cascade_stages.py) and 42 more

### Top implementations of Cascading comparison

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_leaderboard` | 100% (57 of 57 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Real measurement](SPECS.md#metric-for-cascading-comparison)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Parent confirmation](parent_confirmation/README.md)** (solution with implementations): Protect the whole a part serves by ensuring no implementation of the part is chosen on a gain that lowers the whole's result.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Cascading comparison<br/>(leaderboard)"]
    s1["Parent confirmation<br/>(parent-confirmation)"]
    s1 -->|"Parent result, Parent passed share, Confirmed, Confirmed reason, Rank agreement"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Highest result, with exact tests of its lead](SPECS.md#leaderboardmargin-leaderboard)** | `leaderboard:margin-leaderboard` | Determines as best the implementation with the highest result at the latest tier run, and names any other implementation that leads only at an earlier tier as the next worth measuring. The certainty of a lead is stated through exact statistical tests on the cases two implementations share: a paired test where the outcome of each case is kept, a test on totals where it is not, and a labelled best guess where no test is possible. Repeated measurements of one implementation on the same cases are pooled, and results on unlike cases are never compared. Ideas are compared before they are built, through the intent owner's ratings on a scale whose every value is defined. | [`interface.py`](interface.py) | selected | [Intent registry](../../structure/intent_registry/README.md), [Parent confirmation](parent_confirmation/README.md) |
| **[Lead stated as a probability](SPECS.md#leaderboardposterior-ranking)** | `leaderboard:posterior-ranking` | The implementation with the highest result at the latest tier run is determined best, and the one in use is kept as the solution's approach says; what differs is how the certainty of a lead is stated. From the outcome of each case, the probability that each implementation is truly the best of those compared is estimated and updated as each tier adds cases, so what early tiers showed carries into later ones, and how much the probabilities could still change says what further measurement is worth. | no code yet |  | none |

## Metrics

- **[Real measurement](SPECS.md#metric-for-cascading-comparison):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_leaderboard`, 57 of 57 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Down: [implementations/python/esoi/optimization/leaderboard/parent_confirmation](parent_confirmation/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
