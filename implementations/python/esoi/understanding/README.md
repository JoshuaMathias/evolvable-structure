# ESOI library's understanding tools

**Vision statement:** An intent is understood as its owner means it by everyone who carries it out.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's understanding tools

This sub-intent is an implementation of the solution `esoi-understanding` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: Understanding of an intent could reach people and AI in whatever medium each learns best.

## How the solutions fit together

Understanding is how ESOI reaches the people and agents who apply it. The Standard teaches anyone how a solution is shaped and how a project adopts it, with templates to fill in by hand, and for the order of the work it relies on The ESOI Steps. The Standard also ships the author's skill through Skill Distribution, which publishes a complete public copy that cannot leak or go stale. ESOI Applied to AI Behaviour gives an agent the principles as standing instructions and measures, case by case, whether its replies act on them, asking the ESOI Behaviour Judge to grade what a pattern cannot settle. When a reader needs one part of a project, three parts help. Readable Records gives every intent folder a page made from its records. Spec Search finds the records and standards a request concerns. The Local ESOI Index says which projects apply ESOI and where to look first in each. When a matter concerns several solutions, Solution Consideration forms one prompt per solution and per parent level from the records each connects to, so every solution gets its own consideration. Solution Consideration asks Solution Relevance which solutions a matter concerns, and Solution Relevance ranks them with the records Spec Search finds. The Review Tracker puts the whole intent network and its latest results in front of a reviewer and carries the reviewer's edits back to the records, so people steer by metrics without reading the code. Remote Copy Sync keeps an intent's records in step, both ways, with a copy that people edit in another system, so a person corrects a record where they already work. Specification Writing rates each record against its owner's intent before work proceeds from it, on the one scale every record type shares, recorded through the Implementation Leaderboard.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["ESOI applied to AI behaviour<br/><i>esoi-for-ai</i>"]
    s1["Readable Specifications<br/><i>readable-records</i>"]
    s2["Solution consideration<br/><i>solution-consideration</i>"]
    s3["Solution relevance<br/><i>solution-relevance</i>"]
    s4["Spec Search<br/><i>spec-search</i>"]
    s5["Specification correction<br/><i>specification-correction</i>"]
    s6["Framework guidance<br/><i>the-standard</i>"]
    s7["ESOI behaviour judge<br/><i>esoi-behaviour-judge</i>"]
    s8["Guidance distribution<br/><i>skill-distribution</i>"]
    s9["Application steps<br/><i>the-steps</i>"]
    s1 -->|"An overview page of the intent in each folder that holds specifications, and the form in which each field of a specification is shown"| s5
    s3 -->|"Solutions best first, each with a score and the specifications that brought it"| s2
    s4 -->|"The specifications that bear on the task, best first, each with what it connects to; which stage proposed each; how many times the judge was called; and an indication when nothing bears on the task"| s3
    s7 -->|"A verdict, pass or fail, with its reason in one line"| s0
    s8 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s6
    s9 -->|"The next step, until the intent is specified, built, measured and its best implementation selected"| s6
