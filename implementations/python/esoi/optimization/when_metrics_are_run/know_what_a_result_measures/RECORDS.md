# Records of know_what_a_result_measures

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../RECORDS.md#optimization)

## Problems

### prob-results-stale-when-nothing-measured-changed

<!-- esoi-base: name=9f80c59e description=1e4661da who_has_it=f662e831 significance=adf581b2 impediment=a52e333e workarounds=5ed4de7d solution_ids=46599b51 ideal_ids=d0848c23 parent_problem_ids=f645e307 -->

**Name**: Results called stale when what they measure did not change

**Description**: A recorded result is called stale when any file of the repository's measured code changed, so every component's metrics are re-run after every commit although what most of them measure did not change. The reruns cost time and money, and people learn to ignore the staleness test or to stop running metrics.

**Who has it**: Maintainers and AI agents who commit often, and whoever pays for a re-run.

**Significance**: A result that still describes the code it measured is current evidence, and re-measuring it repeats what is known. When code changes many times a day, a rule that stales everything turns each commit into a full re-run or into a habit of not checking.

**Impediment**: What a result measures is not written in the result: it depends on which files the arm's module reads, which of them are shared, and which cases it runs. A rule narrow enough to save reruns can keep a result whose measured code changed, which is worse than a rerun.

**Workarounds**: Staling every result when any measured file changed (one list of code paths for the whole repository), and re-recording by hand when someone remembers.

