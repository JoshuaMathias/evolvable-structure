# Apply measures

**Purpose:** Decide what best means for a solution, before anything is built to win it.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI User Interface](../../README.md) > [Follow application steps](../README.md) > Apply measures

Part of [Follow application steps](../README.md)

## [Apply measures](README.md) (`apply-measures`)

**Approach:** State the solution's metric as applications of foundational measuring solutions with this solution's values and cases, and ask the owner to confirm them.

**Application question:** What would show that this solution is best, and on which cases?

**Out of scope:** Running the metric on any implementation.

- **Problems:**
  - **[Best undefined before build](SPECS.md#prob-best-undefined-before-build):** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.
  - **[No order to follow](../SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Best decided first](SPECS.md#ideal-best-decided-first):** What is best is decided, as a number, before anything is built to be the best.
  - **[Evident next step](../SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](../README.md), [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Apply Foundational Measures With This Solution's Cases](SPECS.md#apply-measuresapply-foundations):** The AI writes the metric as a formula over foundational measuring solutions, sets their parameters to this solution's values, writes cases including do-less cases, orders the cascade cheapest first, and asks the owner to confirm.
- **Metric:** **[Rate a field against its definition](SPECS.md#metric-for-apply-measures):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### Top implementations of Apply measures

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a field against its definition](SPECS.md#metric-for-apply-measures)**. Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Apply Foundational Measures With This Solution's Cases](SPECS.md#apply-measuresapply-foundations)** | `apply-measures:apply-foundations` | The AI writes the metric as a formula over foundational measuring solutions, sets their parameters to this solution's values, writes cases including do-less cases, orders the cascade cheapest first, and asks the owner to confirm. | no code yet | selected | none |
| **[Write the Metric After the First Build](SPECS.md#apply-measuresmetric-after)** | `apply-measures:metric-after` | The metric is written once an implementation exists, from what that implementation does well. | no code yet |  | none |

## Metrics

- **[Rate a field against its definition](SPECS.md#metric-for-apply-measures):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

## Problems

- **[Best undefined before build](SPECS.md#prob-best-undefined-before-build):** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.

## Ideals

- **[Best decided first](SPECS.md#ideal-best-decided-first):** What is best is decided, as a number, before anything is built to be the best.

## Where to go next

- Up: [implementations/python/esoi/ui/the_steps](../README.md)
- Intent: [ESOI User Interface](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