```

## Running experiments

1. `x-research-standard` One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [ESOI applied to AI behaviour](esoi_for_ai/README.md) (solution with implementations and parts below it): Ensure AI acts by ESOI's principles in its own work.
- [Local ESOI Index](local_application_index/README.md) (solution with implementations): Orient those who carry out intents to where each intent is specified.
- [Readable Specifications](readable_records/README.md) (solution with implementations): Display an intent specification for people to understand at a glance.
- [Remote Copy Sync](remote_copy_sync/README.md) (solution with implementations): Let people correct an intent specification in the system where they already work.
- [Review Tracker](review_tracker/README.md) (solution with implementations): Give an intent owner the whole intent and its latest results to review in one place.
- [Solution consideration](solution_consideration/README.md) (solution with implementations): Inform every judgement about a solution with what that solution has already learned.
- [Solution relevance](solution_relevance/README.md) (solution with implementations): Identify every solution a change, proposal or request concerns.
- [Spec Search](spec_search/README.md) (solution with implementations): Bring each reader the specifications that bear on their task.
- [Specification correction](specification_correction/README.md) (solution with implementations): Let an intent owner correct a specification at the moment and place they notice a fault.
- [Specification writing](specification_writing/README.md) (solution with implementations): Represent the intent owner's meaning exactly in every specification.
- [Framework guidance](the_standard/README.md) (solution with implementations and parts below it): Enable anyone to apply ESOI without its author.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| ESOI applied to AI behaviour: Provide the principles to an AI in the form that measures best across situations that state the behaviour each principle calls for, compared with the same AI without them. | `esoi-for-ai` | `esoi.run("esoi-for-ai", '.')` | Standing instructions (`skill-as-standing-instructions`) | Behaviour adherence |
| Local ESOI Index: Keep a personal index of the systems that hold an intent specification, with where each begins and how they relate, and answer from it for any place or system asked. | `local-application-index` | `esoi.run("local-application-index", '.')` | Index folder in the user's home (`live_index`) | Orientation accuracy |
| Readable Specifications: Generate pages from the specifications that give a reader first what they need first, and report any page that differs from them. | `readable-records` | `esoi.run("readable-records", '.')` | At a glance, full specification below (`at_a_glance`) | Understanding at a glance, Page fidelity |
| Remote Copy Sync: Match each specification with its copy, merge field by field against what both sides last agreed on, carry every change to the other side, and report every conflict with both texts. | `remote-copy-sync` | `esoi.run("remote-copy-sync", '.')` | Two-way sync through an adapter (`adapter_sync`) | Sync fidelity |
| Review Tracker: Gather every specification and its latest result into one view for review, keep the reviewer's notes each time the view is gathered again, and return them to the source. | `review-tracker` | `esoi.run("review-tracker", '.')` | Review tables and a synced sheet (`tracker-and-sheet`) | Review coverage |
| Solution consideration: Form each consideration from the network of specifications connected to a solution, placing what decides the judgement first within the attention available, with one consideration per solution and per level of the hierarchy. | `solution-consideration` | `esoi.run("solution-consideration", {'project': '.', 'solution_id': ''})` | Network by tiers (`network_tiered`) | Consideration soundness |
| Solution relevance: Match a matter to the specifications it resembles, carry each match to the solution it belongs or connects to, and keep those near the best with the parent level of each. | `solution-relevance` | `esoi.run("solution-relevance", ...)` | Word matches carried along connections (`index_with_links`) | Relevance completeness |
| Spec Search: Rank specifications by their bearing on a task through stages of rising cost, return the few that matter with what each connects to, and spend judgement only where cheaper stages leave doubt. | `spec-search` | `esoi.run("spec-search", ...)` | Staged search with a confidence gate (`lexical-vector-gated`) | Search relevance, Recall by words alone |
| Specification correction: Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime. | `specification-correction` | `esoi.run("specification-correction", '.')` | Editable specification page per folder (`records_page`) | Specification editability |
| Specification writing: Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing. | `specification-writing` | `esoi.run("specification-writing", '.')` | Rate and rewrite (`rate-and-rewrite`) | Specification quality |
| Framework guidance: Provide the author's own words as one source, organized by what a reader needs at each step of application, and improve it wherever a reader had to ask. | `the-standard` | `esoi.run("the-standard", '.')` | Single reference document (`standard-document`) | Guidance sufficiency, Application effort |
| ESOI behaviour judge: Judge each work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the intent owner's own judgements. | `esoi-behaviour-judge` | `esoi.run("esoi-behaviour-judge", '.')` | AI judge by stated criteria (`model-judge-on-the-rubric`) | Judge agreement |
| Guidance distribution: Derive every shared copy from the author's one source, verify that each copy equals what the source produces now and holds nothing private, and offer it in a form that needs nothing else to receive. | `skill-distribution` | `esoi.run("skill-distribution", '.')` | Generated public copy (`generated-public-copy`) | Shared copy fidelity |
| Application steps: State one order from why to what to how, sized to the work, that marks where a person is needed and names where to return when something changes. | `the-steps` | `esoi.run("the-steps", '.')` | Complete ordered steps (`esoi-steps`) | Steps followed |

## Problems and ideals

**Problems**

- AI behaviour drifts from principles (`prob-ai-behaviour-drifts-from-principles`): An AI given an intent owner's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.
- Applied structure rediscovered (`prob-applied-structure-is-rediscovered`): Which systems already hold an intent specification, where each begins and how they relate is rediscovered each time work starts, because it is known only to those who were there before.
- Specifications unreadable at a glance (`prob-records-unreadable-at-a-glance`): An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.
- Copies of an intent drift apart (`prob-remote-copy-drifts`): An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.
- Review needs implementations (`prob-review-needs-implementations`): An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.
- Broad consideration (`prob-solution-skipped-in-a-broad-pass`): A matter that concerns several solutions is judged in one broad consideration, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.
- Relevant solutions unknown (`prob-relevant-solutions-not-named`): A change, a proposal or a request concerns some of an intent's solutions, and which ones is not known when work on it begins.
- Relevant specifications not found (`prob-intent-specs-not-found-for-new-input`): Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.
- Finding rebuilt by each system (`prob-spec-search`): Each system that brings relevant specifications to its readers builds its own way of finding them, so what one learns about finding does not improve the others.
- Correction out of reach (`prob-record-hand-editing-is-hard`): An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because the specification is kept in a form and a place made for tools.
- and 6 more: all 16 are in [problems](#problems) of the full record below

**Ideals**

- Principled behaviour (`ideal-principled-behaviour`): A principle exists to the degree that it is acted on. An AI that holds an intent owner's principles acts by them where they call for action and where they call for restraint, so its work can be trusted without being read.
- Found structure (`ideal-found-structure`): Structure that already exists can serve only where it is known to exist. Awareness of where each intent is specified, and of how intents relate, is particular to each person's work, and it turns what exists into the place where work begins.
- Glanceable intent (`ideal-glanceable-intent`): Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.
- Informed judgement (`ideal-each-solution-considered`): Each solution is an area that deserves its own depth of focus, and what it has specified, measured and learned is the expertise that makes that depth possible. Each level of a hierarchy is a distinct scope, with value of its own in how its parts combine.
- Relevant awareness (`ideal-no-solution-skipped`): Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
- Focused attention (`ideal-right-spec-at-the-right-time`): Attention is the scarcest resource of those who carry out an intent. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.
- Shared discovery (`ideal-spec-search`): How to find what is relevant among connected specifications is general to any system; only a system's own content and judgement of meaning are particular to it. What is general serves best when held once, where each improvement benefits every system that relies on it.
- Effortless correction (`ideal-records-edited-where-people-work`): An intent owner's correction is among their most valuable contributions, since it improves both the specification and how future specifications are written. A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- Exact specification (`ideal-exact-specification`): A specification is exact when it says all its intent owner means and nothing else, in words that carry that meaning to a reader who has nothing more. Exactness is reached through correction, and a correction once understood need not be made again.
- Calibrated judgement (`ideal-calibrated-judging`): A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.
- and 2 more: all 12 are in [ideals](#ideals) of the full record below

## Metrics and their leaders

- Behaviour adherence (`metric-esoi-behaviour-adherence`): Ensures an AI's work acts by the intent owner's principles, in restraint as much as in action, as a result of how it was given them.: leader `reference_good`, 52 of 52 cases
- Orientation accuracy (`metric-local-index-lookup`): Ensures those beginning work are pointed to where an intent is specified and how its system relates to others, including for systems that general guidance never named.: leader `live_index`, 10 of 10 cases
- Page fidelity (`metric-readme-fidelity`): Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.: leader `live_readme`, 10 of 10 cases
- Understanding at a glance (`metric-readme-glanceability`): Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next, from a page that says only what is specified.: leader `at_a_glance`, 2 of 4 cases
- Sync fidelity (`metric-remote-sync-fidelity`): Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.
- Review coverage (`metric-review-coverage`): Ensures an intent owner can review every specification of an intent with its latest result in one place, and that every note they make there is kept.: leader `live_tracker`, 10 of 10 cases
- Consideration soundness (`metric-solution-consideration`): Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.: leader `network_tiered`, 22 of 22 cases
- Fit of consideration soundness (`metric-solution-consideration-fit`): Ensures the metric Consideration soundness measures what its solution exists to achieve, as the intent owner judges it.
- Relevance completeness (`metric-solution-relevance`): Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.: leader `index_with_links`, 53 of 86 cases
- Fit of relevance completeness (`metric-solution-relevance-fit`): Ensures the metric Relevance completeness measures what its solution exists to achieve, as the intent owner judges it.
- and 8 more: all 18 are in [metrics](#metrics) of the full record below

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Records beside the code: [implementations/python/esoi/understanding/esoi_for_ai](esoi_for_ai/README.md), [implementations/python/esoi/understanding/local_application_index](local_application_index/README.md), [implementations/python/esoi/understanding/readable_records](readable_records/README.md), [implementations/python/esoi/understanding/remote_copy_sync](remote_copy_sync/README.md), [implementations/python/esoi/understanding/review_tracker](review_tracker/README.md), [implementations/python/esoi/understanding/solution_consideration](solution_consideration/README.md), [implementations/python/esoi/understanding/solution_relevance](solution_relevance/README.md), [implementations/python/esoi/understanding/spec_search](spec_search/README.md), [implementations/python/esoi/understanding/specification_correction](specification_correction/README.md), [implementations/python/esoi/understanding/specification_writing](specification_writing/README.md), [implementations/python/esoi/understanding/the_standard](the_standard/README.md), [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge](esoi_for_ai/esoi_behaviour_judge/README.md), [implementations/python/esoi/understanding/the_standard/skill_distribution](the_standard/skill_distribution/README.md), [implementations/python/esoi/understanding/the_standard/the_steps](the_standard/the_steps/README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)
- Records: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi records where ID` names the file of any record
- Diagram page: [diagram.md](diagram.md)

