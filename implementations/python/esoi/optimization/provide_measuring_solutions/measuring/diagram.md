These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Measuring Solutions

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Measuring Solutions connect
    accDescr: 3 solutions and 2 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Measure change quality<br/>(measure-change-quality)"]
    s1["Measure screen quality<br/>(measure-screen-quality)"]
    s2["Measure structure fit<br/>(measure-structure-fit)"]
    s1 -->|"understood, arranged, worded, passed, says, mend"| s0
    s2 -->|"belongs, builds, score, passed"| s0
```

The same in words:

- Measure screen quality gives understood, arranged, worded, passed, says, mend to Measure change quality
- Measure structure fit gives belongs, builds, score, passed to Measure change quality
