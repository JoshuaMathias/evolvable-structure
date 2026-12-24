# Specifications of reuse_outputs

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI Runtime](../SPECS.md#runtime)

## Solutions

### reuse-outputs

<!-- esoi-base: name=ab568d79 approach=1de53851 purpose=8cf1c3f1 description=8993df6e out_of_scope=88a9b2ef measures_of_success=bf4a85c7 milestones=951f54b3 parameters=8be1cca1 inputs=8a83d448 outputs=01963146 effects=004df34d usage_notes=6eafa39e application_question=80e758c8 problem_ids=f1570b5f ideal_ids=6170bc12 metric_ids=f8ce03b3 interface_name=8ac35810 implementations=eecbd557 selected=eecbd557 authoritative_metric_id=f8ce03b3 milestones_sentence=2d28ce06 -->

> Chosen now: [Kept Outputs in Project Files](#reuse-outputsjson-file-store) (it is the one selected).

**Name:** Reuse unchanged outputs

**Approach:** Keep each output under the implementation version, inputs and parameters that produced it, and recompute it when any of these changes.

**Purpose:** Spare callers the cost of recomputing outputs that would come out the same, such as derived assumptions.

**Description:** Many outputs change rarely, such as derived assumptions, yet each call would pay to compute them again. A kept output is returned only for the same implementation version, inputs and parameters, so it's never stale when the implementation changes. Each solution states whether its outputs may be kept: deterministic ones always, nondeterministic ones only where one run's answer is good enough. A caller that records a kept output in its own spec is told when that output changes.

**Out of scope:** Judging whether an output is correct.

**Measures of success:** How often a kept output matches what a fresh run would give, and how much cost reuse saves.

**Milestones:**
- no-stale-output [metric=metric-reuse-outputs@tier-2]
  - **Sentence:** Tier 2 of Scripted check: no kept output is returned after the implementation that produced it changes.

**Parameters:**
- keep (never, always, or until expiration; the solution sets the default and a caller may ask for a fresh output)
- expiration (optional)

**Inputs:**
- solution_name
- call_inputs
- call_parameters
- implementation_version (from the selection that served the call)

**Outputs:**
- outputs
- reused (whether the output was kept or newly computed)
- produced_by (the implementation version that produced it)

**Effects:** marks_outputs_stale (When an implementation changes, its kept outputs are marked stale), dependents_told (Their registered dependents are told)

**Usage notes:** Apply philosophy keeps every judgement and the model merge of Interpret philosophy keeps its decision through it; the store is .esoi_cache/outputs under the project (ESOI_REUSE_DIR names another folder). The interpretive framework's fingerprint is part of a judgement's parameters, so changing one assumption makes the judgements that depended on it stale and they are recomputed.

**Application question:** How long does an answer stay good here?

**Problem ids:**
- [prob-dependents-unaware-of-change](../../SPECS.md#prob-dependents-unaware-of-change) (Unseen dependencies)
- [prob-embedding-soundness-unknown](../consumer_check/SPECS.md#prob-embedding-soundness-unknown) (Dependence unverified)

**Ideal ids:**
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-reuse-outputs](#metric-for-reuse-unchanged-outputs)

**Interface name:** ReuseOutputs

**Implementations:**
- [json-file-store](#reuse-outputsjson-file-store) (Kept Outputs in Project Files)

**Selected:** [json-file-store](#reuse-outputsjson-file-store) (Kept Outputs in Project Files)

**Authoritative metric id:** [metric-reuse-outputs](#metric-for-reuse-unchanged-outputs)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### reuse-outputs:json-file-store

<!-- esoi-base: name=2905b2a5 description=cde65ca9 advantages=85cdb91d disadvantages=58e27809 artifacts=399a88d0 solution_id=295ee7c7 uses_solution_ids=06474cab -->

**Name:** Kept Outputs in Project Files

**Description:** Each output is a JSON file of its own under the project (.esoi_cache/outputs, or in the folder ESOI_REUSE_DIR names), named by a digest of the solution, its inputs and its parameters, with the implementation version that produced it (a digest of the implementation's source). A lookup returns the output only when the version matches and it has not expired. Recording an output made by a new version replaces the old one and tells the dependents registered for the solution.

**Advantages:** It needs no service, and a change to the implementation, an input or a parameter (the interpretive framework is one) cannot return a stale output.

**Disadvantages:** The folder serves one project and is not shared between machines; a version is the source of a whole module, so an edit that changes nothing in behaviour still recomputes.

**Artifacts:**
- [implementations/python/esoi/runtime/reuse_outputs/interface.py::JsonFileStore](interface.py)
- [implementations/python/esoi/runtime/reuse_outputs/reuse.py](reuse.py)

**Solution id:** [reuse-outputs](#reuse-outputs) (Reuse unchanged outputs)

**Uses solution ids:**
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Reuse unchanged outputs

<!-- esoi-base: cascading_conditionals=72d5a346 formula=cd694275 expiration=68f532dc solution_ids=295ee7c7 measuring_solution_ids=ea152215 parent_metric_ids=91b1ec72 cascading_conditionals_instruction=b0fdf5e8 cascading_conditionals_pass=65967932 cascading_conditionals_when=4368ada3 parameters=9723f4a5 -->

**Metric id:** metric-reuse-outputs · **Measures:** [reuse-outputs](#reuse-outputs)

**Formula:** [(scripted-check, 0.5), (resource-metering, 0.5)]

> **Measured by:**
>
> - **Check promises with scripts** ([scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check)): Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
> - **Meter case resources** ([resource-metering](../../optimization/measurement_harness/resource_metering/SPECS.md#resource-metering)): Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A scripted check with no cost: no kept output is returned after the implementation that produced it changes.
  - **Pass:** No kept output is returned after the implementation that produced it changes.
  - **When:** After the idea tier passes.
- one-output [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One kept output is compared with a fresh run of the same implementation version, inputs and parameters.
  - **Pass:** The kept output equals the fresh run.
  - **When:** After the form tier passes.
- thirty-outputs [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty kept outputs are compared with fresh runs, and the cost saved is metered, stopping at the first mismatch.
  - **Pass:** All thirty equal their fresh runs.
  - **When:** After one case passes.

**Expiration:** Results expire when the way outputs are kept or the cost of a fresh run changes; a tier's result otherwise stands.

**Solution ids:**
- [reuse-outputs](#reuse-outputs) (Reuse unchanged outputs)

**Measuring solution ids:**
- [scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check) (Check promises with scripts)
- [resource-metering](../../optimization/measurement_harness/resource_metering/SPECS.md#resource-metering) (Meter case resources)

**Parent metric ids:**
- [metric-contribution-reach](../../SPECS.md#metric-for-operate-esoi)

**Parameters:**

- **Check promises with scripts** ([scripted-check](../../optimization/measurement_harness/scripted_check/SPECS.md#scripted-check))
  - **Question:** What have you promised that must always hold?
  - **Answer:** Promises: no kept output is returned after the implementation that produced it changed, and a kept output equals a fresh run.
- **Meter case resources** ([resource-metering](../../optimization/measurement_harness/resource_metering/SPECS.md#resource-metering))
  - **Question:** How long would people wait for one result, and how much may it cost?
  - **Answer:** Time bound: the seconds of a fresh run of the same case. Cost bound: the dollars of a fresh run of the same case.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Run policy ids.
