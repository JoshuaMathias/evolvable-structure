# How People and Agents Come to Apply ESOI

**Vision statement:** Documentation ensures that an intent is optimally carried out.

Breadcrumb: [Top](../../../../esoi/README.md) > How People and Agents Come to Apply ESOI

This sub-intent is an implementation of the solution `esoi-understanding` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: ESOI can be taught and guided in many media (documents, an installable skill, a questionnaire, standing instructions for agents, generated pages, a course) for people who never install the tools. This creative space goes beyond any one tool, and it is where every adopter first meets ESOI.

## How the solutions fit together

Understanding is how ESOI reaches the people and agents who apply it. The Standard teaches anyone how a solution is shaped and how a project adopts it, with templates to fill in by hand, and for the order of the work it relies on The ESOI Steps. The Standard also ships the author's skill through Skill Distribution, which publishes a complete public copy that cannot leak or go stale. ESOI Applied to AI Behaviour gives an agent the principles as standing instructions and measures, case by case, whether its replies act on them, asking the ESOI Behaviour Judge to grade what a pattern cannot settle. When a reader needs one part of a project, three parts help. Readable Records gives every intent folder a page made from its records. Spec Search finds the records and standards a request concerns. The Local ESOI Index says which projects apply ESOI and where to look first in each. When a matter concerns several solutions, Solution Consideration forms one prompt per solution and per parent level from the records each connects to, so every solution gets its own consideration. Solution Consideration asks Solution Relevance which solutions a matter concerns, and Solution Relevance ranks them with the records Spec Search finds. The Review Tracker puts the whole intent network and its latest results in front of a reviewer and carries the reviewer's edits back to the records, so people steer by metrics without reading the code. Remote Copy Sync keeps an intent's records in step, both ways, with a copy that people edit in another system, so a person corrects a record where they already work. Specification Writing rates each record against its owner's intent before work proceeds from it, on the one scale every record type shares, recorded through the Implementation Leaderboard.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["ESOI Applied to AI Behaviour<br/><i>esoi-for-ai</i>"]
    s1["Solution Consideration<br/><i>solution-consideration</i>"]
    s2["Solution Relevance<br/><i>solution-relevance</i>"]
    s3["Spec Search<br/><i>spec-search</i>"]
    s4["The Standard<br/><i>the-standard</i>"]
    s5["ESOI Behaviour Judge<br/><i>esoi-behaviour-judge</i>"]
    s6["Skill Distribution<br/><i>skill-distribution</i>"]
    s7["The ESOI Steps<br/><i>the-steps</i>"]
    s2 -->|"Solutions best first, each with a score and the records that reached it; the caller adds the parents"| s1
    s3 -->|"A Selection: ranked items best first with their linked items, the candidates, which search proposed each, the number of judge calls, the route and the no-solution cue"| s2
    s5 -->|"A verdict (pass or fail) and a one-line reason"| s0
    s6 -->|"A public skill folder, a plugin manifest and marketplace file, and an installed copy"| s4
    s7 -->|"Linked records, a checked metric, measured implementations and a recorded selection; a short summary of how the steps were applied"| s4