---

## The full record

### Problems

- AI behaviour drifts from principles (`prob-ai-behaviour-drifts-from-principles`): An AI given an intent owner's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.
- Applied structure rediscovered (`prob-applied-structure-is-rediscovered`): Which systems already hold an intent specification, where each begins and how they relate is rediscovered each time work starts, because it is known only to those who were there before.
- Specifications unreadable at a glance (`prob-records-unreadable-at-a-glance`): An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.
- Copies of an intent drift apart (`prob-remote-copy-drifts`): An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.
- Review needs implementations (`prob-review-needs-implementations`): An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.
- Broad consideration (`prob-solution-skipped-in-a-broad-pass`): A matter that concerns several solutions is judged in one broad consideration, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.
- Relevant solutions unknown (`prob-relevant-solutions-not-named`): A change, a proposal or a request concerns some of an intent's solutions, and which ones is not known when work on it begins.
- Relevant specifications not found (`prob-intent-specs-not-found-for-new-input`): Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.
- Finding rebuilt by each system (`prob-spec-search`): Each system that brings relevant specifications to its readers builds its own way of finding them, so what one learns about finding does not improve the others.
- Correction out of reach (`prob-record-hand-editing-is-hard`): An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because the specification is kept in a form and a place made for tools.
- Intent lost in its specification (`prob-intent-lost-in-specification`): A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
- Corrections repeated (`prob-owner-corrections-unlearned`): A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.
- Framework bound to its author (`prob-others-cannot-adopt`): A framework is applied as intended only by those its author has taught, because what is written about it does not suffice alone.
- Uncalibrated judgement (`prob-behaviour-verdicts-uncalibrated`): A judgement that stands in for a person's, on whether work acts by their principles, may disagree with that person in ways that are not known.
- Guidance unsafe to share (`prob-skill-cannot-be-reached-safely`): Guidance is maintained where its author works, among what is private, so the copy others receive is incomplete, out of date, or carries what was not meant to be shared.
- No order to follow (`prob-no-order-to-follow`): Those who apply a framework know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.

