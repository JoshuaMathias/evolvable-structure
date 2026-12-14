These are ESOI records rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those records, not this page.

# Solution diagram: ESOI library's optimization tools

Each solution here supplies one thing that continuous improvement by metric needs: a metric that represents its intent owner, alternatives worth comparing, results that can be trusted, measuring only where it is worth its cost, a sound determination of the best, its selection by default, and an account of what each piece of work changed. Metric refinement holds each metric to its intent owner's own judgement, and keeps the owner's ratings on the scale that Cascading comparison defines. Alternative exploration widens what is compared beyond what a solution's contributors already know, and each alternative found enters the comparison as an idea. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. Before anything is spent, Real measurement asks whether the run is worth its cost, which Measurement policy decides. Real measurement also shows, by the worse implementations that Discriminating cases supplies, that a metric rates a worse implementation lower, and adds each result to the log that Cascading comparison reads. To decide what is worth measuring, Measurement policy learns which results still describe what they measured from Result currency, and turns for what others have already measured to Public evidence. Public evidence grades what others report and sets each grade beside the standings that Cascading comparison holds. Cascading comparison reads each solution, its implementations and its metric from Intent registry, and determines the best implementation tier by tier, stating how certain its lead is. Automatic promotion makes that implementation its solution's selection, acting only on a lead determined by Cascading comparison and only on results that were produced on the same cases by Real measurement; Contextual selection then serves the selection to all who depend on the solution. Measured improvement finds the solution a request serves through Specification search, directs the work to that solution's next priority, and shows what the work changed in the metric. For each reading, Measured improvement takes the metric's latest result from the log of Cascading comparison when Result currency judges that result current, and otherwise makes an offline run through Real measurement within the limits of Measurement policy. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measured improvement<br/><i>keep-metric-record</i>"]
    s1["Cascading comparison<br/><i>leaderboard</i>"]
    s2["Real measurement<br/><i>measurement-harness</i>"]
    s3["Metric refinement<br/><i>metric-refinement</i>"]
    s4["Automatic promotion<br/><i>promote-the-winner</i>"]
    s5["Measurement policy<br/><i>when-metrics-are-run</i>"]
    s6["Discriminating cases<br/><i>discriminating-cases</i>"]
    s7["Result currency<br/><i>know-what-a-result-measures</i>"]
    s8["Public evidence<br/><i>public-evidence</i>"]
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s0
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s2
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s3
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s4
    s1 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s8
    s2 -->|"One result for each run, kept with what produced it, and the outcome of each case"| s0
    s2 -->|"One result for each run, kept with what produced it, and the outcome of each case"| s4
    s5 -->|"For a proposed run: whether it may proceed, and the reason where it is declined. For results already kept: which no longer describe their implementation, and which of those are worth renewing"| s0
    s5 -->|"For a proposed run: whether it may proceed, and the reason where it is declined. For results already kept: which no longer describe their implementation, and which of those are worth renewing"| s2
    s6 -->|"For each worse implementation, whether the metric rated it lower"| s2
    s7 -->|"For each result: current or overtaken, the reason naming what changed, and what changed that was judged not to bear on the result"| s0
    s7 -->|"For each result: current or overtaken, the reason naming what changed, and what changed that was judged not to bear on the result"| s5
    s8 -->|"For each alternative and what was measured: a grade, the concerns raised, and the one measurement of one's own that would settle the question"| s5
```
