These are ESOI records rendered as a diagram (evolvable structure that optimizes intent). This page is generated from the solutions' outputs and the implementations' `uses_solution_ids` by `esoi diagram`; edit those records, not this page.

# Solution diagram: ESOI library's structure tools

Structure keeps a project's records and code one true and lean whole. The Intent Registry holds every problem, ideal, solution, implementation and metric as linked records beside the code they describe. It takes its fields from the author's template through Template Sync and fills the rows the code already declares through Specify from the Code, leaving a person's words untouched. The Ownership Map ties every file to the solution it serves, so code that serves nothing has nowhere to hide. Structure Check runs every rule on each change, reading the files the Ownership Map assigns and the fields Template Sync reads from the template, and reports each finding by rule and path with the next action. Structure Check also hands the code and records to Structure Quality, which scores how well the work is divided into solutions (one job each, small and simple parts, connections only through declared entry points or the project's shared kernel, no copied code, a used public surface, behavior kept) as one balanced number with the worst offenders named, and Structure Check reports each part that scores low as an advisory finding. Library Adoption lets a repository refer to a solution another library's records define instead of copying them, resolving each reference through the Intent Registry's records so no job is described twice. Structure Budget weighs what the rules that Structure Check runs cost each change against the real mistakes they catch, admits a new rule only with the mistake that justifies it, and prunes what stops paying.

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Intent Registry<br/><i>intent-registry</i>"]
    s1["Library Adoption<br/><i>library-adoption</i>"]
    s2["Ownership Map<br/><i>ownership-map</i>"]
    s3["Structure Budget<br/><i>structure-budget</i>"]
    s4["Structure Check<br/><i>structure-check</i>"]
    s5["Structure Quality<br/><i>structure-quality</i>"]
    s6["Specify from the Code<br/><i>specify-from-code</i>"]
    s7["Template Sync<br/><i>template-sync</i>"]
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s1
    s2 -->|"For each file, the component that owns it and the solutions it serves; the generated index of components"| s4
    s4 -->|"A list of findings, each led by its rule and place with the next action, and an exit code"| s3
    s5 -->|"One balanced number from 0 to 1, the score of each quality, the qualities flagged and the worst places of each"| s4
    s6 -->|"What is declared and not yet specified, the specifications written, and for a new solution its specification, a skeleton of its code and a place for its evaluation"| s0
    s7 -->|"The list of fields for each type of specification, as every tool reads it"| s0
    s7 -->|"The list of fields for each type of specification, as every tool reads it"| s4
```
