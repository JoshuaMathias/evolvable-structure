# structure_check

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > structure_check

Part of [ESOI library's structure tools](../README.md)

## Structure check (`structure-check`)

Keep a structure true to its own rules as it changes.

- Out of scope: Whether a rule deserves to exist. It's also not the mending of what it reports; it gives whoever mends direction.
- Delegates to: structure-budget, ownership-map
- Entry call: `esoi.run("structure-check", '.')`
- Selected implementation: Whole-intent rule runner (`rule-script`)
- Metric: none yet
- Implemented by: [`.github/workflows/publish.yml`](../../../../../.github/workflows/publish.yml), [`implementations/python/LICENSE`](../../../LICENSE), [`implementations/python/NOTICE`](../../../NOTICE), [`implementations/python/conftest.py`](../../../conftest.py), [`implementations/python/docs/configuration.md`](../../../docs/configuration.md), [`implementations/python/docs/evaluation-components.md`](../../../docs/evaluation-components.md), [`implementations/python/docs/rules.md`](../../../docs/rules.md), [`implementations/python/esoi/__main__.py`](../../__main__.py) and 216 more

### Top implementations of Structure check

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (76 of 76 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Departure detection. Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Departure detection (`measure-violation-detection`)

Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Verification time (`measure-check-dependability`)

Ensures verifying a structure stays quick enough that it is run on every change.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Whole-intent rule runner | `structure-check:rule-script` | One runner applies every rule, each written as an independent numbered rule to a common interface, to the whole of an intent at once: its files, its specifications, its recorded results and its granted exceptions. Each finding is led by its rule and place and states the next action. Rules whose inputs have not changed since the last run are not run again, so the whole check stays quick enough to run on every change. An intent disables rules, sets their limits and adds rules of its own, and an exception that no longer applies is itself reported. | [`interface.py`](interface.py) | selected |
| Rules inside tools already in use | `structure-check:linter-plugins` | Each rule is written as a plugin of a checking tool that those who contribute already run, so departures appear where they already look: beside the line as it is written, and in the verification they already have. | no code yet |  |
| Rules in prose | `structure-check:prose-rules` | The rules are written in a document, and those who contribute are expected to read and follow them, and a reviewer who knows the rules verifies every one of them on each change, by reading. | no code yet |  |

## Metrics

- Departure detection (`metric-violation-detection`): Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change. (leader `live_checker`, 76 of 76 cases)
- Verification time (`metric-check-dependability`): Ensures verifying a structure stays quick enough that it is run on every change. (leader `live_checker`, 76 of 76 cases)

## Problems

- Structure rules decay (`prob-structure-rules-decay`): The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.

## Ideals

- Structural integrity (`ideal-structural-integrity`): A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
