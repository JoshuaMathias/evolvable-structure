These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Measurement Quality

Measure rating holds every measure to the vision, and is the intent's authoritative metric; Measure rating makes its result a probability in the statistical sense, with its uncertainty, through the sub-intent Calibrated likelihood. Measure rating rates a measure on levels that Rating scales make a stated degree of that likelihood a rater can check. Rating scales check that two raters reach the same level through the Second reading; Measure rating also puts its own rating to the Second reading, to count how far that rating repeats. Rating scales let one measure serve every intent where a solution plays the same role by calling Metric application, each application saying what each level means for its own role and ideals. Content representation is the first measure built this way. Whether a measure splits is decided only when a role shows a different definition of best. Measurement philosophy decides how strongly each of a solution's measures counts and how certain each stage of its cascade must be, by taking the evidence standard that Epistemology decides from the owner's four values. Weighing takes the priorities that Measurement philosophy decides and turns them into the weights, level meanings and pass bars of metrics. Contextual knowledge stores each knowledge row together with the perspective and context in which it holds.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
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
