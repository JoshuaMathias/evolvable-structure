# Records of measurement_harness

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Problems

### prob-evaluation-detached-from-shipped-code

<!-- esoi-base: name=ba7264a5 description=64f25252 who_has_it=397b1e42 significance=a46a9bfa impediment=da1ce560 constraints=120c753d workarounds=300ce49c solution_ids=554efb0d ideal_ids=a7e324b5 parent_problem_ids=afa12281 -->

**Name**: Measurement of a copy

**Description**: What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.

**Who has it**: Those who depend on a solution, and intent owners who choose its implementation by the result.

**Significance**: On one extreme, a result gives confidence in something that is not in use, and the two drift further apart with every change; on the other extreme, measuring what is truly used puts at risk the data, the spending and the people it serves.

**Impediment**: What is truly used is entangled with real data, real cost and real consequences, so a separate copy is the easier thing to measure.

**Constraints**: Measure the implementation that those who depend on the solution use, through the path by which they use it. Protect what is real (data, spending, those served) from the act of measuring. Keep each result tied to the exact form of the implementation it measured.

**Workarounds**: Tests in a separate environment, trials on a small share of real use, and observing real use after release.

**Solution ids**:
- [measurement-harness](#measurement-harness) (Real measurement)

**Ideal ids**:
- [ideal-faithful-measurement](../RECORDS.md#ideal-faithful-measurement) (Faithful measurement)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../RECORDS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### measurement-harness

<!-- esoi-base: name=56997757 description=86894a64 purpose=01a1af5b approach=80d4cb4e application_question=b7da00ac out_of_scope=f712100f measures_of_success=96cb9c7d milestones=107d4590 knowledge=d8f643a8 tags=5c7bc81a parameters=47cc8736 inputs=4220702f outputs=648e1ae4 effects=2da00977 usage_notes=12d417c7 problem_ids=a78d7da6 ideal_ids=d27fc6ad metric_ids=c6bc4732 interface_name=6d89a6dd implementations=734ece10 selected=6b0e5d51 authoritative_metric_id=c6bc4732 delegates_to=af8b6932 change_driver=fdf9ba08 ideal_ids_limitations=77793832 -->

> Chosen now: [Cases kept beside the implementation](#measurement-harnesscomponent-harness) (it is the one selected). The metric's leader is `live_harness`.

**Name**: Real measurement

**Description**: A metric informs a choice only when its value comes from the implementation as it is truly used. Each implementation of a solution is measured on the same cases, through the path by which those who depend on the solution use it, so results are comparable and describe the real thing. All that the intent owner values in an outcome, such as accuracy, cost and time, is combined into one number by weights fixed before any implementation is measured. Every result is kept with what produced it, so anyone can produce it again. While an implementation is being improved, measuring stops at its first failure, so improvement comes before further measurement, and what was already measured is not measured again. People improve a metric through its cases, and their corrections are kept apart from what AI wrote.

**Purpose**: Measure every implementation as it is truly used.

**Approach**: Run each implementation on the same cases through the path its dependents use, combine all that is valued into one number by weights fixed beforehand, and keep each result with what produced it.

**Application question**: How will each implementation be measured as it is truly used?

**Out of scope**: What a metric should value; the intent owner decides that through the metric's specification. It's also not a verdict: a result says how an implementation performed, not whether to use it or whether measuring it was worthwhile.

**Measures of success**: The agreement of an implementation's measured result with the outcome observed where it is truly used.

**Milestones**:
1. Every prepared run with a known right outcome is confirmed, at no cost. [met: 2026-10-26]
2. The results of one real solution are produced again by someone who did not make the first measurement, and agree with the outcome observed in use more closely than results from the best available baseline way of measuring the same solution.
3. The same holds for 30 results across 5 diverse real solutions, and each result that was not confirmed has improved how results are produced and been measured again.
4. Human intent owners of 5 intents find that measured results matched what they then experienced in use.

**Knowledge**:
- A measure is valid to the degree that it reflects what it is meant to assess, so a result is judged by its agreement with real use and not by how repeatable it is alone. *(theory; Construct validity: Cronbach and Meehl, Construct Validity in Psychological Tests, 1955)* <!-- k-measurement-harness-1 -->
- Findings often cannot be produced again by others when what produced them was not kept, so every result is kept with what produced it. *(evidence; Open Science Collaboration, Estimating the Reproducibility of Psychological Science, 2015)* <!-- k-measurement-harness-2 -->
- A real test of the whole is worth more than tests of its parts: the real thing, the problem solved in the wild, is what matters. *(assumption; Chosen by the author; principle 10 in the skill)* <!-- k-measurement-harness-3 -->
- People improve a metric through labelling or choosing its cases, and their corrections are kept apart from AI judgements and learned from. *(assumption; Chosen by the author; principles 4 and 10 in the skill)* <!-- k-measurement-harness-4 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: The solution's cases, the implementation, a sample of the cases or named cases, a limit on calls to a model, and whether the result is kept.

**Inputs**: The cases and scorer of a solution's metric, the implementation as it is used, and any service the cases need.

**Outputs**: One result for each run, kept with what produced it, and the outcome of each case.

**Effects**: A run that calls a model spends within its limit; a run declared offline is refused any call to a model or connection to a network. Keeping a result adds it to the project's results.

**Usage notes**: `esoi run COMPONENT --impl NAME` measures and stops at the first failure; `--failed` measures only the cases that last failed; `--sample N` measures a small part first; `--record`, on committed code, keeps the result.

**Problem ids**:
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-measurements-untrusted](../RECORDS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-evaluation-detached-from-shipped-code](#prob-evaluation-detached-from-shipped-code) (Measurement of a copy)
- [prob-simulated-arm-false-loss](../RECORDS.md#prob-simulated-arm-false-loss) (Simulation compared as real)
- [prob-metric-measures-a-stand-in](../RECORDS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
  - **Limitations**: Whether a difference between two results is beyond chance is outside the measurement, which follows single results into use.
- [ideal-faithful-measurement](../RECORDS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-provenance-completeness](#metric-provenance-completeness) (Measurement fidelity)

**Interface name**: MeasurementHarnessing

**Implementations**:
- [component-harness](#measurement-harnesscomponent-harness) (Cases kept beside the implementation)
- [external-eval-platform](#measurement-harnessexternal-eval-platform) (A service made for evaluation)

**Selected**: [component-harness](#measurement-harnesscomponent-harness) (Cases kept beside the implementation)

**Authoritative metric id**: [metric-provenance-completeness](#metric-provenance-completeness) (Measurement fidelity)

**Delegates to**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### measurement-harness:component-harness

<!-- esoi-base: solution_id=554efb0d name=1d0e6bc1 description=85e23d5a advantages=c1356bb6 disadvantages=100b56ed artifacts=7cd552ad uses_solution_ids=c6cc2bd4 -->

**Solution id**: [measurement-harness](#measurement-harness) (Real measurement)

**Name**: Cases kept beside the implementation

**Description**: Each solution's metric is kept in the same repository as its implementations: a folder of cases, a scorer, and an entry for each implementation that calls it as its dependents do. One command measures an implementation on those cases, counts what it spends in calls, tokens, time and money, and combines accuracy, cost and time into one number by weights written down beforehand. A result is kept with the exact form of the implementation and of the cases that produced it, together with the outcome of each case. A run stops at its first failure unless told otherwise, measures only the failed cases when asked, and reuses what was already measured for an unchanged implementation. Calls to a model can be replayed from an earlier run, a run declared offline is refused any call or connection, and a metric can build on the results of a metric it depends on without repeating them. People's corrections to cases are kept apart from what AI wrote.

**Advantages**: Because the cases are kept and versioned with the implementation, a result is tied to exactly what it measured and can be produced again from the repository alone. Because the implementation is called as its dependents call it, what is measured is what is used. Nothing outside the project is needed, so measuring costs only what the implementation itself spends.

**Disadvantages**: It measures only what a program in the repository can call, so a solution carried out by people, or one that lives in another system, needs an entry written for it. Its display of results is plain beside tools made for exploring them. The project maintains its cases and scorers itself.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/interface.py::ComponentHarness](interface.py)
- $ esoi run | measures one implementation on a solution's cases

**Uses solution ids**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)
- [discriminating-cases](discriminating_cases/RECORDS.md#discriminating-cases) (Discriminating cases)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### measurement-harness:external-eval-platform

<!-- esoi-base: solution_id=554efb0d name=3b21af61 description=0b88d40e advantages=f30a2bea disadvantages=d96f85cc -->

**Solution id**: [measurement-harness](#measurement-harness) (Real measurement)

**Name**: A service made for evaluation

**Description**: A service made for evaluation holds the cases, runs each implementation on them, and keeps and displays the results.

**Advantages**: Because such a service is made for comparison, it offers views, histories and collaboration that take long to build oneself. Cases and results can be shared across projects and with people who do not work in the code.

**Disadvantages**: Results live apart from the implementation they measured, so tying a result to the exact form measured, and acting on it automatically, takes further work. Such a service tends to measure a part in isolation, apart from the path by which dependents use it. The project comes to depend on another party's availability, prices and form of data.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-provenance-completeness

<!-- esoi-base: name=ca97272b purpose=540bc802 record=e7dac70f limitations=efff13a1 cascading_conditionals=9f040e3b expiration=3d1dc4cb solution_ids=554efb0d command=a9ab6b5b parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=5273107d cascading_conditionals_pass=62bca69c cascading_conditionals_when=021646d5 -->

**Name**: Measurement fidelity

**Purpose**: Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

**Record**: The share of results that are confirmed, over all results evaluated: a result is confirmed when it was produced from the implementation in use, can be produced again from what is kept with it, and agrees with the outcome observed in real use.

**Limitations**: Real use is observed only in the cases sampled, so a disagreement that would show elsewhere is not seen. A prepared run confirms that a result is kept with what produced it, not that the cases resemble real use. Agreement with real use is an estimate wherever the real outcome is itself a judgement.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Prepared runs with a known right outcome are measured at no cost: each verifies that a result is produced from the implementation in use and kept with what produced it, that what a run spends is counted, and that a run which may spend money, or is simulated, is treated as such.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-solution [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One implementation of one real solution is measured, the result is produced again by someone who did not make the first measurement, and both are compared with the outcome observed where the implementation is used.
  - **Pass**: The result is produced again and agrees with the outcome observed.
  - **When**: After the cases pass.
- thirty-results [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty results across five or more diverse real solutions are followed in the same way, stopping at the first that is not confirmed.
  - **Pass**: All are confirmed.
  - **When**: After one solution passes.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents indicate, for results of their own solutions, whether each matched what they then experienced in use; each contrary answer improves how results are produced and is measured again.
  - **When**: After thirty results pass.

**Expiration**: Results expire when how an implementation is run, or what is kept with a result, changes; a tier's result otherwise stands.

**Solution ids**:
- [measurement-harness](#measurement-harness) (Real measurement)

**Command**: esoi run measure_implementations --impl live_harness

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../RECORDS.md#metric-intent-owner-value-efficiency) (Intent owner value efficiency)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
