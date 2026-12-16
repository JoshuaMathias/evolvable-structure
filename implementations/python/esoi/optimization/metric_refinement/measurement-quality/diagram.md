These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Measurement quality

Draft (2026-12-15), for Joshua: Measure rating judges any measure for validity, reliability and economy, and is the intent's authoritative metric. Rating scales and Metric application are the two ways a measure is made reusable: a scale whose every level is defined, and an application that answers the measure's parameters with its own meaning per value. Content representation is the first measure built on them. Which measures split into separate solutions (per medium, per problem) is decided here only when a problem shows a different definition of best.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measure rating<br/><i>measure-rating</i>"]
    s1["Rating scales<br/><i>rating-scales</i>"]
    s2["Metric application<br/><i>metric-application</i>"]
    s1 -->|"Form problems from the check; a rating-quality rating"| s0
    s2 -->|"A scale that rates on the measure's values with the application's meanings"| s1
```
