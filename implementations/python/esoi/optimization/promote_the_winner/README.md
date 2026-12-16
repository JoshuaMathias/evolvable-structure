# Automatic promotion

**Purpose:** Make the best implementation of each solution its selection, for all who depend on it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > Automatic promotion

Part of [ESOI library's optimization tools](../README.md)

## [Automatic promotion](README.md) (`promote-the-winner`)

**Approach:** Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required.

**Application question:** When your metric finds a better implementation, should it be put into use automatically or wait for your approval?

**Out of scope:** Determining which implementation is best; this solution acts on a determination and makes none. It's also not the delivery of the selected implementation to each place the solution is used, only the change of which one is selected, which those places follow by default.

- **Entry call:** `esoi.run("promote-the-winner", '.')`
- **Selected implementation:** **[Promotion written into the specification](SPECS.md#promote-the-winnermargin-promotion):** The determination made for each solution is read, and where another implementation is determined better than the selected one, on the same cases and with current results, the solution's selection, its stated reason and the command that runs its metric are changed together in the specification, with the evidence kept beside them. Each solution states whether its metric may decide alone; where it may not, the identical change is shown for a person to apply with one command. Results that are outdated, unverified or on unlike cases are refused. **Uses:** [Cascading comparison](../leaderboard/README.md), [Real measurement](../measurement_harness/README.md), [Intent registry](../../structure/intent_registry/README.md), [Contextual selection](../../runtime/implementation_selection/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-automatic-promotion):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: occasions when a determination could change a solution's selection: evidence current and comparable, evidence that is not, a change permitted, and approval required. Pass rule: an occasion passes when the selection ends as it should: changed to the implementation determined best where evidence is current and comparable and the change is permitted, prepared for a person where approval is required, and left as it was otherwise. Ensures: Ensures each solution's selection is the implementation its metric determines best, so those who depend on it benefit by default, and that no selection changes on evidence that does not warrant it. Limits: It sees whether a change followed the evidence, not whether the evidence deserved to be followed: a metric that misrepresents the intent owner is promoted just as soundly. A case made for the metric has a right outcome by construction. How long a change left for a person waits is not seen.
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/optimization/promote_the_winner/interface.py`](interface.py), [`implementations/python/esoi/optimization/promote_the_winner/promote.py`](promote.py), [`implementations/python/evaluation/components/per_case.csv`](../../../evaluation/components/per_case.csv), [`implementations/python/evaluation/components/promote_the_winner/__init__.py`](../../../evaluation/components/promote_the_winner/__init__.py), [`implementations/python/evaluation/components/promote_the_winner/broken/__init__.py`](../../../evaluation/components/promote_the_winner/broken/__init__.py), [`implementations/python/evaluation/components/promote_the_winner/broken/never_promotes.py`](../../../evaluation/components/promote_the_winner/broken/never_promotes.py) and 24 more

### Top implementations of Automatic promotion

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_promote` | 100% (17 of 17 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Real measurement](SPECS.md#metric-for-automatic-promotion)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Promotion written into the specification](SPECS.md#promote-the-winnermargin-promotion)** | `promote-the-winner:margin-promotion` | The determination made for each solution is read, and where another implementation is determined better than the selected one, on the same cases and with current results, the solution's selection, its stated reason and the command that runs its metric are changed together in the specification, with the evidence kept beside them. Each solution states whether its metric may decide alone; where it may not, the identical change is shown for a person to apply with one command. Results that are outdated, unverified or on unlike cases are refused. | [`interface.py`](interface.py) | selected | [Cascading comparison](../leaderboard/README.md), [Real measurement](../measurement_harness/README.md), [Intent registry](../../structure/intent_registry/README.md), [Contextual selection](../../runtime/implementation_selection/README.md) |

## Metrics

- **[Real measurement](SPECS.md#metric-for-automatic-promotion):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_promote`, 17 of 17 cases)

## Problems

- **[Best implementation not in use](SPECS.md#prob-winner-not-adopted):** An implementation that its solution's metric shows to be better than the selected one is not put into use.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
