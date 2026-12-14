# Alternative exploration

**Purpose:** Widen the alternatives compared for a solution beyond what its contributors already know.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's optimization tools](../README.md) > Alternative exploration

Part of [ESOI library's optimization tools](../README.md)

## Alternative exploration (`alternative-exploration`)

- Out of scope: Comparing the alternatives or determining which is best; this solution widens what is compared. It's also not exploration for its own sake, beyond what the intention at hand justifies.
- Delegates to: leaderboard, public-evidence
- Entry call: `esoi admit SOLUTION NAME --why TEXT`
- Selected implementation: Alternatives proposed by contributors (`contributors-propose`)
- Metric: Exploration yield

### Top implementations of Alternative exploration

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Exploration yield. Ensures exploration brings a solution alternatives that its contributors would not have considered and that prove worth comparing, for an effort the intention at hand justifies.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Alternatives proposed by contributors | `alternative-exploration:contributors-propose` | Whoever works on a solution proposes the alternatives that come to mind or that they come across, and each is registered as an idea of its solution with the reason it was proposed. | no code yet | selected |
| Perspectives taken in turn | `alternative-exploration:perspectives-in-turn` | A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently, what others have already built) is taken up one at a time, and from each an alternative is proposed and specified as an idea. Every idea is rated on the first tier of the solution's metric, and exploration stops when the intention at hand no longer justifies it. | no code yet |  |

## Metrics

- Exploration yield (`metric-exploration-yield`): Ensures exploration brings a solution alternatives that its contributors would not have considered and that prove worth comparing, for an effort the intention at hand justifies.

## Problems

- Narrow exploration (`prob-alternatives-unconsidered`): The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's optimization tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
