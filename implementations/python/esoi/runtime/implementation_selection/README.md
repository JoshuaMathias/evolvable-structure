# Select implementations by context

**Purpose:** Serve every use of a solution with the implementation decided as best for its context.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Runtime](../README.md) > Select implementations by context

Part of [ESOI Runtime](../README.md)

## [Select implementations by context](README.md) ([`implementation-selection`](SPECS.md#implementation-selection))

**Approach:** Resolve each use of a solution to the most specific choice that applies to its context, default to the implementation the solution's metric selected, and refuse a choice that names no known implementation.

**Application question:** In what uses of your solution do you want a particular implementation instead of the default, and why?

**Out of scope:** Deciding which implementation is best; this solution serves what was decided, whether by a metric or by an explicit choice for a context. It's also not a place for logic about alternatives: a use never branches on which implementation it receives.

- **Problems:**
  - **[Contributions stay local](../../SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
  - **[Decision and use diverge](SPECS.md#prob-selection-default-kept-twice):** The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.
  - **[Replaceability mistimed](../SPECS.md#prob-swappable-needs-ceremony):** Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
- **Ideals:**
  - **[Scaled value](../../SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
  - **[Humble selection](../../optimization/SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
  - **[Realized improvement](../../optimization/SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Hold intent specifications](../../structure/intent_registry/README.md), [Compare implementations by metric](../../optimization/leaderboard/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Promote the best implementation](../../optimization/promote_the_winner/README.md), [Assemble systems by interface](../assemble_by_name/README.md), [Verify dependent systems](../consumer_check/README.md), [Check the structure rules](../../structure/structure_check/README.md), [Optimize intent](../../README.md), [Operate ESOI](../../README.md), [Design the framework](../../README.md), [Ensure structure](../../README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("implementation-selection", 'structure-check')`
- **Selected implementation:** **[Declarations in Code](SPECS.md#implementation-selectiondeclarations):** Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. The implementation is composed of two parts. A table of each solution's implementations by name, kept as plain data that the declarations fill, turns a name into its implementation and reads nothing from its surroundings. An ordered set of layers gives the table the name for each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read from Intent registry when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. A name may carry settings for its implementation, and the same implementation with other settings is then one more alternative, chosen like any other. A system that must hold still pins the selections it runs with, each pin keeping the result from Cascading comparison that justified it, and a newer selection waits until its owner moves the pin.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-select-implementations-by-context-resolution-correctness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: uses of a solution in different contexts, each with the implementation decided for its context, and some contexts for which none can be. Pass rule: a use passes when it is served by the implementation decided for its context or, where none can be, is refused with the valid choices. Ensures: Ensures every use of a solution is served by the implementation decided for its context, and never silently by another. Limits: It confirms that what was decided is what served, not that the decision was good. A use that reaches an implementation without going through the solution's interface is not seen. A context that no case or observation covers is not seen. A choice for a context that has no reason, or has outlived its reason, counts as served as decided.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-select-implementations-by-context-cost-of-running):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: one program, written as plain functions and as solutions, with functions that do no work, a tenth of a millisecond and a millisecond, called directly and inside an assembled system. Pass rule: the answers are the same, a call adds less than its ceiling, and a program whose functions do real work takes at most a few percent longer. Ensures: Ensures that a part can be made replaceable without its users paying for it in speed. Limits: It times one process on one computer; memory, and what is saved by outputs that are reused, are outside it.
- Implemented by: [`implementations/python/esoi/runtime/implementation_selection/call_context.py`](call_context.py), [`implementations/python/esoi/runtime/implementation_selection/declare.py`](declare.py), [`implementations/python/esoi/runtime/implementation_selection/interface.py`](interface.py), [`implementations/python/esoi/runtime/implementation_selection/lock_command.py`](lock_command.py), [`implementations/python/esoi/runtime/implementation_selection/rests_on.py`](rests_on.py), [`implementations/python/esoi/runtime/implementation_selection/select.py`](select.py), [`implementations/python/esoi/runtime/implementation_selection/selection_cascade.py`](selection_cascade.py), [`implementations/python/esoi/runtime/implementation_selection/selection_registry.py`](selection_registry.py) and 90 more

### Top implementations of Select implementations by context

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_selector` | 100% (32 of 32 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-select-implementations-by-context-resolution-correctness)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Declarations in Code](SPECS.md#implementation-selectiondeclarations)** | `implementation-selection:declarations` | Each alternative is declared beside its own code, and the interface is declared once with the solution it stands for; a use is a call to that interface. The implementation is composed of two parts. A table of each solution's implementations by name, kept as plain data that the declarations fill, turns a name into its implementation and reads nothing from its surroundings. An ordered set of layers gives the table the name for each use: a name given for the single use, a choice held for a scope of work, a setting of the environment, a setting of the deployment, and last the implementation selected in the solution's specification, read from Intent registry when the use happens. The chosen implementation is loaded only when first used, so what an unused alternative requires is never needed. A name the solution doesn't list is refused with the valid names. A name may carry settings for its implementation, and the same implementation with other settings is then one more alternative, chosen like any other. A system that must hold still pins the selections it runs with, each pin keeping the result from Cascading comparison that justified it, and a newer selection waits until its owner moves the pin. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../../structure/intent_registry/README.md), [Compare implementations by metric](../../optimization/leaderboard/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Installed Plugins](SPECS.md#implementation-selectionentry-point-plugins)** | `implementation-selection:entry-point-plugins` | Each alternative is a separate package that registers itself with the solution when it is installed, so anyone can contribute one with no change to the solution or to the other alternatives. A use is served the choice named for it or for its environment, and otherwise the default in the solution's specification; a name that isn't installed is refused with the names that are. | no code yet |  | none |
| **[Defaults per Context](SPECS.md#implementation-selectionmetric-per-context)** | `implementation-selection:metric-per-context` | The solution's specification holds, beside its default, the implementation that its metric determines best for each context the metric's cases tell apart, and lists the alternatives. Each use states its context, in the words the specification uses for contexts, and is served the implementation determined for that context, or the default where the context has none; a name the specification doesn't list is refused with the valid names. No choice is a setting kept by those who use the solution: every difference between contexts is decided by the metric and held where the default is held. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-select-implementations-by-context-resolution-correctness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_selector`, 32 of 32 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-select-implementations-by-context-cost-of-running):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `settled_choice`, 8 of 8 cases)

## Problems

- **[Decision and use diverge](SPECS.md#prob-selection-default-kept-twice):** The decision of which implementation is best is made in one place and needed in every place the solution is used, so what is used can differ from what was decided.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Runtime](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
