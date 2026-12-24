# Replay real use

**Purpose:** Show developers and reviewers whether a system serves what people actually asked, rather than what its authors imagined.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Optimization](../../README.md) > [Measure implementations on real cases](../README.md) > Replay real use

Part of [Measure implementations on real cases](../README.md)

## [Replay real use](README.md) ([`real-use-replay`](SPECS.md#real-use-replay))

**Approach:** Replay tagged real requests inside the deployment, read each result against its tag, and release only ids, tags and verdicts.

**Application question:** What real requests do you keep, and what did the people behind them agree to?

**Out of scope:** Requests whose state was not recorded, beyond what the request alone shows; requests the deployment's privacy terms do not allow to be replayed.

- **Problems:**
  - **[Results untrusted](../../SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](../../SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](../../SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve without breaking dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Measure implementations on real cases](../README.md), [Optimize intent](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Deployment Replay](SPECS.md#real-use-replayinside-the-deployment):** Not yet built. Recorded requests, tagged with what each needed, are replayed through the implementation inside the deployment and read there; only ids, tags and verdicts leave it.
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-replay-real-use):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: replaying recorded real requests. Intended measurement: how an implementation does on what people truly ask. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### Top implementations of Replay real use

| Implementation | Result | In use |
|---|---|---|
| Deployment Replay (`inside-the-deployment`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](SPECS.md#metric-for-replay-real-use)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Deployment Replay](SPECS.md#real-use-replayinside-the-deployment)** | `real-use-replay:inside-the-deployment` | Not yet built. Recorded requests, tagged with what each needed, are replayed through the implementation inside the deployment and read there; only ids, tags and verdicts leave it. | no code yet | selected | [Evolve without breaking dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |

## Metrics

- **[Rate a measure's specification](SPECS.md#metric-for-replay-real-use):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

## Where to go next

- Up: [implementations/python/esoi/optimization/measurement_harness](../README.md)
- Intent: [Pragmatic Optimization](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
