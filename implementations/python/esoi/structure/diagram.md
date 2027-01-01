These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: Structure Tools

An intent keeps the benefit of what is built on it when one network says what stays, what may change and what comes next, and when that network is known to be sound after every change. Hold intent specifications holds the network, in which each solution's specification stays stable for those who depend on it, its implementations may change, and its milestones give the next priority. It takes the fields of every specification from the author's templates through Follow the specification template, so a refinement of the templates reaches everything written to them. It leaves what is built to state its own facts through Derive facts from what is built, so no one specifies them a second time. Adopt solutions defined elsewhere lets an intent build on solutions defined under another intent, and resolves each reference against the specifications in Hold intent specifications. Map parts to purposes gives every part of what is built a solution it serves, which it reads from Hold intent specifications, so a change of intent shows the parts it touches. Check the structure rules verifies on every change that the whole is still sound. It reads the network from Hold intent specifications, the fields a specification must have from Follow the specification template, and the solution each part serves from Map parts to purposes. It then reports where the work is divided worst, which it learns from Assess how a structure divides work, without stopping a change for it. It verifies that the pages people read and correct, and the tables they review, still say what the specifications say, through Display specifications readably, Correct specifications in place and Review intents with their results. It verifies each metric's tiers through Compare implementations by metric, and each selected implementation through Select implementations by context. Distribute guidance delivers the author's current guidance, whole and safe to share, to every project that adopts the library's standards, so a project benefits from the standards without copying them. Weigh structure against its cost keeps all of this worth its cost by weighing each rule that Check the structure rules runs against the mistakes the rule prevents. Provide evolvable approaches gives each solution an approach that lets its implementations change without disturbing those who depend on it, and Adopt solutions defined elsewhere follows each solution to the approach it names. Reach an intended state is the job that every strategy in any field carries out, so an intent of any kind can apply it from here.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of Structure Tools connect
    accDescr: 9 solutions and 10 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Hold intent specifications<br/>(intent-registry)"]
    s1["Adopt solutions defined elsewhere<br/>(library-adoption)"]
    s2["Map parts to purposes<br/>(ownership-map)"]
    s3["Provide evolvable approaches<br/>(provide-evolvable-approaches)"]
    s4["Weigh structure against its cost<br/>(structure-budget)"]
    s5["Check the structure rules<br/>(structure-check)"]
    s6["Assess how a structure divides work<br/>(structure-quality)"]
    s7["Derive facts from what is built<br/>(specify-from-code)"]
    s8["Follow the specification template<br/>(template-sync)"]
    s0 -->|"specification_network"| s1
    s0 -->|"specification_network"| s2
    s0 -->|"specification_network"| s5
    s1 -->|"unresolved_references, root_descriptions"| s3
    s2 -->|"part_ownership, solution_parts"| s5
    s5 -->|"departures"| s4
    s6 -->|"quality_number, quality_scores, flagged_qualities, worst_places"| s5
    s7 -->|"unspecified_facts, written_specifications"| s0
    s8 -->|"field_lists, mismatch_report"| s0
    s8 -->|"field_lists, mismatch_report"| s5
```

The same in words:

- Hold intent specifications gives specification network to Adopt solutions defined elsewhere
- Hold intent specifications gives specification network to Map parts to purposes
- Hold intent specifications gives specification network to Check the structure rules
- Adopt solutions defined elsewhere gives unresolved references, root descriptions to Provide evolvable approaches
- Map parts to purposes gives part ownership, solution parts to Check the structure rules
- Check the structure rules gives departures to Weigh structure against its cost
- Assess how a structure divides work gives quality number, quality scores, flagged qualities, worst places to Check the structure rules
- Derive facts from what is built gives unspecified facts, written specifications to Hold intent specifications
- Follow the specification template gives field lists, mismatch report to Hold intent specifications
- Follow the specification template gives field lists, mismatch report to Check the structure rules
