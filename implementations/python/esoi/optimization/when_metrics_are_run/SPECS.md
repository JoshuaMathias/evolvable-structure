# Specifications of when_metrics_are_run

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../SPECS.md#optimization)

## Problems

### prob-metrics-run-at-the-wrong-time

<!-- esoi-base: name=f6193f66 description=b561fa5f who_has_it=a8d4f4e1 significance=00c5157b impediment=ce9a25c1 constraints=38430c09 workarounds=dd347238 solution_ids=6df87243 ideal_ids=9ec1141a parent_problem_ids=aae851f8 -->

**Name:** Measurement at the wrong time

**Description:** A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.

**Who has it:** Intent owners, who bear the cost of measurement, and those who improve or choose implementations by its results.

**Significance:** On one extreme, resources go to measuring what is about to change or what no decision depends on, and improvement waits on measurement; on the other extreme, decisions rest on results that no longer describe what was decided between. Either way, the metric comes to be distrusted or left unused.

**Impediment:** What a measurement will teach is not known until it is run, its cost and its value fall to different people at different times, and an implementation can change faster than its results are renewed.

**Constraints:** Run a metric only where what may be learned is worth more than its cost. Place known improvements before measurement. Begin with what costs least, and let each result decide whether the next, more costly measurement is worthwhile. Leverage what was already measured, here or by others, before measuring again. Require a person's approval only where the cost or the stakes warrant it.

**Workarounds:** Measuring everything after every change, measuring only before a release, fixed schedules, and asking whoever remembers.

