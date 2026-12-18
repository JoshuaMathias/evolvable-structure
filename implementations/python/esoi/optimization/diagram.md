These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Pragmatic Optimization

Eighteen solutions together make improvement by metric continuous. Provide measuring solutions gives every metric a measuring solution to apply with its own parameters, held in one hierarchy apart from the intents of the solutions they measure. In that hierarchy, Metric refinement holds each metric to its intent owner's own judgement, and has Cascading comparison compare alternative forms of a metric by the owner's ratings, as it compares any implementations. Alternative exploration widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. Before anything is spent, Real measurement asks whether the run is worth its cost, which Measurement policy decides. Real measurement also measures the deliberately worse implementations that Known-worse implementations supplies, which shows whether a metric rates a worse implementation lower, and adds each result to the log that Cascading comparison reads. To decide what is worth measuring, Measurement policy learns which results still describe what they measured from Result freshness, and turns for what others have already measured to Public evidence. Public evidence grades what others report and sets each grade beside the standings that Cascading comparison holds. Cascading comparison reads each solution, its implementations and its metric from Intent registry, and determines the best implementation tier by tier, stating how certain its lead is. Automatic promotion makes that implementation its solution's selection, acting only on a lead determined by Cascading comparison and only on results that were produced on the same cases by Real measurement; Contextual selection then serves the selection to all who depend on the solution. Measured improvement finds the solution a request serves through Specification search, directs the work to that solution's next priority, and shows what the work changed in the metric. For each reading, Measured improvement takes the metric's latest result from the log of Cascading comparison when Result freshness judges that result current, and otherwise makes an offline run through Real measurement within the limits of Measurement policy. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending. Real measurement settles a case a script can decide with Scripted check, and runs Resource metering to count each case's time, calls and money, Reference-set check to compare a returned set with what was needed, Labelled-answer check to score answers against labelled cases, Pairwise preference where outputs have no pass or fail, and Real-use replay to judge what people really asked. Real measurement folds accuracy, cost and time into one number with weights it takes from Weighing, which turns the priorities that Measurement philosophy decides for each solution's metric into weights, records why, and refuses to decide when its evidence decides nothing. Cascading comparison holds a part to the whole it serves by consulting Parent confirmation.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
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
