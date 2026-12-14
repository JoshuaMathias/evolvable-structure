# Records of structure_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [A Project's Records and Code as One Structure](../RECORDS.md#structure)

## Problems

### prob-structure-rules-decay

<!-- esoi-base: name=02979502 description=9bef986d who_has_it=b6f36c4c significance=fbbefd75 impediment=7d58e36c workarounds=e133c900 solution_ids=d065091e ideal_ids=7e43951a parent_problem_ids=1749fd6d -->

**Name**: Structure rules decay

**Description**: Rules written in prose (where files go, which way imports point, what must be documented) are followed by whoever read them and broken by the next agent, and generated documents drift from what they describe.

**Who has it**: Maintainers and every agent working in the repository.

**Significance**: The structure only gives its benefits while it holds; a rule broken once is copied.

**Impediment**: Agents start without memory, rules multiply, and a check that is slow or noisy gets skipped.

**Workarounds**: Linters, pre-commit hooks, architecture tests (import-linter, ArchUnit), code review.

**Solution ids**:
- [structure-check](#structure-check) (Structure Check)
- [the-standard](../../understanding/the_standard/RECORDS.md#the-standard) (The Standard)

**Ideal ids**:
- [ideal-self-evolving-structure](#ideal-self-evolving-structure) (Self-evolving structure)

**Parent problem ids**:
- [prob-others-cannot-adopt](../../understanding/the_standard/RECORDS.md#prob-others-cannot-adopt) (Others cannot adopt)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-self-evolving-structure

<!-- esoi-base: name=970b13fc principle=83cd9aad state_description=548a4327 hints_of_measurement=82a101f3 problem_ids=ddb44d9a solution_ids=35c70fa7 parent_ideal_ids=82e33341 -->

**Name**: Self-evolving structure

**Principle**: The structure notices where it falls short and improves itself at the moment a change makes it worse.

**State description**: An agent who has never read the rules sees each finding as it happens, with the rule, the path and the next step, and rules that stop catching anything fall away.

**Hints of measurement**: The share of injected violations reported by the right rule and path, the share of clean trees never flagged, and how many rules caught nothing over a month.

**Problem ids**:
- [prob-structure-rules-decay](#prob-structure-rules-decay) (Structure rules decay)

**Solution ids**:
- [esoi-structure](../../RECORDS.md#esoi-structure) (Structure)
- [structure-check](#structure-check) (Structure Check)

**Parent ideal ids**:
- [ideal-adoptable-structure](../../understanding/the_standard/RECORDS.md#ideal-adoptable-structure) (Adoptable structure)

## Solutions

### structure-check

<!-- esoi-base: name=c86fc69a description=a5af4159 purpose=facc8a76 approach=a9dae1f2 out_of_scope=d5f0753a measures_of_success=150a938d milestones=b4baa822 knowledge=2bccebe9 parameters=cc844d6c inputs=daf5e970 outputs=2e0fa361 effects=e54da289 usage_notes=161113e7 problem_ids=ece9f64b ideal_ids=adaf6a29 metric_ids=e6f92f59 interface_name=30f7f6a4 implementations=13dee203 selected=bf05a287 authoritative_metric_id=6954269e delegates_to=bd0c89f3 change_driver=f0371d4d -->

> Chosen now: [Rule script](#structure-checkrule-script) (it is the one selected). The metric's leader is `live_checker`.

**Name**: Structure Check

**Description**: Runs every structural rule on each change quickly enough that nobody skips it, reports each finding by rule and path with its next action, and keeps rule exceptions honest by reporting those that no longer apply. The rules are numbered modules written to one interface, each with the one-line statement of what it checks.

**Purpose**: Run every structural rule on each change and report each finding by rule and path with its next action, quickly enough that nobody skips it.

**Approach**: Run every enabled rule against the tree, report findings by rule id and path with the next action, and flag any accepted exception that no longer applies. A rule is a numbered module written to one interface, shipped with the library and extended by plugins.

**Out of scope**: Deciding whether a rule earns its place; judging quality beyond the rules.

**Measures of success**: Every injected violation is reported by the right rule and path, a clean tree is never flagged, an exception that no longer applies is reported, and the run is fast enough that nobody skips it. Standing conditions: Any rule written to the rule interface runs and reports by rule and path; a repository can disable a rule or add its own; each rule catches a mistake that has happened.

**Milestones**:
1. Violation detection: every injected violation is reported by the right rule and path. [met: 2026-10-26]
2. Check dependability: a clean tree is never flagged and an exception that no longer applies is always reported, and all mutation cases pass. [met: 2026-10-26]

**Knowledge**:
- Architecture tests and linters (import-linter, ArchUnit). *(best guess; the solution's knowledge field of structure-check, migrated 2026-11-08)* <!-- k-structure-check-1 -->
- plugin systems. *(best guess; the solution's knowledge field of structure-check, migrated 2026-11-08)* <!-- k-structure-check-2 -->
- the repository's numbered rules (esoi rules). *(best guess; the solution's knowledge field of structure-check, migrated 2026-11-08)* <!-- k-structure-check-3 -->
- the leaderboard (reused, not copied). *(best guess; the solution's knowledge field of structure-check, migrated 2026-11-08)* <!-- k-structure-check-4 -->

**Parameters**: Strict mode; the rule ids to disable; the plugins to load; per-rule settings such as the module size ceiling and the layers.

**Inputs**: The repository, the registry, the results log, the waivers, the configuration.

**Outputs**: A list of violations, each led by its rule id, and an exit code.

**Effects**: Blocks a commit or a test run that breaks a rule.

**Usage notes**: Keep the runner free of any one rule: a new rule is a rule group written to the interface, never an edit to the runner. Add a rule when a mistake has happened twice; whether a rule stays is the business of the structure budget.

**Problem ids**:
- [prob-structure-rules-decay](#prob-structure-rules-decay) (Structure rules decay)
- [prob-purposeless-oversized-code](../RECORDS.md#prob-purposeless-oversized-code) (Purposeless, oversized code)
- [prob-measurements-untrusted](../../optimization/RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)
- [prob-metric-measures-a-stand-in](../../RECORDS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-self-evolving-structure](#ideal-self-evolving-structure) (Self-evolving structure)
- [ideal-trustworthy-evidence](../../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

**Metric ids**:
- [metric-violation-detection](#metric-violation-detection) (Violation detection)
- [metric-check-dependability](#metric-check-dependability) (Check dependability)

**Interface name**: StructureChecking

**Implementations**:
- [rule-script](#structure-checkrule-script) (Rule script)
- [linter-plugins](#structure-checklinter-plugins) (Rules as linter plugins)
- [prose-rules](#structure-checkprose-rules) (Rules in prose)

**Selected**: [rule-script](#structure-checkrule-script) (Rule script)

**Authoritative metric id**: [metric-violation-detection](#metric-violation-detection) (Violation detection)

**Delegates to**:
- [structure-budget](../structure_budget/RECORDS.md#structure-budget) (Structure Budget)
- [ownership-map](../ownership_map/RECORDS.md#ownership-map) (Ownership Map)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### structure-check:rule-script

<!-- esoi-base: solution_id=a5ee610b name=e60c4633 description=92ddd1b7 advantages=91610149 disadvantages=43535aa4 artifacts=77fbe1c1 uses_solution_ids=2cab3ffc -->

**Solution id**: [structure-check](#structure-check) (Structure Check)

**Name**: Rule script

**Description**: `esoi check` runs every registered rule group, the numbered rule modules, over the tree, registry and results, with strict mode, disabled ids, plugins and waivers; each finding is led by its rule id and path and says its next action.

**Advantages**: One runner for every rule, fast, runs before commit and in tests; a plugin adds a rule without touching it; enforced in code and named by id and path. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: A custom tool to maintain; the reason for a rule is not recorded beside it.

**Artifacts**:
- [implementations/python/esoi/structure/structure_check/interface.py::RuleScript](interface.py)

**Uses solution ids**:
- [ownership-map](../ownership_map/RECORDS.md#ownership-map) (Ownership Map)
- [template-sync](../intent_registry/template_sync/RECORDS.md#template-sync) (Template Sync)
- [structure-quality](../structure_quality/RECORDS.md#structure-quality) (Structure Quality)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### structure-check:linter-plugins

<!-- esoi-base: solution_id=a5ee610b name=ddb47053 description=8b65d8c6 advantages=d100f1bc disadvantages=8aff55b5 -->

**Solution id**: [structure-check](#structure-check) (Structure Check)

**Name**: Rules as linter plugins

**Description**: Runs each rule as a plugin of a linter people already use, so violations show in the editor and in existing hooks.

**Advantages**: Reuses tools and editor integration that contributors already have.

**Disadvantages**: A linter reads one file at a time, so rules that compare the records with the code across files do not fit.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### structure-check:prose-rules

<!-- esoi-base: solution_id=a5ee610b name=3d08c9f0 description=57f39b95 advantages=6bf0400a disadvantages=71a8a789 -->

**Solution id**: [structure-check](#structure-check) (Structure Check)

**Name**: Rules in prose

**Description**: The rules written in the standard document and followed by whoever read it, with code review as the check.

**Advantages**: Costs nothing to write or change.

**Disadvantages**: Followed by whoever read them and broken by the next agent.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-violation-detection

<!-- esoi-base: name=fd43eeb8 purpose=f914d096 record=f3821f8c solution_ids=a5ee610b command=eb9687c0 parent_metric_ids=087b8f57 run_policy_ids=a8083038 -->

**Name**: Violation detection

**Purpose**: Share of injected violations reported by the right rule and path. It does not show the mistake behind each rule or what each rule has caught since.

**Record**: The share of injected violations reported by the right rule and path, per run of the mutation cases.

**Solution ids**:
- [structure-check](#structure-check) (Structure Check)

**Command**: esoi run check_the_structure --impl live_checker

**Parent metric ids**:
- [metric-check-dependability](#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.

### metric-check-dependability

<!-- esoi-base: name=fc379935 purpose=c686f34b record=73329220 solution_ids=a5ee610b command=eb9687c0 parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Check dependability

**Purpose**: Whether a clean tree is never flagged, an exception that no longer applies is reported, and how long the check takes.

**Record**: Per run of the mutation cases: whether a clean tree is flagged, whether an unused exception is reported, and the check's run time.

**Solution ids**:
- [structure-check](#structure-check) (Structure Check)

**Command**: esoi run check_the_structure --impl live_checker

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
