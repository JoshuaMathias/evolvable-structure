# lifecycle

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > lifecycle

Part of [intent_registry](../README.md)

## [Retire a specification](README.md) ([`retire-a-specification`](SPECS.md#retire-a-specification))

**Purpose:** Let a specification that is no longer wanted, or is a duplicate, leave use without losing why.

**Approach:** Mark it archived with the date and the reason, and for a merge point every link to it at the specification that takes its place.

**Application question:** What is retired, into what, and why?

**Out of scope:** Deciding that two specifications are duplicates (the owner's, or the finder's).

- **Problems:**
  - **[Obsolete specification keeps steering](SPECS.md#prob-obsolete-specification-steers):** A specification no one wants any more stays in the structure, so it keeps being found, offered as a focus and chosen as an answer, and steers work toward what was dropped.
  - **[Duplicate solution](../../../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Leveraged structure](../../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Evolve a way of working](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Ensure structure](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Archive with Repointed Links](SPECS.md#retire-a-specificationarchive-and-repoint):** `esoi retire ID --why TEXT [--into TARGET] [--apply]` is a dry run first and prints each link it would repoint; a retired intent is no longer offered by `esoi focus` or counted as having no parent.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-retire-a-specification):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/lifecycle/lifecycle.py`](lifecycle.py)

### Top implementations of Retire a specification

| Implementation | Result | In use |
|---|---|---|
| Archive with Repointed Links (`archive-and-repoint`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-retire-a-specification)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Override a selection](README.md) ([`override-a-selection`](SPECS.md#override-a-selection))

**Purpose:** Let the owner choose an implementation the metric did not select, and keep the choice and why.

**Approach:** Write the owner's choice as the selected implementation, record who chose and why, and say how to stop the metric switching it back.

**Application question:** Which implementation do you choose over the metric's, and why?

**Out of scope:** Deciding whether the owner is right (the metric and the owner's reasons are the judges).

- **Problems:**
  - **[Decision not the owner's](SPECS.md#prob-decision-not-owners):** The metric picks the implementation that runs, and the owner who knows something it does not has no way to choose another that is kept and explained, so the decision is not theirs.
- **Ideals:**
  - **[Optimized human value](../../../SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- **Uses:** [Evolve a way of working](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Ensure structure](../../../README.md)
- **Entry call:** `esoi next SOLUTION`
- **Selected implementation:** **[Owner choice](SPECS.md#override-a-selectionowner-choice):** `esoi override SOLUTION --implementation NAME --why TEXT [--apply]` is a dry run first, a person only, and prints the command that keeps the choice from being promoted over.
- **Metric:** **[Reproduce results from kept records](SPECS.md#metric-for-override-a-selection):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
  - **Formula:** [(measure-provenance-completeness, 1)]
  - **Measured by:**
    - **[Reproduce results from kept records](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/lifecycle/lifecycle.py`](lifecycle.py)

### Top implementations of Override a selection

| Implementation | Result | In use |
|---|---|---|
| Owner choice (`owner-choice`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Reproduce results from kept records](SPECS.md#metric-for-override-a-selection)**. Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Archive with Repointed Links](SPECS.md#retire-a-specificationarchive-and-repoint)** | `retire-a-specification:archive-and-repoint` | `esoi retire ID --why TEXT [--into TARGET] [--apply]` is a dry run first and prints each link it would repoint; a retired intent is no longer offered by `esoi focus` or counted as having no parent. | [`lifecycle.py`](lifecycle.py) | selected | [Evolve a way of working](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |
| **[Owner choice](SPECS.md#override-a-selectionowner-choice)** | `override-a-selection:owner-choice` | `esoi override SOLUTION --implementation NAME --why TEXT [--apply]` is a dry run first, a person only, and prints the command that keeps the choice from being promoted over. | [`lifecycle.py`](lifecycle.py) | selected | [Evolve a way of working](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-retire-a-specification):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
- **[Reproduce results from kept records](SPECS.md#metric-for-override-a-selection):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

## Problems

- **[Decision not the owner's](SPECS.md#prob-decision-not-owners):** The metric picks the implementation that runs, and the owner who knows something it does not has no way to choose another that is kept and explained, so the decision is not theirs.
- **[Obsolete specification keeps steering](SPECS.md#prob-obsolete-specification-steers):** A specification no one wants any more stays in the structure, so it keeps being found, offered as a focus and chosen as an answer, and steers work toward what was dropped.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
