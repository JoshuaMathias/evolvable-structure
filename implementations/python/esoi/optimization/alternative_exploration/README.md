# alternative_exploration

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > alternative_exploration

Part of [ESOI library's optimization tools](../README.md)

## [Alternative exploration](README.md) (`alternative-exploration`)

**Purpose:** Widen the alternatives compared for a solution beyond what its contributors already know.

**Approach:** Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and continue only while another alternative is likely to gain more than delaying the decision costs.

**Application question:** What do you want more alternatives for, and whose points of view should they come from?

**Out of scope:** Exploration for its own sake: an alternative that could not serve the solution's purpose is not sought, however novel, and neither is a further alternative once deciding is worth more than seeking.

- **Entry call:** `esoi admit SOLUTION NAME --why TEXT`
- **Selected implementation:** **[Perspectives taken in turn](SPECS.md#alternative-explorationperspectives-in-turn):** A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea.
- **Metric:** **[Exploration yield](SPECS.md#metric-for-alternative-exploration):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Exploration yield](README.md):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

### Top implementations of Alternative exploration

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Exploration yield](SPECS.md#metric-for-alternative-exploration)**. Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Exploration yield](README.md) (`measure-exploration-yield`)

**Purpose:** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

**Approach:** Count the alternatives proposed that were not already among the solution's implementations and that pass the first tier of its metric, and divide by the effort spent exploring.

**Application question:** Which sources explore the solution, and how is the effort spent counted?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Perspectives taken in turn](SPECS.md#alternative-explorationperspectives-in-turn)** | `alternative-exploration:perspectives-in-turn` | A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea. | no code yet | selected | none |
| **[Search of what others have built](SPECS.md#alternative-explorationprior-work-search)** | `alternative-exploration:prior-work-search` | For the purpose a solution serves, what others have published, built and measured is searched across the fields that meet a like problem, and each distinct way found is specified as an idea with its source. | no code yet |  | none |

## Metrics

- **[Exploration yield](SPECS.md#metric-for-alternative-exploration):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

## Problems

- **[Narrow exploration](SPECS.md#prob-alternatives-unconsidered):** The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
