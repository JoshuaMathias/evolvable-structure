These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: ESOI library's optimization tools

Twenty-one solutions together make improvement by metric continuous. Metric refinement holds each metric to its intent owner's own judgement, and has Cascading comparison compare alternative forms of a metric by the owner's ratings, as it compares any implementations. Alternative exploration widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. Before anything is spent, Real measurement asks whether the run is worth its cost, which Measurement policy decides. Real measurement also measures the deliberately worse implementations that Known-worse implementations supplies, which shows whether a metric rates a worse implementation lower, and adds each result to the log that Cascading comparison reads. To decide what is worth measuring, Measurement policy learns which results still describe what they measured from Result freshness, and turns for what others have already measured to Public evidence. Public evidence grades what others report and sets each grade beside the standings that Cascading comparison holds. Cascading comparison reads each solution, its implementations and its metric from Intent registry, and determines the best implementation tier by tier, stating how certain its lead is. Automatic promotion makes that implementation its solution's selection, acting only on a lead determined by Cascading comparison and only on results that were produced on the same cases by Real measurement; Contextual selection then serves the selection to all who depend on the solution. Measured improvement finds the solution a request serves through Specification search, directs the work to that solution's next priority, and shows what the work changed in the metric. For each reading, Measured improvement takes the metric's latest result from the log of Cascading comparison when Result freshness judges that result current, and otherwise makes an offline run through Real measurement within the limits of Measurement policy. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending. Real measurement settles a case a script can decide with Scripted check, and runs Resource metering to count each case's time, calls and money, Reference-set check to compare a returned set with what was needed, Labelled-answer check to score answers against labelled cases, Pairwise preference where outputs have no pass or fail, and Real-use replay to judge what people really asked. Real measurement folds accuracy, cost and time into one number with weights it takes from Weighing, which turns the priorities that Measurement philosophy decides for each solution's metric into weights, records why, and refuses to decide when its evidence decides nothing. Cascading comparison holds a part to the whole it serves by consulting Parent confirmation.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Measured improvement<br/>(keep-metric-record)"]
    s1["Cascading comparison<br/>(leaderboard)"]
    s2["Real measurement<br/>(measurement-harness)"]
    s3["Metric refinement<br/>(metric-refinement)"]
    s4["Automatic promotion<br/>(promote-the-winner)"]
    s5["Measurement policy<br/>(when-metrics-are-run)"]
    s6["Parent confirmation<br/>(parent-confirmation)"]
    s7["Known-worse implementations<br/>(discriminating-cases)"]
    s8["Labelled-answer check<br/>(labelled-answer-check)"]
    s9["Pairwise preference<br/>(pairwise-preference)"]
    s10["Real-use replay<br/>(real-use-replay)"]
    s11["Reference-set check<br/>(reference-set-check)"]
    s12["Resource metering<br/>(resource-metering)"]
    s13["Scripted check<br/>(scripted-check)"]
    s14["Result freshness<br/>(know-what-a-result-measures)"]
    s15["Public evidence<br/>(public-evidence)"]
    s1 -->|"For each solution"| s0
    s1 -->|"For each solution"| s2
    s1 -->|"For each solution"| s3
    s1 -->|"For each solution"| s4
    s1 -->|"For each solution"| s15
    s2 -->|"Result, Case outcomes, Passed share, Passed range, Balanced score, Held-out passed share, Kind shares, Repeat agreement, Gate failures"| s0
    s2 -->|"Result, Case outcomes, Passed share, Passed range, Balanced score, Held-out passed share, Kind shares, Repeat agreement, Gate failures"| s4
    s5 -->|"May proceed, Reason declined, Stale results, Worth renewing, Continue, Stop reason, Selection confidence"| s0
    s5 -->|"May proceed, Reason declined, Stale results, Worth renewing, Continue, Stop reason, Selection confidence"| s2
    s6 -->|"Parent result, Parent passed share, Confirmed, Confirmed reason, Rank agreement"| s1
    s7 -->|"For each worse implementation, whether the metric rated it lower"| s2
    s8 -->|"Case answers, Accepted share, Confusions"| s2
    s9 -->|"Case preferences, Win share, Order agreement"| s2
    s10 -->|"Verdicts, Tag agreement, Model agreement with a person"| s2
    s11 -->|"Case verdicts, Passed share, Missed items, Forbidden items returned, Share of needed items returned, Share of returned items that were needed, Lists agreement"| s2
    s12 -->|"Seconds, Model calls, Money, Time kept, Cost kept, Within bounds share, Cases over a bound, Unstable cases"| s2
    s13 -->|"Script results, Passed share, Clause coverage, Unscripted clauses, Regressions, Disagreeing scripts"| s2
    s14 -->|"For each result"| s0
    s14 -->|"For each result"| s5
    s15 -->|"Grade, Concerns, Settling measurement, Admitted results, Source weight"| s5
```
