These are ESOI records rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those records, not this page.

# Solution diagram: ESOI library's understanding tools

Understanding is how ESOI reaches the people and agents who apply it. The Standard teaches anyone how a solution is shaped and how a project adopts it, with templates to fill in by hand, and for the order of the work it relies on The ESOI Steps. The Standard also ships the author's skill through Skill Distribution, which publishes a complete public copy that cannot leak or go stale. ESOI Applied to AI Behaviour gives an agent the principles as standing instructions and measures, case by case, whether its replies act on them, asking the ESOI Behaviour Judge to grade what a pattern cannot settle. When a reader needs one part of a project, three parts help. Readable Records gives every intent folder a page made from its records. Spec Search finds the records and standards a request concerns. The Local ESOI Index says which projects apply ESOI and where to look first in each. When a matter concerns several solutions, Solution Consideration forms one prompt per solution and per parent level from the records each connects to, so every solution gets its own consideration. Solution Consideration asks Solution Relevance which solutions a matter concerns, and Solution Relevance ranks them with the records Spec Search finds. The Review Tracker puts the whole intent network and its latest results in front of a reviewer and carries the reviewer's edits back to the records, so people steer by metrics without reading the code. Remote Copy Sync keeps an intent's records in step, both ways, with a copy that people edit in another system, so a person corrects a record where they already work. Specification Writing rates each record against its owner's intent before work proceeds from it, on the one scale every record type shares, recorded through the Implementation Leaderboard.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["ESOI applied to AI behaviour<br/><i>esoi-for-ai</i>"]
    s1["Readable Specifications<br/><i>readable-records</i>"]
    s2["Solution consideration<br/><i>solution-consideration</i>"]
    s3["Solution relevance<br/><i>solution-relevance</i>"]
    s4["Spec Search<br/><i>spec-search</i>"]
    s5["Specification correction<br/><i>specification-correction</i>"]
    s6["Framework guidance<br/><i>the-standard</i>"]
    s7["ESOI behaviour judge<br/><i>esoi-behaviour-judge</i>"]
    s8["Guidance distribution<br/><i>skill-distribution</i>"]
    s9["Application steps<br/><i>the-steps</i>"]
    s1 -->|"An overview page of the intent in each folder that holds specifications, and the form in which each field of a specification is shown"| s5
    s3 -->|"Solutions best first, each with a score and the specifications that brought it"| s2
    s4 -->|"The specifications that bear on the task, best first, each with what it connects to; which stage proposed each; how many times the judge was called; and an indication when nothing bears on the task"| s3
    s7 -->|"A verdict, pass or fail, with its reason in one line"| s0
    s8 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s6
    s9 -->|"The next step, until the intent is specified, built, measured and its best implementation selected"| s6
```
