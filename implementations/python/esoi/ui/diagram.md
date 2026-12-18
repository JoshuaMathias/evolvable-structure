These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: ESOI User Interface

An owner reaches the framework from where they are when the entry fits their present moment and the order of the work follows from it. Start where the owner is gives each owner the best entry, beginning with their whole life and then each new intention underneath the intention it serves. Follow application steps gives the order of the work, in the author's own steps. Both are made of the framework's own solutions, so the path improves as their metrics improve them. Follow application steps begins, for any person who lacks what a topic needs, with Learn ESOI, which explains just that topic and is run only when the context-sufficiency judge says the person lacks it. Follow application steps then turns, for each intent, to Define the intent, which states the intent that the specifications are written under. Follow application steps next relies on Write specifications, once for the problems, which say what is true today under that intent, then for the ideals, which state what opposes each critical problem, then for the solutions, which say how the problems are addressed toward the ideals. Each type needs the one before it, and what reuse finds while the solutions are written can send the work back to an earlier type, until a pass adds or changes nothing or the owner says it is done. Follow application steps then depends, for the metric, on Apply measures, which decides what best means for the solution written. Last, Follow application steps hands the planned solution over to Write the implementations, which gives it ways to compete on its metric.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Follow application steps<br/>(the-steps)"]
    s1["Apply measures<br/>(apply-measures)"]
    s2["Define the intent<br/>(define-intent)"]
    s3["Learn ESOI<br/>(learn-esoi)"]
    s4["Write the implementations<br/>(write-implementations)"]
    s1 -->|"metric, cases, cascade, blind_spots, confirmation"| s0
    s2 -->|"intent, served, timeframe, index_match"| s0
    s3 -->|"explanation"| s0
    s4 -->|"implementations, alternatives, ready_to_measure"| s0
```
