These are ESOI specifications rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those specifications, not this page.

# Solution diagram: ESOI Runtime

Four solutions build on one another. Select implementations by context serves each use with the most specific choice made for its context, and otherwise with the solution's default. The decision of which implementation is best is made outside this intent, by the solution's authoritative metric, and written into the solution's specification. Select implementations by context reads that default, at the moment of use, from the specifications kept by Hold intent specifications, so a newly selected implementation serves every use with no dependent changing. Assemble systems by interface composes a system from parts that state each need as a solution's interface. It reads those needs and the defaults from Hold intent specifications, and obtains the part for each need from Select implementations by context in the context the system states at start. It refuses to start when a need can't be met, so each dependency is known as it forms and a newly selected implementation enters the whole system at once. Verify dependent systems lets a system built on another's solutions know that it still depends on them soundly. It reads from Select implementations by context what each of the two systems now selects and holds, and from Assemble systems by interface the choices the dependent system inherits and the reason for each it makes differently. It judges each newly selected implementation by the dependent system's own metric, through Measure implementations on real cases and Compare implementations by metric. Each alternative is measured as it would be served here, so a result describes what dependents receive. Reuse unchanged outputs spares a caller the cost of recomputing an output that would come out the same, such as a derived assumption, and tells whoever recorded the output when it changes.

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Assemble systems by interface<br/>(assemble-by-name)"]
    s1["Verify dependent systems<br/>(consumer-check)"]
    s2["Select implementations by context<br/>(implementation-selection)"]
    s0 -->|"assembled_system"| s1
    s2 -->|"serving_implementation, leading_choice"| s0
    s2 -->|"serving_implementation, leading_choice"| s1
```
