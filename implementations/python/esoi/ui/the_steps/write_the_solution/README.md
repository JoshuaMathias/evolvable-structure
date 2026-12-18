# Write the solution

**Purpose:** Say how the problems will be addressed toward the ideals, reusing a solution that already serves the need.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI User Interface](../../README.md) > [Follow application steps](../README.md) > Write the solution

Part of [Follow application steps](../README.md)

## [Write the solution](README.md) (`write-solution`)

**Approach:** Find and apply an existing solution where one fits, and write only what is left as a solution with its interface, milestones and knowledge, so that implementations can change behind it.

**Application question:** What would address these problems toward these ideals, and does a solution already do it?

**Out of scope:** Building any solution that an existing one already does.

- **Problems:**
  - **[Solution reinvented or underspecified](SPECS.md#prob-solution-reinvented-or-underspecified):** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.
  - **[No order to follow](../SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Solution ready to carry out](SPECS.md#ideal-solution-ready-to-carry-out):** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.
  - **[Evident next step](../SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Consider existing solutions](../../../understanding/solution_consideration/README.md), [Find an applicable solution](../../../understanding/find_applicable_solution/README.md), [Identify relevant solutions](../../../understanding/solution_relevance/README.md), [Adopt solutions defined elsewhere](../../../structure/library_adoption/README.md)
- **Used by:** [Follow application steps](../README.md), [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Consider Existing Solutions, Then Write the Rest](SPECS.md#write-solutionapply-or-write):** The AI considers existing solutions with the intent's problems and ideals, applies one where it fits, and writes the remainder as a solution with an interface, milestones and knowledge, recording what it applied and the parameters.
- **Metric:** **[Rate a field against its definition](SPECS.md#metric-for-write-the-solution):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-solution-applicability, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure solution applicability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability):** Tell those about to create something whether an existing solution could already do the job.

### Top implementations of Write the solution

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a field against its definition](SPECS.md#metric-for-write-the-solution)**. Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Consider Existing Solutions, Then Write the Rest](SPECS.md#write-solutionapply-or-write)** | `write-solution:apply-or-write` | The AI considers existing solutions with the intent's problems and ideals, applies one where it fits, and writes the remainder as a solution with an interface, milestones and knowledge, recording what it applied and the parameters. | no code yet | selected | [Consider existing solutions](../../../understanding/solution_consideration/README.md), [Find an applicable solution](../../../understanding/find_applicable_solution/README.md), [Identify relevant solutions](../../../understanding/solution_relevance/README.md), [Adopt solutions defined elsewhere](../../../structure/library_adoption/README.md) |
| **[Write the Solution From the Intent Alone](SPECS.md#write-solutionwrite-new)** | `write-solution:write-new` | The AI writes the solution from the intent's problems and ideals and does not look for existing solutions. | no code yet |  | none |

## Metrics

- **[Rate a field against its definition](SPECS.md#metric-for-write-the-solution):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

## Problems

- **[Solution reinvented or underspecified](SPECS.md#prob-solution-reinvented-or-underspecified):** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.

## Ideals

- **[Solution ready to carry out](SPECS.md#ideal-solution-ready-to-carry-out):** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.

## Where to go next

- Up: [implementations/python/esoi/ui/the_steps](../README.md)
- Intent: [ESOI User Interface](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
