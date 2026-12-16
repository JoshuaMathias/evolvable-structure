# Specifications of measurement_harness

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../SPECS.md#optimization)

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
- [ideal-faithful-measurement](../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Parent problem ids**:
- [prob-metric-measures-a-stand-in](../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### measurement-harness

<!-- esoi-base: name=56997757 description=395fd7cb purpose=01a1af5b approach=13111b65 out_of_scope=0f0978bc measures_of_success=13eda415 milestones=986327d5 limitations=07d69009 knowledge=5493b786 tags=5c7bc81a parameters=e6300ce2 inputs=a2232676 outputs=0450b613 effects=2da00977 usage_notes=34c0be76 application_question=eb63bf9d problem_ids=a78d7da6 ideal_ids=d27fc6ad metric_ids=c6bc4732 interface_name=6d89a6dd implementations=734ece10 selected=6b0e5d51 authoritative_metric_id=c6bc4732 delegates_to=af8b6932 change_driver=fdf9ba08 ideal_ids_limitations=77793832 milestones_sentence=d6a4b7ed -->

> Chosen now: [Cases kept beside the implementation](#measurement-harnesscomponent-harness) (it is the one selected and the metric determines it best, 29 of 29 cases).

**Name**: Real measurement

**Description**: A metric informs a choice only when its value comes from the implementation as it is truly used. Each implementation of a solution is measured on the same cases, through the path by which those who depend on the solution use it, so results are comparable and describe the real thing. All that the intent owner values in an outcome, such as accuracy, cost and time, is combined into one number by weights that Weighing decides from the solution's own ideals, fixed before any implementation is measured. Every result is kept with what produced it, so anyone can produce it again.

**Purpose**: Measure every implementation as it is truly used.

**Approach**: Run each implementation on the same cases, drawn in the shares its dependents meet in real use, through the path they use; pass or fail each case on all that is valued, report the weighted share passed with its interval, and keep each result with what produced it.

**Out of scope**: What a metric should value; the intent owner decides that through the metric's specification. It's also not a verdict: a result says how an implementation performed, and nothing about what should follow from it.

**Measures of success**: The agreement of an implementation's measured result with the outcome observed where it is truly used, and with the same measurement produced again by someone else.

**Milestones**:
- case-made-metric [met=2026-10-26]
  - **Sentence**: Every case made for the metric, each a run with a known right outcome, is measured rightly at no cost.
- real-solution-result
  - **Sentence**: For one real solution, a result is confirmed: produced again by someone who did not make the first measurement, and in agreement with the outcome observed in use.
- results-across-diverse
  - **Sentence**: All of 30 results across 5 diverse real solutions are confirmed, a greater share than for the best of the workarounds named in Results untrusted, applied to the same solutions, and each result that was not confirmed on the way has improved how results are produced and been measured again.
- human-intent-owners
  - **Sentence**: Human intent owners of 5 intents find that 30 measured results of their own solutions matched what they then experienced in use.
- gap-1-limits-from-owner-bounds
  - **Sentence**: No metric table's weights are assumed or set by hand: balance.py holds no default weights (removed 2026-12-16) and refuses a table with none, every table's weights carry the source that Weighing gives, and the budgets come from the owner's bounds.
- gap-2-no-set-margin
  - **Sentence**: lead_requirement's `margin:<x>` allows a set margin; every limit comes from the metric's own bounds, its cases, a measured disagreement or an interval.
- gap-3-held-out-interval
  - **Sentence**: held_out_parts compares the held-out part with no interval; the held-out result is used when it is lower than the rest by more than the interval.
- gap-4-per-case-gates
  - **Sentence**: Per-case gates do not exist yet: a breach fails the case and takes the implementation out of selection (cascade stage gates are a different mechanism).

**Limitations**: A kind of case not yet written is not seen; the result is only as good as the pass rule it is given.

**Knowledge**:
- A measure is valid to the degree that it reflects what it is meant to assess, so a result is judged by its agreement with real use and not by how repeatable it is alone. *(theory; Construct validity: Cronbach and Meehl, Construct Validity in Psychological Tests, 1955)* <!-- k-measurement-harness-1 -->
- Published findings often cannot be produced again by others because the data and code that produced them were not kept available, so every result is kept with what produced it. *(evidence; Stodden, Seiler and Ma, An Empirical Analysis of Journal Policy Effectiveness for Computational Reproducibility, 2018)* <!-- k-measurement-harness-2 -->
- A real test of the whole is worth more than tests of its parts: the real thing, the problem solved in the wild, is what matters. *(assumption; Chosen by the author; principle 10 in the skill)* <!-- k-measurement-harness-3 -->
- People improve a metric through labelling or choosing its cases, and their corrections are kept apart from AI judgements and learned from. *(assumption; Chosen by the author; principles 4 and 10 in the skill)* <!-- k-measurement-harness-4 -->
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-measurement-harness-5 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**:
- Cases: the solution's cases, a sample of them or named cases, and the kinds of case with their real-use shares (a kind that is rare but costly when failed is drawn more often than it occurs and weighted back to its share).
- Pass rule: what makes one case pass, given by the methods that run and read it.
- Gates: conditions whose breach fails the case and takes the implementation out of selection.
- Held-out cases: set aside before any implementation is tuned and not shown to whoever tunes it; when the result on them is lower than on the rest by more than the interval, the held-out result is used.
- Repeats: per case, for an implementation whose outcome varies.
- Spend limit: a limit on calls to a model.
- Also the implementation, and whether the result is kept.

**Inputs**: The cases and scorer of a solution's metric, the implementation as it is used, and any service the cases need, and each case's pass or fail for one implementation, from the methods that run and read it.

**Outputs**: One result for each run, kept with what produced it, and the outcome of each case. The result is the weighted share of cases passed, with its 95 percent interval (valid at every look when sequential stopping is used); also the per-kind shares, how often repeats of a case disagree, and gate breaches.

**Effects**: A run that calls a model spends within its limit; a run declared offline is refused any call to a model or connection to a network. Keeping a result adds it to the project's results.

**Usage notes**: `esoi run COMPONENT --impl NAME` measures and stops at the first failure; `--failed` measures only the cases that last failed; `--sample N` measures a small part first; `--record`, on committed code, keeps the result. If every implementation is out by a gate, the one with the lowest share of breaching cases is used (on a tie, the current one if it is among the lowest, else the first proposed), and its breaches are reported as the first work to do.

**Application question**: Which kinds of case does your solution meet and how often, what makes one case pass, and how much may a run spend on calling a model?

**Problem ids**:
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-measurements-untrusted](../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-evaluation-detached-from-shipped-code](#prob-evaluation-detached-from-shipped-code) (Measurement of a copy)
- [prob-simulated-arm-false-loss](../SPECS.md#prob-simulated-arm-false-loss) (Simulation compared as real)
- [prob-metric-measures-a-stand-in](../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
  - **Limitations**: Whether a difference between two results is beyond chance is outside the measurement, which follows single results into use.
- [ideal-faithful-measurement](../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-provenance-completeness](#metric-provenance-completeness)

**Interface name**: MeasurementHarnessing

**Implementations**:
- [component-harness](#measurement-harnesscomponent-harness) (Cases kept beside the implementation)
- [external-eval-platform](#measurement-harnessexternal-eval-platform) (A service made for evaluation)

**Selected**: [component-harness](#measurement-harnesscomponent-harness) (Cases kept beside the implementation)

**Authoritative metric id**: [metric-provenance-completeness](#metric-provenance-completeness)

**Delegates to**:
- [leaderboard](../leaderboard/SPECS.md#leaderboard) (Cascading comparison)
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids, Parent ideal ids, Governs metric ids.

### measure-provenance-completeness

<!-- esoi-base: name=ca97272b description=6958cb87 purpose=540bc802 approach=256dd452 measures_of_success=cb7068e9 milestones=627dbffa limitations=84a66e35 application_question=679ae84d milestones_sentence=6567ddd0 -->

> No implementation is selected yet.

**Name**: Measurement fidelity

**Description**: Carries out metric-provenance-completeness for measurement-harness.

**Purpose**: Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-provenance-completeness is recorded for every implementation of measurement-harness.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-provenance-completeness is carried out and its result recorded.

**Limitations**: Real use is observed only in the cases sampled, so a disagreement that would show elsewhere is not seen. A case made for the metric confirms that a result is kept with what produced it, not that the cases resemble real use. Agreement with real use is an estimate wherever the real outcome is itself a judgement.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### measurement-harness:component-harness

<!-- esoi-base: solution_id=554efb0d name=1d0e6bc1 description=a9501745 advantages=c1356bb6 disadvantages=100b56ed artifacts=c1d90eed uses_solution_ids=8a5c22f8 -->

**Solution id**: [measurement-harness](#measurement-harness) (Real measurement)

**Name**: Cases kept beside the implementation

**Description**: Each solution's metric is kept in the same repository as its implementations: its cases, its scorer, and for each implementation the call by which its dependents use it. Because cases and implementation are versioned together, a result is tied to the exact form of both. What a run spends is counted as it runs and enters the one number by the weights written beforehand. A run declared offline is refused any call to a model or connection to a network, and a model's earlier answers can be replayed, so measuring again need not spend again. People's corrections to cases are kept apart from what AI wrote.

**Advantages**: Because the cases are kept and versioned with the implementation, a result is tied to exactly what it measured and can be produced again from the repository alone. Because the implementation is called as its dependents call it, what is measured is what is used. Nothing outside the project is needed, so measuring costs only what the implementation itself spends.

**Disadvantages**: It measures only what a program in the repository can call, so a solution carried out by people, or one that lives in another system, needs an entry written for it. Its display of results is plain beside tools made for exploring them. The project maintains its cases and scorers itself.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/interface.py::ComponentHarness](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/run_component.py::run_component](run_component.py)
- [implementations/python/esoi/optimization/measurement_harness/mutation_score.py::scale_row](mutation_score.py)
- $ esoi run | measures one implementation on a solution's cases
- $ esoi run measure_implementations --impl live_harness | measures this implementation on its solution's metric

**Uses solution ids**:
- [leaderboard](../leaderboard/SPECS.md#leaderboard) (Cascading comparison)
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)
- [discriminating-cases](discriminating_cases/SPECS.md#discriminating-cases) (Known-worse implementations)
- [scripted-check](scripted_check/SPECS.md#scripted-check) (Scripted check)
- [resource-metering](resource_metering/SPECS.md#resource-metering) (Resource metering)
- [reference-set-check](reference_set_check/SPECS.md#reference-set-check) (Reference-set check)
- [labelled-answer-check](labelled_answer_check/SPECS.md#labelled-answer-check) (Labelled-answer check)
- [pairwise-preference](pairwise_preference/SPECS.md#pairwise-preference) (Pairwise preference)
- [real-use-replay](real_use_replay/SPECS.md#real-use-replay) (Real-use replay)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### measurement-harness:external-eval-platform

<!-- esoi-base: solution_id=554efb0d name=3b21af61 description=fe0b7537 advantages=f30a2bea disadvantages=23feaf74 -->

**Solution id**: [measurement-harness](#measurement-harness) (Real measurement)

**Name**: A service made for evaluation

**Description**: A service made for evaluation holds the cases and keeps and displays the results. Each implementation is run from within its project, through the same path its dependents use, and reports each case's outcome to the service. The weights that combine what is valued are fixed in the solution's specification before any run, and each result is stored in the service with the form of the implementation and the cases that produced it.

**Advantages**: Because such a service is made for comparison, it offers views, histories and collaboration that take long to build oneself. Cases and results can be shared across projects and with people who do not work in the code.

**Disadvantages**: Results live apart from the implementation they measured, so tying a result to the exact form measured, and acting on it automatically, takes further work. Every run has to carry what produced it into the service, and a run that fails to report leaves no result. The project comes to depend on another party's availability, prices and form of data.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-provenance-completeness

<!-- esoi-base: record=e7dac70f cascading_conditionals=9f040e3b expiration=3d1dc4cb solution_ids=554efb0d measuring_solution_ids=e0b96d9c command=a9ab6b5b parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=47e1c753 cascading_conditionals_pass=e897629d cascading_conditionals_when=021646d5 -->

**Record**: The share of results that are confirmed, over all results evaluated: a result is confirmed when it was produced from the implementation in use, can be produced again from what is kept with it, and agrees with the outcome observed in real use.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Cases made for the metric, each a run with a known right outcome, are measured at no cost: each verifies that a result is produced from the implementation in use and kept with what produced it, that what a run spends is counted, and that a run which may spend money, or is simulated, is treated as such.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-solution [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One implementation of one real solution is measured, the result is produced again by someone who did not make the first measurement, and both are compared with the outcome observed where the implementation is used.
  - **Pass**: The result is produced again and agrees with the outcome observed.
  - **When**: After the cases pass.
- thirty-results [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty results across five or more diverse real solutions are followed in the same way, and so are results of the same solutions produced by the best of the workarounds named in Results untrusted, stopping at the first result of the implementation that is not confirmed.
  - **Pass**: All are confirmed, and the value is above the baseline's.
  - **When**: After one solution passes.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents indicate, for thirty results of their own solutions, whether each matched what they then experienced in use; each contrary answer improves how results are produced and is measured again.
  - **When**: After thirty results pass.

**Expiration**: Results expire when how an implementation is run, or what is kept with a result, changes; a tier's result otherwise stands.

**Solution ids**:
- [measurement-harness](#measurement-harness) (Real measurement)

**Measuring solution ids**:
- [measure-provenance-completeness](#measure-provenance-completeness) (Measurement fidelity)

**Command**: esoi run measure_implementations --impl live_harness

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-intent-owner-value-efficiency)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
