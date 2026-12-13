# A Project's Records and Code as One Structure

**Vision statement:** A project's structure enables the continuous evolution of interdependent parts to optimize its intent.

Breadcrumb: [Top](../../../../esoi/README.md) > A Project's Records and Code as One Structure

This sub-intent is an implementation of the solution `esoi-structure` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: The structure can keep itself in any language (records beside the code, rules that prune themselves, a template refinement that reaches every record), so adopting ESOI costs a repository less each year it is used. This creative space goes beyond one repository's layout and is what the ideal Self-evolving structure names.

## How the solutions fit together

Structure keeps a project's records and code one true and lean whole. The Intent Registry holds every problem, ideal, solution, implementation and metric as linked records beside the code they describe. It takes its fields from the author's template through Template Sync and fills the rows the code already declares through Specify from the Code, leaving a person's words untouched. The Ownership Map ties every file to the solution it serves, so code that serves nothing has nowhere to hide. Structure Check runs every rule on each change, reading the files the Ownership Map assigns and the fields Template Sync reads from the template, and reports each finding by rule and path with the next action. Structure Check also hands the code and records to Structure Quality, which scores how well the work is divided into solutions (one job each, small and simple parts, connections only through declared entry points or the project's shared kernel, no copied code, a used public surface, behavior kept) as one balanced number with the worst offenders named, and Structure Check reports each part that scores low as an advisory finding. Library Adoption lets a repository refer to a solution another library's records define instead of copying them, resolving each reference through the Intent Registry's records so no job is described twice. Structure Budget weighs what the rules that Structure Check runs cost each change against the real mistakes they catch, admits a new rule only with the mistake that justifies it, and prunes what stops paying.

## Diagram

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
    s0 -->|"A linked intent network that the check, the tracker and the selection read"| s1
    s2 -->|"File-to-solution links and the generated component index"| s4
    s4 -->|"A list of violations, each led by its rule id, and an exit code"| s3
    s5 -->|"One balanced number from 0 to 1, each dimension's score, the dimensions flagged and each one's worst offenders"| s4
    s6 -->|"Findings (rule S30), the rows written, and for a new solution the records, a code skeleton and an evaluation folder"| s0
    s7 -->|"A committed field list per type"| s0
    s7 -->|"A committed field list per type"| s4
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Intent Registry](intent_registry/README.md) (solution with implementations and parts below it): Record every problem, ideal, solution, implementation and metric of a project as linked records that people and checks both read, and that a person can change one field at a time.
- [Library Adoption](library_adoption/README.md) (solution with implementations): Let a repository refer to a solution that another library's records define, and tell the adopted, the specialized and its own solutions apart, so no job is described twice.
- [Ownership Map](ownership_map/README.md) (solution with implementations): Assign every file to exactly one component and every component to the solutions it serves, so code with no purpose cannot hide.
- [Structure Budget](structure_budget/README.md) (solution with implementations): Keep the structure's own cost in view: admit a rule, record or sub-intent only with what it prevents, and prune what stops paying.
- [Structure Check](structure_check/README.md) (solution with implementations): Run every structural rule on each change and report each finding by rule and path with its next action, quickly enough that nobody skips it.
- [Structure Quality](structure_quality/README.md) (solution with implementations): Measure how well a project divides its work into solutions and parts, as one balanced number with the worst offenders named, before and after code exists.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Intent Registry: Store each intent item as one record with fixed fields and links that resolve in both directions. | `intent-registry` | `esoi.run("intent-registry", '.')` | Records beside the code (`beside_code`) | Navigable records, Record completeness, Record editability |
| Library Adoption: A row of solutions.csv names the library solution it adopts or specializes as @library/solution_id; the library's repository is named in the configuration; the checks resolve each reference and inform of restated jobs; the generated page links an adopted solution to the library's page. | `library-adoption` | `esoi.run("library-adoption", '.')` | Reference column (`reference-column`) | Adoption clarity |
| Ownership Map: Give each file one owner and trace that owner through its solutions to a problem and an ideal. | `ownership-map` | `esoi.run("ownership-map", '.')` | Component rows (`component-rows`) | Trace completeness |
| Structure Budget: Admit a rule only with the mistake it prevents and evidence that it still catches something; weigh the effort the structure adds to each change against the real mistakes it catches, and remove what catches nothing. | `structure-budget` | `esoi.run("structure-budget", '.')` | Written weighing rule (`written-weighing-rule`) | Structure cost against catches |
| Structure Check: Run every enabled rule against the tree, report findings by rule id and path with the next action, and flag any accepted exception that no longer applies. A rule is a numbered module written to one interface, shipped with the library and extended by plugins. | `structure-check` | `esoi.run("structure-check", '.')` | Rule script (`rule-script`) | Violation detection, Check dependability |
| Structure Quality: Read the code and records without running them, score seven dimensions (scope, size, coupling, reuse, flow fidelity, public surface, behavior preserved) against budgets fixed beforehand, graded by how far a part goes over its budget where size is concerned, with the project's shared kernel told apart from another solution's internals, weight them into one number no single dimension can win, and mine the git history for files that change together across solutions as a second, more faithful stage of the same number. | `structure-quality` | `esoi.run("structure-quality", 'docs')` | Balanced static scorer (`balanced_static`) | Structure quality agreement |
| Specify from the Code: Read the declarations in the code and write only the missing rows with what the code knows, leaving a person's text untouched. | `specify-from-code` | `esoi.run("specify-from-code", '.')` | Declarations read from the code, rows synced (`declarations-and-sync`) | Declaration sync |
| Template Sync: Read the fields from the template itself and report each field a record leaves unfilled after the template changes. | `template-sync` | `esoi.run("template-sync", '.')` | Template parser (`template-parser`) | Template agreement |

