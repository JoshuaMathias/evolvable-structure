# Records of when_metrics_are_run

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Problems

### prob-metrics-run-at-the-wrong-time

<!-- esoi-base: name=f6193f66 description=b561fa5f who_has_it=a8d4f4e1 significance=00c5157b impediment=ce9a25c1 constraints=38430c09 workarounds=dd347238 solution_ids=6df87243 ideal_ids=9ec1141a parent_problem_ids=aae851f8 -->

**Name**: Measurement at the wrong time

**Description**: A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.

**Who has it**: Intent owners, who bear the cost of measurement, and those who improve or choose implementations by its results.

**Significance**: On one extreme, resources go to measuring what is about to change or what no decision depends on, and improvement waits on measurement; on the other extreme, decisions rest on results that no longer describe what was decided between. Either way, the metric comes to be distrusted or left unused.

**Impediment**: What a measurement will teach is not known until it is run, its cost and its value fall to different people at different times, and an implementation can change faster than its results are renewed.

**Constraints**: Run a metric only where what may be learned is worth more than its cost. Place known improvements before measurement. Begin with what costs least, and let each result decide whether the next, more costly measurement is worthwhile. Leverage what was already measured, here or by others, before measuring again. Require a person's approval only where the cost or the stakes warrant it.

**Workarounds**: Measuring everything after every change, measuring only before a release, fixed schedules, and asking whoever remembers.

