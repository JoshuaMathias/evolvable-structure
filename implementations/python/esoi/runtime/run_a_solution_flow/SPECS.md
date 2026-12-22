# Specifications of run_a_solution_flow

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Runtime](../SPECS.md#runtime)

## Solutions

### run-a-solution-flow

<!-- esoi-base: name=4450bfee approach=f5e7f08c purpose=3d5a4dc8 description=8197bfb4 out_of_scope=2a0db1d1 measures_of_success=6d343f96 milestones=de118bd6 parameters=557cf091 inputs=fd51a336 outputs=250fae41 effects=9baf6ee3 application_question=6fc27fce problem_ids=4d709241 ideal_ids=357834a0 metric_ids=f33631ae implementations=ccd424d3 authoritative_metric_id=f33631ae milestones_sentence=a33488d4 -->

> Chosen now: [The flow.json runner](#run-a-solution-flowflow-json-runner) (it is the one selected).

**Name:** Run a solution flow

**Approach:** Walk the flow's steps in order, call each through `esoi.run` only when its input hash differs from the recorded run, and record each outcome, condition and loop.

**Purpose:** Let an intent's flow run from its specification, re-running only what changed.

**Description:** An intent's flow is data, so it can be run, drawn and checked from one source. The flow is written in `flow.json` in the intent's folder as steps (a call of a solution, named values, `if`, `for each`, `repeat until` with a maximum), each condition is evaluated by Evaluate a condition, a call is made only when its input differs from the recorded run, and the run is recorded with its outcome as data: done, a loop limit reached, the budget out (what was done, what remains, what was spent) or a failed call.

**Out of scope:** Evaluating a condition (Evaluate a condition); writing the flow; the gap checks; creating or revising an artifact.

**Measures of success:** The share of skipped steps whose output equals a fresh run, the count of steps recomputed that no changed input required (none), and every stop recorded as data with what remains.

**Milestones:**
- one-flow-from-data
  - **Sentence:** One real intent's flow runs from data, and a rerun continues at the first changed call.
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

**Application question:** Which flow should run for this intent, and with what cap?

**Problem ids:**
- [prob-swappable-needs-ceremony](../SPECS.md#prob-swappable-needs-ceremony) (Replaceability mistimed)
- [prob-work-does-not-last](../../SPECS.md#prob-work-does-not-last) (Short-lived work)

**Ideal ids:**
- [ideal-lasting-progress](../../SPECS.md#ideal-lasting-progress) (Lasting progress)

**Metric ids:**
- [metric-run-solution-flow](#metric-for-run-a-solution-flow)

**Implementations:**
- [flow-json-runner](#run-a-solution-flowflow-json-runner) (The flow.json runner)

**Authoritative metric id:** [metric-run-solution-flow](#metric-for-run-a-solution-flow)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### run-a-solution-flow:flow-json-runner

<!-- esoi-base: name=27d98485 description=cf57b25a advantages=50bcf8aa disadvantages=65bcc385 artifacts=d0caf97f solution_id=23e2afa1 -->

**Name:** The flow.json runner

**Description:** `esoi run-flow INTENT [--apply] [--budget calls=N]` reads the flow, shows the steps in a dry run, and with `--apply` runs them, keeps the record, stops before a call that would pass the budget, and ends a loop at its maximum with the outcome limit-reached.

**Advantages:** The flow is data, so what runs and what was recorded can be read without reading code; every stop is an outcome `esoi next` turns into an act.

**Disadvantages:** The flow is a file and not yet a template field (that is the author's to approve), `if` and `repeat until` are evaluated by the allowlisted expression language only, and spend of tokens and cost is recorded only when a result reports its usage.

**Artifacts:**
- [implementations/python/esoi/runtime/run_a_solution_flow/flow_run.py](flow_run.py)

**Solution id:** [run-a-solution-flow](#run-a-solution-flow) (Run a solution flow)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Run a solution flow

<!-- esoi-base: purpose=4529814c cascading_conditionals=1a92d7c1 formula=3417ea82 expiration=bf78bdf7 solution_ids=23e2afa1 measuring_solution_ids=e0b96d9c cascading_conditionals_instruction=18ee7663 -->

**Metric id:** metric-run-solution-flow · **Measures:** [run-a-solution-flow](#run-a-solution-flow)

**Formula:** [(measure-provenance-completeness, 1)]

> **Measured by:**
>
> - **Reproduce results from kept records** ([measure-provenance-completeness](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness)): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

**Purpose:** The share of skipped steps whose output equals a fresh run, over the flow runs evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would run a flow from data and re-run only what changed.
- one-flow [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One flow with an if and a repeat until is run, rerun unchanged and rerun with a changed input.
- thirty-reruns [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty reruns are compared with fresh runs.

**Expiration:** Results expire when the flow format changes; a tier's result otherwise stands.

**Solution ids:**
- [run-a-solution-flow](#run-a-solution-flow) (Run a solution flow)

**Measuring solution ids:**
- [measure-provenance-completeness](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness) (Reproduce results from kept records)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parameters, Command, Parent metric ids, Run policy ids.
