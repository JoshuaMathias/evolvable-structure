These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Structure Tools

An intent keeps the benefit of what is built on it when one network says what stays, what may change and what comes next, and when that network is known to be sound after every change. Hold intent specifications holds the network, in which each solution's specification stays stable for those who depend on it, its implementations may change, and its milestones give the next priority. It takes the fields of every specification from the author's templates through Follow the specification template, so a refinement of the templates reaches everything written to them. It leaves what is built to state its own facts through Derive facts from what is built, so no one specifies them a second time. Adopt solutions defined elsewhere lets an intent build on solutions defined under another intent, and resolves each reference against the specifications in Hold intent specifications. Map parts to purposes gives every part of what is built a solution it serves, which it reads from Hold intent specifications, so a change of intent shows the parts it touches. Check the structure rules verifies on every change that the whole is still sound. It reads the network from Hold intent specifications, the fields a specification must have from Follow the specification template, and the solution each part serves from Map parts to purposes. It then reports where the work is divided worst, which it learns from Assess how a structure divides work, without stopping a change for it. It verifies that the pages people read and correct, and the tables they review, still say what the specifications say, through Display specifications readably, Correct specifications in place and Review intents with their results. It verifies each metric's tiers through Compare implementations by metric, and each selected implementation through Select implementations by context. Distribute guidance delivers the author's current guidance, whole and safe to share, to every project that adopts the library's standards, so a project benefits from the standards without copying them. Weigh structure against its cost keeps all of this worth its cost by weighing each rule that Check the structure rules runs against the mistakes the rule prevents.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Hold intent specifications<br/>(intent-registry)"]
    s1["Adopt solutions defined elsewhere<br/>(library-adoption)"]
    s2["Map parts to purposes<br/>(ownership-map)"]
    s3["Weigh structure against its cost<br/>(structure-budget)"]
    s4["Check the structure rules<br/>(structure-check)"]
    s5["Assess how a structure divides work<br/>(structure-quality)"]
    s6["Derive facts from what is built<br/>(specify-from-code)"]
    s7["Follow the specification template<br/>(template-sync)"]
    s0 -->|"specification_network"| s1
    s0 -->|"specification_network"| s2
    s0 -->|"specification_network"| s4
    s2 -->|"part_ownership, solution_parts"| s4
    s4 -->|"departures"| s3
    s5 -->|"quality_number, quality_scores, flagged_qualities, worst_places"| s4
    s6 -->|"unspecified_facts, written_specifications"| s0
    s7 -->|"field_lists, mismatch_report"| s0
    s7 -->|"field_lists, mismatch_report"| s4
```
