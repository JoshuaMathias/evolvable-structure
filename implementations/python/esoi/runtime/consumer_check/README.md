# Verify dependent systems

**Purpose:** Show every system built on another's solutions whether its dependence on them is sound.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Runtime](../README.md) > Verify dependent systems

Part of [ESOI Runtime](../README.md)

## [Verify dependent systems](README.md) ([`consumer-check`](SPECS.md#consumer-check))

**Approach:** Verify from the dependent system's side that each point of dependence is known, meets the standard of the solution it serves and is current or knowingly held back, and judge each improvement offered by the dependent system's own metric.

**Application question:** What solutions does your system build on, and should being behind on them fail your checks or only tell you?

**Out of scope:** Changing the dependent system; this solution makes its state evident and advises, and the dependent system's owner decides when to move. It's also not the measurement by which an improvement is judged; results are read where their owner keeps them.

- **Problems:**
  - **[Dependence unverified](SPECS.md#prob-embedding-soundness-unknown):** A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.
  - **[Unseen dependencies](../../SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
  - **[Contributions stay local](../../SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
- **Ideals:**
  - **[Sound dependence](SPECS.md#ideal-sound-integration):** A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.
  - **[Scaled value](../../SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- **Uses:** [Select implementations by context](../implementation_selection/README.md), [Assemble systems by interface](../assemble_by_name/README.md), [Compare implementations by metric](../../optimization/leaderboard/README.md), [Measure implementations on real cases](../../optimization/measurement_harness/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Operate ESOI](../../README.md)
- **Entry call:** `esoi.run("consumer-check", 'esoi')`
- **Selected implementation:** **[Declared List, Verified by Command](SPECS.md#consumer-checkconsumer-command):** The dependent system keeps one list of every point where it touches the solutions it builds on: which solution each serves, how it is chosen, which tests and metric cover it, and what is still missing. One command, run within the dependent system, verifies that list against the solutions as installed: each point names a solution that exists, each implementation the dependent system supplies for one of those solutions offers everything the solution's interface requires and has a current result on that solution's own cases, and how far the installed version of those solutions is behind their latest, counted in changes to the source, is reported. A second command compares what the system it builds on now selects with what the dependent system holds, reads the choices it inherits and the reason for each one it makes differently, ranks the newly selected implementation among the dependent system's results on its own metric, and advises taking it or keeping the difference. Nothing of the dependent system is sent anywhere.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-verify-dependent-systems):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: dependent systems, built for the purpose and real ones, each with its points of dependence on another's solutions and the state of each, sound or unsound with what is wrong. Pass rule: a point passes when the implementation reports its state as it truly is; a point it never brings to light fails; the value is the share passed over all systems. Ensures: Ensures what a system built on another's solutions is told about its dependence is true: nothing unsound passes unseen, and nothing sound is called unsound. Limits: A point of dependence that neither the implementation nor an independent inspection brings to light is not counted. A true report that a part meets the cases of the solution it serves doesn't show that those cases represent what the dependent system's own users need. A constructed dependent system is simpler than a real one. Whether each improvement offered was judged rightly by the dependent system's own metric is not seen.
- Implemented by: [`implementations/python/esoi/runtime/consumer_check/consumer.py`](consumer.py), [`implementations/python/esoi/runtime/consumer_check/follow.py`](follow.py), [`implementations/python/esoi/runtime/consumer_check/interface.py`](interface.py), [`implementations/python/esoi/__main__.py`](../../__main__.py), [`implementations/python/esoi/command_table.py`](../../command_table.py), [`implementations/python/evaluation/components/check_a_consumer/__init__.py`](../../../evaluation/components/check_a_consumer/__init__.py), [`implementations/python/evaluation/components/check_a_consumer/broken/__init__.py`](../../../evaluation/components/check_a_consumer/broken/__init__.py), [`implementations/python/evaluation/components/check_a_consumer/broken/columns_only.py`](../../../evaluation/components/check_a_consumer/broken/columns_only.py) and 29 more

### Top implementations of Verify dependent systems

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_consumer_check` | 100% (22 of 22 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-verify-dependent-systems)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Declared List, Verified by Command](SPECS.md#consumer-checkconsumer-command)** | `consumer-check:consumer-command` | The dependent system keeps one list of every point where it touches the solutions it builds on: which solution each serves, how it is chosen, which tests and metric cover it, and what is still missing. One command, run within the dependent system, verifies that list against the solutions as installed: each point names a solution that exists, each implementation the dependent system supplies for one of those solutions offers everything the solution's interface requires and has a current result on that solution's own cases, and how far the installed version of those solutions is behind their latest, counted in changes to the source, is reported. A second command compares what the system it builds on now selects with what the dependent system holds, reads the choices it inherits and the reason for each one it makes differently, ranks the newly selected implementation among the dependent system's results on its own metric, and advises taking it or keeping the difference. Nothing of the dependent system is sent anywhere. | [`interface.py`](interface.py) | selected | [Select implementations by context](../implementation_selection/README.md), [Assemble systems by interface](../assemble_by_name/README.md), [Compare implementations by metric](../../optimization/leaderboard/README.md), [Measure implementations on real cases](../../optimization/measurement_harness/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Shipped Cases Run as Tests](SPECS.md#consumer-checkcontract-test-plugin)** | `consumer-check:contract-test-plugin` | The cases of each solution are shipped as tests that a dependent system installs and runs within its own tests. Each implementation it supplies for one of those solutions is registered with those tests, which is how its points of dependence become known, and the same registration states the choices it inherits and the reason for each one it makes differently or holds back. A failing case appears among the dependent system's own failures, and so does any installed case that is older than its source. A newly selected implementation is run on the dependent system's own cases in the same test run. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-verify-dependent-systems):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_consumer_check`, 22 of 22 cases)

## Problems

- **[Dependence unverified](SPECS.md#prob-embedding-soundness-unknown):** A system built on another's solutions cannot tell whether its use of them is still sound, or how far it has fallen behind their improvements.

## Ideals

- **[Sound dependence](SPECS.md#ideal-sound-integration):** A system is only as sound as its dependence on what it builds on. What is built on something sound inherits that soundness only where the dependence itself is known and proven.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Runtime](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
