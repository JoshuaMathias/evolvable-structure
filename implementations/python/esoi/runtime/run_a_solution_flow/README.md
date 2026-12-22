# Run a solution flow

**Purpose:** Let an intent's flow run from its specification, re-running only what changed.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Runtime](../README.md) > Run a solution flow

Part of [ESOI Runtime](../README.md)

## [Run a solution flow](README.md) ([`run-a-solution-flow`](SPECS.md#run-a-solution-flow))

**Approach:** Walk the flow's steps in order, call each through `esoi.run` only when its input hash differs from the recorded run, and record each outcome, condition and loop.

**Application question:** Which flow should run for this intent, and with what cap?

**Out of scope:** Evaluating a condition (Evaluate a condition); writing the flow; the gap checks; creating or revising an artifact.

- **Problems:**
  - **[Replaceability mistimed](../SPECS.md#prob-swappable-needs-ceremony):** Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
  - **[Short-lived work](../../SPECS.md#prob-work-does-not-last):** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
- **Ideals:**
  - **[Lasting progress](../../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Used by:** [Operate ESOI](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[The flow.json runner](SPECS.md#run-a-solution-flowflow-json-runner):** `esoi run-flow INTENT [--apply] [--budget calls=N]` reads the flow, shows the steps in a dry run, and with `--apply` runs them, keeps the record, stops before a call that would pass the budget, and ends a loop at its maximum with the outcome limit-reached.
- **Metric:** **[Reproduce results from kept records](SPECS.md#metric-for-run-a-solution-flow):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
  - **Formula:** [(measure-provenance-completeness, 1)]
  - **Measured by:**
    - **[Reproduce results from kept records](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- Implemented by: [`implementations/python/esoi/ask_model_claude.py`](../../ask_model_claude.py), [`implementations/python/esoi/runtime/run_a_solution_flow/flow_run.py`](flow_run.py), [`implementations/python/esoi/runtime/run_a_solution_flow/simulated_arm.py`](simulated_arm.py)

### Top implementations of Run a solution flow

| Implementation | Result | In use |
|---|---|---|
| The flow.json runner (`flow-json-runner`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Reproduce results from kept records](SPECS.md#metric-for-run-a-solution-flow)**. Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[The flow.json runner](SPECS.md#run-a-solution-flowflow-json-runner)** | `run-a-solution-flow:flow-json-runner` | `esoi run-flow INTENT [--apply] [--budget calls=N]` reads the flow, shows the steps in a dry run, and with `--apply` runs them, keeps the record, stops before a call that would pass the budget, and ends a loop at its maximum with the outcome limit-reached. | [`flow_run.py`](flow_run.py) | selected | none |

## Metrics

- **[Reproduce results from kept records](SPECS.md#metric-for-run-a-solution-flow):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Runtime](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
