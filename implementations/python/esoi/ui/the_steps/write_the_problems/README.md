# Write the problems

**Purpose:** Say what is true today that is not as good as it could be, with what makes it hard and what is already known.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI User Interface](../../README.md) > [Follow application steps](../README.md) > Write the problems

Part of [Follow application steps](../README.md)

## [Write the problems](README.md) (`write-problems`)

**Approach:** Write each problem as a plain statement of what is missing, for whom and at what cost, with its difficulties, constraints, workarounds and the knowledge and existing structure already found for it.

**Application question:** What is not as good as it could be today, for whom, and what makes it hard to fix?

**Out of scope:** Choosing or describing how a problem will be solved.

- **Problems:**
  - **[Problems missing or untrue](SPECS.md#prob-problems-missing-or-untrue):** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.
  - **[No order to follow](../SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[True problems](SPECS.md#ideal-true-problems):** Each problem says what is true today, so that what is built answers something real.
  - **[Evident next step](../SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](../README.md), [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Gather What Exists, Then Draft and Review](SPECS.md#write-problemsdraft-from-what-exists):** The AI gathers knowledge and existing structure first, drafts each problem from it with its difficulties and workarounds, and reviews the list again, dropping or rewording what the gathering contradicted.
- **Metric:** **[Rate a field against its definition](SPECS.md#metric-for-write-the-problems):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.6), (measure-success-share, 0.4)]
  - **Measured by:**
    - **[Rate a field against its definition](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### Top implementations of Write the problems

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a field against its definition](SPECS.md#metric-for-write-the-problems)**. Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Gather What Exists, Then Draft and Review](SPECS.md#write-problemsdraft-from-what-exists)** | `write-problems:draft-from-what-exists` | The AI gathers knowledge and existing structure first, drafts each problem from it with its difficulties and workarounds, and reviews the list again, dropping or rewording what the gathering contradicted. | no code yet | selected | none |
| **[Write Problems From the Owner's Words Alone](SPECS.md#write-problemsdraft-only)** | `write-problems:draft-only` | The AI writes problems from the owner's words and does not search for knowledge or existing structure. | no code yet |  | none |

## Metrics

- **[Rate a field against its definition](SPECS.md#metric-for-write-the-problems):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

## Problems

- **[Problems missing or untrue](SPECS.md#prob-problems-missing-or-untrue):** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.

## Ideals

- **[True problems](SPECS.md#ideal-true-problems):** Each problem says what is true today, so that what is built answers something real.

## Where to go next

- Up: [implementations/python/esoi/ui/the_steps](../README.md)
- Intent: [ESOI User Interface](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
