# Measure content representation

**Purpose:** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement Quality](../README.md) > Measure content representation

Part of [Measurement Quality](../README.md)

## [Measure content representation](README.md) ([`content-representation`](SPECS.md#content-representation))

**Approach:** One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations.

**Application question:** What content do you make, for whom, and what must it convey?

**Out of scope:** Reach and results of the content, which each channel measures.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Judgement defined per use](../SPECS.md#prob-judgement-defined-per-use):** Each intent writes its own metric for a role another intent already measures (does this content convey what its owner means?), so the same role has levels that mean different likelihoods in each place, and a refinement made in one never reaches the others.
  - **[Metric measures a stand-in](../../../../../SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Defined once, applied everywhere](../SPECS.md#ideal-defined-once-applied-everywhere):** A role is measured once and the measure applied wherever a solution plays that role, through its parameters, each application saying what every level means for its own role and ideals.
  - **[Role reflected](../SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
- **Uses:** [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Entry call:** No entry declared
- **Selected implementation:** **[One Measure, Medium as a Parameter](SPECS.md#content-representationone-measure-medium-parameter):** content-quality is the measure; writing-quality is its application for words, shared by its own applications (specification quality, site language, public pieces). Selected because: the simplest that serves every current use (principle 12); only words are rated today.
- **Metric:** **[Measure measurement quality](SPECS.md#metric-for-measure-content-representation):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** [(measure-measurement-quality, 1)]
  - **Measured by:**
    - **[Measure measurement quality](../measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
      - **Parameters:** object: the content-quality measure and its applications (writing-quality, specification-quality, site language)

### Top implementations of Measure content representation

| Implementation | Result | In use |
|---|---|---|
| One Measure, Medium as a Parameter (`one-measure-medium-parameter`) | not measured | selected |
| A Measure per Medium (`measure-per-medium`) | not measured |  |
| Separate Measures per Problem (`measure-per-problem`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure measurement quality](SPECS.md#metric-for-measure-content-representation)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One Measure, Medium as a Parameter](SPECS.md#content-representationone-measure-medium-parameter)** | `content-representation:one-measure-medium-parameter` | content-quality is the measure; writing-quality is its application for words, shared by its own applications (specification quality, site language, public pieces). Selected because: the simplest that serves every current use (principle 12); only words are rated today. | no code yet | selected | [Evolve without breaking dependents](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) |
| **[A Measure per Medium](SPECS.md#content-representationmeasure-per-medium)** | `content-representation:measure-per-medium` | A sub-intent with one solution per medium (writing, video, image), each with its own measure and areas. | no code yet |  | none |
| **[Separate Measures per Problem](SPECS.md#content-representationmeasure-per-problem)** | `content-representation:measure-per-problem` | No shared content measure: each problem that needs content judged (specifications lose intent, a site loses a skeptical visitor) gets its own measure beside the others. | no code yet |  | none |

## Metrics

- **[Measure measurement quality](SPECS.md#metric-for-measure-content-representation):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement Quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
