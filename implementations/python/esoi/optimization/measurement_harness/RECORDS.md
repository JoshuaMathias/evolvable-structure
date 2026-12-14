# Records of measurement_harness

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Problems

### prob-evaluation-detached-from-shipped-code

<!-- esoi-base: name=f23a10eb description=02c24d5d who_has_it=20604eb9 significance=0749df41 impediment=ae5861c6 workarounds=e9e42756 solution_ids=538cbc4c ideal_ids=a7e324b5 parent_problem_ids=97efeebd -->

**Name**: Evaluation detached from shipped code

**Description**: Evaluations built beside production code test copies, stubs or scripts of their own, so their results describe something that does not run.

**Who has it**: Joshua (who named this), maintainers deciding from results.

**Significance**: A detached evaluation gives false confidence and decays as the real code changes.

**Impediment**: Driving real code needs realistic inputs, fakes for external services, and isolation from real data and spend.

**Workarounds**: Integration tests, shadow traffic, canary releases, end-to-end tests against staging.

**Solution ids**:
- [measurement-harness](#measurement-harness) (Measurement Harness)
- [discriminating-cases](discriminating_cases/RECORDS.md#discriminating-cases) (Discriminating Cases)

**Ideal ids**:
- [ideal-faithful-measurement](../../RECORDS.md#ideal-faithful-measurement) (Faithful measurement)

**Parent problem ids**:
- [prob-measurements-untrusted](../RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Solutions

### measurement-harness

<!-- esoi-base: name=6451f846 description=db11e3ca purpose=0761b529 approach=b4f01d94 out_of_scope=c95dab12 measures_of_success=13156fda milestones=11e27d4f knowledge=eff84140 parameters=f93f22f0 inputs=8bf720ac outputs=d0f66eda effects=90ae81ef usage_notes=53b2c7e2 problem_ids=a78d7da6 ideal_ids=d27fc6ad metric_ids=c6bc4732 interface_name=6d89a6dd implementations=734ece10 selected=6b0e5d51 delegates_to=af8b6932 change_driver=fdf9ba08 -->

> Chosen now: [Component harness](#measurement-harnesscomponent-harness) (it is the one selected). The metric's leader is `live_harness`.

**Name**: Measurement Harness

**Description**: Makes every result trustworthy by running the code that ships against the solution's cases and recording where the result came from, so anyone can rerun it.

**Purpose**: Run each implementation against its solution's cases through the shipped code, and record each result with its provenance.

**Approach**: Drive the shipped implementation over fixed cases and record each score with its commit, case hash, cost and tokens under a call budget.

**Out of scope**: Ranking; deciding whether a run is worth it.

**Measures of success**: Any result can be rerun from its record, and no result was produced by code other than what ships. Standing conditions: Every eval solution has cases, a scorer and implementations that drive shipped code; every recorded result carries its commit, case hash, cost and tokens; a call budget stops a run.

**Milestones**: 1. Provenance completeness: every latest result has a clean commit, a case hash, cost and tokens, run through shipped code, and all provenance cases pass. [met: 2026-10-26]

**Knowledge**:
- Evaluation practice for language models (held-out cases, staged sample sizes, judged rubrics). *(best guess; the solution's knowledge field of measurement-harness, migrated 2026-11-08)* <!-- k-measurement-harness-1 -->
- experiment tracking. *(best guess; the solution's knowledge field of measurement-harness, migrated 2026-11-08)* <!-- k-measurement-harness-2 -->
- the eval ladder of three, ten and thirty cases. *(best guess; the solution's knowledge field of measurement-harness, migrated 2026-11-08)* <!-- k-measurement-harness-3 -->

**Parameters**: Solution, implementation, case subset, call budget.

**Inputs**: Case files, the implementation, any live services the cases need.

**Outputs**: A results row per run.

**Effects**: Model spend on live runs; refuses to run against production.

**Usage notes**: Start live runs small and stop at the budget; re-record on committed code after any change to measured code or cases.

**Problem ids**:
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-measurements-untrusted](../RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)
- [prob-evaluation-detached-from-shipped-code](#prob-evaluation-detached-from-shipped-code) (Evaluation detached from shipped code)
- [prob-simulated-arm-false-loss](../RECORDS.md#prob-simulated-arm-false-loss) (Simulated arm shows a false loss)
- [prob-metric-measures-a-stand-in](../../RECORDS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../RECORDS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-provenance-completeness](#metric-provenance-completeness) (Provenance completeness)

**Interface name**: MeasurementHarnessing

**Implementations**:
- [component-harness](#measurement-harnesscomponent-harness) (Component harness)
- [external-eval-platform](#measurement-harnessexternal-eval-platform) (External eval platform)

**Selected**: [component-harness](#measurement-harnesscomponent-harness) (Component harness)

**Delegates to**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### measurement-harness:component-harness

<!-- esoi-base: solution_id=554efb0d name=4a4be632 description=c60e13e0 advantages=a0e0fd54 disadvantages=85c711ab artifacts=b272f75f uses_solution_ids=c6cc2bd4 -->

**Solution id**: [measurement-harness](#measurement-harness) (Measurement Harness)

**Name**: Component harness

**Description**: One folder per solution with cases, a scorer and implementation files that drive live code; `esoi run --record` appends provenance-stamped rows to `results.csv`.

**Advantages**: Measures shipped code, versioned with it, no outside service. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: Built and maintained by us; less tooling than dedicated eval platforms.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/interface.py::ComponentHarness](interface.py)

**Uses solution ids**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)
- [discriminating-cases](discriminating_cases/RECORDS.md#discriminating-cases) (Discriminating Cases)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### measurement-harness:external-eval-platform

<!-- esoi-base: solution_id=554efb0d name=2ec206d1 description=7c9cf508 advantages=4122b38c disadvantages=785d4af6 -->

**Solution id**: [measurement-harness](#measurement-harness) (Measurement Harness)

**Name**: External eval platform

**Description**: promptfoo, LangSmith or a similar tool runs the cases and stores results.

**Advantages**: Mature reporting and comparison views.

**Disadvantages**: Results outside the repository, harder to tie to the selection and the check, often tests prompts apart from the shipped code.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-provenance-completeness

<!-- esoi-base: name=f8efbbfa purpose=5d5b574f record=c325dd9c solution_ids=554efb0d command=a9ab6b5b parent_metric_ids=c7c271f1 run_policy_ids=a8083038 -->

**Name**: Provenance completeness

**Purpose**: Share of latest results with a clean commit, a case hash, cost and tokens, run through shipped code.

**Record**: The share of latest results with a clean commit, a case hash, cost and tokens, per run of the provenance cases.

**Solution ids**:
- [measurement-harness](#measurement-harness) (Measurement Harness)

**Command**: esoi run measure_implementations --impl live_harness

**Parent metric ids**:
- [metric-promotion-correctness](../promote_the_winner/RECORDS.md#metric-promotion-correctness) (Promotion correctness)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
