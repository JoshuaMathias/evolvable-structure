# consumer_check

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's operation tools](../README.md) > consumer_check

Part of [ESOI library's operation tools](../README.md)

## Dependent verification (`consumer-check`)

Show every system built on another's solutions whether its dependence on them is sound.

- Out of scope: Changing the dependent system; this solution makes its state evident and advises, and the dependent system's owner decides when to move. It's also not the measurement by which an improvement is judged; results are read where their owner keeps them.
- Delegates to: implementation-selection, assemble-by-name, measurement-harness, leaderboard
- Entry call: `esoi.run("consumer-check", 'esoi')`
- Selected implementation: Declared list, verified by command (`consumer-command`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/esoi/runtime/consumer_check/consumer.py`](consumer.py), [`implementations/python/esoi/runtime/consumer_check/follow.py`](follow.py), [`implementations/python/esoi/runtime/consumer_check/interface.py`](interface.py), [`implementations/python/evaluation/components/check_a_consumer/__init__.py`](../../../evaluation/components/check_a_consumer/__init__.py), [`implementations/python/evaluation/components/check_a_consumer/broken/__init__.py`](../../../evaluation/components/check_a_consumer/broken/__init__.py), [`implementations/python/evaluation/components/check_a_consumer/broken/columns_only.py`](../../../evaluation/components/check_a_consumer/broken/columns_only.py) and 25 more

### Top implementations of Dependent verification

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_consumer_check` | 100% (22 of 22 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Verification fidelity. Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Verification fidelity (`measure-consumer-soundness`)

Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Declared list, verified by command | `consumer-check:consumer-command` | The dependent system keeps one list of every point where it touches the solutions it builds on: which solution each serves, how it is chosen, which tests and metric cover it, and what is still missing. One command, run within the dependent system, verifies that list against the solutions as installed: each point names a solution that exists, each implementation the dependent system supplies for one of those solutions offers everything the solution's interface requires and has a current result on that solution's own cases, and how far the installed version of those solutions is behind their latest, counted in changes to the source, is reported. A second command compares what the system it builds on now selects with what the dependent system holds, reads the choices it inherits and the reason for each one it makes differently, ranks the newly selected implementation among the dependent system's results on its own metric, and advises taking it or keeping the difference. Nothing of the dependent system is sent anywhere. | [`interface.py`](interface.py) | selected |
| Shipped cases run as tests | `consumer-check:contract-test-plugin` | The cases of each solution are shipped as tests that a dependent system installs and runs within its own tests. Each implementation it supplies for one of those solutions is registered with those tests, which is how its points of dependence become known, and the same registration states the choices it inherits and the reason for each one it makes differently or holds back. A failing case appears among the dependent system's own failures, and so does any installed case that is older than its source. A newly selected implementation is run on the dependent system's own cases in the same test run. | no code yet |  |

## Metrics

- Verification fidelity (`metric-consumer-soundness`): Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound. (leader `live_consumer_check`, 22 of 22 cases)

## Problems

- Dependence unverified (`prob-embedding-soundness-unknown`): A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.

## Ideals

- Sound dependence (`ideal-sound-integration`): A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's operation tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
