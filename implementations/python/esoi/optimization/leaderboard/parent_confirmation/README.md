# Parent confirmation

**Purpose:** Protect the whole a part serves by ensuring no implementation of the part is chosen on a gain that lowers the whole's result.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Cascading comparison](../README.md) > Parent confirmation

Part of [Cascading comparison](../README.md)

## [Parent confirmation](README.md) (`parent-confirmation`)

**Approach:** Run the parent's metric with each leading implementation of the part in place, and confirm those not significantly below the best at the parent.

**Application question:** Which parent metric and which setting do you want to run each leading implementation of this part under?

**Out of scope:** Ranking or choosing among implementations that are not leaders on the part's own measure, and judging the part where no parent metric exists.

- **Entry call:** `esoi.run("parent-confirmation", ...)`
- **Selected implementation:** **[A stage that requires the parent at the peer floor](SPECS.md#parent-confirmationpeer-floor):** Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. The parent result is taken as the part's result for the leaders: the decision lists, for the winner, the leader and every contender, the parent row it took (its name and counts), and an arm with no parent-level row is named as missing, is never counted as a pass, and is not selectable once any arm has a parent run (while none has, the requirement is skipped but each leader's missing row is still named).
- **Metric:** **[Measurement quality](SPECS.md#metric-for-parent-confirmation):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/lead_requirement.py`](../lead_requirement.py), [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/interface.py`](interface.py), [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/peer_floor.py`](peer_floor.py)

### Top implementations of Parent confirmation

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-parent-confirmation)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[A stage that requires the parent at the peer floor](SPECS.md#parent-confirmationpeer-floor)** | `parent-confirmation:peer-floor` | Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. The parent result is taken as the part's result for the leaders: the decision lists, for the winner, the leader and every contender, the parent row it took (its name and counts), and an arm with no parent-level row is named as missing, is never counted as a pass, and is not selectable once any arm has a parent run (while none has, the requirement is skipped but each leader's missing row is still named). | [`interface.py`](interface.py) | selected | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-parent-confirmation):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/leaderboard](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
