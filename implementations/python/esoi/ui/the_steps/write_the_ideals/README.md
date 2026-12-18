# Write the ideals

**Purpose:** Say what better would be, as a state that whoever is affected would recognize, and leave no critical problem unopposed.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI User Interface](../../README.md) > [Follow application steps](../README.md) > Write the ideals

Part of [Follow application steps](../README.md)

## [Write the ideals](README.md) (`write-ideals`)

**Approach:** Draft one ideal for each direction of improvement as the state wanted, and check that every critical problem is opposed by at least one ideal, asking the owner to confirm both.

**Application question:** What would it be like if each of these problems were gone?

**Out of scope:** Naming how an ideal will be reached.

- **Problems:**
  - **[Ideals leave problems unopposed](SPECS.md#prob-ideals-leave-problems-unopposed):** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.
  - **[No order to follow](../SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Every critical problem opposed](SPECS.md#ideal-every-critical-problem-opposed):** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.
  - **[Evident next step](../SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](../README.md), [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Draft the Ideals, Then Check Coverage](SPECS.md#write-idealsdraft-with-coverage):** The AI drafts an ideal for each direction of improvement, links each critical problem to the ideal that opposes it, writes a new ideal or a won't-do entry for any left over, and asks the owner to confirm.
- **Metric:** **[Rate a field against its definition](SPECS.md#metric-for-write-the-ideals):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### Top implementations of Write the ideals

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a field against its definition](SPECS.md#metric-for-write-the-ideals)**. Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Draft the Ideals, Then Check Coverage](SPECS.md#write-idealsdraft-with-coverage)** | `write-ideals:draft-with-coverage` | The AI drafts an ideal for each direction of improvement, links each critical problem to the ideal that opposes it, writes a new ideal or a won't-do entry for any left over, and asks the owner to confirm. | no code yet | selected | none |
| **[Write Ideals Without a Coverage Check](SPECS.md#write-idealsideals-only)** | `write-ideals:ideals-only` | The AI writes ideals from the intent and does not check them against the problems. | no code yet |  | none |

## Metrics

- **[Rate a field against its definition](SPECS.md#metric-for-write-the-ideals):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

## Problems

- **[Ideals leave problems unopposed](SPECS.md#prob-ideals-leave-problems-unopposed):** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.

## Ideals

- **[Every critical problem opposed](SPECS.md#ideal-every-critical-problem-opposed):** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.

## Where to go next

- Up: [implementations/python/esoi/ui/the_steps](../README.md)
- Intent: [ESOI User Interface](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
