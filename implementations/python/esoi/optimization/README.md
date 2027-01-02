# Pragmatic Optimization

**Vision statement:** The best known implementation of every solution is selected automatically by a metric, and the best metric is selected according to root philosophy.

Breadcrumb: [Top](../../../../esoi/README.md) > Pragmatic Optimization

This sub-intent is an implementation of the solution `optimize-intent` of its parent intent [`esoi`](../../../../esoi/README.md).

**Opportunities:** Because the same tools serve any system, what one system learns could serve every other: a metric refined by one intent owner, or an alternative measured in one project, could become the starting point wherever a like solution appears. Optimization could also reach beyond software to anything a metric can represent, such as a way of teaching or what an organization offers.

**Description [human]:** An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked.

**Advantages [human]:** The library tools enable use of the same tools by any system and intent. Because it's an open-source repository, many people can contribute and benefit. The automation tools and associated documentation make it efficient for AI to continuously iterate on a human intent, while ensuring ESOI is appropriately applied. The automated display of ESOI specifications and tracking of human corrections facilitates human intervention.

**Disadvantages [human]:** It pursues whatever the metric says, so a metric that misrepresents the owner is optimized just as faithfully. Its automation reaches only what a program can run; elsewhere a person applies the documentation by hand. A project must adopt the library's conventions and specification layout before it benefits.

**Artifacts [human]:** [implementations/python/esoi/optimization/flow.py::OptimizationFlow](flow.py) | the entry that calls each tool in turn; [implementations/python/esoi/optimization/](.) | the tools themselves, one folder per solution; $ esoi run | measures one implementation on a solution's cases; $ esoi leaderboard | ranks the implementations of each solution; $ esoi cascade | shows a metric's tiers and what to run next; $ esoi select | shows or switches the implementation in use; [docs/how-to/](../../../../docs/how-to) | how each tool is applied; `esoi.run("optimize-intent", ".")` | the call from code that returns the report of each tool

## How the solutions fit together

These solutions make improvement by metric continuous. Provide measuring solutions gives every metric a measuring solution to apply with its own parameters, held in one hierarchy apart from the intents of the solutions they measure. In that hierarchy, Refine metrics toward owner value holds each metric to its intent owner's judgement, and has Compare implementations by metric compare alternative forms of a metric by the owner's ratings. Explore alternatives widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Test metrics with known-worse implementations supplies deliberately worse implementations, which shows whether a metric rates a worse implementation lower. Replay real use measures an implementation on what people really asked, so a metric is judged on real use. Weigh metric parts folds accuracy, cost and time into one number, with weights from Set measure priorities from ideals, which records why and refuses to decide when its evidence decides nothing. Measure implementations on real cases measures every implementation as it is truly used, keeps each result with what produced it, and settles a case a script can decide with a scripted check before it spends a model call. Run metrics when they can change a decision weighs what a run costs against what it could change. It learns which results still describe what they measured from Check result freshness, and turns for what others have already measured to Grade public evidence. Grade public evidence grades what others report and sets each grade beside the standings that Compare implementations by metric holds. Compare implementations by metric reads each solution, its implementations and its metric from Hold intent specifications, and determines the best implementation tier by tier, stating how certain its lead is. It holds a part to the whole it serves by consulting Confirm against the parent metric. Promote the best implementation makes the implementation that Compare implementations by metric determines best its solution's selection, acting only on a lead stated certain and only on results produced on the same cases. Select implementations by context then serves that selection to all who depend on the solution. Work toward the next milestone finds the solution a request serves through Search specifications, directs the work to that solution's next priority, and shows what the work changed in the metric. It reads the metric's latest result from Compare implementations by metric. It trusts that result only when Check result freshness judges it current. It otherwise makes an offline run, within the limits that Run metrics when they can change a decision sets for it. Plan toward a milestone in periods turns each milestone into goals for shorter periods, so Work toward the next milestone knows what is next down to the day. Choose the highest leverage step names the one thing in a period that would change the most, rated by Measure leverage, and Keep next dates true moves a date that no longer says what comes next. Understand next focus orders from the highest containing solution down, and Know which scope applies now says which part the present moment belongs to.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Pragmatic Optimization connect
    accDescr: 15 solutions and 19 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Work toward the next milestone<br/>(keep-metric-record)"]
    s1["Compare implementations by metric<br/>(leaderboard)"]
    s2["Measure implementations on real cases<br/>(measurement-harness)"]
    s3["Promote the best implementation<br/>(promote-the-winner)"]
    s4["Run metrics when they can change a decision<br/>(when-metrics-are-run)"]
    s5["Confirm against the parent metric<br/>(parent-confirmation)"]
    s6["Test metrics with known-worse implementations<br/>(discriminating-cases)"]
    s7["Check answers against labels<br/>(labelled-answer-check)"]
    s8["Prefer outputs pairwise<br/>(pairwise-preference)"]
    s9["Replay real use<br/>(real-use-replay)"]
    s10["Check returned sets against references<br/>(reference-set-check)"]
    s11["Meter case resources<br/>(resource-metering)"]
    s12["Check promises with scripts<br/>(scripted-check)"]
    s13["Check result freshness<br/>(know-what-a-result-measures)"]
    s14["Grade public evidence<br/>(public-evidence)"]
    s1 -->|"standings"| s0
    s1 -->|"standings"| s2
    s1 -->|"standings"| s3
    s1 -->|"standings"| s14
    s2 -->|"result, case_outcomes, passed_share, passed_range, balanced_score, held_out_passed_share, kind_shares, repeat_agreement, gate_failures"| s0
    s2 -->|"result, case_outcomes, passed_share, passed_range, balanced_score, held_out_passed_share, kind_shares, repeat_agreement, gate_failures"| s3
    s4 -->|"may_proceed, reason_declined, stale_results, worth_renewing, continue, stop_reason, selection_confidence"| s0
    s4 -->|"may_proceed, reason_declined, stale_results, worth_renewing, continue, stop_reason, selection_confidence"| s2
    s5 -->|"parent_result, parent_passed_share, confirmed, confirmed_reason, rank_agreement"| s1
    s6 -->|"rated_lower"| s2
    s7 -->|"case_answers, accepted_share, confusions"| s2
    s8 -->|"case_preferences, win_share, order_agreement"| s2
    s9 -->|"verdicts, tag_agreement, model_agreement_with_a_person"| s2
    s10 -->|"case_verdicts, passed_share, missed_items, forbidden_items_returned, share_of_needed_items_returned, share_of_returned_items_that_were_needed, lists_agreement"| s2
    s11 -->|"seconds, model_calls, money, time_kept, cost_kept, within_bounds_share, cases_over_a_bound, unstable_cases"| s2
    s12 -->|"script_results, passed_share, clause_coverage, unscripted_clauses, regressions, disagreeing_scripts"| s2
    s13 -->|"result_status, change_reason, irrelevant_changes"| s0
    s13 -->|"result_status, change_reason, irrelevant_changes"| s4
    s14 -->|"grade, concerns, settling_measurement, admitted_results, source_weight"| s4
