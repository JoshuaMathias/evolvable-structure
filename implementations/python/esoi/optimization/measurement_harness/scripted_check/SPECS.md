# Specifications of scripted_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### scripted-check

<!-- esoi-base: name=ccd2d2d9 description=eb66efd9 purpose=1fdd22e8 approach=005b04a9 out_of_scope=ffb40a3b measures_of_success=c5c45773 milestones=2f988f11 limitations=24d314d4 knowledge=b32781cc parameters=9d778647 inputs=2fdc8254 outputs=cc4d5d49 application_question=cc21e118 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=9e32f2d6 interface_name=954c798e implementations=5e475002 selected=5e475002 authoritative_metric_id=9e32f2d6 delegates_to=554efb0d -->

> Chosen now: [Case expectations in expect.py](#scripted-checkexpect-checks) (it is the one selected).

**Name**: Scripted check

**Description**: Decides, for each situation, whether what is run (a component, the workspace an agent finished, or the built world after a request has run) keeps its written promise (a contract, or a task's proof). Write one script per promise and situation, run it with no model where the implementation can neither read nor change it, and check the outcome against the promise.

**Purpose**: Decides, for each situation, whether what is run (a component, the workspace an agent finished, or the built world after a request has run) keeps its written promise (a contract, or a task's proof).

**Approach**: Write one script per promise and situation, run it with no model where the implementation can neither read nor change it, and check the outcome against the promise.

**Out of scope**: A promise no script can prove, which a judge reads instead; and what the results are combined into, which Real measurement does.

**Measures of success**: The share of the situations that would break whoever relies on a promise that have a script, and scripts whose repeated runs agree.

**Milestones**:
1. Clauses with no script are listed beside the scripts' results.
2. Scripts that passed before a change are run again after it, and held-out scripts are written by someone other than the implementer.

**Limitations**: Only scripted situations are seen; a promise wrong for those who rely on it still passes; a promise no script can prove is read by a judge instead.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-scripted-check-1 -->

**Parameters**: The promises, where a clause is one promise; one script per clause and situation, with how often that situation is met; regression, so that scripts that passed before the change must still pass; held-out scripts, written after the implementation last changed by someone other than its implementer; and repeats for a script that involves timing, injected failure or concurrency, where a script whose runs disagree fails.

**Inputs**: The component, the workspace an agent finished, or the built world after a request has run.

**Outputs**: Each script's pass or fail and the clause a failure broke; clauses with no script; regressions.

**Application question**: Where are the promises written, and which situations would break whoever relies on them if a promise were not kept?

**Problem ids**:
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-scripted-check](#metric-scripted-check)

**Interface name**: ScriptedChecking

**Implementations**:
- [expect-checks](#scripted-checkexpect-checks) (Case expectations in expect.py)

**Selected**: [expect-checks](#scripted-checkexpect-checks) (Case expectations in expect.py)

**Authoritative metric id**: [metric-scripted-check](#metric-scripted-check)

**Delegates to**:
- [measurement-harness](../SPECS.md#measurement-harness) (Real measurement)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### scripted-check:expect-checks

<!-- esoi-base: solution_id=f9af250c name=0d1e7efc description=85accf2b advantages=f46407a9 disadvantages=adf6d535 artifacts=3873794f -->

**Solution id**: [scripted-check](#scripted-check) (Scripted check)

**Name**: Case expectations in expect.py

**Description**: A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model.

**Advantages**: No model is called, so a check costs nothing and gives the same verdict every time; a new case is data only.

**Disadvantages**: It checks an output against stated expectations; it does not itself list the clauses that have no script or catch regressions.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/scripted_check/interface.py::ExpectChecks](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/scripted_check/expect.py::check](expect.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-scripted-check

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=f9af250c measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [scripted-check](#scripted-check) (Scripted check)

**Measuring solution ids**:
- [measure-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids**:
- [metric-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
