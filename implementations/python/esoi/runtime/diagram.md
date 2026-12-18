These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: ESOI Runtime

Four solutions build on one another. Contextual selection serves each use with the most specific choice made for its context, and otherwise with the solution's default. The decision of which implementation is best is made outside this intent, by the solution's authoritative metric, and written into the solution's specification. Contextual selection reads that default from the specifications that Intent registry holds, at the moment of use, so a newly selected implementation serves every use with no dependent changing. Assembly by interface composes a system from parts that state each need as a solution's interface. It reads those needs and the defaults from the specifications in Intent registry, obtains the part for each need from Contextual selection in the context the system states at start, and refuses to start when a need can't be met, so each dependency is known as it forms and a newly selected implementation enters the whole system at once. Dependent verification lets a system built on another's solutions know that it still depends on them soundly. It reads from Contextual selection what each of the two systems now selects and holds, and from Assembly by interface the choices the dependent system inherits and the reason for each one it makes differently. It judges each newly selected implementation by the dependent system's own metric, through Real measurement and Cascading comparison. Each alternative is measured as it would be served here, so a result describes what dependents receive. Reuse unchanged outputs spares a caller the cost of recomputing an output that would come out the same, such as a derived assumption, and tells whoever recorded the output when it changes. A contribution made once to a solution thereby reaches every use, every assembled system and every dependent system, and the owner of each can see which implementation serves it and why.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Assembly by interface<br/>(assemble-by-name)"]
    s1["Dependent verification<br/>(consumer-check)"]
    s2["Contextual selection<br/>(implementation-selection)"]
    s0 -->|"The assembled system"| s1
    s2 -->|"The implementation that serves the use, and the choice that led to it"| s0
    s2 -->|"The implementation that serves the use, and the choice that led to it"| s1
```
