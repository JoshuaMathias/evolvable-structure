# Records of structure

**ESOI library's structure tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### structure

<!-- esoi-base: name=79d079cc vision_statement=1117486a implements=acaf75fc opportunities=3a813a67 description=9b3e0620 advantages=28f9eb41 disadvantages=fa0f657a artifacts=45e8fe41 solution_coherence=857b2b0c -->

**Name**: ESOI library's structure tools

**Vision statement**: An intent's structure keeps the benefit of everything built on it as the intent changes.

**Implements**: [esoi-structure](../RECORDS.md#esoi-structure) (Evolvable structure)

**Opportunities**: A structure that verifies and measures itself could be kept almost entirely by AI.

**Description**: An open-source library of automation tools and documentation, applicable to any system and intent. It holds an intent's specifications as a network kept beside what they describe, with sub-intents arising as implementations of solutions. The specification templates and the ways specifications connect are what stays stable, and every implementation is changeable. It traces everything implemented to the solution it serves, verifies on each change that the network is whole and consistent against a set of rules, and reports what falls short with the next action to take. It measures the quality of the structure itself, and lets an intent build on solutions defined elsewhere instead of defining them again.

**Advantages**: Because verification is automatic and names the next action, AI can keep a structure consistent and improving with little human input. The same tools serve any intent whose specifications are kept in the library's layout, so what one use teaches improves the tools for all. Each rule is kept only while what it catches is worth what it costs, so the structure does not grow for its own sake.

**Disadvantages**: It verifies form and connection, not meaning: a structure can pass every check and still specify the wrong thing. Its tracing of what exists to solutions works on the files of a repository; what an intent holds elsewhere is structured by hand. Its conventions and layout must be adopted, and the rules it enforces can constrain a structure that would be better shaped differently.

**Artifacts**:
- [implementations/python/esoi/structure/flow.py::StructureFlow](flow.py) | the entry that calls each tool in turn, run as esoi.run("esoi-structure", ".")
- [implementations/python/esoi/structure/](.) | the tools themselves, one folder per solution
- $ esoi check | verifies an intent's specifications and what is built from them
- $ esoi structure-quality | measures how well the work is divided into solutions
- $ esoi template sync | follows the specification templates as they change
- [esoi/standards/](../../../../esoi/standards) | the rules, each with the risk it mitigates

**Solution coherence**: Structure keeps a project's records and code one true and lean whole. The Intent Registry holds every problem, ideal, solution, implementation and metric as linked records beside the code they describe. It takes its fields from the author's template through Template Sync and fills the rows the code already declares through Specify from the Code, leaving a person's words untouched. The Ownership Map ties every file to the solution it serves, so code that serves nothing has nowhere to hide. Structure Check runs every rule on each change, reading the files the Ownership Map assigns and the fields Template Sync reads from the template, and reports each finding by rule and path with the next action. Structure Check also hands the code and records to Structure Quality, which scores how well the work is divided into solutions (one job each, small and simple parts, connections only through declared entry points or the project's shared kernel, no copied code, a used public surface, behavior kept) as one balanced number with the worst offenders named, and Structure Check reports each part that scores low as an advisory finding. Library Adoption lets a repository refer to a solution another library's records define instead of copying them, resolving each reference through the Intent Registry's records so no job is described twice. Structure Budget weighs what the rules that Structure Check runs cost each change against the real mistakes they catch, admits a new rule only with the mistake that justifies it, and prunes what stops paying.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### prob-purposeless-oversized-code

<!-- esoi-base: name=fd98e69a description=b56dea8e who_has_it=8f6db646 significance=f7379bcd impediment=0c5278c8 constraints=d857bd9e workarounds=c7df57a3 solution_ids=12f585bc ideal_ids=35f225b7 parent_problem_ids=4013cee1 -->

**Name**: Purpose untraceable

**Description**: Parts of what is built can no longer be traced to a purpose they serve, and they are kept and keep growing because what removing them would cost is unknown.

**Who has it**: Intent owners, and those who must understand what is built in order to change it.

**Significance**: On one extreme, everything is kept, and each part without a purpose costs attention, upkeep and risk while hiding the parts that matter; on the other extreme, a part is removed whose purpose was real but unstated, and what depended on it fails.

**Impediment**: What is built accumulates faster than it is pruned, and a purpose that was not specified when a part was made is rarely recovered afterwards.

**Constraints**: Trace every part of what is built to a solution it serves, as the part is made. Make a part that serves no solution evident, so that removing it is a routine decision. Require less effort to keep the trace than the trace returns.

**Workarounds**: Asking whoever made a part, periodic clean-up, assigning each part an owner, and leaving in place whatever is not understood.

**Solution ids**:
- [ownership-map](ownership_map/RECORDS.md#ownership-map) (Ownership Map)
- [structure-check](structure_check/RECORDS.md#structure-check) (Structure Check)
- [esoi-structure](../RECORDS.md#esoi-structure) (Evolvable structure)

**Ideal ids**:
- [ideal-explicit-intent](../RECORDS.md#ideal-explicit-intent) (Understood intent)
- [ideal-purposeful-code](#ideal-purposeful-code) (Evident purpose)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-purposeful-code

<!-- esoi-base: name=87e8d4e8 principle=e47ef25f state_description=8194f109 hints_of_measurement=057a3d7f problem_ids=e9c04d89 solution_ids=d69c2f85 parent_ideal_ids=ade3d4a6 -->

**Name**: Evident purpose

**Principle**: Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.

**State description**: I step aboard a ship I did not rig and take the nearest rope in my hand. I follow it upward, and it ends at a sail. I try another, and another: a spar, an anchor, a lantern. Each time, I know what would happen if I pulled. Near the stern I find one rope that climbs the mast and comes back down to a cleat, holding nothing. I loosen it and coil it on the dock without asking anyone. When we cast off, the ship answers the helm more lightly, and I find I can name every line aboard.

**Hints of measurement**: The share of what exists that is traced to a solution it serves approaches one, while the resources spent to learn why a given part exists, or to remove one that serves no solution, decline toward none.

**Problem ids**:
- [prob-purposeless-oversized-code](#prob-purposeless-oversized-code) (Purpose untraceable)

**Solution ids**:
- [esoi-structure](../RECORDS.md#esoi-structure) (Evolvable structure)
- [ownership-map](ownership_map/RECORDS.md#ownership-map) (Ownership Map)

**Parent ideal ids**:
- [ideal-explicit-intent](../RECORDS.md#ideal-explicit-intent) (Understood intent)