```

## Running experiments

1. `x-research-standard` One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [ESOI Applied to AI Behaviour](esoi_for_ai/README.md) (solution with implementations and parts below it): Make an AI agent act by the evolvable-structure principles when designing, building, writing and advising.
- [Local ESOI Index](local_application_index/README.md) (solution with implementations): Find which projects ESOI is applied to, how they relate and where to look first in each.
- [Readable Records](readable_records/README.md) (solution with implementations): Give every intent folder a page, made from its records, that says at a glance what the intent is and how its parts fit, and a page of the whole records that a person reads, follows links through and edits.
- [Remote Copy Sync](remote_copy_sync/README.md) (solution with implementations): Keep the records of one intent in step, both ways, with a copy that people edit in another system.
- [Review Tracker](review_tracker/README.md) (solution with implementations): Put the whole intent network and its current results in front of a reviewer, and carry their edits back to the records.
- [Solution Consideration](solution_consideration/README.md) (solution with implementations): Give each relevant solution its own consideration, with a prompt formed from the records it connects to, for any pass of AI that judges work against it.
- [Solution Relevance](solution_relevance/README.md) (solution with implementations): Name, for any change, candidate or request, the solutions that need their own consideration, so none is skipped.
- [Spec Search](spec_search/README.md) (solution with implementations): Find the records, standards and product items that a request concerns, cheapest first, each with the records it links to.
- [Specification Writing](specification_writing/README.md) (solution with implementations): Help any writer of specifications, an AI above all, say exactly what the owner means, briefly, so a reader can act on it alone.
- [The Standard](the_standard/README.md) (solution with implementations and parts below it): Teach anyone, person or AI, how a solution is shaped and how a project adopts it, with explanation and fill-in templates that need no code.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| ESOI Applied to AI Behaviour: Give the agent the principles in a chosen form and measure, case by case, whether its replies act on them compared with the same agent without them. | `esoi-for-ai` | `esoi.run("esoi-for-ai", '.')` | Skill as standing instructions (`skill-as-standing-instructions`) | Behaviour adherence |
| Local ESOI Index: Look the project up in the person's own index of pointers and relations, and answer none for a path outside every project. | `local-application-index` | `esoi.run("local-application-index", '.')` | Index folder in the user's home (`live_index`) | Local index lookup cases |
| Readable Records: Generate the pages from the records, report any page that no longer matches them, and write a person's edits on a page back to the records. | `readable-records` | `esoi.run("readable-records", '.')` | At a glance, full record below (`at_a_glance`) | README glanceability, README fidelity, Record editability |
| Remote Copy Sync: Match records through a map of ids, merge each field against what both sides held at the last sync, and leave what is specific to the other system to an adapter. | `remote-copy-sync` | `esoi.run("remote-copy-sync", '.')` | Sync through an adapter (`adapter_sync`) | Remote sync fidelity |
| Review Tracker: Build one review view from the records and results, and return the reviewer's edits to the records so that rebuilds keep them. | `review-tracker` | `esoi.run("review-tracker", '.')` | Tracker and sheet (`tracker-and-sheet`) | Review coverage |
| Solution Consideration: Gather the records connected to a solution, weight each by the kind of edge that connects it, fill a size budget with the closest and most decision-relevant records first, and offer its knowledge items for the situation to choose from. | `solution-consideration` | `esoi.run("solution-consideration", {'project': '.', 'solution_id': ''})` | Network by tiers (`network_tiered`) | Deciding records reach the pass |
| Solution Relevance: Rank the records a text matches, carry each match to the solution it belongs to or links to, keep the solutions that score near the best, and add the parent level after them. | `solution-relevance` | `esoi.run("solution-relevance", ...)` | Index with links (`index_with_links`) | Relevant solutions named, recall first |
| Spec Search: Score the records lexically with the index's own formula, fuse that ranking with an optional semantic search the caller supplies, let only confident results through a gate with named thresholds, and let a judge the caller supplies choose at most once, keeping the candidates when it fails. | `spec-search` | `esoi.run("spec-search", ...)` | Lexical vector gated (`lexical-vector-gated`) | Spec search correctness, Specification recall at k |
| Specification Writing: Judge each specification against the intent it stands for before work proceeds from it. | `specification-writing` | `esoi.run("specification-writing", '.')` | Rate and rewrite (`rate-and-rewrite`) | Specification quality |
| The Standard: Lay out the shape of a solution and the steps to adopt it in documents that can be followed alone: explain each idea in plain words and provide templates that can be filled in without code. | `the-standard` | `esoi.run("the-standard", '.')` | Standard document (`standard-document`) | Adoption effort, Newcomer effort |
| ESOI Behaviour Judge: Grade each reply against a rubric and score the grader against labelled replies, counting false passes and false fails apart. | `esoi-behaviour-judge` | `esoi.run("esoi-behaviour-judge", '.')` | Model judge on the rubric (`model-judge-on-the-rubric`) | Judge agreement |
| Skill Distribution: Generate the public copy from the source, check it against the source, and scan it for private terms, paths and addresses; let a program read the packaged copy through esoi.skill_text and esoi.skill_dir. | `skill-distribution` | `esoi.run("skill-distribution", '.')` | Generated public copy (`generated-public-copy`) | Skill copy agreement and leaks |
| The ESOI Steps: State the steps in order from why to what to how, mark the human steps, and name where to return when something changes. | `the-steps` | `esoi.run("the-steps", '.')` | The ESOI steps (`esoi-steps`) | Steps followed |

## Problems and ideals

**Problems**

- AI behaviour drifts from the principles (`prob-ai-behaviour-drifts-from-principles`): An AI agent asked to do work applies the principles inconsistently, and how often is rarely measured. It builds a framework for a one-off fix, treats a task as a problem, merges use cases whose best differs into one function, drops the qualifier from a rule it restates, or pastes a fifth copy, and the instructions meant to prevent this (a skill, a system prompt) are edited with no measure showing whether the behaviour got better or worse.
- Applied structure is rediscovered (`prob-applied-structure-is-rediscovered`): Where ESOI is already applied, how those projects relate and where to look in each is rediscovered in every session.
- Records unreadable at a glance (`prob-records-unreadable-at-a-glance`): An intent's folder of CSV files states it completely, but a person clicking into it cannot tell at a glance what the intent is for, how its solutions fit or where to go next: that takes opening several files and following ids between them.
- A remote copy of the records drifts (`prob-remote-copy-drifts`): A copy of an intent's records that people edit in another system drifts from the repository: edits made there do not reach the records, and changes made here overwrite them, so two versions of one intent are kept and reconciled by hand.
- Review needs implementations (`prob-review-needs-implementations`): A person who wants to steer quality has to read implementations, because ideals, metrics and current results are not gathered anywhere they can read and correct.
- A solution's own records skipped in a broad pass (`prob-solution-skipped-in-a-broad-pass`): One pass of AI judges a change, a candidate or a finding across many solutions from general knowledge, and the records a solution already holds (a measured result that lost, a finding, its Knowledge) are not in front of it. A candidate whose arm was already measured and lost is rated strongest by reputation.
- The solutions a matter concerns are not named (`prob-relevant-solutions-not-named`): A change, an outside candidate, a request or a bug report concerns some of a project's solutions, and no step of the work names which. A pass is then either broad, judging everything from general knowledge, or narrow by guess, and a solution that needed consideration is skipped.
- Specifications not found for new input (`prob-intent-specs-not-found-for-new-input`): A new use case or input arrives, and it is hard for a person or an AI to tell which of a project's problems, ideals, solutions, implementations and metrics apply without reading most of them. The specifications exist, but finding the relevant few is left to whoever happens to remember them.
- Specifications hard to search (`prob-spec-search`): A system that finds a repository's records for a request, or finds them together with its own notes or documents, rebuilds the same stages inside its own code: lexical scoring, a semantic search, rank fusion, a confidence gate, one judging call and the way a ranked record brings its links. The copy in one product cannot be reused or improved by the next.
- Intent lost in its specification (`prob-intent-lost-in-specification`): A specification can pass every check of form and still misstate its owner's intent: vague where the intent is specific, padded, silent where a reader needs it, or adding what was not meant.
- and 5 more: all 15 are in [problems](#problems) of the full record below

**Ideals**

- Principled behaviour (`ideal-principled-behaviour`): An AI agent acts by the principles in its own work, including holding back where structure costs more than it returns, and keeps every qualifier when it restates one.
- Found structure (`ideal-found-structure`): Structure that already exists is found and reused instead of rediscovered.
- Glanceable intent (`ideal-glanceable-intent`): Anyone clicking into an intent folder sees on the first screen what the intent is, how its solutions fit together and where to go next.
- Each solution considered on its own records (`ideal-each-solution-considered`): Every solution a matter concerns receives its own consideration, against its own records, and no level of the hierarchy is skipped.
- No relevant solution skipped (`ideal-no-solution-skipped`): Every solution a matter concerns is named for its own consideration, with few that it does not concern.
- Right specification at the right time (`ideal-right-spec-at-the-right-time`): For any new use case or input, whoever applies a project's specifications works from the few that bear on it, at a small fraction of the cost of reading them all.
- Shared specification search (`ideal-spec-search`): An application that finds specifications for a request writes only what is its own, and every improvement to finding them reaches it without a change on its side.
- Exact specification (`ideal-exact-specification`): Every specification says exactly what its owner means: enough for a reader to act alone, and no more.
- Adoptable structure (`ideal-adoptable-structure`): Another team can apply the same structure to its own code by following one standard and reusing this library's tools.
- Calibrated judging (`ideal-calibrated-judging`): A judge's verdicts agree with the human verdicts they stand in for, and where they disagree is known.
- and 2 more: all 12 are in [ideals](#ideals) of the full record below

## Metrics and their leaders

- Behaviour adherence (`metric-esoi-behaviour-adherence`): Share of cases where an agent's reply acts by the principle the case tests, per principle, for each way of giving the agent the principles and for an agent without them.: leader `reference_good`, 52 of 52 cases
- Local index lookup cases (`metric-local-index-lookup`): Measures whether a lookup finds the project, its first file and its relations for a world of projects the guidance never named.: leader `live_index`, 10 of 10 cases
- README fidelity (`metric-readme-fidelity`): Measures whether the generated page equals what the records say and is reported when it does not.: leader `live_readme`, 10 of 10 cases
- README glanceability (`metric-readme-glanceability`): Measures whether an intent folder's README tells a person on the first screen what the intent is, how its solutions fit and where to go next.: leader `at_a_glance`, 2 of 4 cases
- Remote sync fidelity (`metric-remote-sync-fidelity`): Measures whether an edit made in the remote copy and a change made here both reach the other side whole, and whether a conflict or a lost map of ids loses either text.
- Review coverage (`metric-review-coverage`): Share of records and verdicts present in the sheet, and share of reviewer edits that survive a rebuild and reach the repository.: leader `live_tracker`, 10 of 10 cases
- Deciding records reach the pass (`metric-solution-consideration`): Measures whether a pass of AI that considers one solution is given the records its verdict depends on, the ones held only in the network (a recorded result, a finding, the parent, the children's coherence, a dependency's interface) included, within a size budget, closest first; and, at the paid stages, whether such a pass reaches the verdict the records support where a pass without them does not. Knowledge cases ask whether the items a situation bears on reach the pass while contradicted, expired and unrelated ones do not.: leader `network_tiered`, 22 of 22 cases
- Whether metric-solution-consideration fits its solution (`metric-solution-consideration-fit`): The intent owner's judgement of whether metric-solution-consideration measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.
- Relevant solutions named, recall first (`metric-solution-relevance`): Measures whether, for a change, a candidate or a request, every solution that needed its own consideration is named, and how few that did not, at what cost: on cases mined from a repository's history (a commit's subject in, the solutions whose code it changed out) and hand-labelled cases for requests, outside candidates and bug reports, with a held-out share.: leader `index_with_links`, 53 of 86 cases
- Whether metric-solution-relevance fits its solution (`metric-solution-relevance-fit`): The intent owner's judgement of whether metric-solution-relevance measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.
- and 7 more: all 17 are in [metrics](#metrics) of the full record below

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Records beside the code: [implementations/python/esoi/understanding/esoi_for_ai](esoi_for_ai/README.md), [implementations/python/esoi/understanding/local_application_index](local_application_index/README.md), [implementations/python/esoi/understanding/readable_records](readable_records/README.md), [implementations/python/esoi/understanding/remote_copy_sync](remote_copy_sync/README.md), [implementations/python/esoi/understanding/review_tracker](review_tracker/README.md), [implementations/python/esoi/understanding/solution_consideration](solution_consideration/README.md), [implementations/python/esoi/understanding/solution_relevance](solution_relevance/README.md), [implementations/python/esoi/understanding/spec_search](spec_search/README.md), [implementations/python/esoi/understanding/specification_writing](specification_writing/README.md), [implementations/python/esoi/understanding/the_standard](the_standard/README.md), [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge](esoi_for_ai/esoi_behaviour_judge/README.md), [implementations/python/esoi/understanding/the_standard/skill_distribution](the_standard/skill_distribution/README.md), [implementations/python/esoi/understanding/the_standard/the_steps](the_standard/the_steps/README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)
- Records: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi records where ID` names the file of any record
- Diagram page: [diagram.md](diagram.md)

