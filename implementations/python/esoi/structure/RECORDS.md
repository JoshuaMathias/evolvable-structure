# Records of structure

**ESOI library's structure tools**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/RECORDS.md#esoi)

## Intent

### structure

<!-- esoi-base: name=79d079cc vision_statement=e85d41db implements=acaf75fc opportunities=539c78cc description=70d53d29 advantages=912d8403 disadvantages=fa0f657a artifacts=54386d1c solution_coherence=857b2b0c -->

**Name**: ESOI library's structure tools

**Vision statement**: A project's structure enables the continuous evolution of interdependent parts to optimize its intent.

**Implements**: [esoi-structure](../RECORDS.md#esoi-structure) (Root structure)

**Opportunities**: A structure that verifies and measures itself could be kept almost entirely by AI, and one that is the same across intents could let an improvement to its form benefit all of them at once.

**Description**: An open-source library of automation tools and documentation, applicable to any system and intent. It holds an intent's specifications as a network kept beside what they describe, with sub-intents arising as implementations of solutions, and follows the author's specification templates as they change. It traces everything that exists to the solution it serves, verifies on each change that the network is whole and consistent, and reports what falls short with the next action to take. It measures the quality of the structure itself, weighs what each of its rules costs against what the rule catches, and lets an intent build on solutions defined elsewhere instead of defining them again.

**Advantages**: Because verification is automatic and names the next action, AI can keep a structure consistent and improving with little human input. The same tools serve any repository that keeps its specifications in the library's layout, so what one use teaches improves the tools for all. Each rule is weighed by what it costs against what it catches, which keeps the structure from growing for its own sake.

**Disadvantages**: It verifies form and connection, not meaning: a structure can pass every check and still specify the wrong thing. Its tracing of what exists to solutions works on the files of a repository; what an intent holds elsewhere is structured by hand. Its conventions and layout must be adopted, and the rules it enforces can constrain a structure that would be better shaped differently.

**Artifacts**:
- [implementations/python/esoi/structure/flow.py::StructureFlow](flow.py) | the entry that calls each tool in turn
- [implementations/python/esoi/structure/](.) | the tools themselves, one folder per solution
- $ esoi check | verifies an intent's specifications and what is built from them
- $ esoi structure-quality | measures how well the work is divided into solutions
- $ esoi template sync | follows the author's specification templates
- [esoi/standards/](../../../../esoi/standards) | the rules, each with the risk it mitigates

**Solution coherence**: Structure keeps a project's records and code one true and lean whole. The Intent Registry holds every problem, ideal, solution, implementation and metric as linked records beside the code they describe. It takes its fields from the author's template through Template Sync and fills the rows the code already declares through Specify from the Code, leaving a person's words untouched. The Ownership Map ties every file to the solution it serves, so code that serves nothing has nowhere to hide. Structure Check runs every rule on each change, reading the files the Ownership Map assigns and the fields Template Sync reads from the template, and reports each finding by rule and path with the next action. Structure Check also hands the code and records to Structure Quality, which scores how well the work is divided into solutions (one job each, small and simple parts, connections only through declared entry points or the project's shared kernel, no copied code, a used public surface, behavior kept) as one balanced number with the worst offenders named, and Structure Check reports each part that scores low as an advisory finding. Library Adoption lets a repository refer to a solution another library's records define instead of copying them, resolving each reference through the Intent Registry's records so no job is described twice. Structure Budget weighs what the rules that Structure Check runs cost each change against the real mistakes they catch, admits a new rule only with the mistake that justifies it, and prunes what stops paying.

> Not filled in (add a line such as `**Solution diagram**: text` to fill one): Solution diagram.

## Problems

### prob-purposeless-oversized-code

<!-- esoi-base: name=b71ed8e9 description=7b0f4227 who_has_it=168ba8f0 significance=2a220a3f impediment=82788280 workarounds=c1782f33 solution_ids=1abc5252 ideal_ids=35f225b7 parent_problem_ids=4013cee1 -->

**Name**: Purposeless, oversized code

**Description**: Files that cannot be traced to a purpose stay because deleting them feels risky, and modules grow until they are too long to read whole (one adapter file reached thousands of lines).

**Who has it**: Maintainers, and AI agents whose context fills with code that does not matter to the task.

**Significance**: Every unowned line costs reading, testing and risk, and hides the parts that matter.

**Impediment**: AI writes code faster than anyone prunes it, and without a record of purpose there is no basis to delete.

**Workarounds**: Dead-code finders (vulture), code owners files, size linters, periodic clean-up passes.

**Solution ids**:
- [intent-registry](intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [ownership-map](ownership_map/RECORDS.md#ownership-map) (Ownership Map)
- [structure-check](structure_check/RECORDS.md#structure-check) (Structure Check)
- [esoi-structure](../RECORDS.md#esoi-structure) (Root structure)

**Ideal ids**:
- [ideal-explicit-intent](../RECORDS.md#ideal-explicit-intent) (Understood intent)
- [ideal-purposeful-code](#ideal-purposeful-code) (Purposeful code)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-purposeful-code

<!-- esoi-base: name=3dc33a60 principle=a7c3e765 state_description=77d66079 hints_of_measurement=2db8bdfa problem_ids=e9c04d89 solution_ids=247e5999 parent_ideal_ids=ade3d4a6 -->

**Name**: Purposeful code

**Principle**: Nothing exists that serves no solution, and every part is small enough to understand in one reading.

**State description**: The repository holds only what earns its place, each module has one role, and deleting dead code is routine.

**Hints of measurement**: No file without a component, no component without a solution, no module over the size ceiling.

**Problem ids**:
- [prob-purposeless-oversized-code](#prob-purposeless-oversized-code) (Purposeless, oversized code)

**Solution ids**:
- [esoi-structure](../RECORDS.md#esoi-structure) (Root structure)
- [intent-registry](intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [ownership-map](ownership_map/RECORDS.md#ownership-map) (Ownership Map)

**Parent ideal ids**:
- [ideal-explicit-intent](../RECORDS.md#ideal-explicit-intent) (Understood intent)
