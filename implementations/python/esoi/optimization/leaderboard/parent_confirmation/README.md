# Parent confirmation

**Purpose:** Holds a part to the whole it serves, so a part's gain that costs the whole is never selected.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's optimization tools](../../README.md) > [leaderboard](../README.md) > Parent confirmation

Part of [leaderboard](../README.md)

## Parent confirmation (`parent-confirmation`)

- Out of scope: Choosing among the leaders by their parent results, which Cascading comparison does.
- Delegates to: leaderboard
- Entry call: `esoi.run("parent-confirmation", ...)`
- Selected implementation: A stage that requires the parent at the peer floor (`peer-floor`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/lead_requirement.py`](../lead_requirement.py), [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/interface.py`](interface.py), [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/peer_floor.py`](peer_floor.py)

### Top implementations of Parent confirmation

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Measurement quality. Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| A stage that requires the parent at the peer floor | `parent-confirmation:peer-floor` | Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. It does not yet take the parent result as the part's result for the leaders. | [`interface.py`](interface.py) | selected |

## Metrics

- Measurement quality (`metric-parent-confirmation`): Ensures a measure's result reflects the likelihood that the solution measured fulfills its role to bring about its intent's ideals, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/leaderboard](../README.md)
- Intent: [ESOI library's optimization tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