**Solution ids**:
- [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)
- [public-evidence](public_evidence/RECORDS.md#public-evidence) (Public evidence)

**Ideal ids**:
- [ideal-timely-affordable-evidence](#ideal-timely-affordable-evidence) (Worthwhile measurement)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-timely-affordable-evidence

<!-- esoi-base: name=d491742b principle=98b9a437 state_description=7e93590a hints_of_measurement=6b2f9739 problem_ids=f645e307 solution_ids=6df87243 parent_ideal_ids=a7913531 -->

**Name**: Worthwhile measurement

**Principle**: A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.

**State description**: I sit at the wheel with a shelf of drying bowls behind me and the great kiln cold in the yard. Firing it takes two days and a cord of wood. I turn a bowl over and its foot is too thick: I trim it now, and need no fire to tell me. I tap each rim and listen, and set aside the one that answers dull. A glaze I have not tried goes on a single small tile, into the little test kiln for an afternoon. It comes out pitted, so I change the glaze and fire that tile again, alone. Only when the shelf is full of pieces I can find no fault in do I lay the fire in the great kiln. I light it once. When I open the door, there is little left for it to surprise me with.

**Hints of measurement**: The value of what is learned for the resources spent on measurement rises, while the share of measurements that changed no decision and no implementation declines, and decisions made on results that no longer describe what was decided between decline toward none.

**Problem ids**:
- [prob-metrics-run-at-the-wrong-time](#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)

**Solution ids**:
- [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)
- [public-evidence](public_evidence/RECORDS.md#public-evidence) (Public evidence)

**Parent ideal ids**:
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)

## Solutions

### when-metrics-are-run

<!-- esoi-base: name=a84a5bd7 description=907ad7df purpose=7c8e34ed approach=671b58dc application_question=f4b4a6a6 out_of_scope=cec67cc1 measures_of_success=3c88ddd9 milestones=e88dcd21 knowledge=5aaf0473 tags=5c7bc81a parameters=11e0d410 inputs=063bcb03 outputs=cadd2456 effects=3b8ff621 usage_notes=9bce9457 problem_ids=f645e307 ideal_ids=9ec1141a metric_ids=67538bb8 interface_name=875dd501 implementations=d0577baf selected=0dac98b8 governs_metric_ids=c69deb85 authoritative_metric_id=67538bb8 delegates_to=a247d845 change_driver=fdf9ba08 -->

> Chosen now: [When a decision depends on it](#when-metrics-are-runon-a-decision) (it is the one selected). The metric's leader is `live_checker`.

**Name**: Measurement policy

**Description**: A measurement is worth making only where what may be learned from it is worth more than it costs, so when each metric is run is itself decided with care. Known improvements are made before a metric is run, and a single failure is improved and measured again by itself before the whole is measured. A metric's tiers are run from the least costly, and each result decides whether the next is worthwhile. A measurement that cannot change a decision is declined: one whose outcome is already known, one that an existing result already surpasses, or one that others have measured well enough. A result that no longer describes what it measured informs whoever decides, and by itself calls for nothing. A measurement that spends money has a limit set beforehand and the approval its cost warrants. Every run is kept, finished or not, so what was learned is never paid for twice.

**Purpose**: Spend measurement only where what it teaches is worth its cost.

**Approach**: Place known improvements before measurement, run each metric from its least costly tier, and continue only while what may be learned is worth more than its cost, within limits and approvals set beforehand.

**Application question**: When is running your metric worth what it costs?

**Out of scope**: What a metric measures, and how; this solution decides only whether and when measuring is worthwhile. It's also not a duty to keep results fresh: a result that no longer describes its implementation informs, and is renewed only when something depends on it.

**Measures of success**: The share of occasions on which measurement is run where it is worth its cost, declined where it is not, and no decision rests on a result that no longer holds.

**Milestones**:
1. Every prepared state of a project with a known right outcome is judged rightly, at no cost. [met: 2026-10-26]
2. On one real occasion, the decision to run or decline a costly measurement matches what running it shows was worthwhile.
3. Across 30 real occasions in 5 diverse solutions, more is learned for the resources spent than with the best available baseline of measuring after every change, and no decision rests on a result that no longer described its implementation.
4. Human intent owners of 5 intents would have decided the same on the measurements run and declined for them.

**Knowledge**:
- Measuring in samples of rising size and stopping once the answer is clear reaches the same decision with fewer observations than a sample fixed beforehand. *(theory; Wald, Sequential Analysis, 1947)* <!-- k-when-metrics-are-run-1 -->
- Repeating a measurement until it gives the wished-for answer manufactures a result, so the conditions of a measurement are set before it is run. *(evidence; Simmons, Nelson and Simonsohn, False-Positive Psychology, 2011)* <!-- k-when-metrics-are-run-2 -->
- An improvement is made at once after a single failure, and the failing case is measured again by itself before the whole is: improving an implementation comes before measuring it. *(assumption; Chosen by the author; principle 10 in the skill, the note on the iterative use of metrics)* <!-- k-when-metrics-are-run-3 -->
- Running a metric is often not useful long-term when the implementation is about to change, so a metric is run only where what is learned is worth more than its cost. *(assumption; Chosen by the author; principle 11 in the skill)* <!-- k-when-metrics-are-run-4 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: For each metric: its tiers, what makes its results expire, a limit on what one run may spend, and who approves spending. For the project: a written policy of when metrics are run.

**Inputs**: The implementation and cases as they are now, the results and runs already kept, and what others have measured.

**Outputs**: For a proposed run: whether it may proceed, and the reason where it is declined. For results already kept: which no longer describe their implementation, and which of those are worth renewing.

**Effects**: Declines a run before anything is spent, and stops a run that exceeds its limit. Keeps a log of every run, finished or not. Calls no model and no network.

**Usage notes**: `esoi run --stale --plan` lists the results that no longer describe their implementation; `esoi run --stale --for-decision` renews those a decision depends on. A run that may spend money needs an estimate of its cost, a small first sample, a limit on calls, and the approval the project's policy names.

**Problem ids**:
- [prob-metrics-run-at-the-wrong-time](#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)

**Ideal ids**:
- [ideal-timely-affordable-evidence](#ideal-timely-affordable-evidence) (Worthwhile measurement)

**Metric ids**:
- [metric-decisions-backed-by-current-results](#metric-decisions-backed-by-current-results) (Measurement worth)

**Interface name**: WhenMetricsAreRun

**Implementations**:
- [on-a-decision](#when-metrics-are-runon-a-decision) (When a decision depends on it)
- [on-every-change](#when-metrics-are-runon-every-change) (After every change)
- [on-a-schedule](#when-metrics-are-runon-a-schedule) (At a fixed interval)
- [on-drift](#when-metrics-are-runon-drift) (When a sign of change appears)

**Selected**: [on-a-decision](#when-metrics-are-runon-a-decision) (When a decision depends on it)

**Governs metric ids**:
- [metric-esoi-behaviour-adherence](../../understanding/esoi_for_ai/RECORDS.md#metric-esoi-behaviour-adherence) (Behaviour adherence)
- [metric-esoi-judge-agreement](../../understanding/esoi_for_ai/esoi_behaviour_judge/RECORDS.md#metric-esoi-judge-agreement) (Judge agreement)
- [metric-local-index-lookup](../../understanding/local_application_index/RECORDS.md#metric-local-index-lookup) (Orientation accuracy)
- [metric-trace-completeness](../../structure/ownership_map/RECORDS.md#metric-trace-completeness) (Trace completeness)
- [metric-template-agreement](../../structure/intent_registry/template_sync/RECORDS.md#metric-template-agreement) (Template agreement)
- [metric-provenance-completeness](../measurement_harness/RECORDS.md#metric-provenance-completeness) (Measurement fidelity)
- [metric-ranking-correctness](../leaderboard/RECORDS.md#metric-ranking-correctness) (Determination accuracy)
- [metric-violation-detection](../../structure/structure_check/RECORDS.md#metric-violation-detection) (Violation detection)
- [metric-review-coverage](../../understanding/review_tracker/RECORDS.md#metric-review-coverage) (Review coverage)
- [metric-consumer-soundness](../../runtime/consumer_check/RECORDS.md#metric-consumer-soundness) (Dependence soundness)
- [metric-decisions-backed-by-current-results](#metric-decisions-backed-by-current-results) (Measurement worth)
- [metric-skill-copy-agreement](../../understanding/the_standard/skill_distribution/RECORDS.md#metric-skill-copy-agreement) (Shared copy fidelity)
- [metric-record-completeness](../../structure/intent_registry/RECORDS.md#metric-record-completeness) (Specification completeness)
- [metric-resolution-correctness](../../runtime/implementation_selection/RECORDS.md#metric-resolution-correctness) (Selection fidelity)
- [metric-declaration-sync](../../structure/intent_registry/specify_from_code/RECORDS.md#metric-declaration-sync) (Declaration sync)
- [metric-readme-fidelity](../../understanding/readable_records/RECORDS.md#metric-readme-fidelity) (Page fidelity)
- [metric-promotion-correctness](../promote_the_winner/RECORDS.md#metric-promotion-correctness) (Promotion soundness)
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)
- [metric-spec-index-recall](../../understanding/spec_search/RECORDS.md#metric-spec-index-recall) (Recall by words alone)
- [metric-assemble-by-name](../../runtime/assemble_by_name/RECORDS.md#metric-assemble-by-name) (Assembly soundness)
- [metric-keep-metric-record](../keep_metric_record/RECORDS.md#metric-keep-metric-record) (Improvement accounting)
- [metric-spec-search](../../understanding/spec_search/RECORDS.md#metric-spec-search) (Search relevance)
- [metric-public-evidence](public_evidence/RECORDS.md#metric-public-evidence) (Evidence grading accuracy)
- [metric-readme-glanceability](../../understanding/readable_records/RECORDS.md#metric-readme-glanceability) (Understanding at a glance)
- [metric-navigable-records](../../structure/intent_registry/RECORDS.md#metric-navigable-records) (Specification navigability)
- [metric-staleness-precision](know_what_a_result_measures/RECORDS.md#metric-staleness-precision) (Currency accuracy)
- [metric-structure-quality-agreement](../../structure/structure_quality/RECORDS.md#metric-structure-quality-agreement) (Structure quality agreement)
- [metric-solution-consideration](../../understanding/solution_consideration/RECORDS.md#metric-solution-consideration) (Consideration soundness)
- [metric-solution-relevance](../../understanding/solution_relevance/RECORDS.md#metric-solution-relevance) (Relevance completeness)
- [metric-record-editability](../../understanding/specification_correction/RECORDS.md#metric-record-editability) (Specification editability)
- [metric-remote-sync-fidelity](../../understanding/remote_copy_sync/RECORDS.md#metric-remote-sync-fidelity) (Sync fidelity)

**Authoritative metric id**: [metric-decisions-backed-by-current-results](#metric-decisions-backed-by-current-results) (Measurement worth)

**Delegates to**:
- [measurement-harness](../measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Cascading comparison)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids.

## Implementations

### when-metrics-are-run:on-a-decision

<!-- esoi-base: solution_id=a8083038 name=f5b5d185 description=9fef98bf advantages=8f2345df disadvantages=e6b1b2c1 artifacts=04711c6f uses_solution_ids=40b1c9e1 -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

**Name**: When a decision depends on it

**Description**: A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.

**Advantages**: Because measurement follows decisions, resources go only where a result can change something, and work on an implementation is never held up by measuring what is about to change. Because a result that has been overtaken still informs, measuring less hides nothing.

**Disadvantages**: Someone must recognize that a decision is near, so a decline that no one suspects stays unseen until the next decision. Between decisions, the results on display may describe an earlier form of what is in use.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/interface.py::OnADecision](interface.py)
- $ esoi run --stale --plan | lists the results that no longer describe their implementation

**Uses solution ids**:
- [know-what-a-result-measures](know_what_a_result_measures/RECORDS.md#know-what-a-result-measures) (Result currency)
- [public-evidence](public_evidence/RECORDS.md#public-evidence) (Public evidence)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### when-metrics-are-run:on-every-change

<!-- esoi-base: solution_id=a8083038 name=8cfe0cb1 description=73dca314 advantages=9ecf2f9c disadvantages=8317f6a8 -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

**Name**: After every change

**Description**: A metric is run each time the implementation it measures, or its cases, change.

**Advantages**: Because every change is measured, results always describe what is in use, and a decline is seen at the change that caused it.

**Disadvantages**: Its cost grows with how often an implementation changes, which makes it unaffordable for a metric that spends money or time, and much of what it measures is about to change again. Improvement waits on measurement after every step.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### when-metrics-are-run:on-a-schedule

<!-- esoi-base: solution_id=a8083038 name=24e38f49 description=1e82407c advantages=707bde74 disadvantages=89a4d353 -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

**Name**: At a fixed interval

**Description**: A metric is run at a set interval, whatever has or has not changed.

**Advantages**: Because it depends on no one noticing anything, it finds changes that arrive from outside the implementation, such as a service it relies on behaving differently. Its cost is known beforehand.

**Disadvantages**: Most runs teach nothing, since nothing changed, and a decision that falls between two runs may rest on an outdated result. The interval is a guess that suits no metric exactly.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### when-metrics-are-run:on-drift

<!-- esoi-base: solution_id=a8083038 name=a47a7cfb description=68b1e755 advantages=9e3d5f0f disadvantages=2b4eaac7 -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

**Name**: When a sign of change appears

**Description**: A cheap and frequent observation watches for a sign that results may no longer hold, such as an announced change to something relied on or a shift in a quick sample, and the metric is run when the sign appears.

**Advantages**: Because the costly measurement waits for a sign, it runs close to the moment it matters, and seldom otherwise.

**Disadvantages**: The observation that watches must itself be built, kept and trusted, and a change it was not made to notice passes unseen.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-decisions-backed-by-current-results

<!-- esoi-base: name=272b8270 purpose=fb7c4f69 record=6bd632df limitations=0df0de28 cascading_conditionals=9ff03423 expiration=dd5909de solution_ids=a8083038 command=cc609541 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=97bf443b cascading_conditionals_pass=638939d7 cascading_conditionals_when=6c809deb -->

**Name**: Measurement worth

**Purpose**: Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.

**Record**: The share of occasions decided rightly, over all occasions evaluated: an occasion is a moment when a metric could be run or a result relied on, and it is decided rightly when a measurement worth its cost is run, one not worth its cost is declined, and a result that no longer describes its implementation is reported before anything rests on it.

**Limitations**: Whether a measurement was worth its cost is known only afterwards, and only for those that were run; the worth of a declined measurement is an estimate. A prepared occasion has a right outcome by construction. Each occasion weighs the same, though one costly mistake can outweigh many small ones.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Prepared states of a project with a known right outcome are judged at no cost: a result that no longer describes its implementation, or is missing, is reported, and a current one is not. Occasions of declining a run and of spending within a limit are not yet among these cases.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-occasion [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: On one real occasion when a costly metric could be run, the decision to run or decline is made, the measurement is then run regardless, and what it taught is weighed against what it cost.
  - **Pass**: The decision matches what the outcome shows was worthwhile.
  - **When**: After the cases pass, with approval of the spending.
- thirty-occasions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty real occasions across five or more diverse solutions are judged afterwards by what each measurement taught, or would have taught, against its cost, an AI acting as intent owner where no person is available.
  - **Pass**: All were decided rightly.
  - **When**: After one occasion passes, as occasions arise in real use.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents review the measurements run and declined for their intents, with what each cost and taught, and indicate for each whether they would have decided the same.
  - **When**: After thirty occasions pass.

**Expiration**: Results expire when the policy of when metrics are run changes; a tier's result otherwise stands.

**Solution ids**:
- [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

**Command**: esoi run know_stale_results --impl live_checker

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../RECORDS.md#metric-intent-owner-value-efficiency) (Intent owner value efficiency)

**Run policy ids**:
- [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
