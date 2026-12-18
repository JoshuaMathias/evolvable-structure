These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Structure Tools

An intent keeps the benefit of what is built on it when one network says what stays, what may change and what comes next, and when that network is known to be sound after every change. Intent registry holds the network, in which each solution's specification stays stable for those who depend on it, its implementations may change, and its milestones give the next priority. It takes the fields of every specification from the author's templates through Template following, so a refinement of the templates reaches everything written to them. It leaves what is built to state its own facts through Fact derivation, so no one specifies them a second time. Solution adoption lets an intent build on solutions defined under another intent, and it resolves each reference against the specifications that Intent registry holds. Purpose map gives every part of what is built a solution it serves, which it reads from Intent registry, so a change of intent shows the parts it touches. Structure check verifies on every change that the whole is still sound. It reads the network from Intent registry, the fields a specification must have from Template following, and the solution each part serves from Purpose map. It then asks Division quality how well the work is divided and reports where the division is worst, without stopping a change for it. It verifies that the pages people read and correct, and the tables they review, still say what the specifications say, through Readable specifications, Specification correction and Review tracker. It verifies each metric's tiers as Cascading comparison reads them, and each selected implementation as Contextual selection resolves it. Guidance distribution delivers the author's current guidance, whole and safe to share, to every project that adopts the library's standards, so a project benefits from the standards without copying them. Structure weighing keeps all of this worth its cost by weighing each rule that Structure check runs against the mistakes the rule prevents. Because each solution's milestones are held in the network in order, the next highest priority improvement is shown from the network alone, and because each of these solutions has a metric of its own, the structure improves by the same means it gives everything built on it.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Intent registry<br/>(intent-registry)"]
    s1["Solution adoption<br/>(library-adoption)"]
    s2["Purpose map<br/>(ownership-map)"]
    s3["Structure weighing<br/>(structure-budget)"]
    s4["Structure check<br/>(structure-check)"]
    s5["Division quality<br/>(structure-quality)"]
    s6["Fact derivation<br/>(specify-from-code)"]
    s7["Template following<br/>(template-sync)"]
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s1
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s2
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s4
    s2 -->|"For each part, its group and the solutions it serves; for each solution, the parts that exist for it"| s4
    s4 -->|"Each departure from a rule, with the rule, where it is and what would resolve it"| s3
    s5 -->|"One number from 0 to 1, the score of each quality, the qualities flagged and the worst places of each"| s4
    s6 -->|"The facts stated by what is built and not yet specified, and the specifications written from them"| s0
    s7 -->|"The list of fields for each type of specification, and a report where that list no longer matches the author's templates"| s0
    s7 -->|"The list of fields for each type of specification, and a report where that list no longer matches the author's templates"| s4
```
