# the_steps

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's understanding tools](../../README.md) > [the_standard](../README.md) > the_steps

Part of [the_standard](../README.md)

## [Application steps](README.md) (`the-steps`)

**Purpose:** Guide anyone applying ESOI to their next step.

**Approach:** State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change.

**Application question:** What intent or change are you starting, and how large is the work?

**Out of scope:** What each specification asks for; this solution is only the order in which specifications are written and applied. It's also not a schedule: it says what comes next, not when.

- **Entry call:** `esoi.run("the-steps", '.')`
- **Selected implementation:** **[Complete ordered steps](SPECS.md#the-stepsesoi-steps):** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. **Uses:** [Guidance distribution](../skill_distribution/README.md).
- **Metric:** **[Steps followed](SPECS.md#metric-for-application-steps):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Steps followed](README.md):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
- Implemented by: [`.claude-plugin/marketplace.json`](../../../../../../.claude-plugin/marketplace.json), [`docs/assets/esoi-structure.svg`](../../../../../../docs/assets/esoi-structure.svg), [`docs/explanation/a-cascade-runs-one-criterion.md`](../../../../../../docs/explanation/a-cascade-runs-one-criterion.md), [`docs/explanation/a-metric-builds-on-its-foundation.md`](../../../../../../docs/explanation/a-metric-builds-on-its-foundation.md), [`docs/explanation/a-problem-says-what-is-true.md`](../../../../../../docs/explanation/a-problem-says-what-is-true.md), [`docs/explanation/a-solution-holds-alternatives-of-one-job.md`](../../../../../../docs/explanation/a-solution-holds-alternatives-of-one-job.md), [`docs/explanation/admitting-a-technology.md`](../../../../../../docs/explanation/admitting-a-technology.md), [`docs/explanation/adopting-solutions-from-a-library.md`](../../../../../../docs/explanation/adopting-solutions-from-a-library.md) and 185 more

### Top implementations of Application steps

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Steps followed](SPECS.md#metric-for-application-steps)**. Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Steps followed](README.md) (`measure-steps-followed`)

**Purpose:** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

**Approach:** Have each person apply the standard through its order of steps with one change made partway, and count the steps completed without asking what comes next and without omitting one silently, scoring an incorrect application as zero.

**Application question:** Which order of steps is followed, and which change is made partway?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Complete ordered steps](SPECS.md#the-stepsesoi-steps)** | `the-steps:esoi-steps` | Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. | [`interface.py`](interface.py) | selected | [Guidance distribution](../skill_distribution/README.md) |
| **[Project documentation checklist](SPECS.md#the-stepsboard-checklist)** | `the-steps:board-checklist` | A checklist of eighteen short items kept beside the work it documents, from purpose, audience and problems through knowledge and ideals to implementations, better alternatives and continued improvement. | no code yet |  | none |

## Metrics

- **[Steps followed](SPECS.md#metric-for-application-steps):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

## Problems

- **[No order to follow](SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.

## Ideals

- **[Evident next step](SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.

## Where to go next

- Up: [implementations/python/esoi/understanding/the_standard](../README.md)
- Intent: [ESOI library's understanding tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
