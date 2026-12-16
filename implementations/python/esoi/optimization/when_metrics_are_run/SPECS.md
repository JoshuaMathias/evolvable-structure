# Specifications of when_metrics_are_run

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../SPECS.md#optimization)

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
- [public-evidence](public_evidence/SPECS.md#public-evidence) (Public evidence)

**Ideal ids**:
- [ideal-timely-affordable-evidence](#ideal-timely-affordable-evidence) (Worthwhile measurement)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-timely-affordable-evidence

<!-- esoi-base: name=d491742b principle=98b9a437 state_description=7e93590a hints_of_measurement=c2430031 problem_ids=f645e307 solution_ids=6df87243 parent_ideal_ids=a7913531 -->

**Name**: Worthwhile measurement

**Principle**: A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.

**State description**: I sit at the wheel with a shelf of drying bowls behind me and the great kiln cold in the yard. Firing it takes two days and a cord of wood. I turn a bowl over and its foot is too thick: I trim it now, and need no fire to tell me. I tap each rim and listen, and set aside the one that answers dull. A glaze I have not tried goes on a single small tile, into the little test kiln for an afternoon. It comes out pitted, so I change the glaze and fire that tile again, alone. Only when the shelf is full of pieces I can find no fault in do I lay the fire in the great kiln. I light it once. When I open the door, there is little left for it to surprise me with.

**Hints of measurement**: The share of measurements that changed a decision or an implementation rises, while the resources spent on measurement for each such change decline, and decisions made on results that no longer describe what was decided between decline toward none.

**Problem ids**:
- [prob-metrics-run-at-the-wrong-time](#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)

**Solution ids**:
- [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)
- [public-evidence](public_evidence/SPECS.md#public-evidence) (Public evidence)

**Parent ideal ids**:
- [ideal-review-by-metric](../../SPECS.md#ideal-review-by-metric) (Optimized human value)

## Solutions

### when-metrics-are-run

<!-- esoi-base: name=a84a5bd7 description=fc01a3c1 purpose=7c8e34ed approach=ca35ddc2 out_of_scope=cec67cc1 measures_of_success=3c88ddd9 milestones=14cbcd53 limitations=b29ff999 knowledge=06867d9e tags=5c7bc81a parameters=5c9f4de5 inputs=5430c3dd outputs=b1929668 effects=59095d96 usage_notes=9bce9457 application_question=aea26e43 problem_ids=f645e307 ideal_ids=9ec1141a metric_ids=67538bb8 interface_name=875dd501 implementations=19cea44a selected=0dac98b8 governs_metric_ids=40ebdb01 authoritative_metric_id=67538bb8 delegates_to=a247d845 change_driver=fdf9ba08 milestones_sentence=f3949083 -->

> Chosen now: [When a decision depends on it](#when-metrics-are-runon-a-decision) (it is the one selected and it leads the metric, 27 of 27 cases).

**Name**: Measurement policy

**Description**: A measurement is worth making only where what may be learned from it is worth more than it costs, so whether and when each metric is run is itself decided with care. Known improvements are made before a metric is run, and a single failure is improved and measured again by itself before the whole is measured. A measurement that cannot change a decision is declined: one whose outcome is already known, one of an implementation that cannot surpass a result already kept, or one that others have measured well enough. A result that no longer describes what it measured informs whoever decides, and by itself calls for nothing. A measurement that spends money has a limit set beforehand and the approval its cost warrants.

**Purpose**: Spend measurement only where what it teaches is worth its cost.

**Approach**: Place known improvements before measurement, and run a metric only while what may be learned is worth more than its cost, within limits and approvals set beforehand.

**Out of scope**: What a metric measures, and how; this solution decides only whether and when measuring is worthwhile. It's also not a duty to keep results fresh: a result that no longer describes its implementation informs, and is renewed only when something depends on it.

**Measures of success**: The share of occasions on which measurement is run where it is worth its cost, declined where it is not, and no decision rests on a result that no longer holds.

**Milestones**:
- case-made-metric [met=2026-12-14]
  - **Sentence**: Every case made for the metric, each an occasion with a known right outcome, is decided rightly at no cost.
- real-occasion-decision
  - **Sentence**: On one real occasion, the decision to run or decline a costly measurement matches what running it shows was worthwhile.
- across-real-occasions
  - **Sentence**: Across 30 real occasions in 5 diverse solutions, all are decided rightly, a greater share than with the best available baseline of measuring after every change.
- human-intent-owners
  - **Sentence**: Human intent owners of 5 intents would have decided the same on 30 measurements run and declined for them.
- gap-1-intervals-valid-at-every-look
  - **Sentence**: 1. stats.bonferroni_alpha and switching_policy's division of alpha by the looks at a pair are a fixed-look correction; results carry intervals valid at every look, so cases, repeats and second readings are added until the two highest separate or the spend bound is reached.

**Limitations**: Two implementations that truly tie never separate, so the spend bound ends the run and the tie rule decides.

**Knowledge**:
- Measuring in samples of rising size and stopping once the answer is clear reaches the same decision with fewer observations than a sample fixed beforehand. *(theory; Wald, Sequential Analysis, 1947)* <!-- k-when-metrics-are-run-1 -->
- Repeating a measurement until it gives the wished-for answer manufactures a result, so the conditions of a measurement are set before it is run. *(evidence; Simmons, Nelson and Simonsohn, False-Positive Psychology, 2011)* <!-- k-when-metrics-are-run-2 -->
- An improvement is made at once after a single failure, and the failing case is measured again by itself before the whole is: improving an implementation comes before measuring it. *(assumption; Chosen by the author; principle 10 in the skill, the note on the iterative use of metrics)* <!-- k-when-metrics-are-run-3 -->
- Running a metric is often not useful long-term when the implementation is about to change, so a metric is run only where what is learned is worth more than its cost. *(assumption; Chosen by the author; principle 11 in the skill)* <!-- k-when-metrics-are-run-4 -->
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-when-metrics-are-run-5 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: For each metric: its tiers, what makes its results expire, a limit on what one run may spend, and who approves spending. For the project: a written policy of when metrics are run; and for sequential stopping, the spend bound for one run.

**Inputs**: The implementation and cases as they are now, the results and runs already kept, and what others have measured; and, for sequential stopping, the running results and their intervals valid at every look (an interval that keeps its 95 percent however often it is checked), and the running disagreement rate and its interval valid at every look, where anything is read twice.

**Outputs**: For a proposed run: whether it may proceed, and the reason where it is declined. For results already kept: which no longer describe their implementation, and which of those are worth renewing. Sequential stopping adds whether to continue, the reason it stopped (separated, or spend bound reached), and whether the selection is significant or a best guess.

**Effects**: Declines a run before anything is spent, and stops a run that exceeds its limit. Keeps a log of every run, finished or not.

**Usage notes**: `esoi run --stale --plan` lists the results that no longer describe their implementation; `esoi run --stale --for-decision` renews those a decision depends on. A run that may spend money needs an estimate of its cost, a small first sample, a limit on calls, and the approval the project's policy names.

**Application question**: How much may one run of your metric spend, and who must approve spending it?

**Problem ids**:
- [prob-metrics-run-at-the-wrong-time](#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)

**Ideal ids**:
- [ideal-timely-affordable-evidence](#ideal-timely-affordable-evidence) (Worthwhile measurement)

**Metric ids**:
- [metric-decisions-backed-by-current-results](#metric-decisions-backed-by-current-results)

**Interface name**: WhenMetricsAreRun

**Implementations**:
- [on-a-decision](#when-metrics-are-runon-a-decision) (When a decision depends on it)
- [on-drift](#when-metrics-are-runon-drift) (When a sign of change appears)

**Selected**: [on-a-decision](#when-metrics-are-runon-a-decision) (When a decision depends on it)

**Governs metric ids**:
- [metric-esoi-behaviour-adherence](../../understanding/esoi_for_ai/SPECS.md#metric-esoi-behaviour-adherence)
- [metric-esoi-judge-agreement](../../understanding/esoi_for_ai/esoi_behaviour_judge/SPECS.md#metric-esoi-judge-agreement)
- [metric-local-index-lookup](../../understanding/local_application_index/SPECS.md#metric-local-index-lookup)
- [metric-trace-completeness](../../structure/ownership_map/SPECS.md#metric-trace-completeness)
- [metric-template-agreement](../../structure/intent_registry/template_sync/SPECS.md#metric-template-agreement)
- [metric-provenance-completeness](../measurement_harness/SPECS.md#metric-provenance-completeness)
- [metric-ranking-correctness](../leaderboard/SPECS.md#metric-ranking-correctness)
- [metric-violation-detection](../../structure/structure_check/SPECS.md#metric-violation-detection)
- [metric-review-coverage](../../understanding/review_tracker/SPECS.md#metric-review-coverage)
- [metric-consumer-soundness](../../runtime/consumer_check/SPECS.md#metric-consumer-soundness)
- [metric-decisions-backed-by-current-results](#metric-decisions-backed-by-current-results)
- [metric-skill-copy-agreement](../../understanding/the_standard/skill_distribution/SPECS.md#metric-skill-copy-agreement)
- [metric-spec-completeness](../../structure/intent_registry/SPECS.md#metric-spec-completeness)
- [metric-resolution-correctness](../../runtime/implementation_selection/SPECS.md#metric-resolution-correctness)
- [metric-declaration-sync](../../structure/intent_registry/specify_from_code/SPECS.md#metric-declaration-sync)
- [metric-readme-fidelity](../../understanding/readable_specs/SPECS.md#metric-readme-fidelity)
- [metric-promotion-correctness](../promote_the_winner/SPECS.md#metric-promotion-correctness)
- [metric-check-dependability](../../structure/structure_check/SPECS.md#metric-check-dependability)
- [metric-spec-index-recall](../../understanding/spec_search/word_ranking/SPECS.md#metric-spec-index-recall)
- [metric-assemble-by-name](../../runtime/assemble_by_name/SPECS.md#metric-assemble-by-name)
- [metric-keep-metric-record](../keep_metric_record/SPECS.md#metric-keep-metric-record)
- [metric-spec-search](../../understanding/spec_search/SPECS.md#metric-spec-search)
- [metric-public-evidence](public_evidence/SPECS.md#metric-public-evidence)
- [metric-readme-glanceability](../../understanding/readable_specs/SPECS.md#metric-readme-glanceability)
- [metric-navigable-records](../../structure/intent_registry/SPECS.md#metric-navigable-records)
- [metric-staleness-precision](know_what_a_result_measures/SPECS.md#metric-staleness-precision)
- [metric-structure-quality-agreement](../../structure/structure_quality/SPECS.md#metric-structure-quality-agreement)
- [metric-solution-consideration](../../understanding/solution_consideration/SPECS.md#metric-solution-consideration)
- [metric-solution-relevance](../../understanding/solution_relevance/SPECS.md#metric-solution-relevance)
- [metric-spec-editability](../../understanding/specification_correction/SPECS.md#metric-spec-editability)
- [metric-remote-sync-fidelity](../../understanding/remote_copy_sync/SPECS.md#metric-remote-sync-fidelity)
- [metric-owner-representation](../metric_refinement/SPECS.md#metric-owner-representation)
- [metric-exploration-yield](../alternative_exploration/SPECS.md#metric-exploration-yield)
- [metric-case-discrimination](../measurement_harness/discriminating_cases/SPECS.md#metric-case-discrimination)

**Authoritative metric id**: [metric-decisions-backed-by-current-results](#metric-decisions-backed-by-current-results)

**Delegates to**:
- [measurement-harness](../measurement_harness/SPECS.md#measurement-harness) (Real measurement)
- [leaderboard](../leaderboard/SPECS.md#leaderboard) (Cascading comparison)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids, Parent ideal ids.

### measure-decisions-backed-by-current-results

<!-- esoi-base: name=272b8270 description=221db6cf purpose=fb7c4f69 approach=256dd452 measures_of_success=96f85d57 milestones=627dbffa limitations=9c3a580c application_question=679ae84d milestones_sentence=9b7443b7 -->

> No implementation is selected yet.

**Name**: Measurement worth

**Description**: Carries out metric-decisions-backed-by-current-results for when-metrics-are-run.

**Purpose**: Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-decisions-backed-by-current-results is recorded for every implementation of when-metrics-are-run.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-decisions-backed-by-current-results is carried out and its result recorded.

**Limitations**: Whether a measurement was worth its cost is known only afterwards, and only for those that were run; the worth of a declined measurement is an estimate. A case made for the metric has a right outcome by construction. Each occasion weighs the same, though one costly mistake can outweigh many small ones.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### when-metrics-are-run:on-a-decision

<!-- esoi-base: solution_id=a8083038 name=f5b5d185 description=9fef98bf advantages=08608bf8 disadvantages=e6b1b2c1 artifacts=a4ffa314 uses_solution_ids=40b1c9e1 -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

**Name**: When a decision depends on it

**Description**: A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.

**Advantages**: Because measurement follows decisions, resources go only where a result can change something, and work on an implementation is never held up by measuring what is about to change. Because a result that has been overtaken is still listed as overtaken, no result is mistaken for current between decisions.

**Disadvantages**: Someone must recognize that a decision is near, so a decline that no one suspects stays unseen until the next decision. Between decisions, the results on display may describe an earlier form of what is in use.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/interface.py::OnADecision](interface.py)
- $ esoi run --stale --plan | lists the results that no longer describe their implementation
- $ esoi run know_stale_results --impl live_checker | measures this implementation on its solution's metric

**Uses solution ids**:
- [know-what-a-result-measures](know_what_a_result_measures/SPECS.md#know-what-a-result-measures) (Result freshness)
- [public-evidence](public_evidence/SPECS.md#public-evidence) (Public evidence)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### when-metrics-are-run:on-drift

<!-- esoi-base: solution_id=a8083038 name=a47a7cfb description=224149ff advantages=9e3d5f0f disadvantages=2b4eaac7 -->

**Solution id**: [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

**Name**: When a sign of change appears

**Description**: A cheap and frequent observation watches for a sign that results may no longer hold, such as an announced change to something relied on or a shift in a quick sample, and the metric is run when the sign appears. Known improvements are made before the run, and the run stays within the limits and approvals set beforehand.

**Advantages**: Because the costly measurement waits for a sign, it runs close to the moment it matters, and seldom otherwise.

**Disadvantages**: The observation that watches must itself be built, kept and trusted, and a change it was not made to notice passes unseen.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-decisions-backed-by-current-results

<!-- esoi-base: record=6bd632df cascading_conditionals=9ff03423 expiration=dd5909de solution_ids=a8083038 measuring_solution_ids=7a6a4fbe command=cc609541 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=08965205 cascading_conditionals_pass=f726df39 cascading_conditionals_when=6c809deb -->

**Record**: The share of occasions decided rightly, over all occasions evaluated: an occasion is a moment when a metric could be run or a result relied on, and it is decided rightly when a measurement worth its cost is run, one not worth its cost is declined, and a result that no longer describes its implementation is reported before anything rests on it.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Cases made for the metric, each an occasion with a known right outcome, are decided at no cost: a measurement that cannot change a decision is declined, one that can is run within its limit, and a result that no longer describes its implementation, or is missing, is reported while a current one is not.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-occasion [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: On one real occasion when a costly metric could be run, the decision to run or decline is made, the measurement is then run regardless, and what it taught is weighed against what it cost.
  - **Pass**: The decision matches what the outcome shows was worthwhile.
  - **When**: After the cases pass, with approval of the spending.
- thirty-occasions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty real occasions across five or more diverse solutions are judged afterwards by what each measurement taught, or would have taught, against its cost, an AI acting as intent owner where no person is available, and the same occasions are decided by the best available baseline, measuring after every change.
  - **Pass**: All were decided rightly, and the value is above the baseline's.
  - **When**: After one occasion passes, as occasions arise in real use.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents review thirty measurements run and declined for their intents, with what each cost and taught, and indicate for each whether they would have decided the same.
  - **When**: After thirty occasions pass.

**Expiration**: Results expire when the policy of when metrics are run changes; a tier's result otherwise stands.

**Solution ids**:
- [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

**Measuring solution ids**:
- [measure-decisions-backed-by-current-results](#measure-decisions-backed-by-current-results) (Measurement worth)

**Command**: esoi run know_stale_results --impl live_checker

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-intent-owner-value-efficiency)

**Run policy ids**:
- [when-metrics-are-run](#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