```

The same in words:

- Compare implementations by metric gives standings to Work toward the next milestone
- Compare implementations by metric gives standings to Measure implementations on real cases
- Compare implementations by metric gives standings to Promote the best implementation
- Compare implementations by metric gives standings to Grade public evidence
- Measure implementations on real cases gives result, case outcomes, passed share, passed range, balanced score, held out passed share, kind shares, repeat agreement, gate failures to Work toward the next milestone
- Measure implementations on real cases gives result, case outcomes, passed share, passed range, balanced score, held out passed share, kind shares, repeat agreement, gate failures to Promote the best implementation
- Run metrics when they can change a decision gives may proceed, reason declined, stale results, worth renewing, continue, stop reason, selection confidence to Work toward the next milestone
- Run metrics when they can change a decision gives may proceed, reason declined, stale results, worth renewing, continue, stop reason, selection confidence to Measure implementations on real cases
- Confirm against the parent metric gives parent result, parent passed share, confirmed, confirmed reason, rank agreement to Compare implementations by metric
- Test metrics with known-worse implementations gives rated lower to Measure implementations on real cases
- Check answers against labels gives case answers, accepted share, confusions to Measure implementations on real cases
- Prefer outputs pairwise gives case preferences, win share, order agreement to Measure implementations on real cases
- Replay real use gives verdicts, tag agreement, model agreement with a person to Measure implementations on real cases
- Check returned sets against references gives case verdicts, passed share, missed items, forbidden items returned, share of needed items returned, share of returned items that were needed, lists agreement to Measure implementations on real cases
- Meter case resources gives seconds, model calls, money, time kept, cost kept, within bounds share, cases over a bound, unstable cases to Measure implementations on real cases
- Check promises with scripts gives script results, passed share, clause coverage, unscripted clauses, regressions, disagreeing scripts to Measure implementations on real cases
- Check result freshness gives result status, change reason, irrelevant changes to Work toward the next milestone
- Check result freshness gives result status, change reason, irrelevant changes to Run metrics when they can change a decision
- Grade public evidence gives grade, concerns, settling measurement, admitted results, source weight to Run metrics when they can change a decision

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
alternative_ideas = alternative_exploration(solution_specification, implementations, known_results, perspectives=perspectives, stopping_gain=stopping_gain, specification_type=specification_type)
before_work, after_work = keep_metric_record(work_request, intent_specification, kept_results, metric_reading_means=metric_reading_means, reading_time_limit=reading_time_limit)
next_focus, candidates, priority = understand_next_focus(recipient, intent, current_focus, situation, scope=scope)
scope = know_scope_for_now(blocks=blocks, now=now, actor=actor)
standings = leaderboard(kept_results, metric_tiers, idea_ratings, project_lead_requirement=project_lead_requirement, caller_sufficient_tier=caller_sufficient_tier)
result, case_outcomes, passed_share, passed_range, balanced_score, held_out_passed_share, kind_shares, repeat_agreement, gate_failures = measurement_harness(cases, scorer, implementation, services, cases=cases, pass_rule=pass_rule, gates=gates, held_out_cases=held_out_cases, repeats=repeats, spend_limit=spend_limit, weights=weights, cost_budget=cost_budget, time_budget=time_budget, implementation=implementation, perspective=perspective, holder=holder)
goals = plan_toward_a_milestone_in_periods(milestone, readings, periods=periods, division=division)
chosen, by, others = choose_highest_leverage(candidates, context, period)
moves = keep_next_dates_true(items=items, context=context, today=today)
focus, perspectives, branches, parts, unsettled = settle_what_is_next_in_a_period(...)
promotion_outcome = promote_the_winner(determination, kept_results, specification, solution=solution, apply_mode=apply_mode, promotion_setting=promotion_setting)
measuring_solution, parameters = provide_measuring_solutions(measured_solution, metric=metric)
may_proceed, reason_declined, stale_results, worth_renewing, continue, stop_reason, selection_confidence = when_metrics_are_run(current_state, kept_runs, others_measurements, sequential_stopping_inputs, tiers=tiers, expiry=expiry, run_limit=run_limit, spend_approver=spend_approver, measurement_policy=measurement_policy, spend_bound=spend_bound, interval_validity=interval_validity)
may_proceed, reason_declined, stale_results, worth_renewing, continue, stop_reason, selection_confidence = skip_a_tier(current_state, kept_runs, others_measurements, sequential_stopping_inputs, answer=answer)
may_proceed, reason_declined, stale_results, worth_renewing, continue, stop_reason, selection_confidence = run_past_the_ceiling(current_state, kept_runs, others_measurements, sequential_stopping_inputs, answer=answer)
may_proceed, reason_declined, stale_results, worth_renewing, continue, stop_reason, selection_confidence = run_despite_a_public_result(current_state, kept_runs, others_measurements, sequential_stopping_inputs, answer=answer)
may_proceed, reason_declined, stale_results, worth_renewing, continue, stop_reason, selection_confidence = run_past_unsolved_failures(current_state, kept_runs, others_measurements, sequential_stopping_inputs, answer=answer)
may_proceed, reason_declined, stale_results, worth_renewing, continue, stop_reason, selection_confidence = repeat_settled_cases(current_state, kept_runs, others_measurements, sequential_stopping_inputs, answer=answer)
parent_result, parent_passed_share, confirmed, confirmed_reason, rank_agreement = parent_confirmation(part_results, parent_results, parent_metric=parent_metric, setting=setting, leaders=leaders, extra_leaders=extra_leaders)
rated_lower = discriminating_cases(metric_cases, worse_implementations, likely_faults=likely_faults, perspective=perspective, holder=holder)
case_answers, accepted_share, confusions = labelled_answer_check(implementation, labelled_cases=labelled_cases, accepted_answers=accepted_answers, parts=parts, part_assignment=part_assignment, seed=seed)
case_preferences, win_share, order_agreement = pairwise_preference(cases, outputs, criterion=criterion, cases=cases, reader=reader, repeat_sample=repeat_sample)
verdicts, tag_agreement, model_agreement_with_a_person = real_use_replay(implementation, requests, tags, request_store=request_store, tags=tags, tag_check=tag_check, request_state=request_state, reader=reader)
case_verdicts, passed_share, missed_items, forbidden_items_returned, share_of_needed_items_returned, share_of_returned_items_that_were_needed, lists_agreement = reference_set_check(returned_set, needed_items=needed_items, forbidden_items=forbidden_items, second_listing=second_listing, cap=cap)
seconds, model_calls, money, time_kept, cost_kept, within_bounds_share, cases_over_a_bound, unstable_cases = resource_metering(cases, provider_report, time_bound=time_bound, cost_bound=cost_bound, prices=prices)
script_results, passed_share, clause_coverage, unscripted_clauses, regressions, disagreeing_scripts = scripted_check(subject, promises=promises, scripts=scripts, situation_shares=situation_shares, regression_rerun=regression_rerun, held_out_scripts=held_out_scripts, repeats=repeats)
level_meanings, weights, pass_bar, normalization, reason, refusal = weighing_metric_parts(solution, outputs_used, scale, areas, priorities, evidence, method=method, values=values)
result_status, change_reason, irrelevant_changes = know_what_a_result_measures(kept_result, production_point, changes_since, implementation_uses, change_rule=change_rule)
grade, concerns, settling_measurement, admitted_results, source_weight = public_evidence(reported_results, judging_date=judging_date, outside_sources=outside_sources, comparison_cases=comparison_cases, source_record=source_record)
```

## Problems and ideals

**Problems**

