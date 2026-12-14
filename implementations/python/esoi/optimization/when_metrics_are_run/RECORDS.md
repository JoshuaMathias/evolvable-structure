# Records of when_metrics_are_run

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Problems

### prob-metrics-run-at-the-wrong-time

<!-- esoi-base: name=e6bf99ca description=daf8d8d2 who_has_it=9207043a significance=f4a44f7e impediment=693ba9a7 workarounds=c9ab1638 solution_ids=a8083038 ideal_ids=9ec1141a parent_problem_ids=aae851f8 -->

**Name**: Metrics run at the wrong time

**Description**: Results are stale when a choice depends on them, or paid runs happen with no decision behind them, so people either decide on numbers that no longer describe the code or stop running the metrics at all.

**Who has it**: Maintainers and AI agents who choose between alternatives, and whoever pays for a run.

**Significance**: A choice made on a stale number picks the wrong default, and a run no decision needed spends money for no lesson. Either failure teaches people to distrust the metrics.

**Impediment**: Cheap and expensive metrics need different rhythms, the code changes faster than anyone re-records, noisy results tempt people to rerun until they like the answer, and a model or price can change under a result that was once true.

**Workarounds**: Running everything in continuous integration, putting every run off until a release, ad hoc scripts, and asking whoever remembers.

