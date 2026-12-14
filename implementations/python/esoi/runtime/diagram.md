These are ESOI records rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those records, not this page.

# Solution diagram: ESOI library's runtime tools

Everything that depends on a solution uses its best implementation without changing when each use is resolved at the moment of use, whole systems are composed the same way, and a system built on another's solutions can tell that it is still sound. Contextual selection serves every use of a solution with the implementation selected as best for its context, and refuses a choice that names no known implementation. Assembly by interface composes a system from parts that depend only on each other's interfaces, and it obtains the part for each interface from Contextual selection, so a newly selected implementation enters the whole system at once. Dependent verification keeps a system built on another's solutions sound and current with them. It compares what the system holds with what Contextual selection now serves at the source, and it reads the selections the system inherits from the way Assembly by interface composed it. It judges each newly selected implementation by the dependent system's own metric, through Real measurement and Cascading comparison. A contribution made once to a solution thereby reaches every use, every assembled system and every dependent system, and each can see that it did.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Assembly by interface<br/><i>assemble-by-name</i>"]
    s1["Dependent verification<br/><i>consumer-check</i>"]
    s2["Contextual selection<br/><i>implementation-selection</i>"]
    s0 -->|"The assembled system: each solution's part with its needs met, the implementation chosen for it and the reason, unchangeable once built"| s1
    s2 -->|"The implementation that serves the use, and the choice that led to it"| s0
    s2 -->|"The implementation that serves the use, and the choice that led to it"| s1
```
