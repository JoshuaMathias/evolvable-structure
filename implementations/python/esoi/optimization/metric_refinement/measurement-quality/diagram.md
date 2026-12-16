These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Measurement quality

Measure rating holds every measure to the vision, and is the intent's authoritative metric; Measure rating makes its result a probability in the statistical sense, with its uncertainty, through the sub-intent Calibrated likelihood. Measure rating rates a measure on levels that Rating scales make a stated degree of that likelihood a rater can check. Rating scales check that two raters reach the same level through Second reading. Measure rating counts how far a rating repeats by asking Second reading whether another reader agrees. Rating scales let one measure serve every intent where a solution plays the same role by calling Metric application, each application saying what each level means for its own role and ideals. Content representation is the first measure built this way. Whether a measure splits is decided only when a role shows a different definition of best.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measure rating<br/><i>measure-rating</i>"]
    s1["Rating scales<br/><i>rating-scales</i>"]
    s2["Metric application<br/><i>metric-application</i>"]
    s3["Second reading<br/><i>second-reading</i>"]
    s1 -->|"Form problems from the check; a rating-quality rating"| s0
    s2 -->|"A scale that rates on the measure's values with the application's meanings"| s1
    s3 -->|"The disagreement rate with its interval, valid at every look when sequential stopping is used; the cases they disagreed on"| s0
    s3 -->|"The disagreement rate with its interval, valid at every look when sequential stopping is used; the cases they disagreed on"| s1
```
