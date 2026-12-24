# Confirm against the parent metric

**Purpose:** Protect the whole a part serves by ensuring no implementation of the part is chosen on a gain that lowers the whole's result.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Compare implementations by metric](../README.md) > Confirm against the parent metric

Part of [Compare implementations by metric](../README.md)

## [Confirm against the parent metric](README.md) ([`parent-confirmation`](SPECS.md#parent-confirmation))

**Approach:** Run the parent's metric with each leading implementation of the part in place, and confirm those not significantly below the best at the parent.

**Application question:** What is this a part of, and how can you tell when the whole is going well?

**Out of scope:** Ranking or choosing among implementations that are not leaders on the part's own measure, and judging the part where no parent metric exists.

- **Problems:**
  - **[Metric measures a stand-in](../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
  - **[Selection follows any lead](../../SPECS.md#prob-any-lead-replaces-the-selected-arm):** The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
- **Ideals:**
  - **[Trustworthy evidence](../../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Realized improvement](../../SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Compare implementations by metric](../README.md), [Optimize intent](../../../README.md)
- **Entry call:** `esoi.run("parent-confirmation", ...)`
- **Selected implementation:** **[A Stage That Requires the Parent at the Peer Floor](SPECS.md#parent-confirmationpeer-floor):** Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. The parent result is taken as the part's result for the leaders: the decision lists, for the winner, the leader and every contender, the parent row it took (its name and counts), and an arm with no parent-level row is named as missing, is never counted as a pass, and is not selectable once any arm has a parent run (while none has, the requirement is skipped but each leader's missing row is still named).
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-confirm-against-the-parent-metric):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: running the leading implementations of a part under the metric of the whole. Intended measurement: which implementation of the part serves the whole best. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.
- Implemented by: [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/interface.py`](interface.py), [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/peer_floor.py`](peer_floor.py), [`implementations/python/esoi/optimization/leaderboard/lead_requirement.py`](../lead_requirement.py)

### Top implementations of Confirm against the parent metric

| Implementation | Result | In use |
|---|---|---|
| A Stage That Requires the Parent at the Peer Floor (`peer-floor`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](SPECS.md#metric-for-confirm-against-the-parent-metric)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[A Stage That Requires the Parent at the Peer Floor](SPECS.md#parent-confirmationpeer-floor)** | `parent-confirmation:peer-floor` | Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. The parent result is taken as the part's result for the leaders: the decision lists, for the winner, the leader and every contender, the parent row it took (its name and counts), and an arm with no parent-level row is named as missing, is never counted as a pass, and is not selectable once any arm has a parent run (while none has, the requirement is skipped but each leader's missing row is still named). | [`interface.py`](interface.py) | selected | [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Rate a measure's specification](SPECS.md#metric-for-confirm-against-the-parent-metric):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

## Where to go next

- Up: [implementations/python/esoi/optimization/leaderboard](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
