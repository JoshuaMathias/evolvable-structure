These are ESOI records rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those records, not this page.

# Solution diagram: ESOI library's optimization tools

Optimization is how a project comes to run its best implementation on evidence. The Measurement Harness runs each implementation through the shipped code on its solution's cases and records every result with its commit, cases and cost, and it shows through Discriminating Cases that those cases can fail a naive implementation. The Measurement Harness leaves the decision to run to When Metrics Are Run, which says whether a run is worth what it costs. When Metrics Are Run relies on the answer of Know What a Result Measures to tell whether the code a result measured has changed, and it consults Grade Public Evidence before paying to measure what others already have. Grade Public Evidence reads the standings of the Implementation Leaderboard to weigh what others measured. The Measurement Harness hands its rows to the Implementation Leaderboard, which turns them into an honest verdict, calling a winner only beyond the noise. Promote the Winner switches a selection when the Implementation Leaderboard shows a clear winner among the rows the Measurement Harness recorded, or proposes the switch when a person must approve it. Keep a Metric Record reads the relevant metric before and after each piece of work and keeps both readings, so progress is judged from a ledger rather than a closing message.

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
