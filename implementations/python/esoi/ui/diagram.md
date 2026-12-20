These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: ESOI User Interface

An owner reaches the framework from where they are when the entry fits their present moment and the order of the work follows from it. Start where the owner is gives each owner the best entry, beginning with their whole life and then each new intention underneath the intention it serves. Follow application steps gives the order of the work, in the author's own steps. Both are made of the framework's own solutions, so the path improves as their metrics improve them. Follow application steps begins, for any person who lacks what a topic needs, with Learn ESOI, which explains just that topic and is run only when the context-sufficiency judge says the person lacks it. Follow application steps then turns, for each intent, to Define the intent, which states the intent that the specifications are written under. Follow application steps next relies on Brainstorm specifications to propose one-liners for a type and on Write specifications to write full fields for what the owner kept. Follow application steps repeats them as a loop in which each iteration decides what is next to specify, does only that step and takes the owner's feedback on just that output, so the order is not fixed and the loop ends when the owner confirms the whole set. Follow application steps relies on Review intents with their results and on Correct specifications in place for that feedback. Last, once the specifications are confirmed, Follow application steps hands the solutions over to Write the implementations, which gives each of them ways to compete on its metric, driven by the intent's next milestone.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Start where the owner is<br/>(start-where-owner-is)"]
    s1["Specify an integrated self<br/>(specify-integrated-self)"]
    s2["Follow application steps<br/>(the-steps)"]
    s3["Define the intent<br/>(define-intent)"]
    s4["Learn ESOI<br/>(learn-esoi)"]
    s5["Write the implementations<br/>(write-implementations)"]
    s1 -->|"top_intent"| s0
    s3 -->|"intent, served, timeframe, index_match"| s2
    s4 -->|"explanation"| s2
    s5 -->|"implementations, alternatives, ready_to_measure"| s2
```
