These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Pragmatic Optimization

These solutions make improvement by metric continuous. Provide measuring solutions gives every metric a measuring solution to apply with its own parameters, held in one hierarchy apart from the intents of the solutions they measure. In that hierarchy, Refine metrics toward owner value holds each metric to its intent owner's judgement, and has Compare implementations by metric compare alternative forms of a metric by the owner's ratings. Explore alternatives widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Test metrics with known-worse implementations supplies deliberately worse implementations, which shows whether a metric rates a worse implementation lower. Replay real use measures an implementation on what people really asked, so a metric is judged on real use. Weigh metric parts folds accuracy, cost and time into one number, with weights from Set measure priorities from ideals, which records why and refuses to decide when its evidence decides nothing. Measure implementations on real cases measures every implementation as it is truly used, keeps each result with what produced it, and settles a case a script can decide with a scripted check before it spends a model call. Run metrics when they can change a decision weighs what a run costs against what it could change. It learns which results still describe what they measured from Check result freshness, and turns for what others have already measured to Grade public evidence. Grade public evidence grades what others report and sets each grade beside the standings that Compare implementations by metric holds. Compare implementations by metric reads each solution, its implementations and its metric from Hold intent specifications, and determines the best implementation tier by tier, stating how certain its lead is. It holds a part to the whole it serves by consulting Confirm against the parent metric. Promote the best implementation makes the implementation that Compare implementations by metric determines best its solution's selection, acting only on a lead stated certain and only on results produced on the same cases. Select implementations by context then serves that selection to all who depend on the solution. Work toward the next milestone finds the solution a request serves through Search specifications, directs the work to that solution's next priority, and shows what the work changed in the metric. It reads the metric's latest result from Compare implementations by metric. It trusts that result only when Check result freshness judges it current. It otherwise makes an offline run, within the limits that Run metrics when they can change a decision sets for it. Plan toward a milestone in periods turns each milestone into goals for shorter periods, so Work toward the next milestone knows what is next down to the day. Choose the highest leverage step names the one thing in a period that would change the most, rated by Measure leverage, and Keep next dates true moves a date that no longer says what comes next. Understand next focus orders from the highest containing solution down, and Know which scope applies now says which part the present moment belongs to.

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
