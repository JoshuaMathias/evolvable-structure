# ESOI library's structure tools

**Vision statement:** An intent's structure keeps the benefit of everything built on it as the intent changes.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's structure tools

This sub-intent is an implementation of the solution `esoi-structure` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: A structure that verifies and measures itself could be kept almost entirely by AI.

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
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s1
    s2 -->|"For each file, the component that owns it and the solutions it serves; the generated index of components"| s4
    s4 -->|"A list of findings, each led by its rule and place with the next action, and an exit code"| s3
    s5 -->|"One balanced number from 0 to 1, the score of each quality, the qualities flagged and the worst places of each"| s4
    s6 -->|"What is declared and not yet specified, the specifications written, and for a new solution its specification, a skeleton of its code and a place for its evaluation"| s0
    s7 -->|"The list of fields for each type of specification, as every tool reads it"| s0
    s7 -->|"The list of fields for each type of specification, as every tool reads it"| s4
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Intent Registry](intent_registry/README.md) (solution with implementations and parts below it): Hold an intent's specifications as one source of truth for all who work on it.
- [Library Adoption](library_adoption/README.md) (solution with implementations): Let an intent build on solutions defined elsewhere while specifying only what is its own.
- [Ownership Map](ownership_map/README.md) (solution with implementations): Give every part of what is built a known purpose.
- [Structure Budget](structure_budget/README.md) (solution with implementations): Keep a structure worth more than it costs those who contribute to it.
- [Structure Check](structure_check/README.md) (solution with implementations): Keep a structure true to its own rules as it changes.
- [Structure Quality](structure_quality/README.md) (solution with implementations): Show those who shape a structure how well it divides its work, and where to improve it next.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Intent Registry: Keep each specification once in a consistent form, connected in both directions to those it relates to, placed where its subject is worked on, and marked with who chose its words. | `intent-registry` | `esoi.run("intent-registry", '.')` | Specifications beside the code (`beside_code`) | Specification navigability, Specification completeness, Specification editability |
| Library Adoption: Refer to a solution at the intent that defines it, distinguish what is adopted, specialized and the intent's own, and report every reference that fails to resolve and every adopted solution that is restated. | `library-adoption` | `esoi.run("library-adoption", '.')` | Adopted by reference (`reference-column`) | Adoption clarity |
| Ownership Map: Assign each part of what is built to one owner and each owner to the solutions it serves, so that everything is traced to a problem and an ideal and what serves no solution is evident. | `ownership-map` | `esoi.run("ownership-map", '.')` | Component rows (`component-rows`) | Trace completeness |
| Structure Budget: Admit each element of structure with the reason that justifies it, weigh what the structure costs each change against what it prevents, and remove what no longer returns its cost. | `structure-budget` | `esoi.run("structure-budget", '.')` | Written weighing rule (`written-weighing-rule`) | Structure return for cost |
| Structure Check: Verify every rule of the structure on each change and report each departure with its place and next action, flagging any accepted exception that no longer applies. | `structure-check` | `esoi.run("structure-check", '.')` | Rule script (`rule-script`) | Violation detection, Check dependability |
| Structure Quality: Measure the division of a structure as one balanced number across the qualities that keep it changeable, with weights fixed beforehand, and name the worst places of each quality. | `structure-quality` | `esoi.run("structure-quality", 'docs')` | Balanced static scorer (`balanced_static`) | Structure quality agreement |
| Specify from the Code: Read what the built implementations declare about themselves and write into their specifications only what is missing and already known, leaving every written word untouched. | `specify-from-code` | `esoi.run("specify-from-code", '.')` | Declarations derived into specifications (`declarations-and-sync`) | Declaration sync |
| Template Sync: Derive the fields of every specification from the author's templates themselves, name what each refinement leaves unanswered, and carry existing specifications to the new form with their words intact. | `template-sync` | `esoi.run("template-sync", '.')` | Template parser (`template-parser`) | Template agreement |

## Problems and ideals

**Problems**

