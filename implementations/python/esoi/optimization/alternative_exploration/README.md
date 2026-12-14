# Alternative exploration

**Purpose:** Widen the alternatives compared for a solution beyond what its contributors already know.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > Alternative exploration

Part of [ESOI library's optimization tools](../README.md)

## Alternative exploration (`alternative-exploration`)

- Out of scope: Exploration for its own sake: an alternative that could not serve the solution's purpose is not sought, however novel, and neither is a further alternative once deciding is worth more than seeking.
- Delegates to: leaderboard, public-evidence
- Entry call: `esoi admit SOLUTION NAME --why TEXT`
- Selected implementation: Perspectives taken in turn (`perspectives-in-turn`)
- Metric: Exploration yield

### Top implementations of Alternative exploration

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Exploration yield. Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Perspectives taken in turn | `alternative-exploration:perspectives-in-turn` | A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea. Every idea is rated on the first tier of the solution's metric, and exploration stops when another alternative is unlikely to gain more than delaying the decision costs. | no code yet | selected |
| Search of what others have built | `alternative-exploration:prior-work-search` | For the purpose a solution serves, what others have published, built and measured is searched across the fields that meet a like problem, and each distinct way found is specified as an idea with its source. Every idea is rated on the first tier of the solution's metric, and the search stops when another alternative is unlikely to gain more than delaying the decision costs. | no code yet |  |

## Metrics

- Exploration yield (`metric-exploration-yield`): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

## Problems

- Narrow exploration (`prob-alternatives-unconsidered`): The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
