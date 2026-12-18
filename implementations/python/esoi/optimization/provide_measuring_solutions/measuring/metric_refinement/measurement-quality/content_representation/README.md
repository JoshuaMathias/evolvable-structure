# Content representation

**Purpose:** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.

Breadcrumb: [Top](../../../../../../../../../esoi/README.md) > [Pragmatic Optimization](../../../../../README.md) > [Measuring Solutions](../../../README.md) > [Measurement quality](../README.md) > Content representation

Part of [Measurement quality](../README.md)

## [Content representation](README.md) (`content-representation`)

**Approach:** One measure whose medium and audience are parameters; applications for words (writing) are shared by specifications, sites and posts. Whether a medium needs a measure of its own is the open strategic choice: see the implementations.

**Application question:** What content do you make, for whom, and what must it convey?

**Out of scope:** Reach and results of the content, which each channel measures.

- **Entry call:** No entry declared
- **Selected implementation:** **[One measure, medium as a parameter](SPECS.md#content-representationone-measure-medium-parameter):** content-quality is the measure; writing-quality is its application for words, shared by its own applications (specification quality, site language, public pieces). Selected because: the simplest that serves every current use (principle 12); only words are rated today.
- **Metric:** **[Measurement quality](SPECS.md#metric-for-content-representation):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measurement quality](../measure_measurement_quality/README.md):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
      - **Parameters:** object: the content-quality measure and its applications (writing-quality, specification-quality, site language)

### Top implementations of Content representation

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measurement quality](SPECS.md#metric-for-content-representation)**. Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One measure, medium as a parameter](SPECS.md#content-representationone-measure-medium-parameter)** | `content-representation:one-measure-medium-parameter` | content-quality is the measure; writing-quality is its application for words, shared by its own applications (specification quality, site language, public pieces). Selected because: the simplest that serves every current use (principle 12); only words are rated today. | no code yet | selected | none |
| **[A measure per medium](SPECS.md#content-representationmeasure-per-medium)** | `content-representation:measure-per-medium` | A sub-intent with one solution per medium (writing, video, image), each with its own measure and areas. | no code yet |  | none |
| **[Separate measures per problem](SPECS.md#content-representationmeasure-per-problem)** | `content-representation:measure-per-problem` | No shared content measure: each problem that needs content judged (specifications lose intent, a site loses a skeptical visitor) gets its own measure beside the others. | no code yet |  | none |

## Metrics

- **[Measurement quality](SPECS.md#metric-for-content-representation):** Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

## Where to go next

- Up: [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/metric_refinement](../../README.md)
- Intent: [Measurement quality](../README.md)
- Repository: [top README](../../../../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
