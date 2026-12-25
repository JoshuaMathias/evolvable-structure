# Run a solution flow

**Purpose:** Let what an intent's flow shows, does and records be one and the same, re-running only what changed.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Runtime](../README.md) > Run a solution flow

Part of [ESOI Runtime](../README.md)

## [Run a solution flow](README.md) ([`run-a-solution-flow`](SPECS.md#run-a-solution-flow))

**Approach:** Keep one source for each flow, read its diagram and its steps from that source, call each solution through its interface only when its input or code changed, and record each outcome.

**Application question:** What should run, and how much may it spend?

**Out of scope:** Evaluating a condition (Evaluate a condition); writing the flow; the gap checks; creating or revising an artifact.

- **Problems:**
  - **[Replaceability mistimed](../SPECS.md#prob-swappable-needs-ceremony):** Making a part of a system replaceable costs effort before any alternative to it exists, so parts tend to be built fixed to the one way they were first carried out, and a later improvement can't reach those who depend on them.
  - **[Short-lived work](../../SPECS.md#prob-work-does-not-last):** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
- **Ideals:**
  - **[Lasting progress](../../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Evolve code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Operate ESOI](../../README.md)
- **Entry call:** `esoi run-flow INTENT`
- **Selected implementation:** **[The Recorded Flow Function](SPECS.md#run-a-solution-flowrecorded-flow-function):** The flow is a function that calls the intent's solutions in the language the rest of the implementation is written in. Its diagram, and a dry run that lists its steps and what they may cost, are read from the function without running it. While it runs, each call's input, output and spend are kept in a record. A call is matched to its record by the solution it calls, its input and the code it runs, so a later run repeats only the calls whose input or code changed. A step can ask a person or a model: with no answer yet, the run stops with the question, and once it is answered the function runs again from the top, each call already recorded returning its kept output, until it passes that point. Every way of stopping is an outcome kept as data with what was done, what remains and what was spent: done, waiting for a person, a loop's limit reached, the budget out, or a failed call. A call made by a name decided while running is added to the diagram from the record, marked as observed.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-run-a-solution-flow):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the output of a skipped step equals a fresh run. Holder: code.
- Implemented by: [`implementations/python/esoi/runtime/run_a_solution_flow/belongs_to.py`](belongs_to.py), [`implementations/python/esoi/runtime/run_a_solution_flow/called_solution.py`](called_solution.py), [`implementations/python/esoi/runtime/run_a_solution_flow/flow_function.py`](flow_function.py), [`implementations/python/esoi/runtime/run_a_solution_flow/flow_run.py`](flow_run.py), [`implementations/python/esoi/runtime/run_a_solution_flow/flow_starters.py`](flow_starters.py), [`implementations/python/esoi/runtime/run_a_solution_flow/flow_steps.py`](flow_steps.py), [`implementations/python/esoi/runtime/run_a_solution_flow/flow_text.py`](flow_text.py), [`implementations/python/esoi/runtime/run_a_solution_flow/kept_values.py`](kept_values.py) and 12 more

### Top implementations of Run a solution flow

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `flow_as_data` | 100% (22 of 22 cases) | free |  |
| 2 | `flow_as_function` | 100% (22 of 22 cases) | free |  |

How sure: `flow_as_data` and `flow_as_function` are level.

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-run-a-solution-flow)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[The flow.json runner](SPECS.md#run-a-solution-flowflow-json-runner)** | `run-a-solution-flow:flow-json-runner` | The flow is data: a list of steps in a file of the intent's folder, each a call of a solution, a named value, a condition, a loop with a limit, a question for a person or a question for a model. One runner reads the file. It lists the steps and what they may cost without calling anything, and when told to, runs them in order. Conditions are evaluated by the solution Evaluate a condition. Each call is kept under its step's own name and its place in the loops around it, with its input, its output and the code it ran, so a later run repeats only the calls whose input or code changed. With no answer yet to a question the run stops, and goes on from there once it is answered. A call that would pass the budget isn't made. Every way of stopping is an outcome kept as data with what was done, what remains and what was spent: done, waiting for a person, a loop's limit reached, the budget out, or a failed call. | [`flow_run.py`](flow_run.py) |  | none |
| **[The Flow Function](SPECS.md#run-a-solution-flowflow-function)** | `run-a-solution-flow:flow-function` | The flow is a function that calls the intent's solutions in the language the rest of the implementation is written in. Its diagram, its steps and what passes between them are read from that function without running it, and are drawn again whenever it changes. Conditions and loops are those of the language. Running the flow is calling the function, and each solution's own kept output is reused when its input and code are unchanged. | no code yet |  | none |
| **[The Observed Run](SPECS.md#run-a-solution-flowobserved-run)** | `run-a-solution-flow:observed-run` | The flow is a function that calls the intent's solutions, and each call is noted as it happens: its input, its output, and which earlier output it received. The diagram is drawn from the notes of the latest run. | no code yet |  | none |
| **[The Journaled Flow Function](SPECS.md#run-a-solution-flowjournaled-flow-function)** | `run-a-solution-flow:journaled-flow-function` | The flow is a function that calls the intent's solutions in the language the rest of the implementation is written in, and its diagram is read from that function without running it. While it runs, each call's input and output are kept in a journal. A step can ask a person or a model: when no answer is there yet the run stops with the question, and once it is answered the function runs again from the top, each call the journal holds returning its kept output, until it passes the point where it stopped. The caps on calls, time and spend are checked before each call that isn't in the journal. | no code yet |  | none |
| **[The Recorded Flow Function](SPECS.md#run-a-solution-flowrecorded-flow-function)** | `run-a-solution-flow:recorded-flow-function` | The flow is a function that calls the intent's solutions in the language the rest of the implementation is written in. Its diagram, and a dry run that lists its steps and what they may cost, are read from the function without running it. While it runs, each call's input, output and spend are kept in a record. A call is matched to its record by the solution it calls, its input and the code it runs, so a later run repeats only the calls whose input or code changed. A step can ask a person or a model: with no answer yet, the run stops with the question, and once it is answered the function runs again from the top, each call already recorded returning its kept output, until it passes that point. Every way of stopping is an outcome kept as data with what was done, what remains and what was spent: done, waiting for a person, a loop's limit reached, the budget out, or a failed call. A call made by a name decided while running is added to the diagram from the record, marked as observed. | [`flow_function.py`](flow_function.py) | selected | [Evolve code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-run-a-solution-flow):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make. (leader `flow_as_data`, 22 of 22 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Runtime](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