## Problems and ideals

**Problems**

- Purposeless, oversized code (`prob-purposeless-oversized-code`): Files that cannot be traced to a purpose stay because deleting them feels risky, and modules grow until they are too long to read whole (one adapter file reached thousands of lines).
- Specification far from the code (`prob-spec-far-from-code`): A person reading the code of a solution cannot find its specification without leaving the code tree: the records sit in a separate folder, a code folder carries no page that says what it is for, and a change to the code and to its spec happen in two places.
- Who reviewed a record is not recorded (`prob-review-not-recorded`): A record does not say whether a person reviewed it or the AI kept it, so a program that changes structure is told by its caller which records a person owns, and a record nobody told it about may be changed as if it were the AI's.
- Editing one record by hand is hard (`prob-record-hand-editing-is-hard`): A person who wants to change one record cannot easily find which file and row hold it, must edit long one-paragraph cells in wide CSV files, and cannot edit where their team already works, so changes to records are slow, error-prone or put off.
- Copies of a library's solutions in an application (`prob-copied-library-solutions`): An application that needs jobs a shared library already defines tends to copy the library's solution records into its own. The copies carry their own vision, problems and ideals, so one job is described in two places in different words, the application's structure grows by every copy (one application of this kind held about seventy-four solution records, many restating its hub's), and a change in the library does not reach the copies.
- Structure costs more than it returns (`prob-structure-costs-more-than-it-returns`): Every rule, record and check adds work to each change, and past a point contributors spend more time satisfying the structure than improving the code.
- Rules unjustified (`prob-rules-unjustified`): A rule is kept in code with no record of the mistake that justified it or of what it has caught since, so whether it still earns its place, or why its limit has its value, cannot be told without asking its author.
- Structure rules decay (`prob-structure-rules-decay`): Rules written in prose (where files go, which way imports point, what must be documented) are followed by whoever read them and broken by the next agent, and generated documents drift from what they describe.
- Scope and modularity drift (`prob-scope-and-modularity-drift`): Code and records that were divided well when written lose their shape as people and AI add to them: a package tree reached about a thousand files in one folder, a solution list of 74 records held 33 functions over 150 lines, a merge left a family of arms that define no method of their solution's interface, a library came to name its one consumer, and the same due-date arithmetic was written out in six places. Linters that count lines or files catch part of it; the damage that costs most (a library coupled to its consumer, copies that drift, a refactor that removes behavior production uses) is spread across files and is seen when someone reads the whole.
- Records copy the code (`prob-records-copy-the-code`): The records repeat what the code already says: which alternatives of a solution exist, the file each lives in, and an interface's signature. Each repeated fact is kept in step by hand, or by a check that only reports the drift, so adding an alternative means editing the code and several records, and the two drift apart.
- and 2 more: all 12 are in [problems](#problems) of the full record below

**Ideals**

- Purposeful code (`ideal-purposeful-code`): Nothing exists that serves no solution, and every part is small enough to understand in one reading.
- Navigable records (`ideal-navigable-records`): A person opening a code folder finds the specification of what it holds beside it, and a person opening a specification finds its code one folder away.
- Records edited where people work (`ideal-records-edited-where-people-work`): A person can correct any record in seconds, where they already work, and the correction reaches the records alone, without overwriting anyone's other change.
- An application's records say only what is its own (`ideal-own-records-only`): An application's records describe what only the application has, and a reader sees at once which jobs it borrows from a library and which it defines.
- Proportionate structure (`ideal-proportionate-structure`): The structure costs less than it returns, and a small change carries a small cost.
- Rules earn their place (`ideal-rules-earn-their-place`): Every rule can say which mistake it prevents, and is removed when it stops catching any.
- Self-evolving structure (`ideal-self-evolving-structure`): The structure notices where it falls short and improves itself at the moment a change makes it worse.
- Well-divided work (`ideal-well-divided-work`): Each solution has one job, each part is small enough to read whole, and parts connect only through what they declare.
- Living template (`ideal-living-template`): When the template's author refines it, every record and every tool that reads records follows.

## Metrics and their leaders

- Record completeness (`metric-record-completeness`): Share of records with every template field filled and every link resolving both ways.: leader `live_checker`, 11 of 14 cases
- Navigable records (`metric-navigable-records`): Measures whether a solution's specification and its code can be found from each other: in the same folder or one link apart, reachable from the top README, linked in one hop to the files or registry that implement it, kept once, and described by a README wherever an implementation lives.: leader `beside_code`, 23 of 50 cases
- Record editability (`metric-record-editability`): Measures whether a person can change a field of a record, or add a record, where they already work and have the change reach the records alone.
- Adoption clarity (`metric-adoption-clarity`): Whether a reader can tell, for each solution of an adopting repository, if it is adopted, specialized or its own, and whether no adopted solution restates its library.
- Trace completeness (`metric-trace-completeness`): Share of files that reach a problem and an ideal through a component and a solution.: leader `live_checker`, 16 of 16 cases
- Structure cost against catches (`metric-structure-cost-against-catches`): Time and files the structure adds per change, against real violations it caught. No run measures it yet; the written weighing rule is applied by people.
- Violation detection (`metric-violation-detection`): Share of injected violations reported by the right rule and path. It does not show the mistake behind each rule or what each rule has caught since.: leader `live_checker`, 76 of 76 cases
- Check dependability (`metric-check-dependability`): Whether a clean tree is never flagged, an exception that no longer applies is reported, and how long the check takes.: leader `live_checker`, 76 of 76 cases
- Structure quality agreement (`metric-structure-quality-agreement`): Whether the scorer agrees with labelled structural incidents and clean exemplars, and cannot be won by cutting files small: each case is a small project of a generic incident shape, and a comparison case needs the balanced real structure to score above the same project cut into tiny files.: leader `balanced_static`, 49 of 49 cases
- Whether metric-structure-quality-agreement fits its solution (`metric-structure-quality-agreement-fit`): The intent owner's judgement of whether metric-structure-quality-agreement measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.
- and 2 more: all 12 are in [metrics](#metrics) of the full record below

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Records beside the code: [implementations/python/esoi/structure/intent_registry](intent_registry/README.md), [implementations/python/esoi/structure/library_adoption](library_adoption/README.md), [implementations/python/esoi/structure/ownership_map](ownership_map/README.md), [implementations/python/esoi/structure/structure_budget](structure_budget/README.md), [implementations/python/esoi/structure/structure_check](structure_check/README.md), [implementations/python/esoi/structure/structure_quality](structure_quality/README.md), [implementations/python/esoi/structure/intent_registry/specify_from_code](intent_registry/specify_from_code/README.md), [implementations/python/esoi/structure/intent_registry/template_sync](intent_registry/template_sync/README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)
- Records: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi records where ID` names the file of any record
- Diagram page: [diagram.md](diagram.md)

---

## The full record

### Problems

- Purposeless, oversized code (`prob-purposeless-oversized-code`): Files that cannot be traced to a purpose stay because deleting them feels risky, and modules grow until they are too long to read whole (one adapter file reached thousands of lines).
- Specification far from the code (`prob-spec-far-from-code`): A person reading the code of a solution cannot find its specification without leaving the code tree: the records sit in a separate folder, a code folder carries no page that says what it is for, and a change to the code and to its spec happen in two places.
- Who reviewed a record is not recorded (`prob-review-not-recorded`): A record does not say whether a person reviewed it or the AI kept it, so a program that changes structure is told by its caller which records a person owns, and a record nobody told it about may be changed as if it were the AI's.
- Editing one record by hand is hard (`prob-record-hand-editing-is-hard`): A person who wants to change one record cannot easily find which file and row hold it, must edit long one-paragraph cells in wide CSV files, and cannot edit where their team already works, so changes to records are slow, error-prone or put off.
- Copies of a library's solutions in an application (`prob-copied-library-solutions`): An application that needs jobs a shared library already defines tends to copy the library's solution records into its own. The copies carry their own vision, problems and ideals, so one job is described in two places in different words, the application's structure grows by every copy (one application of this kind held about seventy-four solution records, many restating its hub's), and a change in the library does not reach the copies.
- Structure costs more than it returns (`prob-structure-costs-more-than-it-returns`): Every rule, record and check adds work to each change, and past a point contributors spend more time satisfying the structure than improving the code.
- Rules unjustified (`prob-rules-unjustified`): A rule is kept in code with no record of the mistake that justified it or of what it has caught since, so whether it still earns its place, or why its limit has its value, cannot be told without asking its author.
- Structure rules decay (`prob-structure-rules-decay`): Rules written in prose (where files go, which way imports point, what must be documented) are followed by whoever read them and broken by the next agent, and generated documents drift from what they describe.
- Scope and modularity drift (`prob-scope-and-modularity-drift`): Code and records that were divided well when written lose their shape as people and AI add to them: a package tree reached about a thousand files in one folder, a solution list of 74 records held 33 functions over 150 lines, a merge left a family of arms that define no method of their solution's interface, a library came to name its one consumer, and the same due-date arithmetic was written out in six places. Linters that count lines or files catch part of it; the damage that costs most (a library coupled to its consumer, copies that drift, a refactor that removes behavior production uses) is spread across files and is seen when someone reads the whole.
- Records copy the code (`prob-records-copy-the-code`): The records repeat what the code already says: which alternatives of a solution exist, the file each lives in, and an interface's signature. Each repeated fact is kept in step by hand, or by a check that only reports the drift, so adding an alternative means editing the code and several records, and the two drift apart.
- Template copies drift (`prob-template-copies-drift`): The intent template is being refined in the skill, and every registry and checker that copied its fields falls out of date.
- Records lag a template rename (`prob-records-lag-template-renames`): When the template renames or adds a field, the record files that already exist keep the old column names, so each repository fixes its headers by hand and its checks fail until it does.

### Ideals

- Purposeful code (`ideal-purposeful-code`): Nothing exists that serves no solution, and every part is small enough to understand in one reading.
- Navigable records (`ideal-navigable-records`): A person opening a code folder finds the specification of what it holds beside it, and a person opening a specification finds its code one folder away.
- Records edited where people work (`ideal-records-edited-where-people-work`): A person can correct any record in seconds, where they already work, and the correction reaches the records alone, without overwriting anyone's other change.
- An application's records say only what is its own (`ideal-own-records-only`): An application's records describe what only the application has, and a reader sees at once which jobs it borrows from a library and which it defines.
- Proportionate structure (`ideal-proportionate-structure`): The structure costs less than it returns, and a small change carries a small cost.
- Rules earn their place (`ideal-rules-earn-their-place`): Every rule can say which mistake it prevents, and is removed when it stops catching any.
- Self-evolving structure (`ideal-self-evolving-structure`): The structure notices where it falls short and improves itself at the moment a change makes it worse.
- Well-divided work (`ideal-well-divided-work`): Each solution has one job, each part is small enough to read whole, and parts connect only through what they declare.
- Living template (`ideal-living-template`): When the template's author refines it, every record and every tool that reads records follows.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Intent Registry: Store each intent item as one record with fixed fields and links that resolve in both directions. | `intent-registry` | Records beside the code (`beside_code`) | Navigable records, Record completeness, Record editability |
| Library Adoption: A row of solutions.csv names the library solution it adopts or specializes as @library/solution_id; the library's repository is named in the configuration; the checks resolve each reference and inform of restated jobs; the generated page links an adopted solution to the library's page. | `library-adoption` | Reference column (`reference-column`) | Adoption clarity |
| Ownership Map: Give each file one owner and trace that owner through its solutions to a problem and an ideal. | `ownership-map` | Component rows (`component-rows`) | Trace completeness |
| Structure Budget: Admit a rule only with the mistake it prevents and evidence that it still catches something; weigh the effort the structure adds to each change against the real mistakes it catches, and remove what catches nothing. | `structure-budget` | Written weighing rule (`written-weighing-rule`) | Structure cost against catches |
| Structure Check: Run every enabled rule against the tree, report findings by rule id and path with the next action, and flag any accepted exception that no longer applies. A rule is a numbered module written to one interface, shipped with the library and extended by plugins. | `structure-check` | Rule script (`rule-script`) | Violation detection, Check dependability |
| Structure Quality: Read the code and records without running them, score seven dimensions (scope, size, coupling, reuse, flow fidelity, public surface, behavior preserved) against budgets fixed beforehand, graded by how far a part goes over its budget where size is concerned, with the project's shared kernel told apart from another solution's internals, weight them into one number no single dimension can win, and mine the git history for files that change together across solutions as a second, more faithful stage of the same number. | `structure-quality` | Balanced static scorer (`balanced_static`) | Structure quality agreement |
| Specify from the Code: Read the declarations in the code and write only the missing rows with what the code knows, leaving a person's text untouched. | `specify-from-code` | Declarations read from the code, rows synced (`declarations-and-sync`) | Declaration sync |
| Template Sync: Read the fields from the template itself and report each field a record leaves unfilled after the template changes. | `template-sync` | Template parser (`template-parser`) | Template agreement |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Records in the esoi folder | `intent-registry:esoi_folder` | [implementations/python/esoi/structure/intent_registry/interface.py::CsvRecords](intent_registry/interface.py) |  |
| Records beside the code | `intent-registry:beside_code` | [implementations/python/esoi/structure/intent_registry/interface.py::BesideCodeRecords](intent_registry/interface.py) |  |
| Sheet as source | `intent-registry:sheet-as-source` |  |  |
| One record found and changed by id | `intent-registry:edit_by_id` |  |  |
| Reference column | `library-adoption:reference-column` | [implementations/python/esoi/structure/library_adoption/interface.py::ReferenceColumn](library_adoption/interface.py) |  |
| Copied records | `library-adoption:copied-records` |  |  |
| Component rows | `ownership-map:component-rows` | [implementations/python/esoi/structure/ownership_map/interface.py::ComponentRows](ownership_map/interface.py) |  |
| Ownership inferred from imports and declarations | `ownership-map:inferred-from-imports` |  |  |
| Written weighing rule | `structure-budget:written-weighing-rule` | [implementations/python/esoi/structure/structure_budget/interface.py::WrittenWeighingRule](structure_budget/interface.py) |  |
| Measured cost and catches | `structure-budget:measured-cost-and-catches` |  |  |
| Rule script | `structure-check:rule-script` | [implementations/python/esoi/structure/structure_check/interface.py::RuleScript](structure_check/interface.py) |  |
| Rules as linter plugins | `structure-check:linter-plugins` |  |  |
| Rules in prose | `structure-check:prose-rules` |  |  |
| Balanced static scorer | `structure-quality:balanced_static` | [implementations/python/esoi/structure/structure_quality/interface.py::BalancedStatic](structure_quality/interface.py) |  |
| File size only | `structure-quality:file_size_only` | [implementations/python/esoi/structure/structure_quality/interface.py::FileSizeOnly](structure_quality/interface.py) |  |
| Expert scoping review | `structure-quality:expert_review` | [implementations/python/esoi/structure/structure_quality/interface.py::ExpertScopingReview](structure_quality/interface.py) |  |
| Declarations read from the code, rows synced | `specify-from-code:declarations-and-sync` | [implementations/python/esoi/structure/intent_registry/specify_from_code/interface.py::DeclarationsAndSync](intent_registry/specify_from_code/interface.py) |  |
| Records kept by hand | `specify-from-code:hand-kept-records` |  |  |
| Template parser | `template-sync:template-parser` | [implementations/python/esoi/structure/intent_registry/template_sync/interface.py::TemplateParser](intent_registry/template_sync/interface.py) |  |
| Hand-kept field list | `template-sync:hand-kept-field-list` |  |  |

### Metrics

- Record completeness (`metric-record-completeness`): Share of records with every template field filled and every link resolving both ways.; `esoi run record_intent --impl live_checker`
- Navigable records (`metric-navigable-records`): Measures whether a solution's specification and its code can be found from each other: in the same folder or one link apart, reachable from the top README, linked in one hop to the files or registry that implement it, kept once, and described by a README wherever an implementation lives.; `esoi run navigable_records --impl beside_code; esoi run navigable_records --impl esoi_folder`
- Record editability (`metric-record-editability`): Measures whether a person can change a field of a record, or add a record, where they already work and have the change reach the records alone.; `python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_record_pages.py implementations/python/tests/test_remote_sync.py -q`
- Adoption clarity (`metric-adoption-clarity`): Whether a reader can tell, for each solution of an adopting repository, if it is adopted, specialized or its own, and whether no adopted solution restates its library.; `none`
- Trace completeness (`metric-trace-completeness`): Share of files that reach a problem and an ideal through a component and a solution.; `esoi run own_every_file --impl live_checker`
- Structure cost against catches (`metric-structure-cost-against-catches`): Time and files the structure adds per change, against real violations it caught. No run measures it yet; the written weighing rule is applied by people.; `none`
- Violation detection (`metric-violation-detection`): Share of injected violations reported by the right rule and path. It does not show the mistake behind each rule or what each rule has caught since.; `esoi run check_the_structure --impl live_checker`
- Check dependability (`metric-check-dependability`): Whether a clean tree is never flagged, an exception that no longer applies is reported, and how long the check takes.; `esoi run check_the_structure --impl live_checker`
- Structure quality agreement (`metric-structure-quality-agreement`): Whether the scorer agrees with labelled structural incidents and clean exemplars, and cannot be won by cutting files small: each case is a small project of a generic incident shape, and a comparison case needs the balanced real structure to score above the same project cut into tiny files.; `esoi run score_structure_quality --impl balanced_static; esoi run score_structure_quality --impl file_size_only; esoi run score_structure_quality --impl expert_review`
- Whether metric-structure-quality-agreement fits its solution (`metric-structure-quality-agreement-fit`): The intent owner's judgement of whether metric-structure-quality-agreement measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.; `none`
- Declaration sync (`metric-declaration-sync`): Measures whether what the code declares reaches the records, and whether a person's text survives.; `esoi run specify_from_code --impl live_declarations`
- Template agreement (`metric-template-agreement`): Whether the registry's fields equal the skill template's fields, and the count of required fields left empty after a refinement.; `esoi run sync_the_template --impl live_parser`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
