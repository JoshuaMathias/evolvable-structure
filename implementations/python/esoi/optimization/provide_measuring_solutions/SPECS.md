# Specifications of provide_measuring_solutions

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../SPECS.md#optimization)

## Solutions

### provide-measuring-solutions

<!-- esoi-base: name=5d0c101c approach=2a0dbae9 purpose=f41e5f95 description=1d219ce9 out_of_scope=8a95883b measures_of_success=68eece66 milestones=1aed8b59 parameters=41166023 inputs=add697fc outputs=f54c45b8 usage_notes=4d8c9c61 application_question=1e5c6754 problem_ids=601226eb ideal_ids=674989fe metric_ids=9a4e76f0 implementations=82226049 selected=82226049 authoritative_metric_id=9a4e76f0 milestones_sentence=793c23cf -->

> Chosen now: [Measuring Solutions](measuring/SPECS.md#measuring) (it is the one selected).

**Name:** Provide measuring solutions

**Approach:** Hold every measuring solution in one hierarchy, and have each metric apply one with its own parameters instead of writing a measure of its own.

**Purpose:** Give every metric a measuring solution to apply, found in one place apart from the solution it measures.

**Description:** Every metric measures with a measuring solution, and the measuring solutions are held together in one hierarchy beneath this solution, apart from the intents of the solutions they measure. A metric applies one by name and gives its own parameters, so a measure that only restates a foundational one with fixed parameters is not written twice; a new measuring solution is written only when consideration of existing and more foundational solutions finds none that fits. Every measuring solution outputs one normalized score between 0 and 1, which the formula of the metric that applies it combines, and one or more raw values in their natural units (counts, rates, ratings or times, each named with its unit), which a person can read.

**Out of scope:** Deciding whether a measure is good, which belongs to the measures of the measuring solutions, and running a metric.

**Measures of success:** How often a metric applies an existing measuring solution with parameters instead of adding a measuring solution of its own.

**Milestones:**
- applied-not-added [metric=metric-provide-measuring-solutions@tier-2]
  - **Sentence:** Tier 2 passes: every metric names a measuring solution that exists, and none of the measuring solutions restates a foundational one with fixed parameters.

**Parameters:** metric (the metric that needs a measure)

**Inputs:** measured_solution (the solution the metric measures)

**Outputs:**
- measuring_solution (the id of the measuring solution to apply)
- parameters (the metric's answers to that solution's application question)

**Usage notes:** Milestones, the conditions of a metric's tiers (its cascading conditionals), period goals and quest completion criteria may each be written in either form: a raw value, naming the output it uses (for example paid_subscribers reaches 500 by March), or the normalized score. The measuring solution gives both for the same reading, so any of them and a metric run compare directly. What it settles: which measuring solution the metric applies, and with which parameters.

**Application question:** What do you want to be able to tell is going well?

**Problem ids:**
- [prob-measure-restated-per-metric](measuring/SPECS.md#prob-measure-restated-per-metric) (Measure restated per metric)
- [prob-metric-measures-a-stand-in](../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-faithful-measurement](../SPECS.md#ideal-faithful-measurement) (Faithful measurement)
- [ideal-trustworthy-evidence](../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-measure-defined-once](measuring/SPECS.md#ideal-measure-defined-once) (Measure defined once)

**Metric ids:**
- [metric-provide-measuring-solutions](#metric-for-provide-measuring-solutions)

**Implementations:**
- [measuring](measuring/SPECS.md#measuring) (Measuring Solutions)

**Selected:** [measuring](measuring/SPECS.md#measuring) (Measuring Solutions)

**Authoritative metric id:** [metric-provide-measuring-solutions](#metric-for-provide-measuring-solutions)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Effects, Specializes, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids.

## Metrics

### Metric for Provide measuring solutions

<!-- esoi-base: cascading_conditionals=324ada4f formula=83c74dba expiration=2dc8d80e solution_ids=4fec6b35 measuring_solution_ids=f9af250c cascading_conditionals_instruction=34e35482 cascading_conditionals_pass=acc25973 cascading_conditionals_when=15bf560d parameters=761617c8 -->

**Metric id:** metric-provide-measuring-solutions · **Measures:** [provide-measuring-solutions](#provide-measuring-solutions)

**Formula:** [(scripted-check, 1)]

> **Measured by:**
>
> - **Check promises with scripts** ([scripted-check](../measurement_harness/scripted_check/SPECS.md#scripted-check)): Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A script reads every metric: it names a measuring solution that exists, and every measuring solution sits in the measuring hierarchy.
  - **Pass:** Every metric applies an existing measuring solution that is in the hierarchy.
  - **When:** After the idea tier passes.

**Expiration:** Results expire when a metric or a measuring solution is added, removed or renamed.

**Solution ids:**
- [provide-measuring-solutions](#provide-measuring-solutions) (Provide measuring solutions)

**Measuring solution ids:**
- [scripted-check](../measurement_harness/scripted_check/SPECS.md#scripted-check) (Check promises with scripts)

**Parameters:**

- **Check promises with scripts** ([scripted-check](../measurement_harness/scripted_check/SPECS.md#scripted-check))
  - **Question:** What have you promised that must always hold?
  - **Answer:** Promises: every metric names a measuring solution that exists; every measuring solution is in the measuring hierarchy. Scripts: one script reads every metrics file.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Parent metric ids, Run policy ids.