**Solution ids:**
- [when-metrics-are-run](#when-metrics-are-run) (Run metrics when they can change a decision)
- [public-evidence](public_evidence/SPECS.md#public-evidence) (Grade public evidence)

**Ideal ids:**
- [ideal-timely-affordable-evidence](#ideal-timely-affordable-evidence) (Worthwhile measurement)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-timely-affordable-evidence

<!-- esoi-base: name=d491742b principle=98b9a437 state_description=7e93590a hints_of_measurement=c2430031 problem_ids=f645e307 solution_ids=cddd7aa9 parent_ideal_ids=a7913531 -->

**Name:** Worthwhile measurement

**Principle:** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.

**State description:** I sit at the wheel with a shelf of drying bowls behind me and the great kiln cold in the yard. Firing it takes two days and a cord of wood. I turn a bowl over and its foot is too thick: I trim it now, and need no fire to tell me. I tap each rim and listen, and set aside the one that answers dull. A glaze I have not tried goes on a single small tile, into the little test kiln for an afternoon. It comes out pitted, so I change the glaze and fire that tile again, alone. Only when the shelf is full of pieces I can find no fault in do I lay the fire in the great kiln. I light it once. When I open the door, there is little left for it to surprise me with.

**Hints of measurement:** The share of measurements that changed a decision or an implementation rises, while the resources spent on measurement for each such change decline, and decisions made on results that no longer describe what was decided between decline toward none.

**Problem ids:**
- [prob-metrics-run-at-the-wrong-time](#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)

**Solution ids:**
- [when-metrics-are-run](#when-metrics-are-run) (Run metrics when they can change a decision)
- [public-evidence](public_evidence/SPECS.md#public-evidence) (Grade public evidence)
- [epistemology](../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/epistemology/SPECS.md#epistemology) (Settle what counts as evidence)
- [measurement-philosophy](../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy/SPECS.md#measurement-philosophy) (Set measure priorities from ideals)

**Parent ideal ids:**
- [ideal-review-by-metric](../../SPECS.md#ideal-review-by-metric) (Optimized human value)

## Solutions

### when-metrics-are-run

<!-- esoi-base: name=06cde165 approach=ff9507e4 purpose=2416773e description=fbf05e92 out_of_scope=65b31619 measures_of_success=47ad37f1 milestones=136d3202 limitations=3eb31c37 knowledge=c9718cbb tags=5c7bc81a parameters=c7cedab4 inputs=e2bcf4c0 outputs=eae4d183 effects=e929d05c usage_notes=1a250314 application_question=03aba4f7 problem_ids=f645e307 ideal_ids=9ec1141a metric_ids=67538bb8 interface_name=875dd501 implementations=19cea44a selected=0dac98b8 governs_metric_ids=8305b02d authoritative_metric_id=67538bb8 milestones_sentence=28a9c3b4 -->

> Chosen now: [When a Decision Depends on It](#when-metrics-are-runon-a-decision) (it is the one selected and it leads the metric, 27 of 27 cases).

**Name:** Run metrics when they can change a decision

**Approach:** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Purpose:** Spare the people who run metrics from paying for measurements that cannot change a decision, and from skipping the ones a decision needs.

**Description:** Measures only where what may be learned is worth more than the cost, so a measurement that cannot change a decision is declined: one whose outcome is already known, one of an implementation that cannot surpass a result already kept, or one that others have measured well enough. A single failure is improved and measured again by itself before the whole is measured. A measurement that spends money needs the approval its cost warrants. A run that adds cases and repeats checks after each round and stops as soon as the two best implementations are clearly different or the spend bound is reached, then says whether the selection is significant or only a best guess. A result that no longer describes what it measured is shown to whoever decides, and nothing is renewed on its account alone.

**Out of scope:** What a metric measures, and how.

**Measures of success:** The share of occasions on which measurement is run where it is worth its cost and declined where it is not, with runs stopped at the first check that settles the choice and costly runs approved first.

**Milestones:**
- case-made-metric [met=2026-12-14]
  - **Sentence:** Every case made for the metric, each an occasion with a known right outcome, is decided rightly at no cost.
- real-occasion-decision
  - **Sentence:** On one real occasion, the decision to run or decline a costly measurement matches what running it shows was worthwhile.
- across-real-occasions
  - **Sentence:** Across 30 real occasions in 5 diverse solutions, all are decided rightly, a greater share than with the best available baseline of measuring after every change.
- human-intent-owners
  - **Sentence:** Human intent owners of 5 intents would have decided the same on 30 measurements run and declined for them.
- gap-1-intervals-valid-at-every-look [met=2026-12-16]
  - **Sentence:** Two implementations that truly tie, tested over 60 checks of the running results, are falsely declared different in under 5 percent of seeded simulated runs, so a run may add cases, repeats and second readings until the two best separate or the spend bound is reached.

**Limitations:** Two implementations that truly tie never separate, so the run ends at the spend bound and the selection is reported as only a best guess. Where the metric declares a tie-break (a cost or time preference), that decides. Otherwise the selected implementation stays in place.

**Knowledge:**
- Measuring in samples of rising size and stopping once the answer is clear reaches the same decision with fewer observations than a sample fixed beforehand. *(theory; Wald, Sequential Analysis, 1947)* <!-- k-when-metrics-are-run-1 -->
- Repeating a measurement until it gives the wished-for answer manufactures a result, so the conditions of a measurement are set before it is run. *(evidence; Simmons, Nelson and Simonsohn, False-Positive Psychology, 2011)* <!-- k-when-metrics-are-run-2 -->
- An improvement is made at once after a single failure, and the failing case is measured again by itself before the whole is: improving an implementation comes before measuring it. *(assumption; Chosen by the author; principle 10 in the skill, the note on the iterative use of metrics)* <!-- k-when-metrics-are-run-3 -->
- Running a metric is often not useful long-term when the implementation is about to change, so a metric is run only where what is learned is worth more than its cost. *(assumption; Chosen by the author; principle 11 in the skill)* <!-- k-when-metrics-are-run-4 -->
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-when-metrics-are-run-5 -->
- Before spending more on a measurement, apply the tier strategy: run the cheapest evidence tier first and move up only when the cheaper one cannot settle the decision. *(lesson; person:the author, 2026-12-18 (said once))* <!-- k-when-metrics-are-run-6 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** tiers (What are the stages of the metric, from cheapest to most costly? (per metric)), expiry (What makes the metric's results expire? (per metric)), run_limit (What is the most one run of the metric may spend? (per metric)), spend_approver (Who approves spending on the metric? (per metric)), measurement_policy (Where is the written policy of when metrics are run? (project)), spend_bound (What is the most one run may spend? The run stops when it is reached (project, for sequential stopping)), interval_validity (Do results and the disagreement rate carry intervals valid at every look (an interval that keeps its 95 percent however often it is checked)? (project, for sequential stopping))

**Inputs:** current_state (The implementation and cases as they are now), kept_runs (The results and runs already kept), others_measurements (What others have measured), sequential_stopping_inputs (For sequential stopping, also the running results and, where a case is read twice, the running disagreement rate)

**Outputs:** may_proceed (Whether a proposed run may proceed), reason_declined (Why a proposed run is declined, given only when it is), stale_results (Which of the results already kept no longer describe their implementation), worth_renewing (Which of the stale results are worth renewing), continue (With sequential stopping, whether to continue the run), stop_reason (With sequential stopping, why the run stopped: the implementations separated, or the spend bound was reached), selection_confidence (With sequential stopping, whether the selection is significant or only a best guess)

**Effects:** declines_run (Declines a run before anything is spent, and stops a run that exceeds its limit), keeps_log (Keeps a log of every run, finished or not)

**Usage notes:** To list the results that no longer describe their implementation, run `esoi run --stale --plan`. To renew those a decision depends on, run `esoi run --stale --for-decision`. A run that may spend money needs an estimate of its cost, a small first sample, a limit on calls, and the approval the project's policy names.

**Application question:** How much may be spent on measuring before someone has to say yes, and who says it?

**Problem ids:**
- [prob-metrics-run-at-the-wrong-time](#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)

**Ideal ids:**
- [ideal-timely-affordable-evidence](#ideal-timely-affordable-evidence) (Worthwhile measurement)

**Metric ids:**
- [metric-decisions-backed-by-current-results](#metric-for-run-metrics-when-they-can-change-a-decision)

**Interface name:** WhenMetricsAreRun

**Implementations:**
- [on-a-decision](#when-metrics-are-runon-a-decision) (When a Decision Depends on It)
- [on-drift](#when-metrics-are-runon-drift) (When a Sign of Change Appears)

**Selected:** [on-a-decision](#when-metrics-are-runon-a-decision) (When a Decision Depends on It)

**Governs metric ids:**
- [metric-esoi-behaviour-adherence](../../understanding/esoi_for_ai/SPECS.md#metric-for-apply-esoi-in-ai-behaviour)
- [metric-esoi-judge-agreement](../../understanding/esoi_for_ai/esoi_behaviour_judge/SPECS.md#metric-for-judge-esoi-behaviour)
- [metric-local-index-lookup](../../understanding/local_application_index/SPECS.md#metric-for-orient-to-where-intents-are-specified)
- [metric-trace-completeness](../../structure/ownership_map/SPECS.md#metric-for-map-parts-to-purposes)
- [metric-template-agreement](../../structure/intent_registry/template_sync/SPECS.md#metric-for-follow-the-specification-template)
- [metric-provenance-completeness](../measurement_harness/SPECS.md#metric-for-measure-implementations-on-real-cases)
- [metric-ranking-correctness](../leaderboard/SPECS.md#metric-for-compare-implementations-by-metric)
- [metric-violation-detection](../../structure/structure_check/SPECS.md#metric-for-check-the-structure-rules-violation-detection)
- [metric-review-coverage](../../understanding/review_tracker/SPECS.md#metric-for-review-intents-with-their-results)
- [metric-consumer-soundness](../../runtime/consumer_check/SPECS.md#metric-for-verify-dependent-systems)
- [metric-decisions-backed-by-current-results](#metric-for-run-metrics-when-they-can-change-a-decision)
- [metric-skill-copy-agreement](../../structure/skill_distribution/SPECS.md#metric-for-distribute-guidance)
- [metric-spec-completeness](../../structure/intent_registry/SPECS.md#metric-for-hold-intent-specifications-spec-completeness)
- [metric-resolution-correctness](../../runtime/implementation_selection/SPECS.md#metric-for-select-implementations-by-context-resolution-correctness)
- [metric-declaration-sync](../../structure/intent_registry/specify_from_code/SPECS.md#metric-for-derive-facts-from-what-is-built)
- [metric-readme-fidelity](../../understanding/readable_specs/SPECS.md#metric-for-display-specifications-readably-readme-fidelity)
- [metric-promotion-correctness](../promote_the_winner/SPECS.md#metric-for-promote-the-best-implementation)
- [metric-check-dependability](../../structure/structure_check/SPECS.md#metric-for-check-the-structure-rules-check-dependability)
- [metric-assemble-by-name](../../runtime/assemble_by_name/SPECS.md#metric-for-assemble-systems-by-interface)
- [metric-keep-metric-record](../keep_metric_record/SPECS.md#metric-for-work-toward-the-next-milestone)
- [metric-spec-search](../../understanding/spec_search/SPECS.md#metric-for-search-specifications)
- [metric-public-evidence](public_evidence/SPECS.md#metric-for-grade-public-evidence)
- [metric-readme-glanceability](../../understanding/readable_specs/SPECS.md#metric-for-display-specifications-readably-readme-glanceability)
- [metric-navigable-records](../../structure/intent_registry/SPECS.md#metric-for-hold-intent-specifications-navigable-records)
- [metric-staleness-precision](know_what_a_result_measures/SPECS.md#metric-for-check-result-freshness)
- [metric-structure-quality-agreement](../../structure/structure_quality/SPECS.md#metric-for-assess-how-a-structure-divides-work)
- [metric-solution-consideration](../../understanding/solution_consideration/SPECS.md#metric-for-consider-existing-solutions)
- [metric-solution-relevance](../../understanding/solution_relevance/SPECS.md#metric-for-identify-relevant-solutions)
- [metric-spec-editability](../../understanding/specification_correction/SPECS.md#metric-for-correct-specifications-in-place)
- [metric-remote-sync-fidelity](../../understanding/remote_copy_sync/SPECS.md#metric-for-sync-remote-copies)
- [metric-owner-representation](../provide_measuring_solutions/measuring/metric_refinement/SPECS.md#metric-for-refine-metrics-toward-owner-value)
- [metric-exploration-yield](../alternative_exploration/SPECS.md#metric-for-explore-alternatives)
- [metric-case-discrimination](../measurement_harness/discriminating_cases/SPECS.md#metric-for-test-metrics-with-known-worse-implementations)
- [metric-weighing](../measurement_harness/weighing/SPECS.md#metric-for-weigh-metric-parts)
- [metric-epistemology](../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/epistemology/SPECS.md#metric-for-settle-what-counts-as-evidence)
- [metric-measurement-philosophy](../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy/SPECS.md#metric-for-set-measure-priorities-from-ideals)
- [metric-find-applicable-solution](../../understanding/find_applicable_solution/SPECS.md#metric-for-find-an-applicable-solution)
- [metric-learn-esoi](../../ui/the_steps/learn_esoi/SPECS.md#metric-for-learn-esoi)
- [metric-define-intent](../../ui/the_steps/define_the_intent/SPECS.md#metric-for-define-the-intent)
- [metric-specification-set](../../understanding/specification_writing/SPECS.md#metric-for-write-specifications-specification-set)
- [metric-brainstorm-specifications](../../understanding/brainstorm_specifications/SPECS.md#metric-for-brainstorm-specifications)
- [metric-apply-solution](../../understanding/apply_solution/SPECS.md#metric-for-apply-a-solution-to-an-intent)
- [metric-write-implementations](../../ui/the_steps/write_the_implementations/SPECS.md#metric-for-write-the-implementations)
- [metric-ground-problems-in-context](../../understanding/problem_context/SPECS.md#metric-for-ground-problems-in-context)
- [metric-structure-fit](../provide_measuring_solutions/measuring/structure_fit/SPECS.md#metric-for-measure-structure-fit)
- [metric-screen-quality](../provide_measuring_solutions/measuring/screen_quality/SPECS.md#metric-for-measure-screen-quality)
- [metric-change-quality](../provide_measuring_solutions/measuring/change_quality/SPECS.md#metric-for-measure-change-quality)
- [metric-cost-of-running](../../runtime/implementation_selection/SPECS.md#metric-for-select-implementations-by-context-cost-of-running)
- [metric-risk-tags-found](../../understanding/risk_tags/SPECS.md#metric-for-find-the-risk-tags)
- [metric-risk-tags-applied](../../understanding/risk_tags/SPECS.md#metric-for-apply-the-risk-tags)
- [metric-share-a-session](../../ui/share_a_session/SPECS.md#metric-for-share-a-session)
- [metric-measure-by-perspective](../provide_measuring_solutions/measuring/SPECS.md#metric-for-measure-from-a-perspective)

**Authoritative metric id:** [metric-decisions-backed-by-current-results](#metric-for-run-metrics-when-they-can-change-a-decision)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Specializes:** text` to fill one): Specializes, Parent problem ids, Parent ideal ids.

### skip-a-tier

<!-- esoi-base: name=38c214aa purpose=6a99673f description=0a0009d2 parameters=8284dfbb application_question=c3510774 specializes=a8083038 -->

> Chosen now: [When a Decision Depends on It](#when-metrics-are-runon-a-decision) (inherited from when-metrics-are-run until this solution selects its own).

> Inherited, and not written here: approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run.

**Name:** Run a tier before the one below has passed

**Approach:**

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Description:** A guard declines the run; whoever wants it anyway answers this solution's question, and the answer is kept with the result.

**Measures of success:**

**Milestones:**

**Parameters:** answer (why this run is made although the guard declines it)

**Application question:** What will this tier show that passing the tier below would not, and why can it not wait until that one has passed?

**Specializes:** when-metrics-are-run

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### run-past-the-ceiling

<!-- esoi-base: name=79c641f7 purpose=6a99673f description=0a0009d2 parameters=8284dfbb application_question=00dc9d4b specializes=a8083038 -->

> Chosen now: [When a Decision Depends on It](#when-metrics-are-runon-a-decision) (inherited from when-metrics-are-run until this solution selects its own).

> Inherited, and not written here: approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run.

**Name:** Run an arm that cannot do better than one already kept

**Approach:**

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Description:** A guard declines the run; whoever wants it anyway answers this solution's question, and the answer is kept with the result.

**Measures of success:**

**Milestones:**

**Parameters:** answer (why this run is made although the guard declines it)

**Application question:** A result already kept cannot be beaten here. What decision could this run still change?

**Specializes:** when-metrics-are-run

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### run-despite-a-public-result

<!-- esoi-base: name=11f1b3d0 purpose=6a99673f description=0a0009d2 parameters=8284dfbb application_question=267d7e7a specializes=a8083038 -->

> Chosen now: [When a Decision Depends on It](#when-metrics-are-runon-a-decision) (inherited from when-metrics-are-run until this solution selects its own).

> Inherited, and not written here: approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run.

**Name:** Run although a public result exists

**Approach:**

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Description:** A guard declines the run; whoever wants it anyway answers this solution's question, and the answer is kept with the result.

**Measures of success:**

**Milestones:**

**Parameters:** answer (why this run is made although the guard declines it)

**Application question:** Others have already measured this. What differs here that makes their result not answer it?

**Specializes:** when-metrics-are-run

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### run-past-unsolved-failures

<!-- esoi-base: name=48f8d634 purpose=6a99673f description=0a0009d2 parameters=8284dfbb application_question=19edddb2 specializes=a8083038 -->

> Chosen now: [When a Decision Depends on It](#when-metrics-are-runon-a-decision) (inherited from when-metrics-are-run until this solution selects its own).

> Inherited, and not written here: approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run.

**Name:** Run the whole set while failed cases are unsolved

**Approach:**

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Description:** A guard declines the run; whoever wants it anyway answers this solution's question, and the answer is kept with the result.

**Measures of success:**

**Milestones:**

**Parameters:** answer (why this run is made although the guard declines it)

**Application question:** Has each failed case been run alone since its last fix? What would the whole set tell you that those runs would not?

**Specializes:** when-metrics-are-run

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

### repeat-settled-cases

<!-- esoi-base: name=09831226 purpose=6a99673f description=0a0009d2 parameters=8284dfbb application_question=7e8878cc specializes=a8083038 -->

> Chosen now: [When a Decision Depends on It](#when-metrics-are-runon-a-decision) (inherited from when-metrics-are-run until this solution selects its own).

> Inherited, and not written here: approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run.

**Name:** Pay to repeat cases already settled

**Approach:**

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Description:** A guard declines the run; whoever wants it anyway answers this solution's question, and the answer is kept with the result.

**Measures of success:**

**Milestones:**

**Parameters:** answer (why this run is made although the guard declines it)

**Application question:** These cases are settled on this version. What makes you doubt the results kept, and would a few of them show it?

**Specializes:** when-metrics-are-run

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Limitations, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### when-metrics-are-run:on-a-decision

<!-- esoi-base: name=73f56a6c description=9fef98bf advantages=08608bf8 disadvantages=e6b1b2c1 artifacts=a4ffa314 solution_id=a8083038 uses_solution_ids=16cccbd6 -->

**Name:** When a Decision Depends on It

**Description:** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.

**Advantages:** Because measurement follows decisions, resources go only where a result can change something, and work on an implementation is never held up by measuring what is about to change. Because a result that has been overtaken is still listed as overtaken, no result is mistaken for current between decisions.

**Disadvantages:** Someone must recognize that a decision is near, so a decline that no one suspects stays unseen until the next decision. Between decisions, the results on display may describe an earlier form of what is in use.

**Artifacts:**
- [implementations/python/esoi/optimization/when_metrics_are_run/interface.py::OnADecision](interface.py)
- $ esoi run --stale --plan | lists the results that no longer describe their implementation
- $ esoi run know_stale_results --impl live_checker | measures this implementation on its solution's metric

**Solution id:** [when-metrics-are-run](#when-metrics-are-run) (Run metrics when they can change a decision)

**Uses solution ids:**
- [know-what-a-result-measures](know_what_a_result_measures/SPECS.md#know-what-a-result-measures) (Check result freshness)
- [public-evidence](public_evidence/SPECS.md#public-evidence) (Grade public evidence)
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### when-metrics-are-run:on-drift

<!-- esoi-base: name=81cb46d3 description=224149ff advantages=9e3d5f0f disadvantages=2b4eaac7 solution_id=a8083038 -->

**Name:** When a Sign of Change Appears

**Description:** A cheap and frequent observation watches for a sign that results may no longer hold, such as an announced change to something relied on or a shift in a quick sample, and the metric is run when the sign appears. Known improvements are made before the run, and the run stays within the limits and approvals set beforehand.

**Advantages:** Because the costly measurement waits for a sign, it runs close to the moment it matters, and seldom otherwise.

**Disadvantages:** The observation that watches must itself be built, kept and trusted, and a change it was not made to notice passes unseen.

**Solution id:** [when-metrics-are-run](#when-metrics-are-run) (Run metrics when they can change a decision)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Run metrics when they can change a decision

<!-- esoi-base: purpose=6bd632df cascading_conditionals=9ff03423 formula=0099c5fa expiration=dd5909de solution_ids=a8083038 measuring_solution_ids=554efb0d parameters=450ba192 command=cc609541 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=08965205 cascading_conditionals_pass=f726df39 cascading_conditionals_when=6c809deb -->

**Metric id:** metric-decisions-backed-by-current-results · **Measures:** [when-metrics-are-run](#when-metrics-are-run)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of occasions decided rightly, over all occasions evaluated: an occasion is a moment when a metric could be run or a result relied on, and it is decided rightly when a measurement worth its cost is run, one not worth its cost is declined, and a result that no longer describes its implementation is reported before anything rests on it.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Cases made for the metric, each an occasion with a known right outcome, are decided at no cost: a measurement that cannot change a decision is declined, one that can is run within its limit, and a result that no longer describes its implementation, or is missing, is reported while a current one is not.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and each time the implementation changes.
- one-occasion [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** On one real occasion when a costly metric could be run, the decision to run or decline is made, the measurement is then run regardless, and what it taught is weighed against what it cost.
  - **Pass:** The decision matches what the outcome shows was worthwhile.
  - **When:** After the cases pass, with approval of the spending.
- thirty-occasions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty real occasions across five or more diverse solutions are judged afterwards by what each measurement taught, or would have taught, against its cost, an AI acting as intent owner where no person is available, and the same occasions are decided by the best available baseline, measuring after every change.
  - **Pass:** All were decided rightly, and the value is above the baseline's.
  - **When:** After one occasion passes, as occasions arise in real use.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Human intent owners of five or more intents review thirty measurements run and declined for their intents, with what each cost and taught, and indicate for each whether they would have decided the same.
  - **When:** After thirty occasions pass.

**Expiration:** Results expire when the policy of when metrics are run changes; a tier's result otherwise stands.

**Solution ids:**
- [when-metrics-are-run](#when-metrics-are-run) (Run metrics when they can change a decision)

**Measuring solution ids:**
- [measurement-harness](../measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../measurement_harness/SPECS.md#measurement-harness))
  - **Question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?
  - **Answer:** Cases: occasions when a metric could be run or a result relied on, each with the decision that is right for it. Pass rule: an occasion passes when a measurement worth its cost is run, one not worth its cost is declined, and a result that no longer describes its implementation is reported before anything rests on it. Ensures: Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between. Limits: Whether a measurement was worth its cost is known only afterwards, and only for those that were run; the worth of a declined measurement is an estimate. A case made for the metric has a right outcome by construction. Each occasion weighs the same, though one costly mistake can outweigh many small ones.

**Command:** esoi run know_stale_results --impl live_checker

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-for-optimize-intent)

**Run policy ids:**
- [when-metrics-are-run](#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
