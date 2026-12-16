# Contextual selection

**Purpose:** Serve every use of a solution with the implementation decided as best for its context.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's operation tools](../README.md) > Contextual selection

Part of [ESOI library's operation tools](../README.md)

## [Contextual selection](README.md) (`implementation-selection`)

**Approach:** Resolve each use of a solution to the most specific choice that applies to its context, default to the implementation the solution's metric selected, and refuse a choice that names no known implementation.

**Application question:** In what uses of your solution do you want a particular implementation instead of the default, and why?

**Out of scope:** Deciding which implementation is best; this solution serves what was decided, whether by a metric or by an explicit choice for a context. It's also not a place for logic about alternatives: a use never branches on which implementation it receives.

- **Entry call:** `esoi.run("implementation-selection", 'structure-check')`
- **Selected implementation:** **[Declarations in code](SPECS.md#implementation-selectiondeclarations):** Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. The implementation is composed of two parts. A table of each solution's implementations by name, kept as plain data that the declarations fill, turns a name into its implementation and reads nothing from its surroundings. An ordered set of layers gives the table the name for each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read from Intent registry when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. A name may carry settings for its implementation, and the same implementation with other settings is then one more alternative, chosen like any other. A system that must hold still pins the selections it runs with, each pin keeping the result from Cascading comparison that justified it, and a newer selection waits until its owner moves the pin. **Uses:** [Intent registry](../../structure/intent_registry/README.md), [Cascading comparison](../../optimization/leaderboard/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-contextual-selection):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: uses of a solution in different contexts, each with the implementation decided for its context, and some contexts for which none can be. Pass rule: a use passes when it is served by the implementation decided for its context or, where none can be, is refused with the valid choices. Ensures: Ensures every use of a solution is served by the implementation decided for its context, and never silently by another. Limits: It confirms that what was decided is what served, not that the decision was good. A use that reaches an implementation without going through the solution's interface is not seen. A context that no case or observation covers is not seen. A choice for a context that has no reason, or has outlived its reason, counts as served as decided.
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/esoi_selection.json`](../../esoi_selection.json), [`implementations/python/esoi/optimization/leaderboard/arm_kinds.py`](../../optimization/leaderboard/arm_kinds.py), [`implementations/python/esoi/optimization/leaderboard/arm_selection.py`](../../optimization/leaderboard/arm_selection.py), [`implementations/python/esoi/optimization/leaderboard/board_report.py`](../../optimization/leaderboard/board_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_report.py`](../../optimization/leaderboard/cascade_report.py), [`implementations/python/esoi/optimization/leaderboard/cascade_stages.py`](../../optimization/leaderboard/cascade_stages.py) and 72 more

### Top implementations of Contextual selection

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_selector` | 100% (32 of 32 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Real measurement](SPECS.md#metric-for-contextual-selection)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Declarations in code](SPECS.md#implementation-selectiondeclarations)** | `implementation-selection:declarations` | Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. The implementation is composed of two parts. A table of each solution's implementations by name, kept as plain data that the declarations fill, turns a name into its implementation and reads nothing from its surroundings. An ordered set of layers gives the table the name for each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read from Intent registry when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. A name may carry settings for its implementation, and the same implementation with other settings is then one more alternative, chosen like any other. A system that must hold still pins the selections it runs with, each pin keeping the result from Cascading comparison that justified it, and a newer selection waits until its owner moves the pin. | [`interface.py`](interface.py) | selected | [Intent registry](../../structure/intent_registry/README.md), [Cascading comparison](../../optimization/leaderboard/README.md) |
| **[Installed plugins](SPECS.md#implementation-selectionentry-point-plugins)** | `implementation-selection:entry-point-plugins` | Each alternative is a separate package that registers itself with the solution when it is installed, so anyone can contribute one with no change to the solution or to the other alternatives. A use is served the choice named for it or for its environment, and otherwise the default in the solution's specification; a name that isn't installed is refused with the names that are. | no code yet |  | none |
| **[Defaults per context](SPECS.md#implementation-selectionmetric-per-context)** | `implementation-selection:metric-per-context` | The solution's specification holds, beside its default, the implementation that its metric determines best for each context the metric's cases tell apart, and lists the alternatives. Each use states its context, in the words the specification uses for contexts, and is served the implementation determined for that context, or the default where the context has none; a name the specification doesn't list is refused with the valid names. No choice is a setting kept by those who use the solution: every difference between contexts is decided by the metric and held where the default is held. | no code yet |  | none |

## Metrics

- **[Real measurement](SPECS.md#metric-for-contextual-selection):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_selector`, 32 of 32 cases)

## Problems

- **[Decision and use diverge](SPECS.md#prob-selection-default-kept-twice):** The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's operation tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
