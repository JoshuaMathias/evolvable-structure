# Specifications of scripted_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../../SPECS.md#optimization)

## Solutions

### scripted-check

<!-- esoi-base: name=451d3ac4 approach=252bb520 purpose=02655969 description=8900d337 out_of_scope=7fa6a39b measures_of_success=e156dd9e milestones=aba11cd4 limitations=5880c6e0 knowledge=b32781cc parameters=0fe2b513 inputs=9d117de6 outputs=2062589b application_question=fa515bca specializes=585c7005 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=9e32f2d6 interface_name=954c798e implementations=5e475002 selected=5e475002 authoritative_metric_id=9e32f2d6 -->

> Chosen now: [Case Expectations in expect.py](#scripted-checkexpect-checks) (it is the one selected).

**Name:** Check promises with scripts

**Approach:** Check each promise with its own script, run apart from the implementation and with no model.

**Purpose:** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

**Description:** Gives a fast, free and repeatable pass or fail on whether a built thing keeps a written promise, with no AI model's judgement involved. Each promise gets its own script for each situation in which it matters. The scripts run where the builder can neither read nor change them, so a pass cannot be gamed, and a script whose repeated runs disagree counts as failed.

**Out of scope:** Promises that no script can prove, such as quality that needs a reader's judgement; and combining script results with other evidence into one score.

**Measures of success:** Share of promises that have a script able to catch their breaking (shown by a deliberately broken version failing it); share of scripts whose repeated runs agree; share of earlier-passing scripts still passing after a change.

**Milestones:**
1. Clause coverage is 1 (every promise has a script) and unscripted clauses number 0, or each unscripted clause is listed as such.
2. Regressions number 0 after each change, and the share of scripts written by someone other than the implementer is above 0.

**Limitations:** Only the scripted situations are seen. A promise that is itself wrong for the people relying on it still passes. A script can be too weak to catch a real break.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-scripted-check-1 -->

**Parameters:** promises (The written promises to check; each clause is one promise), scripts (One script per promise and situation), situation_shares (How often people meet each situation, so that common situations are scripted first; optional), regression_rerun (Whether scripts that passed before a change are run again after it; optional), held_out_scripts (Scripts written after the implementation last changed, by someone other than its implementer; optional), repeats (How many times a script that involves timing, injected failure or concurrency is run; a script whose runs disagree fails; optional)

**Inputs:** subject (What is checked, one of a built component, the workspace an agent finished, or the system as it stands after a request has been handled)

**Outputs:** script_results (Each script's pass or fail, and the clause a failure broke), passed_share (The share of scripts that passed, from 0 to 1, higher is better), clause_coverage (The share of clauses that have a script, from 0 to 1, higher is better), unscripted_clauses (The clauses with no script, as a list), regressions (The scripts that passed before the change and fail now, as a list), disagreeing_scripts (The scripts whose repeated runs gave different results, as a list)

**Application question:** What have you promised that must always hold?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids:**
- [metric-scripted-check](#metric-for-check-promises-with-scripts)

**Interface name:** ScriptedChecking

**Implementations:**
- [expect-checks](#scripted-checkexpect-checks) (Case Expectations in expect.py)

**Selected:** [expect-checks](#scripted-checkexpect-checks) (Case Expectations in expect.py)

**Authoritative metric id:** [metric-scripted-check](#metric-for-check-promises-with-scripts)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### scripted-check:expect-checks

<!-- esoi-base: name=8491f7b3 description=85accf2b advantages=f46407a9 disadvantages=adf6d535 artifacts=3873794f solution_id=f9af250c uses_solution_ids=06474cab -->

**Name:** Case Expectations in expect.py

**Description:** A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model.

**Advantages:** No model is called, so a check costs nothing and gives the same verdict every time; a new case is data only.

**Disadvantages:** It checks an output against stated expectations; it does not itself list the clauses that have no script or catch regressions.

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/scripted_check/interface.py::ExpectChecks](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/scripted_check/expect.py::check](expect.py)

**Solution id:** [scripted-check](#scripted-check) (Check promises with scripts)

**Uses solution ids:**
- [evolve-python-code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Check promises with scripts

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=f9af250c measuring_solution_ids=4cab97d8 parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 parameters=72d40d55 -->

**Metric id:** metric-scripted-check · **Measures:** [scripted-check](#scripted-check)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction:** The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the method rates it blind on the same scale.

**Solution ids:**
- [scripted-check](#scripted-check) (Check promises with scripts)

**Measuring solution ids:**
- [measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parent metric ids:**
- [metric-measurement-quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: running a script for each written promise. Intended measurement: whether the promises hold. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
