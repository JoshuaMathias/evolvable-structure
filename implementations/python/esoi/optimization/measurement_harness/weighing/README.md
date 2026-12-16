# weighing

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [measurement_harness](../README.md) > weighing

Part of [measurement_harness](../README.md)

## Weighing (`weighing-metric-parts`)

Decides how a solution's metric parts (accuracy, cost, time, or any named parts) are weighted into one score, from the solution's own ideals and purpose, and records why.

- Out of scope: What each part measures and its budget per case, which Real measurement and the metric's owner set; and whether a score built from the weights picks the better implementation, which the solution's own metric shows.
- Delegates to: measurement-harness
- Entry call: `esoi.run("weighing-metric-parts", ...)`
- Selected implementation: Owner comparisons turned into weights (`stated-priorities`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/optimization/measurement_harness/weighing/ideal_derived.py`](ideal_derived.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/interface.py`](interface.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/outcome_fitted.py`](outcome_fitted.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/shares.py`](shares.py), [`implementations/python/esoi/optimization/measurement_harness/weighing/stated_priorities.py`](stated_priorities.py), [`implementations/python/evaluation/components/weigh_metric_parts/__init__.py`](../../../../evaluation/components/weigh_metric_parts/__init__.py), [`implementations/python/evaluation/components/weigh_metric_parts/cases.json`](../../../../evaluation/components/weigh_metric_parts/cases.json), [`implementations/python/evaluation/components/weigh_metric_parts/interface.py`](../../../../evaluation/components/weigh_metric_parts/interface.py) and 1 more

### Top implementations of Weighing

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Weighing fidelity. Ensures the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Weighing fidelity (`measure-weighing-fidelity`)

Ensures the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Owner comparisons turned into weights | `weighing-metric-parts:stated-priorities` | The owner states how many times more one part is worth than another for each pair of parts, or ranks the parts. The weights are the geometric mean of each part's row of those comparisons, normalized to sum to 1 (a rank gives the rank-order centroid). The geometric consistency index says whether the comparisons agree with each other, and comparisons beyond the limit for that number of parts are refused with the pair that disagrees most. | [`interface.py`](interface.py) | selected |
| Ideals served per part | `weighing-metric-parts:ideal-derived` | Each part is linked to the ideals of the solution that it serves, taken from the ideals recorded for the solution. A part's weight is the number of ideals it serves over the total of those numbers, and the numbers are shown. A part that serves no ideal gets no weight. | [`interface.py`](interface.py) |  |
| Weights fitted to a real outcome | `weighing-metric-parts:outcome-fitted` | Recorded results, each with the score of every part and the outcome observed for it in real use, are fitted by non-negative least squares, and the weights are the fitted values normalized to sum to 1. Each weight has a 95 percent interval from resampling the rows with a fixed seed. With no more rows than parts, or an outcome that moves with no part, it refuses with that reason. | [`interface.py`](interface.py) |  |

## Metrics

- Weighing fidelity (`metric-weighing`): Ensures the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing. (no result recorded)

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
