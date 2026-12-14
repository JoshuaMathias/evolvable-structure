These are ESOI records rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those records, not this page.

# Solution diagram: ESOI library's optimization tools

Each solution here supplies one thing that continuous improvement by metric needs: alternatives worth comparing, results that can be trusted, measuring only where it is worth its cost, a sound determination of the best, its use by everyone, and an account of what each piece of work changed. Alternative exploration widens what is compared beyond what a solution's contributors already know. Real measurement measures every implementation as it is truly used and keeps each result with what produced it. It shows through Discriminating cases that the metric can tell a better implementation from a worse one. It first asks Measurement policy whether a run is worth its cost, and it keeps each result in the log that Cascading comparison reads. Measurement policy spends effort on measuring only where what is learned is worth more than it costs. It learns from Result currency which results still describe what they measured, and it turns to Public evidence for what others have already measured. Public evidence grades what others report, and it sets each grade beside the standings that Cascading comparison holds. Cascading comparison determines the best implementation of each solution, tier by tier from least to most costly, and says how certain its lead is. Automatic promotion puts that implementation into use for all who depend on the solution. It acts only on a lead that Cascading comparison has determined, and only on results that Real measurement produced on the same cases. Measured improvement directs each piece of work to its solution's next priority and shows what the work changed in the metric. It finds the solution a request serves through Specification search. The metric thereby carries the intent owner's judgement through every step, so implementations keep improving where the owner is not attending.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Cascading comparison<br/><i>leaderboard</i>"]
    s1["Real measurement<br/><i>measurement-harness</i>"]
    s2["Automatic promotion<br/><i>promote-the-winner</i>"]
    s3["Measurement policy<br/><i>when-metrics-are-run</i>"]
    s4["Discriminating cases<br/><i>discriminating-cases</i>"]
    s5["Result currency<br/><i>know-what-a-result-measures</i>"]
    s6["Public evidence<br/><i>public-evidence</i>"]
    s0 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s1
    s0 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s2
    s0 -->|"For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running"| s6
    s1 -->|"One result for each run, kept with what produced it, and the outcome of each case"| s2
    s3 -->|"For a proposed run: whether it may proceed, and the reason where it is declined. For results already kept: which no longer describe their implementation, and which of those are worth renewing"| s1
    s4 -->|"For each worse implementation, whether the metric rated it lower"| s1
    s5 -->|"For each result: current or overtaken, the reason naming what changed and which part owns it, and what changed that was judged not to bear on the result"| s3
    s6 -->|"For each candidate and dimension: a grade from A to D, the concerns raised, and the one measurement of one's own that would settle the question. Candidates can be ordered by dimension and compared with one's own results"| s3
```