**Solution ids**:
- [know-what-a-result-measures](#know-what-a-result-measures) (Know What a Result Measures)

**Ideal ids**:
- [ideal-stale-only-when-measured-changed](#ideal-stale-only-when-measured-changed) (Stale only when what it measures changed)

**Parent problem ids**:
- [prob-metrics-run-at-the-wrong-time](../RECORDS.md#prob-metrics-run-at-the-wrong-time) (Metrics run at the wrong time)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-stale-only-when-measured-changed

<!-- esoi-base: name=35dd4d8d principle=ecd12f47 state_description=09250381 hints_of_measurement=4b77d800 problem_ids=e6124c11 solution_ids=46599b51 parent_ideal_ids=9ec1141a -->

**Name**: Stale only when what it measures changed

**Principle**: A recorded result goes stale if and only if the code, cases or circumstances it measures changed.

**State description**: Touching code, cases or documents that a result does not measure leaves that result current, and touching anything it does measure is reported against that result with the changed file and the component that owns it; no result is kept whose measured code changed.

**Hints of measurement**: Across a fixture of commits, no result is kept whose measured code changed (a hard fail) and the results re-run for nothing are few.

**Problem ids**:
- [prob-results-stale-when-nothing-measured-changed](#prob-results-stale-when-nothing-measured-changed) (Results called stale when what they measure did not change)

**Solution ids**:
- [know-what-a-result-measures](#know-what-a-result-measures) (Know What a Result Measures)

**Parent ideal ids**:
- [ideal-timely-affordable-evidence](../RECORDS.md#ideal-timely-affordable-evidence) (Timely affordable evidence)

## Solutions

### know-what-a-result-measures

<!-- esoi-base: name=82bb4dd8 description=4f0b513b purpose=6c70a353 approach=d3a874f1 out_of_scope=2785fc94 measures_of_success=870c8852 milestones=2afbbb75 knowledge=bed378af parameters=d29ccb24 inputs=fa7fde32 outputs=7dea70d8 effects=0590d4d1 usage_notes=c8fc7c9d problem_ids=e6124c11 ideal_ids=d0848c23 metric_ids=96ebea17 interface_name=7d9e08a6 implementations=d62a5e2e selected=0ad2cdc0 delegates_to=a8083038 change_driver=fdf9ba08 -->

> Chosen now: [Import closure](#know-what-a-result-measuresimport_closure) (it leads the metric, 46 of 55 cases).

**Name**: Know What a Result Measures

**Description**: Decides which changed files make a recorded result stale, by what the result's arm measures instead of by the whole repository.

**Purpose**: Tell, for one recorded result, whether the code, cases or circumstances it measures changed since its commit, and say which changed file and which component's ownership explains the answer.

**Approach**: Compare the files changed since a result's commit with the files that result's arm measures (its own code, never test files, shared fixtures or another arm's code), and name the changed file and the component that owns it; a result whose measured files cannot be told apart counts every measured file, so it is never silently fresh.

**Out of scope**: Deciding when a stale result is run again, and how the metric itself is implemented.

**Measures of success**: No result is kept whose measured code changed, and a commit to one component leaves the results of the others current. Standing conditions: an arm without an ownership entry keeps the whole-repository rule; a changed file informs and never blocks a commit.

**Milestones**: 1. Staleness precision: no staleness case keeps a result whose measured code changed, and the selected rule re-runs for nothing in fewer cases than the whole-repository rule.

**Knowledge**:
- Static import analysis. *(best guess; the solution's knowledge field of know-what-a-result-measures, migrated 2026-11-08)* <!-- k-know-what-a-result-measures-1 -->
- the ownership map of this repository. *(best guess; the solution's knowledge field of know-what-a-result-measures, migrated 2026-11-08)* <!-- k-know-what-a-result-measures-2 -->
- the cost of a needless re-run against the cost of trusting a result whose code changed. *(best guess; the solution's knowledge field of know-what-a-result-measures, migrated 2026-11-08)* <!-- k-know-what-a-result-measures-3 -->

**Parameters**: staleness_rule in esoi.toml: repo_wide, component_paths or import_closure; otherwise the arm the records select for this solution.

**Inputs**: The results row (its commit), the files changed since that commit in the working tree, the ownership map (components.csv), the implementation records and the arm's source.

**Outputs**: Stale or current for the row, the reason naming the changed file and its owner, and the files that were ignored with their owners.

**Effects**: Reads git and the source files; runs nothing from the measured code and calls no model.

**Usage notes**: `esoi stale --explain COMPONENT` lists, per arm, the changed files that count and the ones ignored; `esoi stale --count` counts the rows each rule calls stale now.

**Problem ids**:
- [prob-results-stale-when-nothing-measured-changed](#prob-results-stale-when-nothing-measured-changed) (Results called stale when what they measure did not change)

**Ideal ids**:
- [ideal-stale-only-when-measured-changed](#ideal-stale-only-when-measured-changed) (Stale only when what it measures changed)

**Metric ids**:
- [metric-staleness-precision](#metric-staleness-precision) (Staleness precision)

**Interface name**: stale_results

**Implementations**:
- [repo_wide](#know-what-a-result-measuresrepo_wide) (Repo wide)
- [component_paths](#know-what-a-result-measurescomponent_paths) (Component paths)
- [import_closure](#know-what-a-result-measuresimport_closure) (Import closure)

**Selected**: [import_closure](#know-what-a-result-measuresimport_closure) (Import closure)

**Delegates to**:
- [when-metrics-are-run](../RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### know-what-a-result-measures:repo_wide

<!-- esoi-base: solution_id=46599b51 name=54192d41 description=8d22e72d advantages=a9f30cce disadvantages=24764b5d artifacts=6b142b3c -->

**Solution id**: [know-what-a-result-measures](#know-what-a-result-measures) (Know What a Result Measures)

**Name**: Repo wide

**Description**: Any tracked file of the repository's code paths or evaluation folder that changed since the row's commit makes every row stale.

**Advantages**: Safe: it never keeps a result whose measured code changed; needs no ownership map.

**Disadvantages**: Every commit stales every component, so metrics are re-run for components whose measured code did not change.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](staleness.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### know-what-a-result-measures:component_paths

<!-- esoi-base: solution_id=46599b51 name=74f892a7 description=69a2cbf7 advantages=8688e499 disadvantages=9c9bd3a9 artifacts=6b142b3c -->

**Solution id**: [know-what-a-result-measures](#know-what-a-result-measures) (Know What a Result Measures)

**Name**: Component paths

**Description**: Only the files the arm's solution and implementation own in the ownership map (path globs mapped to solutions, the implementation records' files, a records folder that holds the solution's code alone, the component's evaluation folder and the shared fixtures) make the row stale; an unowned file counts for every arm and a component with no ownership entry keeps the whole-repository rule.

**Advantages**: Needs only the ownership map the repository already keeps; an unrelated component's commit leaves the row current.

**Disadvantages**: Keeps a result when a shared utility the arm imports is owned by another component, which the ownership map does not say.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](staleness.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### know-what-a-result-measures:import_closure

<!-- esoi-base: solution_id=46599b51 name=85d38ec1 description=6d049af0 advantages=20ab5171 disadvantages=ae2f92d1 artifacts=6b142b3c -->

**Solution id**: [know-what-a-result-measures](#know-what-a-result-measures) (Know What a Result Measures)

**Name**: Import closure

**Description**: For a Python arm, the repository files its implementation module imports, transitively, found by reading the source (nothing is run), plus its evaluation folder; a changed file that is not Python, a non-Python arm or a computed import falls back to the component rule.

**Advantages**: Follows what the code really imports, so a shared utility counts for the arms that use it and not for the others.

**Disadvantages**: Cannot see what code reads at run time by a computed name or a data file outside the ownership map, so those fall back to the component rule.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/staleness.py](staleness.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-staleness-precision

<!-- esoi-base: name=756e95ba purpose=6cc08211 record=58567b9b limitations=2b2e8e3e solution_ids=46599b51 command=dfa0e5d8 parent_metric_ids=67538bb8 run_policy_ids=a8083038 -->

**Name**: Staleness precision

**Purpose**: Measures, over a fixture of commits to a small repository with several components, whether each rule keeps a result whose measured code changed (false-fresh, a hard fail) and how often it calls a result stale when nothing it measures changed (false-stale).

**Record**: Per run of the staleness precision cases: cases passed out of cases run, with the false-fresh and false-stale counts in the details, one row per run in the results log pinned to the commit and the case hash; an arm with any false-fresh decision is recorded as disqualified.

**Limitations**: The fixture is small and written by hand, so it shows what each rule can and cannot see, not how often a real repository's commits fall in each case.

**Solution ids**:
- [know-what-a-result-measures](#know-what-a-result-measures) (Know What a Result Measures)

**Command**: esoi run staleness_precision --impl repo_wide; esoi run staleness_precision --impl component_paths; esoi run staleness_precision --impl import_closure

**Parent metric ids**:
- [metric-decisions-backed-by-current-results](../RECORDS.md#metric-decisions-backed-by-current-results) (Decisions backed by current results)

**Run policy ids**:
- [when-metrics-are-run](../RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals.
