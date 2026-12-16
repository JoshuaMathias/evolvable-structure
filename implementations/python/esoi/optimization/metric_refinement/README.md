# metric_refinement

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > metric_refinement

Part of [ESOI library's optimization tools](../README.md)

## Metric refinement (`metric-refinement`)

Refine each metric toward what its intent owner values.

- Out of scope: What the intent owner should value; this solution represents their judgement and does not form it. It's also not a metric of a metric without end: the owner's own rating is where it stops.
- Delegates to: leaderboard
- Entry call: `esoi.record_tier_one`
- Selected implementation: Fit rated by the intent owner (`owner-rated-fit`)
- Metric: none yet

### Top implementations of Metric refinement

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Owner representation. Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Owner representation (`measure-owner-representation`)

Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## One level below

- [Measurement quality](measurement-quality/README.md) (sub-intent): All metrics reflect the likelihood that the solution measured fulfills its role to bring about the intent's ideals.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Fit rated by the intent owner | `metric-refinement:owner-rated-fit` | The intent owner, or an AI acting as them whom a person can override, rates each metric on a scale whose every value is defined: how fully it covers the solution's purpose, how well it resists being satisfied without serving that purpose, and how representative its cases are. Where a solution has alternative metrics, the ratings say which is used. The ratings are held by a metric of the metric, which names the metrics it rates, and rating stops there: that metric has no metric of its own. | no code yet | selected |
| Metrics as solutions in a hierarchy of their own | `metric-refinement:metric-hierarchy` | Each metric is a solution in an intent hierarchy of metrics, separate from the intent of the solution it serves. Its implementations are alternative forms of the metric, such as other weights, other cases or another way of judging, and they are compared by the metric's own metric: how often each orders implementations as the intent owner does when judging them directly. The best form is selected automatically, and one metric serves many solutions through its parameters. The intent owner's rating remains the first tier of each metric's own metric, which is where the hierarchy ends. | no code yet |  |

## Metrics

- Owner representation (`metric-owner-representation`): Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
