These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Calibrated Likelihood

Calibrate likelihoods makes a metric's result a probability in the statistical sense. It starts from a stated prior (the base rate), updates on the metric's own results and on recorded outcomes, and reports the result with its uncertainty and base rate, so results mean the same chance across metrics. Calibrate likelihoods checks results against what people did with them by reading Observe outcomes of results.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Calibrated Likelihood connect
    accDescr: 2 solutions and 1 arrow. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Calibrate likelihoods<br/>(likelihood-calibration)"]
    s1["Observe outcomes of results<br/>(outcome-observation)"]
    s1 -->|"outcome_class, share_replaced, amount_added"| s0
```

The same in words:

- Observe outcomes of results gives outcome class, share replaced, amount added to Calibrate likelihoods
