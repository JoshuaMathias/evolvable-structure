# Specifications of run_a_solution_flow

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Runtime](../SPECS.md#runtime)

## Solutions

### run-a-solution-flow

<!-- esoi-base: name=4450bfee approach=45be812e purpose=3ce8e5ba description=d03ccecb out_of_scope=2a0db1d1 measures_of_success=6d343f96 milestones=de118bd6 parameters=557cf091 inputs=fd51a336 outputs=250fae41 effects=9baf6ee3 usage_notes=647ae59a application_question=c73b446a problem_ids=4d709241 ideal_ids=357834a0 metric_ids=f33631ae implementations=81e6cb28 selected=5cc333bb authoritative_metric_id=f33631ae milestones_sentence=38ac7aeb -->

> Chosen now: [The Recorded Flow Function](#run-a-solution-flowrecorded-flow-function) (it is the one selected). [The flow.json runner](#run-a-solution-flowflow-json-runner) is a challenger at cases.

**Name:** Run a solution flow

**Approach:** Keep one source for each flow, read its diagram and its steps from that source, call each solution through its interface only when its input or code changed, and record each outcome.

**Purpose:** Let what an intent's flow shows, does and records be one and the same, re-running only what changed.

**Description:** An intent's flow has one source, from which it is run, drawn and checked, so what is shown is what happens. A flow calls solutions in order, under conditions and in loops that have a limit, and can wait for a person or a model to answer. A call is made only when its input or the code it runs differs from the recorded run, so a flow that stopped goes on from where it was. Each run is recorded with its outcome as data: done, waiting for an answer, a loop limit reached, the budget out (what was done, what remains, what was spent) or a failed call.

**Out of scope:** Evaluating a condition (Evaluate a condition); writing the flow; the gap checks; creating or revising an artifact.

**Measures of success:** The share of skipped steps whose output equals a fresh run, the count of steps recomputed that no changed input required (none), and every stop recorded as data with what remains.

**Milestones:**
- one-flow-from-data
  - **Sentence:** One real intent's flow runs, and a rerun continues at the first changed call.
- thirty-reruns
  - **Sentence:** Thirty reruns skip every unchanged step.

**Parameters:** flow (the flow file to run); budget (a cap on calls, tokens, cost or seconds for this run, lower than the flow's own)

**Inputs:**
- flow_inputs (the flow's own declared inputs)
- prior_run (the recorded run, optional)

**Outputs:**
- flow_outputs
- run_record (per step: input hash, output hash, ran or skipped; per condition and loop; the outcome, the spend and what remains)

**Effects:** Writes the run record to `.esoi_cache/flow_runs/INTENT.json` and a failure record when a call fails; nothing else.

**Usage notes:** Write the flow as a function that calls solutions, and run it with `esoi run-flow INTENT`. After a stop, run the same command again: finished steps are not repeated. Put what varies from run to run, such as the time or a random choice, in `keep`, so a continued run sees the same value.

**Application question:** What should run, and how much may it spend?

**Problem ids:**
- [prob-swappable-needs-ceremony](../SPECS.md#prob-swappable-needs-ceremony) (Replaceability mistimed)
- [prob-work-does-not-last](../../SPECS.md#prob-work-does-not-last) (Short-lived work)

**Ideal ids:**
- [ideal-lasting-progress](../../SPECS.md#ideal-lasting-progress) (Lasting progress)

**Metric ids:**
- [metric-run-solution-flow](#metric-for-run-a-solution-flow)

**Implementations:**
- [flow-json-runner](#run-a-solution-flowflow-json-runner) (The flow.json runner)
- [flow-function](#run-a-solution-flowflow-function) (The Flow Function)
- [observed-run](#run-a-solution-flowobserved-run) (The Observed Run)
- [journaled-flow-function](#run-a-solution-flowjournaled-flow-function) (The Journaled Flow Function)
- [recorded-flow-function](#run-a-solution-flowrecorded-flow-function) (The Recorded Flow Function)

**Selected:** [recorded-flow-function](#run-a-solution-flowrecorded-flow-function) (The Recorded Flow Function)

**Authoritative metric id:** [metric-run-solution-flow](#metric-for-run-a-solution-flow)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Specializes, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### run-a-solution-flow:flow-json-runner

<!-- esoi-base: name=27d98485 description=84c8acc2 advantages=d1bcb349 disadvantages=3f32b27e artifacts=c9c85b9e solution_id=23e2afa1 -->

**Name:** The flow.json runner

**Description:** The flow is data: a list of steps in a file of the intent's folder, each a call of a solution, a named value, a condition, a loop with a limit, a question for a person or a question for a model. One runner reads the file. It lists the steps and what they may cost without calling anything, and when told to, runs them in order. Conditions are evaluated by the solution Evaluate a condition. Each call is kept under its step's own name and its place in the loops around it, with its input, its output and the code it ran, so a later run repeats only the calls whose input or code changed. With no answer yet to a question the run stops, and goes on from there once it is answered. A call that would pass the budget isn't made. Every way of stopping is an outcome kept as data with what was done, what remains and what was spent: done, waiting for a person, a loop's limit reached, the budget out, or a failed call.

**Advantages:** What runs and what was recorded can be read, checked and changed by a person or a program without reading code. Because each step has a name of its own, a kept output is always matched to the right step, and nothing between the steps can have a hidden effect.

**Disadvantages:** Conditions and values are written in a small language of the runner's own, which has to be learned, and which the tools for ordinary code don't check. Anything that language can't say has to become a solution of its own. A flow that already exists in code is written a second time, and the two can differ. The diagram is drawn from the specifications and not from this file.

**Artifacts:**
- [implementations/python/esoi/runtime/run_a_solution_flow/flow_run.py](flow_run.py)
- $ esoi run run_a_solution_flow --impl flow_as_data | measures it

**Solution id:** [run-a-solution-flow](#run-a-solution-flow) (Run a solution flow)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### run-a-solution-flow:flow-function

<!-- esoi-base: name=842d1228 description=fef7c799 advantages=e7d6fba1 disadvantages=b8dea88f solution_id=23e2afa1 -->

**Name:** The Flow Function

**Description:** The flow is a function that calls the intent's solutions in the language the rest of the implementation is written in. Its diagram, its steps and what passes between them are read from that function without running it, and are drawn again whenever it changes. Conditions and loops are those of the language. Running the flow is calling the function, and each solution's own kept output is reused when its input and code are unchanged.

**Advantages:** What is drawn is what runs, since there is only one source. Whoever can write the language can write a flow, and its tools check it.

**Disadvantages:** It can't stop to wait for a person and go on later: a run ends when the function returns or fails. A step chosen by name while running isn't drawn. Someone who doesn't read the language can read the diagram and not change it.

**Solution id:** [run-a-solution-flow](#run-a-solution-flow) (Run a solution flow)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### run-a-solution-flow:observed-run

<!-- esoi-base: name=77e20ff9 description=03452254 advantages=8f9d504c disadvantages=7be26300 solution_id=23e2afa1 -->

**Name:** The Observed Run

**Description:** The flow is a function that calls the intent's solutions, and each call is noted as it happens: its input, its output, and which earlier output it received. The diagram is drawn from the notes of the latest run.

**Advantages:** It shows what happened, with the values that passed, whatever way each step was reached. No reading of code is needed, so it works for a flow in any language.

**Disadvantages:** A flow that has never run has no diagram. A branch not taken is missing, so two runs of one flow can be drawn differently, and drawing costs a run.

**Solution id:** [run-a-solution-flow](#run-a-solution-flow) (Run a solution flow)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### run-a-solution-flow:journaled-flow-function

<!-- esoi-base: name=349c80de description=c7586256 advantages=95c09cf6 disadvantages=73861d2b solution_id=23e2afa1 -->

**Name:** The Journaled Flow Function

**Description:** The flow is a function that calls the intent's solutions in the language the rest of the implementation is written in, and its diagram is read from that function without running it. While it runs, each call's input and output are kept in a journal. A step can ask a person or a model: when no answer is there yet the run stops with the question, and once it is answered the function runs again from the top, each call the journal holds returning its kept output, until it passes the point where it stopped. The caps on calls, time and spend are checked before each call that isn't in the journal.

**Advantages:** What is drawn, what runs and what waits for a person have one source. Conditions and loops are those of the language. A change to one step runs again only what depends on it.

**Disadvantages:** Everything between the calls runs again on each resumption, so it has to give the same result each time and change nothing outside. A step chosen by name while running isn't drawn. Someone who doesn't read the language can read the diagram and not change it.

**Solution id:** [run-a-solution-flow](#run-a-solution-flow) (Run a solution flow)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### run-a-solution-flow:recorded-flow-function

<!-- esoi-base: name=1382e4a1 description=c8d7cb3f advantages=504651c0 disadvantages=462f259d artifacts=19ff3f62 solution_id=23e2afa1 uses_solution_ids=b4c2e16c -->

**Name:** The Recorded Flow Function

**Description:** The flow is a function that calls the intent's solutions in the language the rest of the implementation is written in. Its diagram, and a dry run that lists its steps and what they may cost, are read from the function without running it. While it runs, each call's input, output and spend are kept in a record. A call is matched to its record by the solution it calls, its input and the code it runs, so a later run repeats only the calls whose input or code changed. A step can ask a person or a model: with no answer yet, the run stops with the question, and once it is answered the function runs again from the top, each call already recorded returning its kept output, until it passes that point. Every way of stopping is an outcome kept as data with what was done, what remains and what was spent: done, waiting for a person, a loop's limit reached, the budget out, or a failed call. A call made by a name decided while running is added to the diagram from the record, marked as observed.

**Advantages:** What is drawn, what runs, what waits for a person and what is recorded have one source. Conditions and loops are those of the language. A change to one step runs again only what depends on it, and what comes next after any stop is known from its outcome.

**Disadvantages:** What stands between the calls runs again on each resumption, so it has to give the same result each time; a run that finds it doesn't stops and names the step. Someone who doesn't read the language can read the diagram and not change it.

**Artifacts:**
- [implementations/python/esoi/runtime/run_a_solution_flow/flow_function.py](flow_function.py)
- [implementations/python/esoi/runtime/run_a_solution_flow/flow_steps.py](flow_steps.py) | reads the steps and the diagram from the code
- [implementations/python/esoi/runtime/run_a_solution_flow/kept_values.py](kept_values.py)
- $ esoi run-flow INTENT | shows, draws or runs the flow
- $ esoi run run_a_solution_flow --impl flow_as_function | measures it

**Solution id:** [run-a-solution-flow](#run-a-solution-flow) (Run a solution flow)

**Uses solution ids:**
- [evolve-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Run a solution flow

<!-- esoi-base: purpose=4529814c cascading_conditionals=57e3fbc0 formula=740fdc59 expiration=bf78bdf7 solution_ids=23e2afa1 measuring_solution_ids=f9028ead parameters=1b9d52c5 command=cb5fd126 cascading_conditionals_instruction=db1cb7e8 -->

**Metric id:** metric-run-solution-flow · **Measures:** [run-a-solution-flow](#run-a-solution-flow)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of skipped steps whose output equals a fresh run, over the flow runs evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would run a flow from data and re-run only what changed.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Constructed flows are run, answered, stopped and changed while they are under way, each written in the form the implementation reads. A flow must end as expected, with no finished work done again and none skipped that changed.
- one-flow [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One flow with an if and a repeat until is run, rerun unchanged and rerun with a changed input.
- thirty-reruns [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty reruns are compared with fresh runs.

**Expiration:** Results expire when the flow format changes; a tier's result otherwise stands.

**Solution ids:**
- [run-a-solution-flow](#run-a-solution-flow) (Run a solution flow)

**Measuring solution ids:**
- [measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the output of a skipped step equals a fresh run. Holder: code.

**Command:** esoi run run_a_solution_flow --impl flow_as_function

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent metric ids, Run policy ids.
