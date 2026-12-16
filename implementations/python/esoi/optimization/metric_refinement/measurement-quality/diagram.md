These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Measurement quality

Measure rating holds every measure to the vision: does its result reflect how likely the measured solution fulfills its role toward its intent's ideals, repeatably and at a cost that buys a distinction; it is the intent's authoritative metric. Likelihood calibration makes that result a probability in the statistical sense: calibrated against recorded outcomes, with its uncertainty and base rate, so results mean the same chance across metrics. Rating scales make each rated level a stated degree of that likelihood a rater can check. Metric application lets one measure serve every intent where a solution plays the same role, each application saying what each level means for its own role and ideals. Content representation is the first measure built this way: how likely a piece of content fulfills its role of conveying its owner's meaning to its audience. Whether a measure splits (per medium, per problem) is decided only when a role shows a different definition of best. Measure rating counts how far a rating repeats by asking Second reading whether another reader agrees. Rating scales check that two raters reach the same level through Second reading. Likelihood calibration calibrates results against what people did with them by reading Outcome observation.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Measure rating<br/><i>measure-rating</i>"]
    s1["Rating scales<br/><i>rating-scales</i>"]
    s2["Metric application<br/><i>metric-application</i>"]
    s3["Likelihood calibration<br/><i>likelihood-calibration</i>"]
    s4["Second reading<br/><i>second-reading</i>"]
    s5["Outcome observation<br/><i>outcome-observation</i>"]
    s1 -->|"Form problems from the check; a rating-quality rating"| s0
    s2 -->|"A scale that rates on the measure's values with the application's meanings"| s1
    s4 -->|"The disagreement rate with its interval, valid at every look when sequential stopping is used; the cases they disagreed on"| s0
    s4 -->|"The disagreement rate with its interval, valid at every look when sequential stopping is used; the cases they disagreed on"| s1
    s5 -->|"Per result, its outcome class and, for an edit, the share of the result removed or replaced and the amount added"| s3
```
