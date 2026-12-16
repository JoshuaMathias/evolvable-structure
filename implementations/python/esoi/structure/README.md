# ESOI library's structure tools

**Vision statement:** Every intent stands on a network of specifications that keeps the benefit of what is built as the intent changes, shows its next highest priority improvement, and improves by its own metrics.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's structure tools

This sub-intent is an implementation of the solution `esoi-structure` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: A structure that verifies and measures itself could be kept almost entirely by AI. A library of reusable problems, ideals, solutions and metrics, each adaptable to the intent that takes it up, could let an intent begin from what other intents have specified. Metrics may gain the most from a library of their own, in which measures used across an industry are matched to solutions by meaning and each metric's implementations keep improving. Ideals could be shared as values and truths. A shared problem is the least certain to be worthwhile, since a problem is tied closely to the intent that has it.

## How the solutions fit together

An intent keeps the benefit of what is built on it when one network says what stays, what may change and what comes next, and when that network is known to be sound after every change. Intent registry holds the network, in which each solution's specification stays stable for those who depend on it, its implementations may change, and its milestones give the next priority. It takes the fields of every specification from the author's templates through Template following, so a refinement of the templates reaches everything written to them. It leaves what is built to state its own facts through Fact derivation, so no one specifies them a second time. Solution adoption lets an intent build on solutions defined under another intent, and it resolves each reference against the specifications that Intent registry holds. Purpose map gives every part of what is built a solution it serves, which it reads from Intent registry, so a change of intent shows the parts it touches. Structure check verifies on every change that the whole is still sound. It reads the network from Intent registry, the fields a specification must have from Template following, and the solution each part serves from Purpose map. It then asks Division quality how well the work is divided and reports where the division is worst, without stopping a change for it. It verifies that the pages people read and correct, and the tables they review, still say what the specifications say, through Readable specifications, Specification correction and Review tracker. It verifies each metric's tiers as Cascading comparison reads them, and each selected implementation as Contextual selection resolves it. Structure weighing keeps all of this worth its cost by weighing each rule that Structure check runs against the mistakes the rule prevents. Because each solution's milestones are held in the network in order, the next highest priority improvement is shown from the network alone, and because each of these solutions has a metric of its own, the structure improves by the same means it gives everything built on it.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Intent registry<br/><i>intent-registry</i>"]
    s1["Solution adoption<br/><i>library-adoption</i>"]
    s2["Purpose map<br/><i>ownership-map</i>"]
    s3["Structure weighing<br/><i>structure-budget</i>"]
    s4["Structure check<br/><i>structure-check</i>"]
    s5["Division quality<br/><i>structure-quality</i>"]
    s6["Fact derivation<br/><i>specify-from-code</i>"]
    s7["Template following<br/><i>template-sync</i>"]
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s1
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s2
    s0 -->|"One connected network of the intent's specifications, read the same way by people and tools"| s4
    s2 -->|"For each part, its group and the solutions it serves; for each solution, the parts that exist for it"| s4
    s4 -->|"Each departure from a rule, with the rule, where it is and what would resolve it"| s3
    s5 -->|"One number from 0 to 1, the score of each quality, the qualities flagged and the worst places of each"| s4
    s6 -->|"The facts stated by what is built and not yet specified, and the specifications written from them"| s0
    s7 -->|"The list of fields for each type of specification, and a report where that list no longer matches the author's templates"| s0
    s7 -->|"The list of fields for each type of specification, and a report where that list no longer matches the author's templates"| s4