**Solution ids**:
- [when-metrics-are-run](#when-metrics-are-run) (When Metrics Are Run)

**Ideal ids**:
- [ideal-timely-affordable-evidence](#ideal-timely-affordable-evidence) (Timely affordable evidence)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-timely-affordable-evidence

<!-- esoi-base: name=7eebe09e principle=38baaca7 state_description=0e921300 hints_of_measurement=887c5c03 problem_ids=f645e307 solution_ids=a8083038 parent_ideal_ids=161e6357 -->

**Name**: Timely affordable evidence

**Principle**: Every choice between alternatives is backed by a current result, and what it cost to get was proportionate to the choice and approved.

**State description**: Before choosing, anyone can see when each alternative was measured, on which commit and cases, and whether what it measures has changed since; each metric was run when a decision needed it and its cost was worth what it taught.

**Hints of measurement**: Every selection cites a current result, no paid run lacks an approval, and the number of stale results found late stays near zero.

**Problem ids**:
- [prob-metrics-run-at-the-wrong-time](#prob-metrics-run-at-the-wrong-time) (Metrics run at the wrong time)

**Solution ids**:
- [when-metrics-are-run](#when-metrics-are-run) (When Metrics Are Run)

**Parent ideal ids**:
- [ideal-metric-chosen-defaults](../../RECORDS.md#ideal-metric-chosen-defaults) (Metric-chosen defaults)

## Solutions

### when-metrics-are-run

<!-- esoi-base: name=e12b1e42 description=05dbfd59 purpose=970d0795 approach=6d3bfb5a out_of_scope=b33c3f88 measures_of_success=298c5d28 milestones=50967f96 knowledge=ff0d42eb parameters=82eba41f inputs=6a158329 outputs=c3bf2111 effects=17d9af18 usage_notes=3491e0f0 problem_ids=f645e307 ideal_ids=9ec1141a metric_ids=67538bb8 interface_name=875dd501 implementations=d0577baf selected=0dac98b8 governs_metric_ids=c69deb85 delegates_to=a247d845 change_driver=fdf9ba08 -->

> Chosen now: [On a decision](#when-metrics-are-runon-a-decision) (it is the one selected). The metric's leader is `live_checker`.

**Name**: When Metrics Are Run

**Description**: Ensures decisions rest on current evidence and that spending on measurement is approved and proportionate, by settling in advance when each metric runs.

**Purpose**: Decide when each metric is run, in what stages, with what limit, who approves the spend, and when its result stops counting.

**Approach**: Set for each metric its stages, a call budget, who approves the spend and what makes its result stale, and run it when what it would teach is worth its cost; a stale result informs and orders no run.

**Out of scope**: How a metric is implemented; which alternative wins.

**Measures of success**: Decisions are backed by current results, spend is approved and proportionate, and stale results are found at the change rather than at a release. Standing conditions: Offline metrics run on every change; paid metrics run only when a decision depends on them, in staged samples; every recorded result can be told current from stale.

**Milestones**: 1. Decisions backed by current results: every staleness case passes, so a stale or missing result is reported and a current one is not. [met: 2026-10-26]

**Knowledge**:
- Evaluation practice for models (staged and stratified samples, call budgets, noise). *(best guess; the solution's knowledge field of when-metrics-are-run, migrated 2026-11-08)* <!-- k-when-metrics-are-run-1 -->
- continuous integration practice. *(best guess; the solution's knowledge field of when-metrics-are-run, migrated 2026-11-08)* <!-- k-when-metrics-are-run-2 -->
- the cost of re-running against the cost of deciding wrongly. *(best guess; the solution's knowledge field of when-metrics-are-run, migrated 2026-11-08)* <!-- k-when-metrics-are-run-3 -->

**Parameters**: Trigger: every change for the offline metrics, in the test suite and in continuous integration; a paid metric only when a decision depends on it, in staged samples inside a call budget and with Joshua's approval.

**Inputs**: The committed code, the case files and the results log.

**Outputs**: A row per run in the results log with the commit and the hash of the cases; the strict check's verdict.

**Effects**: Offline metrics call no paid service and no network; a paid metric calls a model only when it is run on a decision. Re-recording changes only the results log.

**Usage notes**: After committing measured code or cases, `esoi run --stale --plan` shows which results no longer describe the code; re-record with `esoi run --stale --for-decision` when a decision or release depends on them, then commit the results log. An arm that calls a model needs a cost estimate, a staged sample and Joshua's approval first.

**Problem ids**:
- [prob-metrics-run-at-the-wrong-time](#prob-metrics-run-at-the-wrong-time) (Metrics run at the wrong time)

**Ideal ids**:
- [ideal-timely-affordable-evidence](#ideal-timely-affordable-evidence) (Timely affordable evidence)

**Metric ids**:
- [metric-decisions-backed-by-current-results](#metric-decisions-backed-by-current-results) (Decisions backed by current results)

**Interface name**: WhenMetricsAreRun

**Implementations**:
- [on-a-decision](#when-metrics-are-runon-a-decision) (On a decision)
- [on-every-change](#when-metrics-are-runon-every-change) (On every change)
- [on-a-schedule](#when-metrics-are-runon-a-schedule) (On a schedule)
- [on-drift](#when-metrics-are-runon-drift) (On drift)

**Selected**: [on-a-decision](#when-metrics-are-runon-a-decision) (On a decision)

**Governs metric ids**:
- [metric-esoi-behaviour-adherence](../../understanding/esoi_for_ai/RECORDS.md#metric-esoi-behaviour-adherence) (Behaviour adherence)
- [metric-esoi-judge-agreement](../../understanding/esoi_for_ai/esoi_behaviour_judge/RECORDS.md#metric-esoi-judge-agreement) (Judge agreement)
- [metric-local-index-lookup](../../understanding/local_application_index/RECORDS.md#metric-local-index-lookup) (Local index lookup cases)
- [metric-trace-completeness](../../structure/ownership_map/RECORDS.md#metric-trace-completeness) (Trace completeness)
- [metric-template-agreement](../../structure/intent_registry/template_sync/RECORDS.md#metric-template-agreement) (Template agreement)
- [metric-provenance-completeness](../measurement_harness/RECORDS.md#metric-provenance-completeness) (Provenance completeness)
- [metric-ranking-correctness](../leaderboard/RECORDS.md#metric-ranking-correctness) (Ranking correctness)
- [metric-violation-detection](../../structure/structure_check/RECORDS.md#metric-violation-detection) (Violation detection)
- [metric-review-coverage](../../understanding/review_tracker/RECORDS.md#metric-review-coverage) (Review coverage)
- [metric-consumer-soundness](../../runtime/consumer_check/RECORDS.md#metric-consumer-soundness) (Consumer soundness)
- [metric-decisions-backed-by-current-results](#metric-decisions-backed-by-current-results) (Decisions backed by current results)
- [metric-skill-copy-agreement](../../understanding/the_standard/skill_distribution/RECORDS.md#metric-skill-copy-agreement) (Skill copy agreement and leaks)
- [metric-record-completeness](../../structure/intent_registry/RECORDS.md#metric-record-completeness) (Record completeness)
- [metric-resolution-correctness](../../runtime/implementation_selection/RECORDS.md#metric-resolution-correctness) (Resolution correctness)
- [metric-declaration-sync](../../structure/intent_registry/specify_from_code/RECORDS.md#metric-declaration-sync) (Declaration sync)
- [metric-readme-fidelity](../../understanding/readable_records/RECORDS.md#metric-readme-fidelity) (README fidelity)
- [metric-promotion-correctness](../promote_the_winner/RECORDS.md#metric-promotion-correctness) (Promotion correctness)
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)
- [metric-spec-index-recall](../../understanding/spec_search/RECORDS.md#metric-spec-index-recall) (Specification recall at k)
- [metric-assemble-by-name](../../runtime/assemble_by_name/RECORDS.md#metric-assemble-by-name) (Assembly by name cases)
- [metric-keep-metric-record](../keep_metric_record/RECORDS.md#metric-keep-metric-record) (Metric record kept)
- [metric-spec-search](../../understanding/spec_search/RECORDS.md#metric-spec-search) (Spec search correctness)
- [metric-public-evidence](public_evidence/RECORDS.md#metric-public-evidence) (Public evidence graded)
- [metric-readme-glanceability](../../understanding/readable_records/RECORDS.md#metric-readme-glanceability) (README glanceability)
- [metric-navigable-records](../../structure/intent_registry/RECORDS.md#metric-navigable-records) (Navigable records)
- [metric-staleness-precision](know_what_a_result_measures/RECORDS.md#metric-staleness-precision) (Staleness precision)
- [metric-structure-quality-agreement](../../structure/structure_quality/RECORDS.md#metric-structure-quality-agreement) (Structure quality agreement)
- [metric-solution-consideration](../../understanding/solution_consideration/RECORDS.md#metric-solution-consideration) (Deciding records reach the pass)
- [metric-solution-relevance](../../understanding/solution_relevance/RECORDS.md#metric-solution-relevance) (Relevant solutions named, recall first)
- [metric-record-editability](../../structure/intent_registry/RECORDS.md#metric-record-editability) (Record editability)
- [metric-remote-sync-fidelity](../../understanding/remote_copy_sync/RECORDS.md#metric-remote-sync-fidelity) (Remote sync fidelity)

**Delegates to**:
- [measurement-harness](../measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Authoritative metric id.

## Implementations

### when-metrics-are-run:on-a-decision

<!-- esoi-base: solution_id=a8083038 name=0d45cb31 description=598870af advantages=363597b3 disadvantages=afca6326 artifacts=083ced82 uses_solution_ids=40b1c9e1 -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (When Metrics Are Run)

**Name**: On a decision

**Description**: Run a metric when a choice depends on its result: a new alternative, a selection change or a suspected regression.

**Advantages**: Spends only where a choice depends on the result, and a stale result still informs. Selected because: Joshua's decision of 2026-11-04 that a changed file only informs and a metric is re-run when a decision depends on it, since code changes many times a day.

**Disadvantages**: Someone has to notice that a decision is coming.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/interface.py::OnADecision](interface.py)

**Uses solution ids**:
- [know-what-a-result-measures](know_what_a_result_measures/RECORDS.md#know-what-a-result-measures) (Know What a Result Measures)
- [public-evidence](public_evidence/RECORDS.md#public-evidence) (Grade Public Evidence)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### when-metrics-are-run:on-every-change

<!-- esoi-base: solution_id=a8083038 name=5276ead1 description=149b59a0 advantages=62a9f39b disadvantages=dc30ba8b -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (When Metrics Are Run)

**Name**: On every change

**Description**: Run a metric whenever the measured code or its cases change.

**Advantages**: Results are always current; nothing is found late.

**Disadvantages**: Unaffordable for a paid or slow metric.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### when-metrics-are-run:on-a-schedule

<!-- esoi-base: solution_id=a8083038 name=8c4f3450 description=37ea1d9d advantages=ef387167 disadvantages=3700948a -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (When Metrics Are Run)

**Name**: On a schedule

**Description**: Run a metric at a fixed interval whatever changed.

**Advantages**: Catches drift in the world without anyone noticing it.

**Disadvantages**: Runs that change nothing; a stale result can still be used between runs.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### when-metrics-are-run:on-drift

<!-- esoi-base: solution_id=a8083038 name=d5d2357e description=41753b57 advantages=1e279b8a disadvantages=032681a1 -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (When Metrics Are Run)

**Name**: On drift

**Description**: Run a metric when a cheap probe or an announcement says the world moved.

**Advantages**: Re-measures exactly when it matters.

**Disadvantages**: Needs a probe that is itself maintained.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-decisions-backed-by-current-results

<!-- esoi-base: name=e506f704 purpose=63067560 record=fd4b1500 solution_ids=a8083038 command=cc609541 parent_metric_ids=c6bc4732 run_policy_ids=a8083038 -->

**Name**: Decisions backed by current results

**Purpose**: Measures the share of selection decisions that cited a current result, and the spend per decision.

**Record**: Per run of the staleness cases: cases passed out of cases run (a stale or missing result is reported and a current one is not), one row per run in the results log; per decision: whether the cited result was current when chosen and what the runs behind it cost, noted in the decision's record.

**Solution ids**:
- [when-metrics-are-run](#when-metrics-are-run) (When Metrics Are Run)

**Command**: esoi run know_stale_results --impl live_checker

**Parent metric ids**:
- [metric-provenance-completeness](../measurement_harness/RECORDS.md#metric-provenance-completeness) (Provenance completeness)

**Run policy ids**:
- [when-metrics-are-run](#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