### Ideals

- Principled behaviour (`ideal-principled-behaviour`): A principle exists to the degree that it is acted on. An AI that holds an intent owner's principles acts by them where they call for action and where they call for restraint, so its work can be trusted without being read.
- Found structure (`ideal-found-structure`): Structure that already exists can serve only where it is known to exist. Awareness of where each intent is specified, and of how intents relate, is particular to each person's work, and it turns what exists into the place where work begins.
- Glanceable intent (`ideal-glanceable-intent`): Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.
- Informed judgement (`ideal-each-solution-considered`): Each solution is an area that deserves its own depth of focus, and what it has specified, measured and learned is the expertise that makes that depth possible. Each level of a hierarchy is a distinct scope, with value of its own in how its parts combine.
- Relevant awareness (`ideal-no-solution-skipped`): Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
- Focused attention (`ideal-right-spec-at-the-right-time`): Attention is the scarcest resource of those who carry out an intent. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.
- Shared discovery (`ideal-spec-search`): How to find what is relevant among connected specifications is general to any system; only a system's own content and judgement of meaning are particular to it. What is general serves best when held once, where each improvement benefits every system that relies on it.
- Effortless correction (`ideal-records-edited-where-people-work`): An intent owner's correction is among their most valuable contributions, since it improves both the specification and how future specifications are written. A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- Exact specification (`ideal-exact-specification`): A specification is exact when it says all its intent owner means and nothing else, in words that carry that meaning to a reader who has nothing more. Exactness is reached through correction, and a correction once understood need not be made again.
- Calibrated judgement (`ideal-calibrated-judging`): A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.
- Faithful distribution (`ideal-installable-skill`): Guidance serves when those who apply it hold what its author means now, whole. One source makes that possible: every copy derives from it, and nothing private travels with it.
- Evident next step (`ideal-followable-process`): The order in which work is done shapes what it can become: what is best is defined before anything is built, and measurement continues after. An order serves when the next step is evident at every point, including the point to return to when something changes.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| ESOI applied to AI behaviour: Provide the principles to an AI in the form that measures best across situations that state the behaviour each principle calls for, compared with the same AI without them. | `esoi-for-ai` | Standing instructions (`skill-as-standing-instructions`) | Behaviour adherence |
| Local ESOI Index: Keep a personal index of the systems that hold an intent specification, with where each begins and how they relate, and answer from it for any place or system asked. | `local-application-index` | Index folder in the user's home (`live_index`) | Orientation accuracy |
| Readable Specifications: Generate pages from the specifications that give a reader first what they need first, and report any page that differs from them. | `readable-records` | At a glance, full specification below (`at_a_glance`) | Understanding at a glance, Page fidelity |
| Remote Copy Sync: Match each specification with its copy, merge field by field against what both sides last agreed on, carry every change to the other side, and report every conflict with both texts. | `remote-copy-sync` | Two-way sync through an adapter (`adapter_sync`) | Sync fidelity |
| Review Tracker: Gather every specification and its latest result into one view for review, keep the reviewer's notes each time the view is gathered again, and return them to the source. | `review-tracker` | Review tables and a synced sheet (`tracker-and-sheet`) | Review coverage |
| Solution consideration: Form each consideration from the network of specifications connected to a solution, placing what decides the judgement first within the attention available, with one consideration per solution and per level of the hierarchy. | `solution-consideration` | Network by tiers (`network_tiered`) | Consideration soundness |
| Solution relevance: Match a matter to the specifications it resembles, carry each match to the solution it belongs or connects to, and keep those near the best with the parent level of each. | `solution-relevance` | Word matches carried along connections (`index_with_links`) | Relevance completeness |
| Spec Search: Rank specifications by their bearing on a task through stages of rising cost, return the few that matter with what each connects to, and spend judgement only where cheaper stages leave doubt. | `spec-search` | Staged search with a confidence gate (`lexical-vector-gated`) | Search relevance, Recall by words alone |
| Specification correction: Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime. | `specification-correction` | Editable specification page per folder (`records_page`) | Specification editability |
| Specification writing: Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing. | `specification-writing` | Rate and rewrite (`rate-and-rewrite`) | Specification quality |
| Framework guidance: Provide the author's own words as one source, organized by what a reader needs at each step of application, and improve it wherever a reader had to ask. | `the-standard` | Single reference document (`standard-document`) | Guidance sufficiency, Application effort |
| ESOI behaviour judge: Judge each work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the intent owner's own judgements. | `esoi-behaviour-judge` | AI judge by stated criteria (`model-judge-on-the-rubric`) | Judge agreement |
| Guidance distribution: Derive every shared copy from the author's one source, verify that each copy equals what the source produces now and holds nothing private, and offer it in a form that needs nothing else to receive. | `skill-distribution` | Generated public copy (`generated-public-copy`) | Shared copy fidelity |
| Application steps: State one order from why to what to how, sized to the work, that marks where a person is needed and names where to return when something changes. | `the-steps` | Complete ordered steps (`esoi-steps`) | Steps followed |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Standing instructions | `esoi-for-ai:skill-as-standing-instructions` | [implementations/python/esoi/understanding/esoi_for_ai/interface.py::SkillAsStandingInstructions](esoi_for_ai/interface.py) |  |
| Principles on request | `esoi-for-ai:skill-on-request` | [implementations/python/evaluation/components/behave_by_esoi/impls/skill_on_request.py](../../evaluation/components/behave_by_esoi/impls/skill_on_request.py) |  |
| No principles given | `esoi-for-ai:no-skill` | [implementations/python/evaluation/components/behave_by_esoi/impls/no_skill.py](../../evaluation/components/behave_by_esoi/impls/no_skill.py) |  |
| Review by perspectives | `esoi-for-ai:perspective-review` |  |  |
| Index folder in the user's home | `local-application-index:live_index` | [implementations/python/esoi/understanding/local_application_index/interface.py::LiveIndex](local_application_index/interface.py) |  |
| Routing written into the guidance | `local-application-index:skill_rows` | [implementations/python/evaluation/components/index_projects/impls/skill_rows.py](../../evaluation/components/index_projects/impls/skill_rows.py) |  |
| Each system's own specifications only | `local-application-index:records_only` | [implementations/python/evaluation/components/index_projects/impls/records_only.py](../../evaluation/components/index_projects/impls/records_only.py) |  |
| Specification tables only | `readable-records:full_page` | [implementations/python/esoi/understanding/readable_records/interface.py::FullPageReadme](readable_records/interface.py) |  |
| At a glance, full specification below | `readable-records:at_a_glance` | [implementations/python/esoi/understanding/readable_records/interface.py::AtAGlanceReadme](readable_records/interface.py) |  |
| Compact page of links | `readable-records:links_page` | [implementations/python/esoi/understanding/readable_records/interface.py::LinksPageReadme](readable_records/interface.py) |  |
| Page written by hand | `readable-records:hand-written-readme` |  |  |
| Two-way sync through an adapter | `remote-copy-sync:adapter_sync` | [implementations/python/esoi/understanding/remote_copy_sync/interface.py::AdapterSync](remote_copy_sync/interface.py) |  |
| One-way export | `remote-copy-sync:export_only` |  |  |
| Review tables and a synced sheet | `review-tracker:tracker-and-sheet` | [implementations/python/esoi/understanding/review_tracker/interface.py::TrackerAndSheet](review_tracker/interface.py) |  |
| Review where changes are proposed | `review-tracker:pull-request-review` |  |  |
| Network by tiers | `solution-consideration:network_tiered` | [implementations/python/esoi/understanding/solution_consideration/fan_out.py](solution_consideration/fan_out.py) |  |
| Specification alone | `solution-consideration:definition_only` | [implementations/python/evaluation/components/solution_consideration/impls/definition_only.py](../../evaluation/components/solution_consideration/impls/definition_only.py) |  |
| All knowledge included | `solution-consideration:all_knowledge` | [implementations/python/evaluation/components/solution_consideration/impls/all_knowledge.py](../../evaluation/components/solution_consideration/impls/all_knowledge.py) |  |
| No knowledge included | `solution-consideration:no_knowledge` | [implementations/python/evaluation/components/solution_consideration/impls/no_knowledge.py](../../evaluation/components/solution_consideration/impls/no_knowledge.py) |  |
| Word matches carried along connections | `solution-relevance:index_with_links` | [implementations/python/esoi/understanding/solution_relevance/relevance.py](solution_relevance/relevance.py) |  |
| Word matches alone | `solution-relevance:lexical_index` | [implementations/python/esoi/understanding/solution_relevance/relevance.py](solution_relevance/relevance.py) |  |
| AI reads every solution | `solution-relevance:model_classifier` | [implementations/python/evaluation/components/solution_relevance/impls/model_classifier.py](../../evaluation/components/solution_relevance/impls/model_classifier.py) |  |
| Word matches, then an AI | `solution-relevance:lexical_then_model` | [implementations/python/evaluation/components/solution_relevance/impls/lexical_then_model.py](../../evaluation/components/solution_relevance/impls/lexical_then_model.py) |  |
| Words only | `spec-search:lexical-only` | [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search/spec_search.py) |  |
| Staged search with a confidence gate | `spec-search:lexical-vector-gated` | [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search/spec_search.py) |  |
| Weighted words | `spec-search:weighted-tfidf` | [implementations/python/esoi/understanding/spec_search/spec_index.py](spec_search/spec_index.py) |  |
| Plain overlap of words | `spec-search:term-overlap` | [implementations/python/esoi/understanding/spec_search/spec_index.py](spec_search/spec_index.py) |  |
| Editable specification page per folder | `specification-correction:records_page` | [implementations/python/esoi/understanding/specification_correction/interface.py::EditablePage](specification_correction/interface.py) |  |
| One specification found and changed by id | `specification-correction:edit_by_id` | [implementations/python/esoi/understanding/specification_correction/record_page_commands.py](specification_correction/record_page_commands.py) |  |
| Rate and rewrite | `specification-writing:rate-and-rewrite` | [implementations/python/esoi/understanding/specification_writing/interface.py::RateAndRewrite](specification_writing/interface.py) |  |
| Template prompts alone | `specification-writing:template-questions-alone` |  |  |
| Check of form | `specification-writing:form-check-only` |  |  |
| Owner reads every specification | `specification-writing:owner-reads-every-record` |  |  |
| Restatement by a fresh reader | `specification-writing:fresh-reader-restatement` |  |  |
| Learning from corrections | `specification-writing:learn-from-corrections` | [implementations/python/esoi/understanding/specification_writing/learning.py](specification_writing/learning.py) |  |
| Single reference document | `the-standard:standard-document` | [implementations/python/esoi/understanding/the_standard/interface.py::StandardDocument](the_standard/interface.py) |  |
| Worked example | `the-standard:worked-example-repository` |  |  |
| Documentation by reader need | `the-standard:documentation-folder` | [implementations/python/esoi/understanding/the_standard/interface.py::DocumentationFolder](the_standard/interface.py) |  |
| Guided questions | `the-standard:guided-questionnaire` |  |  |
| AI judge by stated criteria | `esoi-behaviour-judge:model-judge-on-the-rubric` | [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/interface.py::ModelJudgeOnTheRubric](esoi_for_ai/esoi_behaviour_judge/interface.py) |  |
| Fixed patterns only | `esoi-behaviour-judge:regex-checks-only` | [implementations/python/evaluation/components/judge_esoi_behaviour/impls/regex_only.py](../../evaluation/components/judge_esoi_behaviour/impls/regex_only.py) |  |
| Person judges every work | `esoi-behaviour-judge:human-review-of-every-reply` |  |  |
| Generated public copy | `skill-distribution:generated-public-copy` | [implementations/python/esoi/understanding/the_standard/skill_distribution/interface.py::GeneratedPublicCopy](the_standard/skill_distribution/interface.py) |  |
| Copy made by hand | `skill-distribution:hand-copied-folder` |  |  |
| Source shared as it is | `skill-distribution:publish-the-private-folder` |  |  |
| Complete ordered steps | `the-steps:esoi-steps` | [implementations/python/esoi/understanding/the_standard/the_steps/interface.py::EsoiSteps](the_standard/the_steps/interface.py) |  |
| Project documentation checklist | `the-steps:board-checklist` |  |  |
| One-hour first pass | `the-steps:one-hour-pass` |  |  |
| No stated order | `the-steps:no-stated-order` |  |  |