---

## The full record

### Problems

- AI behaviour drifts from the principles (`prob-ai-behaviour-drifts-from-principles`): An AI agent asked to do work applies the principles inconsistently, and how often is rarely measured. It builds a framework for a one-off fix, treats a task as a problem, merges use cases whose best differs into one function, drops the qualifier from a rule it restates, or pastes a fifth copy, and the instructions meant to prevent this (a skill, a system prompt) are edited with no measure showing whether the behaviour got better or worse.
- Applied structure is rediscovered (`prob-applied-structure-is-rediscovered`): Where ESOI is already applied, how those projects relate and where to look in each is rediscovered in every session.
- Records unreadable at a glance (`prob-records-unreadable-at-a-glance`): An intent's folder of CSV files states it completely, but a person clicking into it cannot tell at a glance what the intent is for, how its solutions fit or where to go next: that takes opening several files and following ids between them.
- A remote copy of the records drifts (`prob-remote-copy-drifts`): A copy of an intent's records that people edit in another system drifts from the repository: edits made there do not reach the records, and changes made here overwrite them, so two versions of one intent are kept and reconciled by hand.
- Review needs implementations (`prob-review-needs-implementations`): A person who wants to steer quality has to read implementations, because ideals, metrics and current results are not gathered anywhere they can read and correct.
- A solution's own records skipped in a broad pass (`prob-solution-skipped-in-a-broad-pass`): One pass of AI judges a change, a candidate or a finding across many solutions from general knowledge, and the records a solution already holds (a measured result that lost, a finding, its Knowledge) are not in front of it. A candidate whose arm was already measured and lost is rated strongest by reputation.
- The solutions a matter concerns are not named (`prob-relevant-solutions-not-named`): A change, an outside candidate, a request or a bug report concerns some of a project's solutions, and no step of the work names which. A pass is then either broad, judging everything from general knowledge, or narrow by guess, and a solution that needed consideration is skipped.
- Specifications not found for new input (`prob-intent-specs-not-found-for-new-input`): A new use case or input arrives, and it is hard for a person or an AI to tell which of a project's problems, ideals, solutions, implementations and metrics apply without reading most of them. The specifications exist, but finding the relevant few is left to whoever happens to remember them.
- Specifications hard to search (`prob-spec-search`): A system that finds a repository's records for a request, or finds them together with its own notes or documents, rebuilds the same stages inside its own code: lexical scoring, a semantic search, rank fusion, a confidence gate, one judging call and the way a ranked record brings its links. The copy in one product cannot be reused or improved by the next.
- Intent lost in its specification (`prob-intent-lost-in-specification`): A specification can pass every check of form and still misstate its owner's intent: vague where the intent is specific, padded, silent where a reader needs it, or adding what was not meant.
- Owner corrections unlearned (`prob-owner-corrections-unlearned`): An AI repeats a specification fault its owner already corrected, because the correction is not kept or shown to the next writer.
- Others cannot adopt (`prob-others-cannot-adopt`): There is no worked, checked example of evolvable structure in code, so each team that wants it designs its own from prose.
- Behaviour verdicts uncalibrated (`prob-behaviour-verdicts-uncalibrated`): A model that grades whether a reply acts by the principles can disagree with the people whose intent the principles express, can favour its own phrasing when it wrote the reply, and can pass a reply that uses the right words while doing the opposite. How far it disagrees is seldom measured, so a score built on its verdicts looks like evidence but may measure the judge.
- Skill cannot be reached safely (`prob-skill-cannot-be-reached-safely`): A person who wants to use the author's skill cannot get it in a form that is both complete and safe to publish. The skill lives in a private folder next to material that is not public, so it cannot simply be shared; a copy made by hand starts to drift on the first edit; and a leaked name, path or internal process cannot be taken back once published.
- No order to follow (`prob-no-order-to-follow`): People who want to apply ESOI have the five record types and the principles but no order to follow. They do not know what to do first, write implementations before deciding what best means, trust a metric before checking that it tells good from bad, skip the perspectives that would find gaps, and stop after the first build instead of looping back.

