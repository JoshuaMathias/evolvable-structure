# Explore alternatives

**Purpose:** Widen the alternatives compared for a solution beyond what its contributors already know.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Optimization](../README.md) > Explore alternatives

Part of [Pragmatic Optimization](../README.md)

## [Explore alternatives](README.md) ([`alternative-exploration`](SPECS.md#alternative-exploration))

**Approach:** Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and continue only while another alternative is likely to gain more than delaying the decision costs.

**Application question:** Whose points of view do you want ideas from?

**Out of scope:** Exploration for its own sake: an alternative that could not serve the solution's purpose is not sought, however novel, and neither is a further alternative once deciding is worth more than seeking.

- **Problems:**
  - **[Narrow exploration](SPECS.md#prob-alternatives-unconsidered):** The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.
  - **[Best alternative unknown](../../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- **Ideals:**
  - **[Humble selection](../SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
- **Uses:** [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Write the implementations](../../ui/the_steps/write_the_implementations/README.md), [Optimize intent](../../README.md)
- **Entry call:** `esoi admit SOLUTION NAME --why TEXT`
- **Selected implementation:** **[Perspectives Taken in Turn](SPECS.md#alternative-explorationperspectives-in-turn):** A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea.
- **Metric:** **[Measure exploration yield](SPECS.md#metric-for-explore-alternatives):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
  - **Formula:** [(measure-exploration-yield, 1)]
  - **Measured by:**
    - **[Measure exploration yield](../provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

### Top implementations of Explore alternatives

| Implementation | Result | In use |
|---|---|---|
| Perspectives Taken in Turn (`perspectives-in-turn`) | not measured | selected |
| Search of What Others Have Built (`prior-work-search`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure exploration yield](SPECS.md#metric-for-explore-alternatives)**. Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Perspectives Taken in Turn](SPECS.md#alternative-explorationperspectives-in-turn)** | `alternative-exploration:perspectives-in-turn` | A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea. | no code yet | selected | [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |
| **[Search of What Others Have Built](SPECS.md#alternative-explorationprior-work-search)** | `alternative-exploration:prior-work-search` | For the purpose a solution serves, what others have published, built and measured is searched across the fields that meet a like problem, and each distinct way found is specified as an idea with its source. | no code yet |  | none |

## Metrics

- **[Measure exploration yield](SPECS.md#metric-for-explore-alternatives):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

## Problems

- **[Narrow exploration](SPECS.md#prob-alternatives-unconsidered):** The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Optimization](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