### Investigations behind the knowledge

- `i-research-standard` (review, standard, done 2026-11-10, revisit 2027-11-10): Which established review practices (reporting, protocol, question framing, evidence grading, rapid and software engineering adaptations) can ESOI adopt for every knowledge search, and where does it need its own part? Applied: i1: document:docs/reference/knowledge-search-standard.md; i2: document:docs/reference/knowledge-search-standard.md; i3: document:docs/reference/knowledge-search-standard.md; i4: document:docs/reference/knowledge-search-standard.md; i5: document:docs/reference/knowledge-search-standard.md; i6: document:docs/reference/knowledge-search-standard.md; i7: document:docs/reference/knowledge-search-standard.md; i8: document:docs/reference/knowledge-search-standard.md.

### Experiments

- `x-research-standard` (running, from 2026-11-10, reevaluate 2026-12-10): How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? Held fixed: record format = research.csv and research_items.csv beside knowledge.csv; grade = the A to D rule of esoi evidence; check = advice only.

### Metrics

- Behaviour adherence (`metric-esoi-behaviour-adherence`): Ensures an AI's work acts by the intent owner's principles, in restraint as much as in action, as a result of how it was given them.; `esoi run behave_by_esoi --impl standing_instructions`
- Orientation accuracy (`metric-local-index-lookup`): Ensures those beginning work are pointed to where an intent is specified and how its system relates to others, including for systems that general guidance never named.; `esoi run index_projects --impl live_index; esoi run index_projects --impl skill_rows; esoi run index_projects --impl records_only`
- Page fidelity (`metric-readme-fidelity`): Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.; `esoi run readable_records --impl live_readme`
- Understanding at a glance (`metric-readme-glanceability`): Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next, from a page that says only what is specified.; `esoi run readme_at_a_glance --impl at_a_glance; esoi run readme_at_a_glance --impl full_page; esoi run readme_at_a_glance --impl links_page`
- Sync fidelity (`metric-remote-sync-fidelity`): Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.; `python -m pytest implementations/python/tests/test_remote_sync.py -q`
- Review coverage (`metric-review-coverage`): Ensures an intent owner can review every specification of an intent with its latest result in one place, and that every note they make there is kept.; `esoi run review_tracker --impl live_tracker`
- Consideration soundness (`metric-solution-consideration`): Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.; `esoi run solution_consideration --impl network_tiered; esoi run solution_consideration --impl definition_only; esoi run solution_consideration --impl all_knowledge; esoi run solution_consideration --impl no_knowledge; esoi run consideration_verdicts --impl network_prompt_model; esoi run consideration_verdicts --impl record_alone_model`
- Fit of consideration soundness (`metric-solution-consideration-fit`): Ensures the metric Consideration soundness measures what its solution exists to achieve, as the intent owner judges it.; `none`
- Relevance completeness (`metric-solution-relevance`): Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.; `esoi run solution_relevance --impl index_with_links; esoi run solution_relevance --impl lexical_index; esoi run solution_relevance --impl model_classifier; esoi run solution_relevance --impl lexical_then_model`
- Fit of relevance completeness (`metric-solution-relevance-fit`): Ensures the metric Relevance completeness measures what its solution exists to achieve, as the intent owner judges it.; `none`
- Recall by words alone (`metric-spec-index-recall`): Ensures ranking by words alone places the specifications a task concerns among the first few, at a small fraction of the attention that reading every specification would take.; `esoi run spec_index --impl weighted_tfidf; esoi run spec_index --impl term_overlap`
- Search relevance (`metric-spec-search`): Ensures each reader receives the specifications that bear on their task, and an indication when none do.; `esoi run spec_search --impl gated; esoi run spec_search --impl lexical_only`
- Specification editability (`metric-record-editability`): Ensures a person can correct a specification where they already work, with the correction changing only what they changed and nothing lost.; `python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_record_pages.py implementations/python/tests/test_remote_sync.py -q`
- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.; `none`
- Guidance sufficiency (`metric-docs-and-templates`): Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.; `none`
- Judge agreement (`metric-esoi-judge-agreement`): Ensures a judge's verdicts on whether work acts by the principles can stand in for the intent owner's own.; `esoi run judge_esoi_behaviour --impl model_judge`
- Shared copy fidelity (`metric-skill-copy-agreement`): Ensures those who receive an author's guidance hold what the author says now, whole, with nothing private in it.; `esoi run sync_the_skill --impl live_skill`
- Steps followed (`metric-steps-followed`): Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.; `none`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
