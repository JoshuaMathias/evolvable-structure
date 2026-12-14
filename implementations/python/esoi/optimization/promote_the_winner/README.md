# Automatic promotion

**Purpose:** Put the best implementation of each solution into use for all who depend on it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > Automatic promotion

Part of [ESOI library's optimization tools](../README.md)

## Automatic promotion (`promote-the-winner`)

- Out of scope: Determining which implementation is best; this solution acts on a determination and makes none. It's also not the delivery of the selected implementation to each place the solution is used, only the change of which one is selected.
- Delegates to: leaderboard, review-tracker
- Entry call: `esoi.run("promote-the-winner", '.')`
- Selected implementation: Promotion written into the specification (`margin-promotion`)
- Metric: Promotion soundness
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/optimization/promote_the_winner/interface.py`](interface.py), [`implementations/python/esoi/optimization/promote_the_winner/promote.py`](promote.py), [`implementations/python/evaluation/components/per_case.csv`](../../../evaluation/components/per_case.csv), [`implementations/python/evaluation/components/promote_the_winner/__init__.py`](../../../evaluation/components/promote_the_winner/__init__.py), [`implementations/python/evaluation/components/promote_the_winner/broken/__init__.py`](../../../evaluation/components/promote_the_winner/broken/__init__.py), [`implementations/python/evaluation/components/promote_the_winner/broken/never_promotes.py`](../../../evaluation/components/promote_the_winner/broken/never_promotes.py) and 24 more

### Top implementations of Automatic promotion

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_promote` | 100% (17 of 17 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Promotion soundness. Ensures all who depend on a solution use the implementation its metric determines best, and that no selection changes on evidence that does not warrant it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Promotion written into the specification | `promote-the-winner:margin-promotion` | The determination made for each solution is read, and where another implementation is determined better than the selected one, on the same cases and with current results, the solution's selection, the command of its metric and the stated reason are changed together in the specification, with the evidence kept beside them. Each solution states whether its metric may decide alone; where it may not, the identical change is shown for a person to apply with one command. Results that are outdated, unverified or on unlike cases are refused. | [`interface.py`](interface.py) | selected |
| A person changes the selection | `promote-the-winner:person-edits-the-records` | A person reads the results of each solution when they choose to, decides whether another implementation should be selected, and changes the selection and its stated reason by hand. | no code yet |  |

## Metrics

- Promotion soundness (`metric-promotion-correctness`): Ensures all who depend on a solution use the implementation its metric determines best, and that no selection changes on evidence that does not warrant it. (leader `live_promote`, 17 of 17 cases)

## Problems

- Best implementation not in use (`prob-winner-not-adopted`): An implementation that its solution's metric shows to be better than the selected one is not put into use.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