### Ideals

- Principled behaviour (`ideal-principled-behaviour`): An AI agent acts by the principles in its own work, including holding back where structure costs more than it returns, and keeps every qualifier when it restates one.
- Found structure (`ideal-found-structure`): Structure that already exists is found and reused instead of rediscovered.
- Glanceable intent (`ideal-glanceable-intent`): Anyone clicking into an intent folder sees on the first screen what the intent is, how its solutions fit together and where to go next.
- Each solution considered on its own records (`ideal-each-solution-considered`): Every solution a matter concerns receives its own consideration, against its own records, and no level of the hierarchy is skipped.
- No relevant solution skipped (`ideal-no-solution-skipped`): Every solution a matter concerns is named for its own consideration, with few that it does not concern.
- Right specification at the right time (`ideal-right-spec-at-the-right-time`): For any new use case or input, whoever applies a project's specifications works from the few that bear on it, at a small fraction of the cost of reading them all.
- Shared specification search (`ideal-spec-search`): An application that finds specifications for a request writes only what is its own, and every improvement to finding them reaches it without a change on its side.
- Exact specification (`ideal-exact-specification`): Every specification says exactly what its owner means: enough for a reader to act alone, and no more.
- Adoptable structure (`ideal-adoptable-structure`): Another team can apply the same structure to its own code by following one standard and reusing this library's tools.
- Calibrated judging (`ideal-calibrated-judging`): A judge's verdicts agree with the human verdicts they stand in for, and where they disagree is known.
- Installable skill (`ideal-installable-skill`): A stranger gets the author's current skill, complete and public-safe, in one step, while the author keeps one source of truth.
- Followable process (`ideal-followable-process`): Anyone applying ESOI can follow one stated order from purpose to selection by metric, sized to the work, and knows where to return when something changes.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| ESOI Applied to AI Behaviour: Give the agent the principles in a chosen form and measure, case by case, whether its replies act on them compared with the same agent without them. | `esoi-for-ai` | Skill as standing instructions (`skill-as-standing-instructions`) | Behaviour adherence |
| Local ESOI Index: Look the project up in the person's own index of pointers and relations, and answer none for a path outside every project. | `local-application-index` | Index folder in the user's home (`live_index`) | Local index lookup cases |
| Readable Records: Generate the pages from the records, report any page that no longer matches them, and write a person's edits on a page back to the records. | `readable-records` | At a glance, full record below (`at_a_glance`) | README glanceability, README fidelity, Record editability |
| Remote Copy Sync: Match records through a map of ids, merge each field against what both sides held at the last sync, and leave what is specific to the other system to an adapter. | `remote-copy-sync` | Sync through an adapter (`adapter_sync`) | Remote sync fidelity |
| Review Tracker: Build one review view from the records and results, and return the reviewer's edits to the records so that rebuilds keep them. | `review-tracker` | Tracker and sheet (`tracker-and-sheet`) | Review coverage |
| Solution Consideration: Gather the records connected to a solution, weight each by the kind of edge that connects it, fill a size budget with the closest and most decision-relevant records first, and offer its knowledge items for the situation to choose from. | `solution-consideration` | Network by tiers (`network_tiered`) | Deciding records reach the pass |
| Solution Relevance: Rank the records a text matches, carry each match to the solution it belongs to or links to, keep the solutions that score near the best, and add the parent level after them. | `solution-relevance` | Index with links (`index_with_links`) | Relevant solutions named, recall first |
| Spec Search: Score the records lexically with the index's own formula, fuse that ranking with an optional semantic search the caller supplies, let only confident results through a gate with named thresholds, and let a judge the caller supplies choose at most once, keeping the candidates when it fails. | `spec-search` | Lexical vector gated (`lexical-vector-gated`) | Spec search correctness, Specification recall at k |
| Specification Writing: Judge each specification against the intent it stands for before work proceeds from it. | `specification-writing` | Rate and rewrite (`rate-and-rewrite`) | Specification quality |
| The Standard: Lay out the shape of a solution and the steps to adopt it in documents that can be followed alone: explain each idea in plain words and provide templates that can be filled in without code. | `the-standard` | Standard document (`standard-document`) | Adoption effort, Newcomer effort |
| ESOI Behaviour Judge: Grade each reply against a rubric and score the grader against labelled replies, counting false passes and false fails apart. | `esoi-behaviour-judge` | Model judge on the rubric (`model-judge-on-the-rubric`) | Judge agreement |
| Skill Distribution: Generate the public copy from the source, check it against the source, and scan it for private terms, paths and addresses; let a program read the packaged copy through esoi.skill_text and esoi.skill_dir. | `skill-distribution` | Generated public copy (`generated-public-copy`) | Skill copy agreement and leaks |
| The ESOI Steps: State the steps in order from why to what to how, mark the human steps, and name where to return when something changes. | `the-steps` | The ESOI steps (`esoi-steps`) | Steps followed |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Skill as standing instructions | `esoi-for-ai:skill-as-standing-instructions` | [implementations/python/esoi/understanding/esoi_for_ai/interface.py::SkillAsStandingInstructions](esoi_for_ai/interface.py) |  |
| Skill on request | `esoi-for-ai:skill-on-request` | [implementations/python/evaluation/components/behave_by_esoi/impls/skill_on_request.py](../../evaluation/components/behave_by_esoi/impls/skill_on_request.py) |  |
| No skill | `esoi-for-ai:no-skill` | [implementations/python/evaluation/components/behave_by_esoi/impls/no_skill.py](../../evaluation/components/behave_by_esoi/impls/no_skill.py) |  |
| Perspective review | `esoi-for-ai:perspective-review` |  |  |
| Index folder in the user's home | `local-application-index:live_index` | [implementations/python/esoi/understanding/local_application_index/interface.py::LiveIndex](local_application_index/interface.py) |  |
| Routing rows in the skill's index | `local-application-index:skill_rows` | [implementations/python/evaluation/components/index_projects/impls/skill_rows.py](../../evaluation/components/index_projects/impls/skill_rows.py) |  |
| Each project's own records only | `local-application-index:records_only` | [implementations/python/evaluation/components/index_projects/impls/records_only.py](../../evaluation/components/index_projects/impls/records_only.py) |  |
| Record tables only | `readable-records:full_page` | [implementations/python/esoi/understanding/readable_records/interface.py::FullPageReadme](readable_records/interface.py) |  |
| At a glance, full record below | `readable-records:at_a_glance` | [implementations/python/esoi/understanding/readable_records/interface.py::AtAGlanceReadme](readable_records/interface.py) |  |
| Compact page of links | `readable-records:links_page` | [implementations/python/esoi/understanding/readable_records/interface.py::LinksPageReadme](readable_records/interface.py) |  |
| README written by hand | `readable-records:hand-written-readme` |  |  |
| Editable records page per folder | `readable-records:records_page` |  |  |
| Sync through an adapter | `remote-copy-sync:adapter_sync` | [implementations/python/esoi/understanding/remote_copy_sync/interface.py::AdapterSync](remote_copy_sync/interface.py) |  |
| One-way export | `remote-copy-sync:export_only` |  |  |
| Tracker and sheet | `review-tracker:tracker-and-sheet` | [implementations/python/esoi/understanding/review_tracker/interface.py::TrackerAndSheet](review_tracker/interface.py) |  |
| Review in the pull request | `review-tracker:pull-request-review` |  |  |
| Network by tiers | `solution-consideration:network_tiered` | [implementations/python/esoi/understanding/solution_consideration/fan_out.py](solution_consideration/fan_out.py) |  |
| The solution's record alone | `solution-consideration:definition_only` | [implementations/python/evaluation/components/solution_consideration/impls/definition_only.py](../../evaluation/components/solution_consideration/impls/definition_only.py) |  |
| Every knowledge item written in | `solution-consideration:all_knowledge` | [implementations/python/evaluation/components/solution_consideration/impls/all_knowledge.py](../../evaluation/components/solution_consideration/impls/all_knowledge.py) |  |
| No knowledge | `solution-consideration:no_knowledge` | [implementations/python/evaluation/components/solution_consideration/impls/no_knowledge.py](../../evaluation/components/solution_consideration/impls/no_knowledge.py) |  |
| Index with links | `solution-relevance:index_with_links` | [implementations/python/esoi/understanding/solution_relevance/relevance.py](solution_relevance/relevance.py) |  |
| Lexical index | `solution-relevance:lexical_index` | [implementations/python/esoi/understanding/solution_relevance/relevance.py](solution_relevance/relevance.py) |  |
| Cheap model over every solution | `solution-relevance:model_classifier` | [implementations/python/evaluation/components/solution_relevance/impls/model_classifier.py](../../evaluation/components/solution_relevance/impls/model_classifier.py) |  |
| Lexical candidates, then a cheap model | `solution-relevance:lexical_then_model` | [implementations/python/evaluation/components/solution_relevance/impls/lexical_then_model.py](../../evaluation/components/solution_relevance/impls/lexical_then_model.py) |  |
| Lexical only | `spec-search:lexical-only` | [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search/spec_search.py) |  |
| Lexical vector gated | `spec-search:lexical-vector-gated` | [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search/spec_search.py) |  |
| Field-weighted TF-IDF over the index | `spec-search:weighted-tfidf` | [implementations/python/esoi/understanding/spec_search/spec_index.py](spec_search/spec_index.py) |  |
| Plain term overlap | `spec-search:term-overlap` | [implementations/python/esoi/understanding/spec_search/spec_index.py](spec_search/spec_index.py) |  |
| Rate and rewrite | `specification-writing:rate-and-rewrite` | [implementations/python/esoi/understanding/specification_writing/interface.py::RateAndRewrite](specification_writing/interface.py) |  |
| Template questions alone | `specification-writing:template-questions-alone` |  |  |
| Form check only | `specification-writing:form-check-only` |  |  |
| Owner reads every record | `specification-writing:owner-reads-every-record` |  |  |
| Fresh reader restatement | `specification-writing:fresh-reader-restatement` |  |  |
| Learn from corrections | `specification-writing:learn-from-corrections` | [implementations/python/esoi/understanding/specification_writing/learning.py](specification_writing/learning.py) |  |
| Standard document | `the-standard:standard-document` | [implementations/python/esoi/understanding/the_standard/interface.py::StandardDocument](the_standard/interface.py) |  |
| Worked example repository | `the-standard:worked-example-repository` |  |  |
| Documentation folder | `the-standard:documentation-folder` | [implementations/python/esoi/understanding/the_standard/interface.py::DocumentationFolder](the_standard/interface.py) |  |
| Guided questionnaire | `the-standard:guided-questionnaire` |  |  |
| Model judge on the rubric | `esoi-behaviour-judge:model-judge-on-the-rubric` | [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/interface.py::ModelJudgeOnTheRubric](esoi_for_ai/esoi_behaviour_judge/interface.py) |  |
| Regex checks only | `esoi-behaviour-judge:regex-checks-only` | [implementations/python/evaluation/components/judge_esoi_behaviour/impls/regex_only.py](../../evaluation/components/judge_esoi_behaviour/impls/regex_only.py) |  |
| Human review of every reply | `esoi-behaviour-judge:human-review-of-every-reply` |  |  |
| Generated public copy | `skill-distribution:generated-public-copy` | [implementations/python/esoi/understanding/the_standard/skill_distribution/interface.py::GeneratedPublicCopy](the_standard/skill_distribution/interface.py) |  |
| Hand-copied folder | `skill-distribution:hand-copied-folder` |  |  |
| Publish the private folder | `skill-distribution:publish-the-private-folder` |  |  |
| The ESOI steps | `the-steps:esoi-steps` | [implementations/python/esoi/understanding/the_standard/the_steps/interface.py::EsoiSteps](the_standard/the_steps/interface.py) |  |
| Project Documentation board checklist | `the-steps:board-checklist` |  |  |
| One-hour first pass | `the-steps:one-hour-pass` |  |  |
| No stated order | `the-steps:no-stated-order` |  |  |

