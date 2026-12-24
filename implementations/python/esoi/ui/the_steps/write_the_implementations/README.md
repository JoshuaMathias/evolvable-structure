# Write the implementations

**Purpose:** Give each solution more than one way to do its job, so that a measurement and not a preference decides.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI User Interface](../../README.md) > [Follow application steps](../README.md) > Write the implementations

Part of [Follow application steps](../README.md)

## [Write the implementations](README.md) ([`write-implementations`](SPECS.md#write-implementations))

**Approach:** Write the implementation planned for a solution and at least one alternative to compete with it on the same metric, using a simple one such as do nothing when there is no second idea.

**Application question:** How much is it worth looking for a better way than the first one?

**Out of scope:** Building, measuring or choosing between implementations.

- **Problems:**
  - **[Implementation without alternative](SPECS.md#prob-implementation-without-alternative):** A solution has one implementation and no other to compare it with, so the one written is used whether or not it is best.
  - **[No order to follow](../SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Alternatives compete](SPECS.md#ideal-alternatives-compete):** The way in use for each job is the best of those tried, and what the choice rests on can be read.
  - **[Evident next step](../SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Brainstorm specifications](../../../understanding/brainstorm_specifications/README.md), [Explore alternatives](../../../optimization/alternative_exploration/README.md), [Evolve a way of working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Follow application steps](../README.md), [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Planned Implementation and an Alternative](SPECS.md#write-implementationsplanned-plus-alternative):** The AI writes the planned implementation and at least one alternative, with a baseline such as do nothing where there is no second idea, each with its advantages and disadvantages.
- **Metric:** **[Rate a field against its definition](SPECS.md#metric-for-write-the-implementations):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
      - **Parameters:** Sufficient line: Sound on the scale specification-quality, for each field an implementation has. Holder: ai or human.
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the solution has the implementation planned and at least one alternative that can be measured on the same metric. Holder: code.

### Top implementations of Write the implementations

| Implementation | Result | In use |
|---|---|---|
| Planned Implementation and an Alternative (`planned-plus-alternative`) | not measured | selected |
| Planned Implementation Only (`plan-only`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a field against its definition](SPECS.md#metric-for-write-the-implementations)**. Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Planned Implementation and an Alternative](SPECS.md#write-implementationsplanned-plus-alternative)** | `write-implementations:planned-plus-alternative` | The AI writes the planned implementation and at least one alternative, with a baseline such as do nothing where there is no second idea, each with its advantages and disadvantages. | no code yet | selected | [Brainstorm specifications](../../../understanding/brainstorm_specifications/README.md), [Explore alternatives](../../../optimization/alternative_exploration/README.md), [Evolve a way of working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |
| **[Planned Implementation Only](SPECS.md#write-implementationsplan-only)** | `write-implementations:plan-only` | Only the planned implementation is written. | no code yet |  | none |

## Metrics

- **[Rate a field against its definition](SPECS.md#metric-for-write-the-implementations):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

## Problems

- **[Implementation without alternative](SPECS.md#prob-implementation-without-alternative):** A solution has one implementation and no other to compare it with, so the one written is used whether or not it is best.

## Ideals

- **[Alternatives compete](SPECS.md#ideal-alternatives-compete):** The way in use for each job is the best of those tried, and what the choice rests on can be read.

## Where to go next

- Up: [implementations/python/esoi/ui/the_steps](../README.md)
- Intent: [ESOI User Interface](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
