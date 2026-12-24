These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Measurement Quality

Rate a measure's specification holds every measure to the vision and is the intent's authoritative metric, and it makes its result a probability in the statistical sense, with its uncertainty, through the sub-intent Calibrated Likelihood. Define rating scales gives a rater levels that each state a degree of that likelihood the rater can check. It checks that two raters reach the same level through Compare second readings, and the rating of a measure is also put to a second reading, to count how far that rating repeats. Define rating scales lets one measure serve every intent where a solution plays the same role, by calling Apply a measure across intents, each application saying what each level means for its own role and ideals. Measure content representation is the first measure built this way. Whether a measure splits is decided only when a role shows a different definition of best. Set measure priorities from ideals decides how strongly each of a solution's measures counts and how certain each stage of its cascade must be, from the evidence standard set by Settle what counts as evidence and the owner's four values. Weigh metric parts turns what Set measure priorities from ideals decides into the weights, level meanings and pass bars of metrics. Hold knowledge in context stores each knowledge row together with the perspective and context in which it holds.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Measurement Quality connect
    accDescr: 6 solutions and 5 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Settle what counts as evidence<br/>(epistemology)"]
    s1["Rate a measure's specification<br/>(measure-rating)"]
    s2["Set measure priorities from ideals<br/>(measurement-philosophy)"]
    s3["Apply a measure across intents<br/>(metric-application)"]
    s4["Define rating scales<br/>(rating-scales)"]
    s5["Compare second readings<br/>(second-reading)"]
    s0 -->|"data_bound, comparison, confidence, error_spent_per_look, switching_tier, finest_difference, pass_certainty, perspectives, context, share_reasons, bias_offsets"| s2
    s3 -->|"applied_scale"| s4
    s4 -->|"form_problems, rating_quality"| s1
    s5 -->|"agreement, agreement_range, disagreed_cases, kappa, kappa_range"| s1
    s5 -->|"agreement, agreement_range, disagreed_cases, kappa, kappa_range"| s4
```

The same in words:

- Settle what counts as evidence gives data bound, comparison, confidence, error spent per look, switching tier, finest difference, pass certainty, perspectives, context, share reasons, bias offsets to Set measure priorities from ideals
- Apply a measure across intents gives applied scale to Define rating scales
- Define rating scales gives form problems, rating quality to Rate a measure's specification
- Compare second readings gives agreement, agreement range, disagreed cases, kappa, kappa range to Rate a measure's specification
- Compare second readings gives agreement, agreement range, disagreed cases, kappa, kappa range to Define rating scales