### Investigations behind the knowledge

- `i-research-standard` (review, standard, done 2026-11-10, revisit 2027-11-10): Which established review practices (reporting, protocol, question framing, evidence grading, rapid and software engineering adaptations) can ESOI adopt for every knowledge search, and where does it need its own part? Applied: i1: document:docs/reference/knowledge-search-standard.md; i2: document:docs/reference/knowledge-search-standard.md; i3: document:docs/reference/knowledge-search-standard.md; i4: document:docs/reference/knowledge-search-standard.md; i5: document:docs/reference/knowledge-search-standard.md; i6: document:docs/reference/knowledge-search-standard.md; i7: document:docs/reference/knowledge-search-standard.md; i8: document:docs/reference/knowledge-search-standard.md.

### Experiments

- `x-research-standard` (running, from 2026-11-10, reevaluate 2026-12-10): How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? Held fixed: record format = research.csv and research_items.csv beside knowledge.csv; grade = the A to D rule of esoi evidence; check = advice only.

### Metrics

- Behaviour adherence (`metric-esoi-behaviour-adherence`): Share of cases where an agent's reply acts by the principle the case tests, per principle, for each way of giving the agent the principles and for an agent without them.; `esoi run behave_by_esoi --impl standing_instructions`
- Local index lookup cases (`metric-local-index-lookup`): Measures whether a lookup finds the project, its first file and its relations for a world of projects the guidance never named.; `esoi run index_projects --impl live_index; esoi run index_projects --impl skill_rows; esoi run index_projects --impl records_only`
- README fidelity (`metric-readme-fidelity`): Measures whether the generated page equals what the records say and is reported when it does not.; `esoi run readable_records --impl live_readme`
- README glanceability (`metric-readme-glanceability`): Measures whether an intent folder's README tells a person on the first screen what the intent is, how its solutions fit and where to go next.; `esoi run readme_at_a_glance --impl at_a_glance; esoi run readme_at_a_glance --impl full_page; esoi run readme_at_a_glance --impl links_page`
- Remote sync fidelity (`metric-remote-sync-fidelity`): Measures whether an edit made in the remote copy and a change made here both reach the other side whole, and whether a conflict or a lost map of ids loses either text.; `python -m pytest implementations/python/tests/test_remote_sync.py -q`
- Review coverage (`metric-review-coverage`): Share of records and verdicts present in the sheet, and share of reviewer edits that survive a rebuild and reach the repository.; `esoi run review_tracker --impl live_tracker`
- Deciding records reach the pass (`metric-solution-consideration`): Measures whether a pass of AI that considers one solution is given the records its verdict depends on, the ones held only in the network (a recorded result, a finding, the parent, the children's coherence, a dependency's interface) included, within a size budget, closest first; and, at the paid stages, whether such a pass reaches the verdict the records support where a pass without them does not. Knowledge cases ask whether the items a situation bears on reach the pass while contradicted, expired and unrelated ones do not.; `esoi run solution_consideration --impl network_tiered; esoi run solution_consideration --impl definition_only; esoi run solution_consideration --impl all_knowledge; esoi run solution_consideration --impl no_knowledge; esoi run consideration_verdicts --impl network_prompt_model; esoi run consideration_verdicts --impl record_alone_model`
- Whether metric-solution-consideration fits its solution (`metric-solution-consideration-fit`): The intent owner's judgement of whether metric-solution-consideration measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.; `none`
- Relevant solutions named, recall first (`metric-solution-relevance`): Measures whether, for a change, a candidate or a request, every solution that needed its own consideration is named, and how few that did not, at what cost: on cases mined from a repository's history (a commit's subject in, the solutions whose code it changed out) and hand-labelled cases for requests, outside candidates and bug reports, with a held-out share.; `esoi run solution_relevance --impl index_with_links; esoi run solution_relevance --impl lexical_index; esoi run solution_relevance --impl model_classifier; esoi run solution_relevance --impl lexical_then_model`
- Whether metric-solution-relevance fits its solution (`metric-solution-relevance-fit`): The intent owner's judgement of whether metric-solution-relevance measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.; `none`
- Specification recall at k (`metric-spec-index-recall`): Measures whether the records a request concerns are among the first few returned for labelled requests (direct, longer and noisier, naming two records, and concerning nothing), run on the live index of this repository's own records, and what share of the records' size the tier-0 scan costs. Nothing is simulated: the index and both ranking functions are the shipped code; a request whose words share nothing with its record is expected to be missed here and is the job of a consumer's vector search.; `esoi run spec_index --impl weighted_tfidf; esoi run spec_index --impl term_overlap`
- Spec search correctness (`metric-spec-search`): Measures whether the records and items a request concerns are among the ranked keys for labelled requests (plain words, an item of another source, and a request about nothing) on the live records of this repository.; `esoi run spec_search --impl gated; esoi run spec_search --impl lexical_only`
- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.; `none`
- Newcomer effort (`metric-docs-and-templates`): Measures how many steps and files a newcomer needs to reach a passing check from the documentation alone.; `none`
- Judge agreement (`metric-esoi-judge-agreement`): Agreement of a judge's verdicts with labelled replies, with false passes and false fails counted apart and the share of labels that are a person's.; `esoi run judge_esoi_behaviour --impl model_judge`
- Skill copy agreement and leaks (`metric-skill-copy-agreement`): Whether the public copy equals what the source generates, and how many private terms, paths or emails it holds.; `esoi run sync_the_skill --impl live_skill`
- Steps followed (`metric-steps-followed`): Measures how well a stated order lets a person or an agent apply ESOI to real work without help.; `none`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
