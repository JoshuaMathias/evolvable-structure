These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Calibrated likelihood

Likelihood calibration makes a metric's result a probability in the statistical sense: it starts from a stated prior (the base rate), updates on the metric's own results and on recorded outcomes, and reports the result with its uncertainty and base rate, so results mean the same chance across metrics. Likelihood calibration calibrates results against what people did with them by reading Outcome observation.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Likelihood calibration<br/><i>likelihood-calibration</i>"]
    s1["Outcome observation<br/><i>outcome-observation</i>"]
    s1 -->|"Per result, its outcome class and, for an edit, the share of the result removed or replaced and the amount added"| s0
```
