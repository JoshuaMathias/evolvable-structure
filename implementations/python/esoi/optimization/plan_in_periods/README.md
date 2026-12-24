# Plan toward a milestone in periods

**Purpose:** Show what to reach in each period, from now until a milestone is due.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > Plan toward a milestone in periods

Part of [Pragmatic Optimization](../README.md)

## [Plan toward a milestone in periods](README.md) ([`plan-toward-a-milestone-in-periods`](SPECS.md#plan-toward-a-milestone-in-periods))

**Approach:** Divide the distance from today's readings to the milestone into goals for shorter periods, each a condition on the same outputs and due within the milestone's target time.

**Application question:** What stretches of time do you plan in?

**Out of scope:** Choosing the milestone or its target time, which are the solution's priorities; the actions taken to meet a goal, which are applications of solutions.

- **Problems:**
  - **[Unaccounted improvement](../SPECS.md#prob-improvement-unaccounted):** Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- **Ideals:**
  - **[Realized improvement](../SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Used by:** [Optimize intent](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure the share of tries that turned out right](../SPECS.md#metric-for-plan-toward-a-milestone-in-periods):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share.share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a goal of a period is met by the end of that period. Period: the period planned in. Perspective: the person whose goal it is.
- Implemented by: [`implementations/python/evaluation/components/plan_toward_a_milestone_in_periods/cases.csv`](../../../evaluation/components/plan_toward_a_milestone_in_periods/cases.csv)

### Top implementations of Plan toward a milestone in periods


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](../SPECS.md#metric-for-plan-toward-a-milestone-in-periods)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
