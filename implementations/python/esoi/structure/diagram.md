These are ESOI records rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those records, not this page.

# Solution diagram: ESOI library's structure tools

An intent's structure keeps the benefit of everything built on it when what stays is kept apart from what changes, and when the whole is known to be sound after each change. Intent registry holds the intent's specifications as one connected source of truth, which is what stays. It takes the form of every specification from the author's templates through Template sync, so a refinement of the form reaches everything written in it. It leaves what is built to state its own facts through Specification from code, so no one specifies them a second time. Library adoption lets an intent build on solutions defined elsewhere, and it resolves each reference against the specifications that Intent registry holds. Ownership map gives every part of what is built a solution it serves. Structure check verifies on every change that the network is still whole. It reads from Ownership map which solution each part serves, and it reads from Template sync which fields a specification must have. It also asks Structure quality how well the work is divided, and reports the places that score low. Structure budget keeps all of this worth its cost, and it weighs each rule that Structure check runs against the mistakes the rule has caught. What stays is thereby small, sound and worth keeping, and every implementation around it is free to change.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Intent registry<br/><i>intent-registry</i>"]
    s1["Library adoption<br/><i>library-adoption</i>"]
    s2["Ownership map<br/><i>ownership-map</i>"]
    s3["Structure budget<br/><i>structure-budget</i>"]
    s4["Structure check<br/><i>structure-check</i>"]
    s5["Structure quality<br/><i>structure-quality</i>"]
    s6["Specification from code<br/><i>specify-from-code</i>"]
    s7["Template sync<br/><i>template-sync</i>"]
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s1
    s2 -->|"For each file, the component that owns it and the solutions it serves; the generated index of components"| s4
    s4 -->|"A list of findings, each led by its rule and place with the next action, and an exit code"| s3
    s5 -->|"One balanced number from 0 to 1, the score of each quality, the qualities flagged and the worst places of each"| s4
    s6 -->|"What is declared and not yet specified, the specifications written, and for a new solution its specification, a skeleton of its code and a place for its evaluation"| s0
    s7 -->|"The list of fields for each type of specification, as every tool reads it"| s0
    s7 -->|"The list of fields for each type of specification, as every tool reads it"| s4
```
