# Dependent verification

**Purpose:** Keep every system built on another's solutions sound and current with them.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's runtime tools](../README.md) > Dependent verification

Part of [ESOI library's runtime tools](../README.md)

## Dependent verification (`consumer-check`)

- Out of scope: Changing the dependent system; this solution makes its state evident and advises, and the dependent system's owner decides when to move. It's also not a copy of the standard it verifies against, which stays with the owner of the solutions depended on.
- Delegates to: implementation-selection, measurement-harness
- Entry call: `esoi.run("consumer-check", 'esoi')`
- Selected implementation: Declared list, verified by command (`consumer-command`)
- Metric: Dependence soundness
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/runtime/consumer_check/consumer.py`](consumer.py), [`implementations/python/esoi/runtime/consumer_check/interface.py`](interface.py), [`implementations/python/evaluation/components/check_a_consumer/__init__.py`](../../../evaluation/components/check_a_consumer/__init__.py), [`implementations/python/evaluation/components/check_a_consumer/broken/__init__.py`](../../../evaluation/components/check_a_consumer/broken/__init__.py), [`implementations/python/evaluation/components/check_a_consumer/broken/columns_only.py`](../../../evaluation/components/check_a_consumer/broken/columns_only.py), [`implementations/python/evaluation/components/check_a_consumer/cases.json`](../../../evaluation/components/check_a_consumer/cases.json) and 24 more

### Top implementations of Dependent verification

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_consumer_check` | 100% (22 of 22 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Dependence soundness. Ensures a system built on another's solutions depends on them soundly: nothing unknown, nothing unverified, and nothing behind unknowingly.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Declared list, verified by command | `consumer-check:consumer-command` | The dependent system keeps one list of every point where it touches the solutions it builds on: which solution each serves, how it is chosen, which tests and metric cover it, and what is still missing. One command, run within the dependent system, verifies that list against the solutions as installed: each point names a solution that exists, each part built in a solution's place offers everything the solution's interface requires and has a current result on that solution's own cases, and the distance of the pinned version from its source is reported. A second command compares what the system depended on now selects with what the dependent system holds, judges each difference by the dependent system's metric, and advises taking it or keeping the difference. Nothing of the dependent system is sent anywhere. | [`interface.py`](interface.py) | selected |
| Installed contract tests | `consumer-check:contract-test-plugin` | The cases of each solution are shipped as tests that a dependent system installs and runs within its own tests, against the parts it built in that solution's place. Verification happens wherever the dependent system already runs its tests, and a failing case appears among its own failures. | no code yet |  |

## Metrics

- Dependence soundness (`metric-consumer-soundness`): Ensures a system built on another's solutions depends on them soundly: nothing unknown, nothing unverified, and nothing behind unknowingly. (leader `live_consumer_check`, 22 of 22 cases)

## Problems

- Dependence unverified (`prob-embedding-soundness-unknown`): A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.

## Ideals

- Sound dependence (`ideal-sound-integration`): A system is only as sound as its dependence on what it builds on. Dependence is sound when every point of it is known, held to the standard of what is depended on, and current by choice.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's runtime tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