```

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Intent registry](intent_registry/README.md) (solution with implementations and parts below it): Hold an intent's specifications as one source of truth for all who work on it.
- [Network wholeness](intent_registry/README.md) (solution with implementations and parts below it): Ensures a gap in the network an intent registry holds is reported, and a whole network is reported as whole.
- [Specification navigability](intent_registry/README.md) (solution with implementations and parts below it): Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it.
- [Solution adoption](library_adoption/README.md) (solution with implementations): Let an intent build on solutions defined elsewhere while specifying only what is its own.
- [Adoption clarity](library_adoption/README.md) (solution with implementations): Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.
- [Purpose map](ownership_map/README.md) (solution with implementations): Give every part of what is built a known purpose.
- [Trace completeness](ownership_map/README.md) (solution with implementations): Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident.
- [Structure weighing](structure_budget/README.md) (solution with implementations): Keep a structure worth more than it costs those who contribute to it.
- [Structure return for cost](structure_budget/README.md) (solution with implementations): Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
- [Structure check](structure_check/README.md) (solution with implementations): Keep a structure true to its own rules as it changes.
- [Departure detection](structure_check/README.md) (solution with implementations): Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change.
- [Verification time](structure_check/README.md) (solution with implementations): Ensures verifying a structure stays quick enough that it is run on every change.
- [Division quality](structure_quality/README.md) (solution with implementations): Show those who shape a structure how well it divides its work, and where to improve it next.
- [Division quality agreement](structure_quality/README.md) (solution with implementations): Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Intent registry: Keep each specification once in a consistent form, connected in both directions to those it relates to and marked with who chose its words, so that what is stable, what is changeable and what comes next are read from one network. | `intent-registry` | `esoi.run("intent-registry", '.')` | Specifications beside what is built (`beside_code`) | none yet |
| Network wholeness: See the metric's record and cascading conditionals. | `measure-spec-completeness` | no entry declared | none selected | none yet |
| Specification navigability: See the metric's record and cascading conditionals. | `measure-navigable-records` | no entry declared | none selected | none yet |
| Solution adoption: Refer to each solution an intent builds on at the intent that defines it, distinguish what is adopted, specialized and the intent's own, and report every reference that fails to resolve and every adopted solution that is restated. | `library-adoption` | `esoi.run("library-adoption", '.')` | Reference kept on the specification (`reference-column`) | none yet |
| Adoption clarity: See the metric's record and cascading conditionals. | `measure-adoption-clarity` | no entry declared | none selected | none yet |
| Purpose map: Tie each part of what is built to the solutions it serves, so that every part is traced to a problem and an ideal. | `ownership-map` | `esoi.run("ownership-map", '.')` | Written list of groups (`component-rows`) | none yet |
| Trace completeness: See the metric's record and cascading conditionals. | `measure-trace-completeness` | no entry declared | none selected | none yet |
| Structure weighing: Admit each element of structure with the mistake or opportunity that justifies it, weigh what the structure costs each change against what it prevents or opens up, and remove what no longer returns its cost. | `structure-budget` | `esoi.run("structure-budget", '.')` | Written weighing rule (`written-weighing-rule`) | none yet |
| Structure return for cost: See the metric's record and cascading conditionals. | `measure-structure-cost-against-catches` | no entry declared | none selected | none yet |
| Structure check: Verify every rule of the structure on each change and report each departure with its place and next action, flagging any accepted exception that no longer applies. | `structure-check` | `esoi.run("structure-check", '.')` | Whole-intent rule runner (`rule-script`) | none yet |
| Departure detection: See the metric's record and cascading conditionals. | `measure-violation-detection` | no entry declared | none selected | none yet |
| Verification time: See the metric's record and cascading conditionals. | `measure-check-dependability` | no entry declared | none selected | none yet |
| Division quality: Measure how well a structure divides its work as one number, by qualities and weights fixed beforehand, and name where the division is worst. | `structure-quality` | `esoi.run("structure-quality", 'docs')` | Balanced read-only scorer (`balanced_static`) | none yet |
| Division quality agreement: See the metric's record and cascading conditionals. | `measure-structure-quality-agreement` | no entry declared | none selected | none yet |
| Fact derivation: Derive into each specification the facts that what is built already states of itself, and leave every written word untouched. | `specify-from-code` | `esoi.run("specify-from-code", '.')` | Declarations derived into specifications (`declarations-and-sync`) | none yet |
| Declaration agreement: See the metric's record and cascading conditionals. | `measure-declaration-sync` | no entry declared | none selected | none yet |
| Template following: Take the fields of every specification from the author's templates themselves, name what each refinement leaves unanswered, and carry existing specifications to the refined templates with their words intact. | `template-sync` | `esoi.run("template-sync", '.')` | Template parser (`template-parser`) | none yet |
| Template agreement: See the metric's record and cascading conditionals. | `measure-template-agreement` | no entry declared | none selected | none yet |

## Problems and ideals

**Problems**

- Purpose untraceable (`prob-purposeless-oversized-code`): Parts of what is built can no longer be traced to a purpose they serve, and they are kept because what removing them would cost is unknown.
- Reach of a change unknown (`prob-change-reach-unknown`): When an intent changes, what the change touches among everything specified and built is not known.
- Reason and result apart (`prob-spec-far-from-code`): Those who work on a part of what is built do not come across the reason for it, and those who specify a reason do not see what fulfills it.
- Authorship unknown (`prob-review-not-recorded`): A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.
- Borrowed solutions restated (`prob-copied-library-solutions`): An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.
- Structure costs more than it returns (`prob-structure-costs-more-than-it-returns`): Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.
- Rules unjustified (`prob-rules-unjustified`): A rule is kept with no account of the mistake that justified it or of what it has prevented since, so whether it still earns its place cannot be told.
- Structure rules decay (`prob-structure-rules-decay`): The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
- Scope and modularity drift (`prob-scope-and-modularity-drift`): A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.
- Specification restates what is built (`prob-specs-copy-the-code`): A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.
- and 2 more: all 12 are in [problems](#problems) of the full specifications below

**Ideals**

- Evident purpose (`ideal-purposeful-code`): Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.
- Navigable specification (`ideal-navigable-specs`): A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.
- Clear provenance (`ideal-own-specs-only`): An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.
- Proportionate structure (`ideal-proportionate-structure`): Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.
- Justified rules (`ideal-rules-earn-their-place`): A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.
- Structural integrity (`ideal-structural-integrity`): A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
- Well-divided work (`ideal-well-divided-work`): A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.
- Consistent facts (`ideal-single-statement`): A fact has one place where it is first true, and every other statement of it is either derived from that place or a chance to disagree with it. Attention spent restating what is already stated is taken from what only a person can say.
- Living template (`ideal-living-template`): The specification templates evolve with their author's understanding, and a refinement is realized when everything written to the templates follows it. What was already written keeps its meaning through every change.

## Metrics and their leaders

- Network wholeness (`metric-spec-completeness`): Ensures a gap in the network an intent registry holds is reported, and a whole network is reported as whole.: leader `live_checker`, 14 of 14 cases
- Specification navigability (`metric-navigable-records`): Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it.: leader `beside_code`, 23 of 50 cases
- Adoption clarity (`metric-adoption-clarity`): Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.
- Trace completeness (`metric-trace-completeness`): Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident.: leader `live_checker`, 16 of 16 cases
- Structure return for cost (`metric-structure-cost-against-catches`): Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
- Departure detection (`metric-violation-detection`): Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change.: leader `live_checker`, 76 of 76 cases
- Verification time (`metric-check-dependability`): Ensures verifying a structure stays quick enough that it is run on every change.: leader `live_checker`, 76 of 76 cases
- Division quality agreement (`metric-structure-quality-agreement`): Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another.: leader `balanced_static`, 49 of 49 cases
- Declaration agreement (`metric-declaration-sync`): Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed.: leader `live_declarations`, 14 of 14 cases
- Template agreement (`metric-template-agreement`): Ensures every specification follows the specification templates as their author has them now, and that nothing already written is lost when they change.: leader `live_parser`, 17 of 17 cases

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Specifications beside the code: [implementations/python/esoi/structure/intent_registry](intent_registry/README.md), [implementations/python/esoi/structure/library_adoption](library_adoption/README.md), [implementations/python/esoi/structure/ownership_map](ownership_map/README.md), [implementations/python/esoi/structure/structure_budget](structure_budget/README.md), [implementations/python/esoi/structure/structure_check](structure_check/README.md), [implementations/python/esoi/structure/structure_quality](structure_quality/README.md), [implementations/python/esoi/structure/intent_registry/specify_from_code](intent_registry/specify_from_code/README.md), [implementations/python/esoi/structure/intent_registry/template_sync](intent_registry/template_sync/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Purpose untraceable (`prob-purposeless-oversized-code`): Parts of what is built can no longer be traced to a purpose they serve, and they are kept because what removing them would cost is unknown.
- Reach of a change unknown (`prob-change-reach-unknown`): When an intent changes, what the change touches among everything specified and built is not known.
- Reason and result apart (`prob-spec-far-from-code`): Those who work on a part of what is built do not come across the reason for it, and those who specify a reason do not see what fulfills it.
- Authorship unknown (`prob-review-not-recorded`): A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.
- Borrowed solutions restated (`prob-copied-library-solutions`): An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.
- Structure costs more than it returns (`prob-structure-costs-more-than-it-returns`): Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.
- Rules unjustified (`prob-rules-unjustified`): A rule is kept with no account of the mistake that justified it or of what it has prevented since, so whether it still earns its place cannot be told.
- Structure rules decay (`prob-structure-rules-decay`): The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.
- Scope and modularity drift (`prob-scope-and-modularity-drift`): A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.
- Specification restates what is built (`prob-specs-copy-the-code`): A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.
- Template copies drift (`prob-template-copies-drift`): The specification templates are refined by their author, while every copy of them held by a tool or a person keeps the wording it was copied with, and each copy drifts from the original.
- Specifications stranded by a changed template (`prob-specs-lag-template-renames`): When a specification template changes, the specifications already written to the earlier template no longer fit it, and each must be brought across.

### Ideals

- Evident purpose (`ideal-purposeful-code`): Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.
- Navigable specification (`ideal-navigable-specs`): A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.
- Clear provenance (`ideal-own-specs-only`): An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.
- Proportionate structure (`ideal-proportionate-structure`): Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.
- Justified rules (`ideal-rules-earn-their-place`): A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.
- Structural integrity (`ideal-structural-integrity`): A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.
- Well-divided work (`ideal-well-divided-work`): A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.
- Consistent facts (`ideal-single-statement`): A fact has one place where it is first true, and every other statement of it is either derived from that place or a chance to disagree with it. Attention spent restating what is already stated is taken from what only a person can say.
- Living template (`ideal-living-template`): The specification templates evolve with their author's understanding, and a refinement is realized when everything written to the templates follows it. What was already written keeps its meaning through every change.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Intent registry: Keep each specification once in a consistent form, connected in both directions to those it relates to and marked with who chose its words, so that what is stable, what is changeable and what comes next are read from one network. | `intent-registry` | Specifications beside what is built (`beside_code`) | none yet |
| Network wholeness: See the metric's record and cascading conditionals. | `measure-spec-completeness` | none selected | none yet |
| Specification navigability: See the metric's record and cascading conditionals. | `measure-navigable-records` | none selected | none yet |
| Solution adoption: Refer to each solution an intent builds on at the intent that defines it, distinguish what is adopted, specialized and the intent's own, and report every reference that fails to resolve and every adopted solution that is restated. | `library-adoption` | Reference kept on the specification (`reference-column`) | none yet |
| Adoption clarity: See the metric's record and cascading conditionals. | `measure-adoption-clarity` | none selected | none yet |
| Purpose map: Tie each part of what is built to the solutions it serves, so that every part is traced to a problem and an ideal. | `ownership-map` | Written list of groups (`component-rows`) | none yet |
| Trace completeness: See the metric's record and cascading conditionals. | `measure-trace-completeness` | none selected | none yet |
| Structure weighing: Admit each element of structure with the mistake or opportunity that justifies it, weigh what the structure costs each change against what it prevents or opens up, and remove what no longer returns its cost. | `structure-budget` | Written weighing rule (`written-weighing-rule`) | none yet |
| Structure return for cost: See the metric's record and cascading conditionals. | `measure-structure-cost-against-catches` | none selected | none yet |
| Structure check: Verify every rule of the structure on each change and report each departure with its place and next action, flagging any accepted exception that no longer applies. | `structure-check` | Whole-intent rule runner (`rule-script`) | none yet |
| Departure detection: See the metric's record and cascading conditionals. | `measure-violation-detection` | none selected | none yet |
| Verification time: See the metric's record and cascading conditionals. | `measure-check-dependability` | none selected | none yet |
| Division quality: Measure how well a structure divides its work as one number, by qualities and weights fixed beforehand, and name where the division is worst. | `structure-quality` | Balanced read-only scorer (`balanced_static`) | none yet |
| Division quality agreement: See the metric's record and cascading conditionals. | `measure-structure-quality-agreement` | none selected | none yet |
| Fact derivation: Derive into each specification the facts that what is built already states of itself, and leave every written word untouched. | `specify-from-code` | Declarations derived into specifications (`declarations-and-sync`) | none yet |
| Declaration agreement: See the metric's record and cascading conditionals. | `measure-declaration-sync` | none selected | none yet |
| Template following: Take the fields of every specification from the author's templates themselves, name what each refinement leaves unanswered, and carry existing specifications to the refined templates with their words intact. | `template-sync` | Template parser (`template-parser`) | none yet |
| Template agreement: See the metric's record and cascading conditionals. | `measure-template-agreement` | none selected | none yet |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Specifications in one central folder | `intent-registry:esoi_folder` | [implementations/python/esoi/structure/intent_registry/interface.py::CsvSpecs](intent_registry/interface.py) |  |
| Specifications beside what is built | `intent-registry:beside_code` | [implementations/python/esoi/structure/intent_registry/interface.py::BesideCodeSpecs](intent_registry/interface.py) |  |
| Shared sheet as source | `intent-registry:sheet-as-source` |  |  |
| Reference kept on the specification | `library-adoption:reference-column` | [implementations/python/esoi/structure/library_adoption/interface.py::ReferenceColumn](library_adoption/interface.py) |  |
| Written list of groups | `ownership-map:component-rows` | [implementations/python/esoi/structure/ownership_map/interface.py::ComponentRows](ownership_map/interface.py) |  |
| Purpose inferred from dependence and declarations | `ownership-map:inferred-from-imports` |  |  |
| Written weighing rule | `structure-budget:written-weighing-rule` | [implementations/python/esoi/structure/structure_budget/interface.py::WrittenWeighingRule](structure_budget/interface.py) |  |
| Measured cost and prevention | `structure-budget:measured-cost-and-catches` |  |  |
| Whole-intent rule runner | `structure-check:rule-script` | [implementations/python/esoi/structure/structure_check/interface.py::RuleScript](structure_check/interface.py) |  |
| Rules inside tools already in use | `structure-check:linter-plugins` |  |  |
| Rules in prose | `structure-check:prose-rules` |  |  |
| Balanced read-only scorer | `structure-quality:balanced_static` | [implementations/python/esoi/structure/structure_quality/interface.py::BalancedStatic](structure_quality/interface.py) |  |
| Size only | `structure-quality:file_size_only` | [implementations/python/esoi/structure/structure_quality/interface.py::FileSizeOnly](structure_quality/interface.py) |  |
| Expert AI review | `structure-quality:expert_review` | [implementations/python/esoi/structure/structure_quality/interface.py::ExpertScopingReview](structure_quality/interface.py) |  |
| Declarations derived into specifications | `specify-from-code:declarations-and-sync` | [implementations/python/esoi/structure/intent_registry/specify_from_code/interface.py::DeclarationsAndSync](intent_registry/specify_from_code/interface.py) |  |
| Template parser | `template-sync:template-parser` | [implementations/python/esoi/structure/intent_registry/template_sync/interface.py::TemplateParser](intent_registry/template_sync/interface.py) |  |

### Metrics

- Network wholeness (`metric-spec-completeness`): Ensures a gap in the network an intent registry holds is reported, and a whole network is reported as whole.; `esoi run record_intent --impl live_checker`
- Specification navigability (`metric-navigable-records`): Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it.; `esoi run navigable_specs --impl beside_code; esoi run navigable_specs --impl esoi_folder`
- Adoption clarity (`metric-adoption-clarity`): Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.; `none`
- Trace completeness (`metric-trace-completeness`): Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident.; `esoi run own_every_file --impl live_checker`
- Structure return for cost (`metric-structure-cost-against-catches`): Ensures a structure returns more to those who contribute to an intent than it costs them on each change.; `none`
- Departure detection (`metric-violation-detection`): Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change.; `esoi run check_the_structure --impl live_checker`
- Verification time (`metric-check-dependability`): Ensures verifying a structure stays quick enough that it is run on every change.; `esoi run check_the_structure --impl live_checker`
- Division quality agreement (`metric-structure-quality-agreement`): Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another.; `esoi run score_structure_quality --impl balanced_static; esoi run score_structure_quality --impl file_size_only; esoi run score_structure_quality --impl expert_review`
- Declaration agreement (`metric-declaration-sync`): Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed.; `esoi run specify_from_code --impl live_declarations`
- Template agreement (`metric-template-agreement`): Ensures every specification follows the specification templates as their author has them now, and that nothing already written is lost when they change.; `esoi run sync_the_template --impl live_parser`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