- **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- **[Simulation compared as real](SPECS.md#prob-simulated-arm-false-loss):** A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.
- **[One measurement decides](SPECS.md#prob-one-run-decides-a-ranking):** A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
- **[Selection follows any lead](SPECS.md#prob-any-lead-replaces-the-selected-arm):** The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
- **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **[Unaccounted improvement](SPECS.md#prob-improvement-unaccounted):** Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- **[Next step unknown](SPECS.md#prob-next-step-unknown):** Whoever should act next, a person or an AI, cannot tell which solution interface to use or which measurement to make toward a milestone, so progress waits for someone to decide it.
- **[Narrow exploration](alternative_exploration/SPECS.md#prob-alternatives-unconsidered):** The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.
- **[What is next ignores the time](keep_metric_record/SPECS.md#prob-next-ignores-the-time):** What is named as next does not fit the time it is asked in, because the person's schedule is not read.
- **[Measurement of a copy](measurement_harness/SPECS.md#prob-evaluation-detached-from-shipped-code):** What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.
- and 6 more: all 16 are in [plan_in_periods/SPECS.md](plan_in_periods/SPECS.md#problems)

**Ideals**

- **[Realized improvement](SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **[Humble selection](SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
- **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **[Worthwhile measurement](when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- **[Current evidence](when_metrics_are_run/know_what_a_result_measures/SPECS.md#ideal-stale-only-when-measured-changed):** A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.

## Solutions

### [Explore alternatives](alternative_exploration/README.md) ([`alternative-exploration`](alternative_exploration/SPECS.md#alternative-exploration))

**Purpose:** Widen the alternatives compared for a solution beyond what its contributors already know.

**Approach:** Seek alternatives systematically across diverse perspectives, specify each as an idea to be rated before it is built, and continue only while another alternative is likely to gain more than delaying the decision costs.

**Application question:** Whose points of view do you want ideas from?

**Out of scope:** Exploration for its own sake: an alternative that could not serve the solution's purpose is not sought, however novel, and neither is a further alternative once deciding is worth more than seeking.

- **Problems:**
  - **[Narrow exploration](alternative_exploration/SPECS.md#prob-alternatives-unconsidered):** The alternatives compared for a solution are those its contributors already know, so a better way that lies in another field, perspective or method goes unproposed.
  - **[Best alternative unknown](../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- **Ideals:**
  - **[Humble selection](SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
- **Uses:** [Evolve a way of working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Write the implementations](../ui/the_steps/write_the_implementations/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi admit SOLUTION NAME --why TEXT`
- **Selected implementation:** **[Perspectives Taken in Turn](alternative_exploration/SPECS.md#alternative-explorationperspectives-in-turn):** A set of perspectives chosen for their difference (other fields that solve a like problem, other methods, those who depend on the solution, those who would choose differently) is taken up one at a time, and from each an alternative is proposed and specified as an idea.
- **Latest result:** not measured yet
- **Metric:** **[Measure exploration yield](alternative_exploration/SPECS.md#metric-for-explore-alternatives):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
  - **Formula:** [(measure-exploration-yield, 1)]
  - **Measured by:**
    - **[Measure exploration yield](provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

### [Work toward the next milestone](keep_metric_record/README.md) ([`keep-metric-record`](keep_metric_record/SPECS.md#keep-metric-record))

**Purpose:** Direct each piece of work to its solution's next priority, and show what it changed.

**Approach:** Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports.

**Out of scope:** The work itself, and the judgement of whether it was good; this solution gives direction and keeps what the metric showed. It's also not a new measurement of the implementation: a reading takes what can be known at once, and a metric that is costly to run stays unread until running it is worthwhile.

- **Problems:**
  - **[Unaccounted improvement](SPECS.md#prob-improvement-unaccounted):** Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Realized improvement](SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Search specifications](../understanding/spec_search/README.md), [Compare implementations by metric](leaderboard/README.md), [Check result freshness](when_metrics_are_run/know_what_a_result_measures/README.md), [Measure implementations on real cases](measurement_harness/README.md), [Run metrics when they can change a decision](when_metrics_are_run/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi.run("keep-metric-record", '.')`
- **Selected implementation:** **[Readings Taken by a Program](keep_metric_record/SPECS.md#keep-metric-recordlibrary-modules):** A program reads the metric before and after each piece of work and calls no model. Before the work, it finds in the intent specification the solution the request serves and that solution's next milestone, and reads the solution's metric from its latest current result or from an offline run within a time limit. After the work, it reads the metric again, writes both readings to a ledger of its own, and sets them beside what the worker reported. The source of the specification, the means of reading and the ledger are each given to it, so each can be replaced alone.
- **Latest result:** `live_record`, 100% (67 of 67 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](keep_metric_record/SPECS.md#metric-for-work-toward-the-next-milestone):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: pieces of work, each with the solution and next priority it belongs to and the value its metric truly had before and after. Pass rule: a piece of work passes when it was given the right solution and next priority and the readings kept before and after it are the values the metric truly had. Ensures: Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work. Limits: It sees whether the right metric was read rightly, not whether the work was worth doing. A metric too costly to read at once leaves a piece of work with one reading or none, which counts against the share although nothing went wrong. A difference between two readings may have a cause other than the work.

### [Understand next focus](keep_metric_record/README.md) ([`understand-next-focus`](keep_metric_record/SPECS.md#understand-next-focus))

**Purpose:** Direct present attention where it's most useful.

**Approach:** Find everything that could be applied now for the recipient's intents, put first what the next priority needs, then what comes earlier in applying ESOI, then what is least certain, and return each as a solution interface to apply.

**Out of scope:** Doing the focus (the recipient does it, through the solution returned); the entry for a person with no intent (start-where-owner-is).

- **Problems:**
  - **[Next step unknown](SPECS.md#prob-next-step-unknown):** Whoever should act next, a person or an AI, cannot tell which solution interface to use or which measurement to make toward a milestone, so progress waits for someone to decide it.
  - **[Progress waits on people](../SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
  - **[Missing root structure](../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Lasting progress](../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
  - **[Rooted intention](../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Review the impact of a change](../structure/intent_registry/review_the_impact_of_a_change/README.md), [Interpret a request](../structure/intent_registry/interpret_a_request/README.md), [Import existing material](../structure/intent_registry/import_existing_material/README.md), [Hold intent specifications](../structure/intent_registry/README.md), [Follow application steps](../ui/the_steps/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi.run("understand-next-focus", ...)`
- **Selected implementation:** **[Needs of the Next Priority](keep_metric_record/SPECS.md#understand-next-focusneeds-of-the-next-priority):** Reads a situation stated as plain data: the intents in their owner's order, their solutions, what is held for each, their milestones and the work planned. It finds the next priority, then every candidate (work to carry on, answers that are missing, unconfirmed or aged, milestones to look back at, solutions to take on, and gaps in the specification, each with the solution of this library that fills it), and orders them by three rules one after the other: what the next priority needs, the step of applying ESOI, the least certain. It says when the rules leave a tie and which candidates may ask for attention unasked: a gap in a specification may only when the next priority cannot go on without it, or serves it and no work is left.
- **Latest result:** `esoi_as_published`, 33% (1 of 3 cases), 2026-12-26
- **Metric:** **[Measure the share of tries that turned out right](keep_metric_record/SPECS.md#metric-for-understand-next-focus):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the person rates what is proposed 0.75 or more (I knew, or I had not seen it) against the best other thing they could do now. Perspective: the intent owner. Holder: ai, then human.
- **Metric:** **[Measure the share of tries that turned out right](keep_metric_record/SPECS.md#metric-for-understand-next-focus-attention-where-it-matters):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the judge gives a likelihood of 0.75 or more that attention goes and stays where it is most useful. Perspective: each of the perspectives evaluated. Holder: ai, then human.
- **Metric:** **[Ask skeptics to try it](keep_metric_record/SPECS.md#metric-for-understand-next-focus-would-they-use-it):** Ensures what would stop people from using a project is found and solved before they meet it.
  - **Formula:** [(ask-skeptics-to-try-it, 1)]
  - **Measured by:**
    - **[Ask skeptics to try it](provide_measuring_solutions/measuring/SPECS.md#ask-skeptics-to-try-it):** Ensures what would stop people from using a project is found and solved before they meet it.
      - **Parameters:** Containing solution: ESOI. Perspectives: the hundred kept with the cases, drawn at random for three and ten; the first thirty for Tier 4. Failing: a flaw met in their own task that clearly justifies "careless", "novice" or "I can't rely on this", and that no supported way takes care of. Bar: it doesn't fail with 3 of 3, 8 of 10, 24 of 30 and 90 of 100.

### [Know which scope applies now](keep_metric_record/README.md) ([`know-scope-for-now`](keep_metric_record/SPECS.md#know-scope-for-now))

**Purpose:** Keep what is next fitting the time of day and week it is asked in.

**Approach:** Read the actor's own schedule, take the most particular block that holds now, and say nothing when no block does.

**Application question:** What part of your plans is this time for?

**Out of scope:** Making a schedule. Ordering what lies inside a scope.

- **Problems:**
  - **[What is next ignores the time](keep_metric_record/SPECS.md#prob-next-ignores-the-time):** What is named as next does not fit the time it is asked in, because the person's schedule is not read.
- **Ideals:**
  - **[Greatest difference first](provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi.run("know-scope-for-now", ...)`
- **Selected implementation:** **[Shortest Block Holding Now](keep_metric_record/SPECS.md#know-scope-for-nowshortest-block-holding-now):** Rules: of the actor's blocks that hold the moment, their own before everyone's, then the shortest.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](keep_metric_record/SPECS.md#metric-for-know-which-scope-applies-now):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

### [Compare implementations by metric](leaderboard/README.md) ([`leaderboard`](leaderboard/SPECS.md#leaderboard))

**Purpose:** Determine the best implementation of each solution by its metric.

**Approach:** Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, determine as best the one with the highest result at the latest tier run, keep the one in use where it led earlier until it too is measured at that tier, and state how certain the lead is.

**Application question:** How sure do you need to be before changing something that already works?

**Out of scope:** The results themselves; this solution compares the results it is given and produces none. It's also not a judgement beyond the metric: what the metric does not weigh, the comparison does not see, and a determination puts nothing into use.

- **Problems:**
  - **[Selection follows any lead](SPECS.md#prob-any-lead-replaces-the-selected-arm):** The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
  - **[Best alternative unknown](../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[One measurement decides](SPECS.md#prob-one-run-decides-a-ranking):** A single measurement decides which implementation is best, although repeated measurements of the same implementation differ by chance.
  - **[Simulation compared as real](SPECS.md#prob-simulated-arm-false-loss):** A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.
- **Ideals:**
  - **[Humble selection](SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Realized improvement](SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Hold intent specifications](../structure/intent_registry/README.md), [Confirm against the parent metric](leaderboard/parent_confirmation/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](keep_metric_record/README.md), [Measure implementations on real cases](measurement_harness/README.md), [Promote the best implementation](promote_the_winner/README.md), [Verify dependent systems](../runtime/consumer_check/README.md), [Select implementations by context](../runtime/implementation_selection/README.md), [Check the structure rules](../structure/structure_check/README.md), [Grade public evidence](when_metrics_are_run/public_evidence/README.md), [Optimize intent](../README.md), [Operate ESOI](../README.md), [Ensure structure](../README.md), [Communicate intent](../README.md), [Reach an intended state](../structure/reach_an_intended_state/README.md)
- **Entry call:** `esoi.run("leaderboard", '.')`
- **Selected implementation:** **[Highest Result, with Exact Tests of Its Lead](leaderboard/SPECS.md#leaderboardmargin-leaderboard):** Determines as best the implementation with the highest result at the latest tier run, and names any other implementation that leads only at an earlier tier as the next worth measuring. The certainty of a lead is stated through exact statistical tests on the cases two implementations share: a paired test where the outcome of each case is kept, a test on totals where it is not, and a labelled best guess where no test is possible. Repeated measurements of one implementation on the same cases are pooled, and results on unlike cases are never compared. Ideas are compared before they are built, through the intent owner's ratings on a scale whose every value is defined.
- **Latest result:** `live_leaderboard`, 100% (57 of 57 cases), 2026-11-10
- **Metric:** **[Measure implementations on real cases](leaderboard/SPECS.md#metric-for-compare-implementations-by-metric):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: comparisons of implementations with their results and how each was produced, each with the choice an intent owner who knows that would make and how sure that owner is. Pass rule: a comparison passes when the implementation determined best is the owner's choice and the certainty stated for its lead agrees with how sure the owner is. Ensures: Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results. Limits: The intent owner's choice is itself a judgement, and a mismatch may reveal a metric that lacks a factor more than a fault in the comparison. A case made for the metric has a right answer by construction, which a real comparison lacks. Alternatives that were never measured are not seen.

### [Measure implementations on real cases](measurement_harness/README.md) ([`measurement-harness`](measurement_harness/SPECS.md#measurement-harness))

**Purpose:** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Approach:** Run every implementation on the same cases, drawn in the shares users meet them and run through the path users take. Fail the run on any must-never-fail case, check against cases held out from tuning, and keep each result with what produced it.

**Application question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?

**Out of scope:** What a metric should value, which the intent owner sets in the metric's specification. Also what should follow from a result: a result says how an implementation performed, and nothing more.

- **Problems:**
  - **[Best alternative unknown](../SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Measurement of a copy](measurement_harness/SPECS.md#prob-evaluation-detached-from-shipped-code):** What is measured is a copy, a part or an earlier form of an implementation, and not the implementation as it is truly used.
  - **[Simulation compared as real](SPECS.md#prob-simulated-arm-false-loss):** A result from simulation and a result from real operation are compared as if alike, so what a simulation leaves unknown, such as real cost, is scored as if it were a loss or a gain for the implementation.
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Compare implementations by metric](leaderboard/README.md), [Run metrics when they can change a decision](when_metrics_are_run/README.md), [Test metrics with known-worse implementations](measurement_harness/discriminating_cases/README.md), [Check promises with scripts](measurement_harness/scripted_check/README.md), [Meter case resources](measurement_harness/resource_metering/README.md), [Check returned sets against references](measurement_harness/reference_set_check/README.md), [Check answers against labels](measurement_harness/labelled_answer_check/README.md), [Prefer outputs pairwise](measurement_harness/pairwise_preference/README.md), [Replay real use](measurement_harness/real_use_replay/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](keep_metric_record/README.md), [Promote the best implementation](promote_the_winner/README.md), [Verify dependent systems](../runtime/consumer_check/README.md), [Optimize intent](../README.md), [Operate ESOI](../README.md), [Communicate intent](../README.md)
- **Entry call:** `esoi.run("measurement-harness", '.')`
- **Selected implementation:** **[Cases Kept beside the Implementation](measurement_harness/SPECS.md#measurement-harnesscomponent-harness):** Each solution's metric is kept in the same repository as its implementations: its cases, its scorer, and for each implementation the call by which its dependents use it. Because cases and implementation are versioned together, a result is tied to the exact form of both. What a run spends is counted as it runs and enters the one number by the weights written beforehand. A run declared offline is refused any call to a model or connection to a network, and a model's earlier answers can be replayed, so measuring again need not spend again. People's corrections to cases are kept apart from what AI wrote.
- **Latest result:** `live_harness`, 100% (33 of 33 cases), 2026-12-22
- **Metric:** **[Reproduce results from kept records](measurement_harness/SPECS.md#metric-for-measure-implementations-on-real-cases):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
  - **Formula:** [(measure-provenance-completeness, 1)]
  - **Measured by:**
    - **[Reproduce results from kept records](provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

### [Plan toward a milestone in periods](plan_in_periods/README.md) ([`plan-toward-a-milestone-in-periods`](plan_in_periods/SPECS.md#plan-toward-a-milestone-in-periods))

**Purpose:** Show what to reach in each period, from now until a milestone is due.

**Approach:** Divide the distance from today's readings to the milestone into goals for shorter periods, each a condition on the same outputs and due within the milestone's target time.

**Application question:** What stretches of time do you plan in?

**Out of scope:** Choosing the milestone or its target time, which are the solution's priorities; the actions taken to meet a goal, which are applications of solutions.

- **Problems:**
  - **[Unaccounted improvement](SPECS.md#prob-improvement-unaccounted):** Work to improve an implementation begins without knowing which priority it should serve, and ends without knowing what it changed in the metric it was meant to raise.
- **Ideals:**
  - **[Realized improvement](SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-plan-toward-a-milestone-in-periods):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share.share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a goal of a period is met by the end of that period. Period: the period planned in. Perspective: the person whose goal it is.

### [Choose the highest leverage step](plan_in_periods/README.md) ([`choose-highest-leverage`](plan_in_periods/SPECS.md#choose-highest-leverage))

**Purpose:** Keep what would change the most from being crowded out of a period by what merely presses.

**Approach:** Name the one thing in scope with the most leverage, say why, and give its next small step a near date that the person confirms.

**Application question:** What would change the most if it were done this period?

**Out of scope:** Dividing a milestone into goals. Ordering the other work. Writing anything without a confirmation.

- **Problems:**
  - **[The period fills with what presses](plan_in_periods/SPECS.md#prob-period-filled-by-urgency):** What is urgent or easy is done first in a period, and the step that would change the most has no near date of its own, so it waits.
- **Ideals:**
  - **[Greatest difference first](provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Measure leverage](provide_measuring_solutions/measuring/leverage/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi.run("choose-highest-leverage", ...)`
- **Selected implementation:** **[Top of the Leverage Ranking](plan_in_periods/SPECS.md#choose-highest-leveragetop-of-leverage-rating):** Takes the first place of Measure leverage, and dates its next small step as many days ahead as the rating said it needs, never after the period ends.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](plan_in_periods/SPECS.md#metric-for-choose-the-highest-leverage-step):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Cases: a period's candidates and what matters. Accepted answer: the step the person added.

### [Keep next dates true](plan_in_periods/README.md) ([`keep-next-dates-true`](plan_in_periods/SPECS.md#keep-next-dates-true))

**Purpose:** Keep the order of what comes next right without asking a person to maintain it.

**Approach:** Move a date only when it no longer says what comes next, move a person's own date only for a clear reason, and show every move with why and a way back.

**Application question:** What dates here no longer say what comes next?

**Out of scope:** Choosing how items without a date are ordered. Deciding what a milestone says. Ordering between items that share a date.

- **Problems:**
  - **[Dates stop saying what is next](plan_in_periods/SPECS.md#prob-dates-stop-saying-what-is-next):** Dates are set once and then pass or fall out of order, so they no longer say what to do next, and keeping them right is work or a stream of questions.
- **Ideals:**
  - **[Greatest difference first](provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi.run("keep-next-dates-true", ...)`
- **Selected implementation:** **[One Call Guarded by Who Set It](plan_in_periods/SPECS.md#keep-next-dates-trueone-call-guarded-by-who-set-it):** One model call sees every dated item and proposes moves. Code then drops any move of a person's date that neither passed nor changes its order with the item named as the reason.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](plan_in_periods/SPECS.md#metric-for-keep-next-dates-true):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Cases: a set of dated items and what matters. Accepted answer: the moves the person leaves standing.

### [Settle what is next in a period](plan_in_periods/README.md) ([`settle-what-is-next-in-a-period`](plan_in_periods/SPECS.md#settle-what-is-next-in-a-period))

**Purpose:** Let anyone look at any length of time and leave knowing what comes first in it.

**Approach:** Settle one focus from several perspectives, what each branch is responsible for, and the purpose of each shorter stretch one level down, and leave everything else until that stretch begins.

**Application question:** What comes first for you in this period?

**Out of scope:** Dividing a measured milestone into goals. What is done inside a shorter stretch. Writing anything without a confirmation.

- **Problems:**
  - **[Too much to face at once](plan_in_periods/SPECS.md#prob-long-period-too-much-to-face):** The longer the period, the more has gathered to decide in it, so its review is put off or ends without one clear thing that comes first.
  - **[The period fills with what presses](plan_in_periods/SPECS.md#prob-period-filled-by-urgency):** What is urgent or easy is done first in a period, and the step that would change the most has no near date of its own, so it waits.
- **Ideals:**
  - **[Greatest difference first](provide_measuring_solutions/measuring/leverage/SPECS.md#ideal-greatest-difference-first):** What changes the most in the long run deserves a near step before what merely presses.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi.run("settle-what-is-next-in-a-period", ...)`
- **Selected implementation:** **[One Call Checked Against What Was Given](plan_in_periods/SPECS.md#settle-what-is-next-in-a-periodone-call-checked-against-what-was-given):** One model call settles focus, branches and parts against each other, and a second reads the draft against what was given and mends only what does not hold. Code drops every branch, part, person and source that was not given, lets one branch lead, keeps the first step near, and lists what was forgotten. A redraft changes what was asked and what follows from it, and says what changed.
- **Latest result:** not measured yet
- **Metric:** **[Check answers against labels](plan_in_periods/SPECS.md#metric-for-settle-what-is-next-in-a-period):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Cases: lives with what is known of them, at every level of period. Accepted answer: all settled, every claim found in what was given.

### [Promote the best implementation](promote_the_winner/README.md) ([`promote-the-winner`](promote_the_winner/SPECS.md#promote-the-winner))

**Purpose:** Make the best implementation of each solution its selection, for all who depend on it.

**Approach:** Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required.

**Application question:** Do you want to say yes before a better way is put into use?

**Out of scope:** Determining which implementation is best; this solution acts on a determination and makes none. It's also not the delivery of the selected implementation to each place the solution is used, only the change of which one is selected, which those places follow by default.

- **Problems:**
  - **[Best implementation not in use](promote_the_winner/SPECS.md#prob-winner-not-adopted):** An implementation that its solution's metric shows to be better than the selected one is not put into use.
- **Ideals:**
  - **[Humble selection](SPECS.md#ideal-metric-chosen-defaults):** No one knows beforehand which implementation is best, or from which perspective a better one will come. The metric that a solution's intent owner chose determines the best among those compared. Even then the metric is a limited approximation of the intent, so it stays open to improvement as the alternatives do. Familiarity, authorship and effort already spent do not make an implementation better.
  - **[Optimized human value](../SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
  - **[Realized improvement](SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Compare implementations by metric](leaderboard/README.md), [Measure implementations on real cases](measurement_harness/README.md), [Hold intent specifications](../structure/intent_registry/README.md), [Select implementations by context](../runtime/implementation_selection/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi.run("promote-the-winner", '.')`
- **Selected implementation:** **[Promotion Written into the Specification](promote_the_winner/SPECS.md#promote-the-winnermargin-promotion):** The determination made for each solution is read, and where another implementation is determined better than the selected one, on the same cases and with current results, the solution's selection, its stated reason and the command that runs its metric are changed together in the specification, with the evidence kept beside them. Each solution states whether its metric may decide alone; where it may not, the identical change is shown for a person to apply with one command. Results that are outdated, unverified or on unlike cases are refused.
- **Latest result:** `live_promote`, 100% (17 of 17 cases), 2026-11-07
- **Metric:** **[Measure implementations on real cases](promote_the_winner/SPECS.md#metric-for-promote-the-best-implementation):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: occasions when a determination could change a solution's selection: evidence current and comparable, evidence that is not, a change permitted, and approval required. Pass rule: an occasion passes when the selection ends as it should: changed to the implementation determined best where evidence is current and comparable and the change is permitted, prepared for a person where approval is required, and left as it was otherwise. Ensures: Ensures each solution's selection is the implementation its metric determines best, so those who depend on it benefit by default, and that no selection changes on evidence that does not warrant it. Limits: It sees whether a change followed the evidence, not whether the evidence deserved to be followed: a metric that misrepresents the intent owner is promoted just as soundly. A case made for the metric has a right outcome by construction. How long a change left for a person waits is not seen.

### [Provide measuring solutions](provide_measuring_solutions/README.md) ([`provide-measuring-solutions`](provide_measuring_solutions/SPECS.md#provide-measuring-solutions))

**Purpose:** Give every metric a measuring solution to apply, found in one place apart from the solution it measures.

**Approach:** Hold every measuring solution in one hierarchy, and have each metric apply one with its own parameters instead of writing a measure of its own.

**Application question:** What do you want to be able to tell is going well?

**Out of scope:** Deciding whether a measure is good, which belongs to the measures of the measuring solutions, and running a metric.

- **Problems:**
  - **[Measure restated per metric](provide_measuring_solutions/measuring/SPECS.md#prob-measure-restated-per-metric):** A metric that needs a measure writes one of its own, so the same measure exists several times with fixed parameters and each copy is improved alone.
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Measure defined once](provide_measuring_solutions/measuring/SPECS.md#ideal-measure-defined-once):** A way of measuring has one definition wherever it is used, and each metric that uses it gives only its own parameters.
- **Uses:** [Refine metrics toward owner value](provide_measuring_solutions/measuring/metric_refinement/README.md), [Apply philosophy](../standards/apply_philosophy/README.md), [Evolve without breaking dependents](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents), [Measure exploration yield](provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield), [Measure metric discrimination](provide_measuring_solutions/measuring/SPECS.md#measure-case-discrimination), [Reproduce results from kept records](provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness), [Measure application effort](provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort), [Measure intent fidelity](provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity), [Measure evolvability](provide_measuring_solutions/measuring/SPECS.md#measure-evolvability), [Measure intent owner value efficiency](provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency), [Measure contribution reach](provide_measuring_solutions/measuring/SPECS.md#measure-contribution-reach), [Measure structure return for cost](provide_measuring_solutions/measuring/SPECS.md#measure-structure-cost-against-catches), [Measure steps followed](provide_measuring_solutions/measuring/SPECS.md#measure-steps-followed), [Measure solution applicability](provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability), [Measure a count against a target](provide_measuring_solutions/measuring/SPECS.md#measure-count-against-target), [Measure the share of tries that turned out right](provide_measuring_solutions/measuring/SPECS.md#measure-success-share), [Measure days done in a row](provide_measuring_solutions/measuring/SPECS.md#measure-daily-streak), [Measure an outcome reached by a date](provide_measuring_solutions/measuring/SPECS.md#measure-outcome-by-date), [Rate a field against its definition](provide_measuring_solutions/measuring/SPECS.md#measure-field-rating), [Measure perspective coverage](provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage), [Measure structure completeness](provide_measuring_solutions/measuring/SPECS.md#measure-structure-completeness), [Measure by an agent trial](provide_measuring_solutions/measuring/SPECS.md#measure-by-agent-trial), [Measure from a perspective](provide_measuring_solutions/measuring/SPECS.md#measure-by-perspective), [Compare with alternatives](provide_measuring_solutions/measuring/SPECS.md#compare-with-alternatives), [Ask skeptics to try it](provide_measuring_solutions/measuring/SPECS.md#ask-skeptics-to-try-it), [Measure scientific utility](provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility), [Measure fit with theory](provide_measuring_solutions/measuring/SPECS.md#measure-fit-with-theory), [Measure idea quality](provide_measuring_solutions/measuring/SPECS.md#measure-idea-quality), [Measure artifact quality](provide_measuring_solutions/measuring/SPECS.md#measure-artifact-quality), [Measure primary use](provide_measuring_solutions/measuring/SPECS.md#measure-primary-use), [Measure diverse perspectives](provide_measuring_solutions/measuring/SPECS.md#measure-diverse-perspectives), [Measure comprehensive perspectives](provide_measuring_solutions/measuring/SPECS.md#measure-comprehensive-perspectives), [Measure scaled robustness](provide_measuring_solutions/measuring/SPECS.md#measure-scaled-robustness), [Measure reality](provide_measuring_solutions/measuring/SPECS.md#measure-reality), [Measure change quality](provide_measuring_solutions/measuring/change_quality/README.md), [Measure leverage](provide_measuring_solutions/measuring/leverage/README.md), [Measure screen quality](provide_measuring_solutions/measuring/screen_quality/README.md), [Measure structure fit](provide_measuring_solutions/measuring/structure_fit/README.md)
- **Used by:** [Optimize intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Measuring Solutions](provide_measuring_solutions/measuring/README.md):** Every measuring solution is held in this one hierarchy, with Measurement quality as the sub-intent that refines them. A metric of any intent names one of its solutions and gives parameters, and the solution's own specification says what each parameter means.
- **Latest result:** not measured yet
- **Metric:** **[Check promises with scripts](provide_measuring_solutions/SPECS.md#metric-for-provide-measuring-solutions):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every metric names a measuring solution that exists; every measuring solution is in the measuring hierarchy. Scripts: one script reads every metrics file.

### [Run metrics when they can change a decision](when_metrics_are_run/README.md) ([`when-metrics-are-run`](when_metrics_are_run/SPECS.md#when-metrics-are-run))

**Purpose:** Spare the people who run metrics from paying for measurements that cannot change a decision, and from skipping the ones a decision needs.

**Approach:** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** How much may be spent on measuring before someone has to say yes, and who says it?

**Out of scope:** What a metric measures, and how.

- **Problems:**
  - **[Measurement at the wrong time](when_metrics_are_run/SPECS.md#prob-metrics-run-at-the-wrong-time):** A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
- **Ideals:**
  - **[Worthwhile measurement](when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
- **Uses:** [Check result freshness](when_metrics_are_run/know_what_a_result_measures/README.md), [Grade public evidence](when_metrics_are_run/public_evidence/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](keep_metric_record/README.md), [Measure implementations on real cases](measurement_harness/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("when-metrics-are-run", '.')`
- **Selected implementation:** **[When a Decision Depends on It](when_metrics_are_run/SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Latest result:** `live_checker`, 100% (27 of 27 cases), 2026-12-14
- **Metric:** **[Measure implementations on real cases](when_metrics_are_run/SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: occasions when a metric could be run or a result relied on, each with the decision that is right for it. Pass rule: an occasion passes when a measurement worth its cost is run, one not worth its cost is declined, and a result that no longer describes its implementation is reported before anything rests on it. Ensures: Ensures measurement is run where what it teaches is worth its cost, and that no decision rests on a result that no longer describes what was decided between. Limits: Whether a measurement was worth its cost is known only afterwards, and only for those that were run; the worth of a declined measurement is an estimate. A case made for the metric has a right outcome by construction. Each occasion weighs the same, though one costly mistake can outweigh many small ones.

### [Run a tier before the one below has passed](when_metrics_are_run/README.md) ([`skip-a-tier`](when_metrics_are_run/SPECS.md#skip-a-tier))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** What will this tier show that passing the tier below would not, and why can it not wait until that one has passed?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](when_metrics_are_run/SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Latest result:** not measured yet
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](when_metrics_are_run/SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

### [Run an arm that cannot do better than one already kept](when_metrics_are_run/README.md) ([`run-past-the-ceiling`](when_metrics_are_run/SPECS.md#run-past-the-ceiling))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** A result already kept cannot be beaten here. What decision could this run still change?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](when_metrics_are_run/SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Latest result:** not measured yet
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](when_metrics_are_run/SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

### [Run although a public result exists](when_metrics_are_run/README.md) ([`run-despite-a-public-result`](when_metrics_are_run/SPECS.md#run-despite-a-public-result))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** Others have already measured this. What differs here that makes their result not answer it?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](when_metrics_are_run/SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Latest result:** not measured yet
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](when_metrics_are_run/SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

### [Run the whole set while failed cases are unsolved](when_metrics_are_run/README.md) ([`run-past-unsolved-failures`](when_metrics_are_run/SPECS.md#run-past-unsolved-failures))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** Has each failed case been run alone since its last fix? What would the whole set tell you that those runs would not?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](when_metrics_are_run/SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Latest result:** not measured yet
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](when_metrics_are_run/SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

### [Pay to repeat cases already settled](when_metrics_are_run/README.md) ([`repeat-settled-cases`](when_metrics_are_run/SPECS.md#repeat-settled-cases))

**Purpose:** Let the person or AI who is about to override see whether something else should be done instead.

**Approach (inherited from when-metrics-are-run):** Order known improvements before measurement. Run a metric only while what may be learned outweighs its cost. Check after each round of cases and stop once the two best are clearly different.

**Application question:** These cases are settled on this version. What makes you doubt the results kept, and would a few of them show it?

**Out of scope (inherited from when-metrics-are-run):** What a metric measures, and how.

**Inherited:** approach, effects, inputs, knowledge, limitations, measures of success, metrics, milestones, out of scope, outputs, tags, usage notes, the current best implementation (on-a-decision) from when-metrics-are-run

- **Used by:** [Optimize intent](../README.md)
- **Entry call:** `esoi run --stale --plan`
- **Selected implementation (inherited from when-metrics-are-run):** **[When a Decision Depends on It](when_metrics_are_run/SPECS.md#when-metrics-are-runon-a-decision):** A metric is run when a choice depends on its result: a new alternative, a change of selection, a suspected decline, or a release. Between such moments a change to an implementation only informs: the results that no longer describe it are listed, and none is renewed for its own sake. A run that may spend money begins with a small sample inside a limit set beforehand, with the approval the project's policy names, and a run whose outcome is already known is declined with the reason.
- **Latest result:** not measured yet
- **Metric (inherited from when-metrics-are-run):** **[Measure implementations on real cases](when_metrics_are_run/SPECS.md#metric-for-run-metrics-when-they-can-change-a-decision):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

### [Confirm against the parent metric](leaderboard/parent_confirmation/README.md) ([`parent-confirmation`](leaderboard/parent_confirmation/SPECS.md#parent-confirmation))

**Purpose:** Protect the whole a part serves by ensuring no implementation of the part is chosen on a gain that lowers the whole's result.

**Approach:** Run the parent's metric with each leading implementation of the part in place, and confirm those not significantly below the best at the parent.

**Application question:** What is this a part of, and how can you tell when the whole is going well?

**Out of scope:** Ranking or choosing among implementations that are not leaders on the part's own measure, and judging the part where no parent metric exists.

- **Problems:**
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
  - **[Selection follows any lead](SPECS.md#prob-any-lead-replaces-the-selected-arm):** The selected implementation is replaced on any lead, whether or not the lead is beyond chance or worth what the change costs those who depend on the solution.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Realized improvement](SPECS.md#ideal-best-available-implementation):** A better alternative has value only once it is in use, and an improvement is real only once the metric shows it.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Compare implementations by metric](leaderboard/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("parent-confirmation", ...)`
- **Selected implementation:** **[A Stage That Requires the Parent at the Peer Floor](leaderboard/parent_confirmation/SPECS.md#parent-confirmationpeer-floor):** Holds an arm to the best arm on the parent's metric: an arm meets the stage unless its pooled pass rate on the parent is lower than that of the best arm and a two-sided exact Fisher test calls the difference significant. A stage of the part's cascade names the parent's component with the key that puts the part's implementation in place, as `requires=<component>@<key>:peer`. The parent result is taken as the part's result for the leaders: the decision lists, for the winner, the leader and every contender, the parent row it took (its name and counts), and an arm with no parent-level row is named as missing, is never counted as a pass, and is not selectable once any arm has a parent run (while none has, the requirement is skipped but each leader's missing row is still named).
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](leaderboard/parent_confirmation/SPECS.md#metric-for-confirm-against-the-parent-metric):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: running the leading implementations of a part under the metric of the whole. Intended measurement: which implementation of the part serves the whole best. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Test metrics with known-worse implementations](measurement_harness/discriminating_cases/README.md) ([`discriminating-cases`](measurement_harness/discriminating_cases/SPECS.md#discriminating-cases))

**Purpose:** Show that a metric can tell a better implementation from a worse one.

**Approach:** Present each metric with implementations made deliberately worse in ways that matter, and rely on it only where it rates each of them lower.

**Application question:** What would a hurried first attempt at your solution get wrong?

**Out of scope:** Whether a metric values what the intent owner values; a metric can tell worse from better and still reward the wrong thing. It's also not a source of alternatives: an implementation made worse on purpose is never considered for use.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Measure implementations on real cases](measurement_harness/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("discriminating-cases", '.')`
- **Selected implementation:** **[Naive Implementations Kept beside the Cases](measurement_harness/discriminating_cases/SPECS.md#discriminating-casesbroken-baselines):** Beside the cases of each metric, the project keeps a few implementations that are wrong in the ways a first attempt would be, and a test at no cost shows that the metric fails each of them. They are written by whoever knows what the solution must not get wrong, and they stay as a lasting statement of what the metric is relied on to notice.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](measurement_harness/discriminating_cases/SPECS.md#metric-for-test-metrics-with-known-worse-implementations):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the metric rates an implementation known to be worse below the one in use. Holder: code.

### [Check answers against labels](measurement_harness/labelled_answer_check/README.md) ([`labelled-answer-check`](measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))

**Purpose:** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Approach:** Compare each answer with its case's label and accepted answers. For an implementation that learns, score only cases it did not learn from.

**Application question:** What would you accept as a right answer in each of your cases?

**Out of scope:** How far the labellers disagree with each other.

- **Problems:**
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve without breaking dependents](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Measure implementations on real cases](measurement_harness/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("labelled-answer-check", {'answer': 'CARD', 'label': 'CARD'})`
- **Selected implementation:** **[Labelled Cases Scored against Accepted Answers](measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-checklabelled-cases):** Each answer of a function is held against the label of its case and is right, wrong or empty; where the label is empty, an empty answer is right. The cases are a table with one row per case and one column for the label. It compares two functions once, without a project, or measures them again whenever a case is added. What an empty answer is worth beside a wrong one can be set.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](measurement_harness/labelled_answer_check/SPECS.md#metric-for-check-answers-against-labels):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: scoring answers against labelled cases. Intended measurement: how well an implementation answers cases it has not seen. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Prefer outputs pairwise](measurement_harness/pairwise_preference/README.md) ([`pairwise-preference`](measurement_harness/pairwise_preference/SPECS.md#pairwise-preference))

**Purpose:** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.

**Approach:** Prefer an output only when it wins in both presentation orders, so position cannot decide a case.

**Application question:** When you compare two results, what makes one better, and whose judgement counts?

**Out of scope:** Judging whether either output is good enough on its own.

- **Problems:**
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve without breaking dependents](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Measure implementations on real cases](measurement_harness/README.md), [Optimize intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Each Pair Read in Both Orders](measurement_harness/pairwise_preference/SPECS.md#pairwise-preferenceboth-orders):** Not yet built. A reader sees the two outputs for a case once in each order; an implementation wins the case only when it is preferred in both orders, and otherwise the case is a tie.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](measurement_harness/pairwise_preference/SPECS.md#metric-for-prefer-outputs-pairwise):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: a reader preferring one of two results on one criterion. Intended measurement: which of two implementations a reader would rather have. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Replay real use](measurement_harness/real_use_replay/README.md) ([`real-use-replay`](measurement_harness/real_use_replay/SPECS.md#real-use-replay))

**Purpose:** Show developers and reviewers whether a system serves what people actually asked, rather than what its authors imagined.

**Approach:** Replay tagged real requests inside the deployment, read each result against its tag, and release only ids, tags and verdicts.

**Application question:** What real requests do you keep, and what did the people behind them agree to?

**Out of scope:** Requests whose state was not recorded, beyond what the request alone shows; requests the deployment's privacy terms do not allow to be replayed.

- **Problems:**
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve without breaking dependents](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Measure implementations on real cases](measurement_harness/README.md), [Optimize intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Deployment Replay](measurement_harness/real_use_replay/SPECS.md#real-use-replayinside-the-deployment):** Not yet built. Recorded requests, tagged with what each needed, are replayed through the implementation inside the deployment and read there; only ids, tags and verdicts leave it.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](measurement_harness/real_use_replay/SPECS.md#metric-for-replay-real-use):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: replaying recorded real requests. Intended measurement: how an implementation does on what people truly ask. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Check returned sets against references](measurement_harness/reference_set_check/README.md) ([`reference-set-check`](measurement_harness/reference_set_check/SPECS.md#reference-set-check))

**Purpose:** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.

**Approach:** Judge each returned set against reader-listed needed items, forbidden items and a size cap, and pass it only when it holds every needed item, no forbidden item and no more than the cap.

**Application question:** What must never be missing from a result, and what must never be in it?

**Out of scope:** Whether a returned item is later used. Any claim about the quality of the step's results beyond the returned set.

- **Problems:**
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve without breaking dependents](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents)
- **Used by:** [Measure implementations on real cases](measurement_harness/README.md), [Optimize intent](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Needed and Forbidden Items Listed per Case](measurement_harness/reference_set_check/SPECS.md#reference-set-checklisted-items):** Not yet built. Each case lists its needed and forbidden items, and a returned set passes only when it holds every needed item, no forbidden item and no more than the cap.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](measurement_harness/reference_set_check/SPECS.md#metric-for-check-returned-sets-against-references):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: comparing a returned set with the items it must and must not hold. Intended measurement: whether the right items are returned. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Meter case resources](measurement_harness/resource_metering/README.md) ([`resource-metering`](measurement_harness/resource_metering/SPECS.md#resource-metering))

**Purpose:** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.

**Approach:** Fail any case whose seconds or money pass a bound the owner set in advance. Price money at fixed prices, so a result never depends on a price that moved.

**Application question:** How long would people wait for one result, and how much may it cost?

**Out of scope:** Judging whether a result is worth what it cost, or ranking methods by value for money.

- **Problems:**
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Measure implementations on real cases](measurement_harness/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("resource-metering", ...)`
- **Selected implementation:** **[Call Meter and Run Cost](measurement_harness/resource_metering/SPECS.md#resource-meteringcall-meter-and-run-cost):** CallMeter counts the model calls, tokens and source reads of a run and replays calls from a cassette (recorded model answers replayed, so a run makes no paid call); run_cost gives the dollar cost to record, from what the provider reported or else tokens times the configured price, and never a zero that reads as free when the cost is unknown.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](measurement_harness/resource_metering/SPECS.md#metric-for-meter-case-resources):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: metering the time and money of each case. Intended measurement: what running an implementation costs. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Check promises with scripts](measurement_harness/scripted_check/README.md) ([`scripted-check`](measurement_harness/scripted_check/SPECS.md#scripted-check))

**Purpose:** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

**Approach:** Check each promise with its own script, run apart from the implementation and with no model.

**Application question:** What have you promised that must always hold?

**Out of scope:** Promises that no script can prove, such as quality that needs a reader's judgement; and combining script results with other evidence into one score.

- **Problems:**
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
- **Ideals:**
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Measure implementations on real cases](measurement_harness/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("scripted-check", {'out': {'n': 1}, 'expect': {'eq': {'n': 1}}})`
- **Selected implementation:** **[Case Expectations in expect.py](measurement_harness/scripted_check/SPECS.md#scripted-checkexpect-checks):** A case names a kind and its arguments and states what it expects as data (equality, contained and forbidden text, lists, tolerances, size and time budgets), and expect.check runs those expectations on the output with no model.
- **Latest result:** not measured yet
- **Metric:** **[Rate a measure's specification](measurement_harness/scripted_check/SPECS.md#metric-for-check-promises-with-scripts):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: running a script for each written promise. Intended measurement: whether the promises hold. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

### [Weigh metric parts](measurement_harness/weighing/README.md) ([`weighing-metric-parts`](measurement_harness/weighing/SPECS.md#weighing-metric-parts))

**Purpose:** Give every value between 0 and 1 in a metric a meaning and a source.

**Approach:** Decide each value from the evidence its metric names (the solution's priorities, the owner's pairwise comparisons or recorded outcomes) and from the evidence standard, and keep no weight, step or bar without a recorded reason.

**Application question:** What tells you how much each thing should count?

**Out of scope:** Whether a metric built from these values picks the better implementation.

- **Problems:**
  - **[Metric measures a stand-in](SPECS.md#prob-metric-measures-a-stand-in):** A metric's result does not move with what its intent owner values, so an implementation can score higher without serving the owner better.
  - **[Measure priorities invented](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#prob-priorities-invented-per-metric):** How much each part of a solution's measures counts, and how sure each check must be before a costlier one is run, are set without the reasons the solution's ideals would give.
  - **[Level meaning misfits](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#prob-level-meaning-misfits):** A level does not state a degree of likelihood a rater can check for the role being rated: it was written for another kind of thing, or describes a fault rather than how likely the role is fulfilled, so raters guess what it means.
- **Ideals:**
  - **[Faithful measurement](SPECS.md#ideal-faithful-measurement):** The real thing, the problem solved in the wild, is what matters. A measurement has value to the degree that what it measures is what is truly used, in the conditions of its use, and that its result moves when the real outcome does.
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
  - **[Role reflected](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#ideal-role-reflected):** What a metric reports is the chance that the solution does the job its intent assigns it, and not a quantity that merely goes with it.
  - **[Checkable levels](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#ideal-checkable-levels):** Every level of every scale states a degree of the likelihood that the rated thing fulfills its role, in terms a rater can see, so two raters with the same evidence reach the same level.
- **Uses:** [Set measure priorities from ideals](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy/README.md), [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code), [Apply philosophy](../standards/apply_philosophy/README.md)
- **Used by:** [Rate a measure's specification](provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("weighing-metric-parts", ...)`
- **Selected implementation:** **[Priorities to Weights](measurement_harness/weighing/SPECS.md#weighing-metric-partspriorities-to-weights):** Turns the priorities of the solution into weights in proportion to their strength, the positive weights summing to 1 and a cost taking a negative weight, and writes each weight's reason, which is its priority's own, once in the weights record. It takes the level meanings and the pass bar from what the evidence standard supports (the finest difference between results and the certainty a result needs to pass) and normalizes each output by the bounds that output names. Nothing is asked of the owner.
- **Latest result:** Stated Pairwise Priorities (`stated-priorities`), 100% (9 of 9 cases), 2026-12-26
- **Metric:** **[Measure implementations on real cases](measurement_harness/weighing/SPECS.md#metric-for-weigh-metric-parts):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: comparisons of parts that the owner has stated for imagined solutions (this part is worth more than that one) and cases whose evidence decides nothing, as cases made for the metric; then the owner's recorded corrections of a weight; then decisions judged by intent owners. Each case holds the parts, the evidence for them and the order the owner chose. Pass rule: a comparison passes when the implementation's weights reproduce it, a case whose evidence decides nothing passes only by a refusal that names why, and for stated pairwise priorities the geometric consistency index is within its limit for that number of parts. Ensures: the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing. Limits: The cases made for the metric are the order an owner states for imagined solutions, so a result shows that an implementation recovers a stated order and not that an owner's stated order is right for their solution. The owner's recorded corrections of a weight are too few to run the thirty-case tier (fewer than thirty are recorded so far). The built implementations run through `esoi run weigh_metric_parts`, and priorities to weights joins them when it is built.
    - **[Check answers against labels](measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The labelled cases are the owner's corrections of a weight, each labelled with the order and worth the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's weights within the range the owner states, and a refusal where the owner states that the evidence decides nothing. No implementation learns from the cases, so there are no splits.

### [Check result freshness](when_metrics_are_run/know_what_a_result_measures/README.md) ([`know-what-a-result-measures`](when_metrics_are_run/know_what_a_result_measures/SPECS.md#know-what-a-result-measures))

**Purpose:** Tell which results still describe what they measured.

**Approach:** Compare what changed since each result was produced with what that result measured, report as overtaken every result whose implementation, cases or circumstances changed, and name what changed.

**Application question:** What would make you stop trusting an earlier result?

**Out of scope:** Whether an overtaken result is worth renewing; this solution says what is no longer known, not what to do about it. It's also not a judgement of whether a change was an improvement, only of which results can still speak for what is in use.

- **Problems:**
  - **[Result freshness unknown](when_metrics_are_run/know_what_a_result_measures/SPECS.md#prob-results-stale-when-nothing-measured-changed):** After a change, it is not known which results still describe what they measured, so everything is measured again, or results are relied on that no longer hold.
- **Ideals:**
  - **[Current evidence](when_metrics_are_run/know_what_a_result_measures/SPECS.md#ideal-stale-only-when-measured-changed):** A result is knowledge about exactly what it measured: it remains true for as long as that is unchanged, and once that has changed it no longer speaks for what is in use. Knowing which is the case is what lets past measurement keep its value.
- **Uses:** [Evolve Python code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Work toward the next milestone](keep_metric_record/README.md), [Run metrics when they can change a decision](when_metrics_are_run/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("know-what-a-result-measures", '.')`
- **Selected implementation:** **[Changes within What Is Truly Used](when_metrics_are_run/know_what_a_result_measures/SPECS.md#know-what-a-result-measuresimport_closure):** A result is overtaken when a file changed among those its implementation truly uses, found by following from the implementation's source to everything it draws on, and on to what those draw on, without running anything; its cases count as well. Where what is used cannot be read in full, ownership is counted in addition, so what cannot be followed is never assumed unused.
- **Latest result:** Any Change Overtakes Every Result (`repo_wide`), 22% (12 of 55 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](when_metrics_are_run/know_what_a_result_measures/SPECS.md#metric-for-check-result-freshness):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: histories of changes, each with the results measured before them and what each result truly measured. Pass rule: a result is judged rightly when it is kept as current and nothing it measured changed, or reported as overtaken and something did; the value is the share judged rightly across a set of changes. Ensures: Ensures no result is relied on after what it measured changed, and that as few results as possible are measured again when it did not. Limits: It weighs a result wrongly kept the same as one wrongly given up; the greater harm of the first is carried only by the pass conditions. Cases written by hand show what each way of judging can and cannot notice, not how often real changes fall in each case. What a result truly measured is itself a person's judgement for each such case. A change in circumstances outside the implementation, such as a service it relies on, is seen only where it is declared.

### [Grade public evidence](when_metrics_are_run/public_evidence/README.md) ([`public-evidence`](when_metrics_are_run/public_evidence/SPECS.md#public-evidence))

**Purpose:** Save teams choosing between alternatives the cost of measuring what others have already measured.

**Approach:** Grade each reported result about an alternative by how far its source can be trusted and how nearly its conditions match ours, state the reason for each grade, and measure only what the graded evidence cannot settle.

**Application question:** Who else has already measured work like yours?

**Out of scope:** Finding what others have published: this solution weighs evidence already gathered and seeks none. Where outside evidence and our own measurement disagree, the disagreement is reported and our own measurement decides.

- **Problems:**
  - **[Measurement at the wrong time](when_metrics_are_run/SPECS.md#prob-metrics-run-at-the-wrong-time):** A metric is run where what it would teach is worth less than its cost, or is not run where a decision depends on what it would teach.
  - **[Results untrusted](SPECS.md#prob-measurements-untrusted):** A reported result cannot be relied on to describe the implementation it is used to judge, because what produced it is unknown, cannot be produced again, or differs from what it is compared with.
- **Ideals:**
  - **[Worthwhile measurement](when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence):** A measurement is worth making only where what may be learned from it provides more value than it costs. Improving an implementation comes before measuring it, and the cheapest evidence that can inform a decision comes before the most rigorous.
  - **[Trustworthy evidence](SPECS.md#ideal-trustworthy-evidence):** A decision is only as sound as the evidence beneath it. Evidence is trustworthy when what produced it is known, when it can be produced again, and when it is compared only with what is comparable. A metric remains a limited approximation, so trustworthy evidence states its own uncertainty.
- **Uses:** [Compare implementations by metric](leaderboard/README.md), [Evolve research](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-research)
- **Used by:** [Run metrics when they can change a decision](when_metrics_are_run/README.md), [Optimize intent](../README.md)
- **Entry call:** `esoi.run("public-evidence")`
- **Selected implementation:** **[Grades by Visible Weights](when_metrics_are_run/public_evidence/SPECS.md#public-evidencegraded):** Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called.
- **Latest result:** Grades by Visible Weights (`graded`), 100% (11 of 11 cases), 2026-11-06
- **Metric:** **[Measure implementations on real cases](when_metrics_are_run/public_evidence/SPECS.md#metric-for-grade-public-evidence):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: alternatives with outside evidence on a question, graded as settling it or not, each with one's own later measurement. Pass rule: a conclusion holds when evidence that settles a question agrees with one's own later measurement, or evidence that does not settle it differs from what it reported; the value is the share that hold. Ensures: Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new. Limits: It grades only evidence that someone has gathered, and cannot see what was never found. Evidence rightly judged unsettled can still prove right in what it reported, and that counts against the grading though the caution was sound. A conclusion can be verified only where one's own measurement is eventually made, which happens least where outside evidence was trusted most.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Measuring Solutions](provide_measuring_solutions/measuring/README.md)** (sub-intent): Every metric applies a measuring solution with its own parameters, and no measure is written twice.
- **[Explore alternatives](alternative_exploration/README.md)** (solution with implementations): Widen the alternatives compared for a solution beyond what its contributors already know.
- **[Work toward the next milestone](keep_metric_record/README.md)** (solution with implementations): Direct each piece of work to its solution's next priority, and show what it changed.
- **[Understand next focus](keep_metric_record/README.md)** (solution with implementations): Direct present attention where it's most useful.
- **[Know which scope applies now](keep_metric_record/README.md)** (solution with implementations): Keep what is next fitting the time of day and week it is asked in.
- **[Compare implementations by metric](leaderboard/README.md)** (solution with implementations and parts below it): Determine the best implementation of each solution by its metric.
- **[Measure implementations on real cases](measurement_harness/README.md)** (solution with implementations and parts below it): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Plan toward a milestone in periods](plan_in_periods/README.md)** (solution with implementations): Show what to reach in each period, from now until a milestone is due.
- **[Choose the highest leverage step](plan_in_periods/README.md)** (solution with implementations): Keep what would change the most from being crowded out of a period by what merely presses.
- **[Keep next dates true](plan_in_periods/README.md)** (solution with implementations): Keep the order of what comes next right without asking a person to maintain it.
- **[Settle what is next in a period](plan_in_periods/README.md)** (solution with implementations): Let anyone look at any length of time and leave knowing what comes first in it.
- **[Promote the best implementation](promote_the_winner/README.md)** (solution with implementations): Make the best implementation of each solution its selection, for all who depend on it.
- **[Run metrics when they can change a decision](when_metrics_are_run/README.md)** (solution with implementations and parts below it): Spare the people who run metrics from paying for measurements that cannot change a decision, and from skipping the ones a decision needs.
- **[Run a tier before the one below has passed](when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Run an arm that cannot do better than one already kept](when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Run although a public result exists](when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Run the whole set while failed cases are unsolved](when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Pay to repeat cases already settled](when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.

## Specification files

- Specifications beside the code: [implementations/python/esoi/optimization/alternative_exploration](alternative_exploration/README.md), [implementations/python/esoi/optimization/keep_metric_record](keep_metric_record/README.md), [implementations/python/esoi/optimization/leaderboard](leaderboard/README.md), [implementations/python/esoi/optimization/measurement_harness](measurement_harness/README.md), [implementations/python/esoi/optimization/plan_in_periods](plan_in_periods/README.md), [implementations/python/esoi/optimization/promote_the_winner](promote_the_winner/README.md), [implementations/python/esoi/optimization/provide_measuring_solutions](provide_measuring_solutions/README.md), [implementations/python/esoi/optimization/when_metrics_are_run](when_metrics_are_run/README.md), [implementations/python/esoi/optimization/leaderboard/parent_confirmation](leaderboard/parent_confirmation/README.md), [implementations/python/esoi/optimization/measurement_harness/discriminating_cases](measurement_harness/discriminating_cases/README.md), [implementations/python/esoi/optimization/measurement_harness/labelled_answer_check](measurement_harness/labelled_answer_check/README.md), [implementations/python/esoi/optimization/measurement_harness/pairwise_preference](measurement_harness/pairwise_preference/README.md), [implementations/python/esoi/optimization/measurement_harness/real_use_replay](measurement_harness/real_use_replay/README.md), [implementations/python/esoi/optimization/measurement_harness/reference_set_check](measurement_harness/reference_set_check/README.md), [implementations/python/esoi/optimization/measurement_harness/resource_metering](measurement_harness/resource_metering/README.md), [implementations/python/esoi/optimization/measurement_harness/scripted_check](measurement_harness/scripted_check/README.md), [implementations/python/esoi/optimization/measurement_harness/weighing](measurement_harness/weighing/README.md), [implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures](when_metrics_are_run/know_what_a_result_measures/README.md), [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence](when_metrics_are_run/public_evidence/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [metrics.csv](metrics.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