- Purpose untraceable (`prob-purposeless-oversized-code`): Parts of what is built can no longer be traced to a purpose they serve, and they are kept and keep growing because what removing them would cost is unknown.
- Specification far from what it describes (`prob-spec-far-from-code`): The specification of a part is kept apart from the part itself, so whoever works on one does not meet the other.
- Authorship unknown (`prob-review-not-recorded`): A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.
- Correction out of reach (`prob-record-hand-editing-is-hard`): An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because the specification is kept in a form and a place made for tools.
- Borrowed solutions restated (`prob-copied-library-solutions`): An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.
- Structure costs more than it returns (`prob-structure-costs-more-than-it-returns`): Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.
- Rules unjustified (`prob-rules-unjustified`): A rule is kept with no account of the mistake that justified it or of what it has prevented since, so whether it still earns its place cannot be told.
- Structure rules decay (`prob-structure-rules-decay`): The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
- Scope and modularity drift (`prob-scope-and-modularity-drift`): A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.
- Specification restates what is built (`prob-records-copy-the-code`): A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.
- and 2 more: all 12 are in [problems](#problems) of the full record below

**Ideals**

- Evident purpose (`ideal-purposeful-code`): Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.
- Navigable specification (`ideal-navigable-records`): A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.
- Effortless correction (`ideal-records-edited-where-people-work`): An intent owner's correction is among their most valuable contributions, since it improves both the specification and how future specifications are written. A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- Clear provenance (`ideal-own-records-only`): An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.
- Proportionate structure (`ideal-proportionate-structure`): Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.
- Justified rules (`ideal-rules-earn-their-place`): A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.
- Well-divided work (`ideal-well-divided-work`): A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.
- Living template (`ideal-living-template`): The form of specification evolves with its author's understanding, and a refinement to the form is realized when everything written in the form follows it. What was already written keeps its meaning through every change of form.

## Metrics and their leaders

- Specification completeness (`metric-record-completeness`): Ensures a gap in an intent's network of specifications (an unanswered field, a connection held from one end only, a specification that connects to nothing) is found, so the network stays whole.: leader `live_checker`, 11 of 14 cases
- Specification navigability (`metric-navigable-records`): Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it.: leader `beside_code`, 23 of 50 cases
- Specification editability (`metric-record-editability`): Ensures a person can correct a specification where they already work, with the correction changing only what they changed and nothing lost.
- Adoption clarity (`metric-adoption-clarity`): Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.
- Trace completeness (`metric-trace-completeness`): Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident.: leader `live_checker`, 16 of 16 cases
- Structure return for cost (`metric-structure-cost-against-catches`): Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
- Violation detection (`metric-violation-detection`): Ensures a departure from a structure's rules is noticed when it is made, with its next action, and that nothing sound is reported.: leader `live_checker`, 76 of 76 cases
- Check dependability (`metric-check-dependability`): Ensures verification of a structure can be trusted and afforded on every change: what is sound is never reported, an exception that no longer applies is reported, and the time verification takes stays small.: leader `live_checker`, 76 of 76 cases
- Structure quality agreement (`metric-structure-quality-agreement`): Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be won by improving one quality at the expense of another.: leader `balanced_static`, 49 of 49 cases
- Structure quality agreement fit (`metric-structure-quality-agreement-fit`): Ensures the metric of structure quality measures what its solution needs, as the intent owner judges it.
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

- Purpose untraceable (`prob-purposeless-oversized-code`): Parts of what is built can no longer be traced to a purpose they serve, and they are kept and keep growing because what removing them would cost is unknown.
- Specification far from what it describes (`prob-spec-far-from-code`): The specification of a part is kept apart from the part itself, so whoever works on one does not meet the other.
- Authorship unknown (`prob-review-not-recorded`): A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.
- Correction out of reach (`prob-record-hand-editing-is-hard`): An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because the specification is kept in a form and a place made for tools.
- Borrowed solutions restated (`prob-copied-library-solutions`): An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.
- Structure costs more than it returns (`prob-structure-costs-more-than-it-returns`): Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.
- Rules unjustified (`prob-rules-unjustified`): A rule is kept with no account of the mistake that justified it or of what it has prevented since, so whether it still earns its place cannot be told.
- Structure rules decay (`prob-structure-rules-decay`): The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
- Scope and modularity drift (`prob-scope-and-modularity-drift`): A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.
- Specification restates what is built (`prob-records-copy-the-code`): A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.
- Template copies drift (`prob-template-copies-drift`): The form of a specification is refined by its author, while every copy of that form held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.
- Specifications stranded by a change of form (`prob-records-lag-template-renames`): When the form of a specification changes, the specifications already written to the old form no longer fit it, and each must be brought across.

### Ideals

- Evident purpose (`ideal-purposeful-code`): Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.
- Navigable specification (`ideal-navigable-records`): A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.
- Effortless correction (`ideal-records-edited-where-people-work`): An intent owner's correction is among their most valuable contributions, since it improves both the specification and how future specifications are written. A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- Clear provenance (`ideal-own-records-only`): An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.
- Proportionate structure (`ideal-proportionate-structure`): Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.
- Justified rules (`ideal-rules-earn-their-place`): A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.
- Well-divided work (`ideal-well-divided-work`): A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.
- Living template (`ideal-living-template`): The form of specification evolves with its author's understanding, and a refinement to the form is realized when everything written in the form follows it. What was already written keeps its meaning through every change of form.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Intent Registry: Keep each specification once in a consistent form, connected in both directions to those it relates to, placed where its subject is worked on, and marked with who chose its words. | `intent-registry` | Specifications beside the code (`beside_code`) | Specification navigability, Specification completeness, Specification editability |
| Library Adoption: Refer to a solution at the intent that defines it, distinguish what is adopted, specialized and the intent's own, and report every reference that fails to resolve and every adopted solution that is restated. | `library-adoption` | Adopted by reference (`reference-column`) | Adoption clarity |
| Ownership Map: Assign each part of what is built to one owner and each owner to the solutions it serves, so that everything is traced to a problem and an ideal and what serves no solution is evident. | `ownership-map` | Component rows (`component-rows`) | Trace completeness |
| Structure Budget: Admit each element of structure with the reason that justifies it, weigh what the structure costs each change against what it prevents, and remove what no longer returns its cost. | `structure-budget` | Written weighing rule (`written-weighing-rule`) | Structure return for cost |
| Structure Check: Verify every rule of the structure on each change and report each departure with its place and next action, flagging any accepted exception that no longer applies. | `structure-check` | Rule script (`rule-script`) | Violation detection, Check dependability |
| Structure Quality: Measure the division of a structure as one balanced number across the qualities that keep it changeable, with weights fixed beforehand, and name the worst places of each quality. | `structure-quality` | Balanced static scorer (`balanced_static`) | Structure quality agreement |
| Specify from the Code: Read what the built implementations declare about themselves and write into their specifications only what is missing and already known, leaving every written word untouched. | `specify-from-code` | Declarations derived into specifications (`declarations-and-sync`) | Declaration sync |
| Template Sync: Derive the fields of every specification from the author's templates themselves, name what each refinement leaves unanswered, and carry existing specifications to the new form with their words intact. | `template-sync` | Template parser (`template-parser`) | Template agreement |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Specifications in one central folder | `intent-registry:esoi_folder` | [implementations/python/esoi/structure/intent_registry/interface.py::CsvRecords](intent_registry/interface.py) |  |
| Specifications beside the code | `intent-registry:beside_code` | [implementations/python/esoi/structure/intent_registry/interface.py::BesideCodeRecords](intent_registry/interface.py) |  |
| Sheet as source | `intent-registry:sheet-as-source` |  |  |
| One specification found and changed by id | `intent-registry:edit_by_id` | [implementations/python/esoi/structure/intent_registry/rowedit.py](intent_registry/rowedit.py) |  |
| Adopted by reference | `library-adoption:reference-column` | [implementations/python/esoi/structure/library_adoption/interface.py::ReferenceColumn](library_adoption/interface.py) |  |
| Copied specifications | `library-adoption:copied-records` |  |  |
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
| Declarations derived into specifications | `specify-from-code:declarations-and-sync` | [implementations/python/esoi/structure/intent_registry/specify_from_code/interface.py::DeclarationsAndSync](intent_registry/specify_from_code/interface.py) |  |
| Specifications kept by hand | `specify-from-code:hand-kept-records` |  |  |
| Template parser | `template-sync:template-parser` | [implementations/python/esoi/structure/intent_registry/template_sync/interface.py::TemplateParser](intent_registry/template_sync/interface.py) |  |
| Hand-kept field list | `template-sync:hand-kept-field-list` |  |  |

### Metrics

- Specification completeness (`metric-record-completeness`): Ensures a gap in an intent's network of specifications (an unanswered field, a connection held from one end only, a specification that connects to nothing) is found, so the network stays whole.; `esoi run record_intent --impl live_checker`
- Specification navigability (`metric-navigable-records`): Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it.; `esoi run navigable_records --impl beside_code; esoi run navigable_records --impl esoi_folder`
- Specification editability (`metric-record-editability`): Ensures a person can correct a specification where they already work, with the correction changing only what they changed and nothing lost.; `python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_record_pages.py implementations/python/tests/test_remote_sync.py -q`
- Adoption clarity (`metric-adoption-clarity`): Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.; `none`
- Trace completeness (`metric-trace-completeness`): Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident.; `esoi run own_every_file --impl live_checker`
- Structure return for cost (`metric-structure-cost-against-catches`): Ensures a structure returns more to those who contribute to an intent than it costs them on each change.; `none`
- Violation detection (`metric-violation-detection`): Ensures a departure from a structure's rules is noticed when it is made, with its next action, and that nothing sound is reported.; `esoi run check_the_structure --impl live_checker`
- Check dependability (`metric-check-dependability`): Ensures verification of a structure can be trusted and afforded on every change: what is sound is never reported, an exception that no longer applies is reported, and the time verification takes stays small.; `esoi run check_the_structure --impl live_checker`
- Structure quality agreement (`metric-structure-quality-agreement`): Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be won by improving one quality at the expense of another.; `esoi run score_structure_quality --impl balanced_static; esoi run score_structure_quality --impl file_size_only; esoi run score_structure_quality --impl expert_review`
- Structure quality agreement fit (`metric-structure-quality-agreement-fit`): Ensures the metric of structure quality measures what its solution needs, as the intent owner judges it.; `none`
- Declaration sync (`metric-declaration-sync`): Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed.; `esoi run specify_from_code --impl live_declarations`
- Template agreement (`metric-template-agreement`): Ensures every specification follows its author's templates as they are now, and that nothing already written is lost when they change.; `esoi run sync_the_template --impl live_parser`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
