# Contextual selection

**Purpose:** Serve every use of a solution with the implementation that is best for its context.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's runtime tools](../README.md) > Contextual selection

Part of [ESOI library's runtime tools](../README.md)

## Contextual selection (`implementation-selection`)

- Out of scope: Deciding which implementation is best; this solution serves what was decided, whether by a metric or by an explicit choice for a context. It's also not a place for logic about alternatives: a use never branches on which implementation it receives.
- Delegates to: leaderboard, promote-the-winner
- Entry call: `esoi.run("implementation-selection", 'structure-check')`
- Selected implementation: Declarations in code (`declarations`)
- Metric: Selection fidelity
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/esoi_selection.json`](../../esoi_selection.json), [`implementations/python/esoi/optimization/leaderboard/arm_kinds.py`](../../optimization/leaderboard/arm_kinds.py), [`implementations/python/esoi/optimization/leaderboard/arm_selection.py`](../../optimization/leaderboard/arm_selection.py), [`implementations/python/esoi/optimization/leaderboard/board_report.py`](../../optimization/leaderboard/board_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_report.py`](../../optimization/leaderboard/cascade_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_stages.py`](../../optimization/leaderboard/cascade_stages.py) and 72 more

### Top implementations of Contextual selection

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_selector` | 100% (32 of 32 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Selection fidelity. Ensures every use of a solution is served by the implementation decided for its context, and never silently by another.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Declarations in code | `implementation-selection:declarations` | Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. One ordered set of layers resolves each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. The same implementation with other parameters is a named variant, chosen like any other. A system that must hold still pins the selections it runs with, sees with evidence what a newer selection would change, and moves when its owner chooses. | [`interface.py`](interface.py) | selected |
| Installed plugins | `implementation-selection:entry-point-plugins` | Each alternative announces itself through the packaging system when it is installed, and a use is served from whichever alternatives the environment holds, by name or by a default. Anyone can contribute an alternative as a separate package, with no change to the solution or to the other alternatives. | no code yet |  |
| Selection table | `implementation-selection:select` | A table kept as plain data lists each solution's implementations and its default. A use passes the table the solution and, where it differs from the default, a name or a set of overrides, and receives the implementation, loaded only then. The table reads nothing from its surroundings: whatever calls it decides the choice and passes it in. An implementation can be added to the table while the system runs. | [`select.py`](select.py) |  |
| Selection by each context's results | `implementation-selection:metric-per-context` | Each result of a solution's metric is kept with the context of the case that produced it, and a use is served the implementation whose results are best among cases of its own context. Where a context has too few results to tell implementations apart, the use is served the implementation that is best overall. No one names a choice for a context; the choice follows the evidence of that context. | no code yet |  |

## Metrics

- Selection fidelity (`metric-resolution-correctness`): Ensures every use of a solution is served by the implementation decided for its context, and never silently by another. (leader `live_selector`, 32 of 32 cases)

## Problems

- Decision and use diverge (`prob-selection-default-kept-twice`): The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's runtime tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
