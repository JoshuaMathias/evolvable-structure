# specify_from_code

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's structure tools](../../README.md) > [intent_registry](../README.md) > specify_from_code

Part of [intent_registry](../README.md)

## Fact derivation (`specify-from-code`)

Spare those who specify an intent from restating what is already stated by what is built.

- Out of scope: The meaning of a specification: its problems, ideals, purposes and metrics are written, never derived. It's also not running or changing what it reads.
- Entry call: `esoi.run("specify-from-code", '.')`
- Selected implementation: Declarations derived into specifications (`declarations-and-sync`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/__main__.py`](../../../__main__.py), [`implementations/python/esoi/command_table.py`](../../../command_table.py), [`implementations/python/esoi/structure/intent_registry/admit.py`](../admit.py), [`implementations/python/esoi/structure/intent_registry/specify_from_code/declarations.py`](declarations.py), [`implementations/python/esoi/structure/intent_registry/specify_from_code/interface.py`](interface.py), [`implementations/python/esoi/structure/intent_registry/specify_from_code/newsolution.py`](newsolution.py), [`implementations/python/esoi/structure/structure_check/rules/declarations.py`](../../structure_check/rules/declarations.py), [`implementations/python/evaluation/components/per_case.csv`](../../../../evaluation/components/per_case.csv) and 27 more

### Top implementations of Fact derivation

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_declarations` | 100% (14 of 14 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Declaration agreement. Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Declaration agreement (`measure-declaration-sync`)

Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Declarations derived into specifications | `specify-from-code:declarations-and-sync` | What is built declares, in the place where it is defined, which solution it belongs to and which implementation it is. The declarations are read as text, without running what is built; whatever is declared and not yet specified is reported, and one command writes the missing specifications with only what the declarations state. A new solution can be begun with its declarations already in place: one command writes its specification, the skeleton of its code and a place for its evaluation. | [`interface.py`](interface.py) | selected |

## Metrics

- Declaration agreement (`metric-declaration-sync`): Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed. (leader `live_declarations`, 14 of 14 cases)

## Problems

- Specification restates what is built (`prob-specs-copy-the-code`): A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.

## Ideals

- Consistent facts (`ideal-single-statement`): A fact has one place where it is first true, and every other statement of it is either derived from that place or a chance to disagree with it. Attention spent restating what is already stated is taken from what only a person can say.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [ESOI library's structure tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
