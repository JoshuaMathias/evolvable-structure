# ESOI library's understanding tools

**Vision statement:** An intent is understood as its owner means it by everyone who carries it out.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI library's understanding tools

This sub-intent is an implementation of the solution `esoi-understanding` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: Understanding of an intent could reach each person and AI in the medium in which they learn best. An AI that acts by its owner's principles could carry that understanding into work no person reads. Each correction could teach every later writer, so an intent owner's standard outlasts their attention.

## How the solutions fit together

An intent is understood as its owner means it when the framework is taught to people and to AI, and when each specification is written, read, corrected, reviewed and found without losing that meaning; the solutions here follow in that order, each keeping one of these from failing. Framework guidance teaches anyone to apply ESOI without its author. It takes the order of the work from Application steps, and it reaches those who apply it through Guidance distribution, which delivers the author's current guidance whole and safe. Application steps conveys the author's own text, so it reaches its readers through Guidance distribution as well. ESOI applied to AI behaviour gives an AI the principles in the way that measures best. It reads the principles from the copy that Guidance distribution delivers, and its metric takes each verdict that fixed patterns can't settle from ESOI behaviour judge, whose agreement with the author is measured before its verdicts are trusted. Every metric here that runs on cases is run by Real measurement. Specification writing holds every specification to its owner's meaning through rating, rewriting and what the owner's corrections teach. It records each rating on the scale that Cascading comparison keeps for a metric's first tier, fills the templates that Template following keeps in step with the author's words, shows a writer the owner's confirmed example of a field in the form that Readable specifications gives it, and draws its lessons from the guidance that Guidance distribution delivers. Readable specifications displays an intent so a person understands it at a glance. Specification correction lets the owner change a field where they read it. It shows each field in the form that Readable specifications gives it, and writes each change through the one writer of Intent registry, which retains what a person replaced; Specification writing brings those corrections to whoever writes next, so a correction is made once. Remote copy sync carries a change made in another system back to the source of truth. Review tracker puts the whole intent and its latest results before its owner in one place. As an intent grows, Specification search brings each reader only the specifications that bear on the task. It begins from the few that Word ranking proposes, at no cost, by the words a task shares with them. Solution relevance names every solution a matter concerns. It ranks them from what Specification search finds. Solution consideration informs a judgement about each solution with what that solution has already learned. It learns from Solution relevance which solutions the matter concerns. Intent orientation points whoever begins work to where each intent is specified. Each solution declares its interface and its alternatives through Contextual selection, so a better implementation takes the place of the selected one without change to what depends on it. A correction thereby returns both to the specification and to every later writing, and the owner's meaning is carried further each time it is corrected. Approach choice is the critical thinking of the step where problems and ideals become chosen solutions: before a candidate has runs, it forecasts how likely the candidate is to work from the evidence for its kind, its fit, the perspectives weighed and the skill of what carries it, and recorded outcomes later test that reasoning.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["ESOI applied to AI behaviour<br/><i>esoi-for-ai</i>"]
    s1["Readable specifications<br/><i>readable-specs</i>"]
    s2["Solution consideration<br/><i>solution-consideration</i>"]
    s3["Solution relevance<br/><i>solution-relevance</i>"]
    s4["Specification search<br/><i>spec-search</i>"]
    s5["Specification correction<br/><i>specification-correction</i>"]
    s6["Specification writing<br/><i>specification-writing</i>"]
    s7["Framework guidance<br/><i>the-standard</i>"]
    s8["ESOI behaviour judge<br/><i>esoi-behaviour-judge</i>"]
    s9["Word ranking<br/><i>word-ranking</i>"]
    s10["Guidance distribution<br/><i>skill-distribution</i>"]
    s11["Application steps<br/><i>the-steps</i>"]
    s1 -->|"A page of each intent that opens with what a reader needs first, and every field of a specification as text a person can read, with lists as lists and connections as links"| s5
    s1 -->|"A page of each intent that opens with what a reader needs first, and every field of a specification as text a person can read, with lists as lists and connections as links"| s6
    s3 -->|"Solutions best first, each with a score and the specifications that brought it"| s2
    s4 -->|"The specifications that bear on the task, best first, each with what it connects to, and an indication when nothing bears on the task"| s3
    s8 -->|"A verdict, pass or fail, with its reason in one line"| s0
    s9 -->|"The specifications that share words with the task, best first, each with its score and the words matched"| s4
    s10 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s0
    s10 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s6
    s10 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s7
    s10 -->|"Shared copies equal to what the source produces, and an installed copy for whoever receives one"| s11
    s11 -->|"The next step, until the intent is specified, built, measured and its best implementation selected"| s7
```

## Running experiments

1. `x-research-standard` One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10)

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- [Approach choice](approach_choice/README.md) (solution with implementations): Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.
- [Approach choice quality](approach_choice/README.md) (solution with implementations): Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
- [ESOI applied to AI behaviour](esoi_for_ai/README.md) (solution with implementations and parts below it): Ensure AI acts by ESOI's principles in its own work.
- [Behaviour adherence](esoi_for_ai/README.md) (solution with implementations and parts below it): Ensures an AI's work acts by ESOI's principles, in restraint as much as in action,.
- [Intent orientation](local_application_index/README.md) (solution with implementations): Orient those who carry out intents to where each intent is specified.
- [Orientation accuracy](local_application_index/README.md) (solution with implementations): Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew.
- [Readable specifications](readable_specs/README.md) (solution with implementations): Display an intent specification for people to understand at a glance.
- [Page fidelity](readable_specs/README.md) (solution with implementations): Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.
- [Understanding at a glance](readable_specs/README.md) (solution with implementations): Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next.
- [Remote copy sync](remote_copy_sync/README.md) (solution with implementations): Let people correct an intent specification in the system where they already work.
- [Sync fidelity](remote_copy_sync/README.md) (solution with implementations): Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.
- [Review tracker](review_tracker/README.md) (solution with implementations): Bring the whole of an intent and its latest results before its owner for review.
- [Review coverage](review_tracker/README.md) (solution with implementations): Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept.
- [Solution consideration](solution_consideration/README.md) (solution with implementations): Inform every judgement about a solution with what that solution has already learned.
- [Consideration soundness](solution_consideration/README.md) (solution with implementations): Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.
- [Metric fit](solution_consideration/README.md) (solution with implementations): Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
- [Solution relevance](solution_relevance/README.md) (solution with implementations): Identify every solution a matter concerns.
- [Relevance completeness](solution_relevance/README.md) (solution with implementations): Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.
- [Specification search](spec_search/README.md) (solution with implementations and parts below it): Bring each reader the specifications that bear on their task.
- [Search relevance](spec_search/README.md) (solution with implementations and parts below it): Ensures each reader receives the specifications that bear on their task, and an indication when none do.
- [Specification correction](specification_correction/README.md) (solution with implementations): Let an intent owner correct a specification at the moment and place they notice a fault.
- [Specification editability](specification_correction/README.md) (solution with implementations): Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost.
- [Specification writing](specification_writing/README.md) (solution with implementations): Represent the intent owner's meaning exactly in every specification.
- [Specification quality](specification_writing/README.md) (solution with implementations): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
- [Framework guidance](the_standard/README.md) (solution with implementations and parts below it): Enable anyone to apply ESOI without its author.
- [Guidance sufficiency](the_standard/README.md) (solution with implementations and parts below it): Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.

## Solutions at a glance

| Solution | Handle | Entry call | Selected implementation | Metric |
|---|---|---|---|---|
| Approach choice: Rate each candidate on the three parts with a level and a reason, combine them with approach_forecast into a likelihood with a stated prior, and compare candidates by it; record outcomes as they come and update the prior by calibration. | `approach-choice` | no entry declared | Foundation scales and forecast (`foundation-scales`) | none yet |
| Approach choice quality: See the metric's record and cascading conditionals. | `measure-approach-choice` | no entry declared | none selected | none yet |
| ESOI applied to AI behaviour: Give an AI that carries out an intent the framework's principles, and measure by one judge whether it acts by them. | `esoi-for-ai` | `esoi.run("esoi-for-ai", '.')` | Standing instructions (`skill-as-standing-instructions`) | none yet |
| Behaviour adherence: See the metric's record and cascading conditionals. | `measure-esoi-behaviour-adherence` | no entry declared | none selected | none yet |
| Intent orientation: Point whoever begins work, from the place where they begin (a folder, a file or a request), to the intent that work belongs to, what to read first in its specification, and the intents it relates to. | `local-application-index` | `esoi.run("local-application-index", '.')` | Index kept by the person (`live_index`) | none yet |
| Orientation accuracy: See the metric's record and cascading conditionals. | `measure-local-index-lookup` | no entry declared | none selected | none yet |
| Readable specifications: Generate, from the specifications, pages that give a reader first what they need first, and report any page that differs from its specifications. | `readable-specs` | `esoi.run("readable-specs", '.')` | At a glance, full specification below (`at_a_glance`) | none yet |
| Page fidelity: See the metric's record and cascading conditionals. | `measure-readme-fidelity` | no entry declared | none selected | none yet |
| Understanding at a glance: See the metric's record and cascading conditionals. | `measure-readme-glanceability` | no entry declared | none selected | none yet |
| Remote copy sync: Keep a copy of an intent's specification in the system where people already work, and bring each correction made there to the source of truth, and each change at the source to the copy, with no text lost. | `remote-copy-sync` | `esoi.run("remote-copy-sync", '.')` | Two-way sync through an adapter (`adapter_sync`) | none yet |
| Sync fidelity: See the metric's record and cascading conditionals. | `measure-remote-sync-fidelity` | no entry declared | none selected | none yet |
| Review tracker: Bring each specification of an intent before its owner beside its latest result, where they already review, and keep what they note with the specification it concerns. | `review-tracker` | `esoi.run("review-tracker", '.')` | Spreadsheet of the whole network (`tracker-and-sheet`) | none yet |
| Review coverage: See the metric's record and cascading conditionals. | `measure-review-coverage` | no entry declared | none selected | none yet |
| Solution consideration: Prepare, for each solution a matter concerns, a briefing of what that solution has specified, measured and learned, placing what decides the judgement first within the attention available. | `solution-consideration` | `esoi.run("solution-consideration", {'project': '.', 'solution_id': ''})` | Network by closeness (`network_tiered`) | none yet |
| Consideration soundness: See the metric's record and cascading conditionals. | `measure-solution-consideration` | no entry declared | none selected | none yet |
| Metric fit: See the metric's record and cascading conditionals. | `measure-solution-consideration-fit` | no entry declared | none selected | none yet |
| Solution relevance: Compare a matter, in its own words, with what an intent's specifications say, and return the solutions it most concerns, best first, with the level above each. | `solution-relevance` | `esoi.run("solution-relevance", ...)` | Word matches weighted by connections (`index_with_links`) | none yet |
| Relevance completeness: See the metric's record and cascading conditionals. | `measure-solution-relevance` | no entry declared | none selected | none yet |
| Specification search: Rank an intent's specifications by their bearing on a task, and return the few that rank highest, each with what it connects to, or nothing where none bears. | `spec-search` | `esoi.run("spec-search", ...)` | Staged search with a confidence gate (`lexical-vector-gated`) | none yet |
| Search relevance: See the metric's record and cascading conditionals. | `measure-spec-search` | no entry declared | none selected | none yet |
| Specification correction: Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime. | `specification-correction` | `esoi.run("specification-correction", '.')` | Field-by-field correction (`specs_page`) | none yet |
| Specification editability: See the metric's record and cascading conditionals. | `measure-spec-editability` | no entry declared | none selected | none yet |
| Specification writing: Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing. | `specification-writing` | `esoi.run("specification-writing", '.')` | Rated writing taught by corrections (`rate-and-rewrite`) | none yet |
| Specification quality: See the metric's record and cascading conditionals. | `measure-specification-quality` | no entry declared | none selected | none yet |
| Framework guidance: Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask. | `the-standard` | `esoi.run("the-standard", '.')` | Documentation by reader need (`documentation-folder`) | none yet |
| Guidance sufficiency: See the metric's record and cascading conditionals. | `measure-docs-and-templates` | no entry declared | none selected | none yet |
| ESOI behaviour judge: Judge each piece of work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the author's own verdicts. | `esoi-behaviour-judge` | `esoi.run("esoi-behaviour-judge", '.')` | AI judge by stated criteria (`model-judge-on-the-rubric`) | none yet |
| Judge agreement: See the metric's record and cascading conditionals. | `measure-esoi-judge-agreement` | no entry declared | none selected | none yet |
| Word ranking: Rank every specification by the words it shares with the task, propose the few that rank highest, and keep one line of each for scanning. | `word-ranking` | `esoi.run("word-ranking", ...)` | Weighted words (`weighted-tfidf`) | none yet |
| Candidate recall: See the metric's record and cascading conditionals. | `measure-spec-index-recall` | no entry declared | none selected | none yet |
| Guidance distribution: Derive every shared copy from the author's one source, verify that each copy equals what the source produces now and holds nothing private, and offer it in a form that needs nothing else to receive. | `skill-distribution` | `esoi.run("skill-distribution", '.')` | Generated public copy (`generated-public-copy`) | none yet |
| Shared copy fidelity: See the metric's record and cascading conditionals. | `measure-skill-copy-agreement` | no entry declared | none selected | none yet |
| Application steps: State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change. | `the-steps` | `esoi.run("the-steps", '.')` | Complete ordered steps (`esoi-steps`) | none yet |
| Steps followed: See the metric's record and cascading conditionals. | `measure-steps-followed` | no entry declared | none selected | none yet |

## Problems and ideals

**Problems**

- Approaches chosen by impression (`prob-approaches-chosen-by-impression`): When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.
- AI behaviour drifts from principles (`prob-ai-behaviour-drifts-from-principles`): An AI given ESOI's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.
- Applied structure rediscovered (`prob-applied-structure-is-rediscovered`): Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.
- Specifications unreadable at a glance (`prob-specs-unreadable-at-a-glance`): An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.
- Copies of a specification drift apart (`prob-remote-copy-drifts`): An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.
- Review requires reading implementations (`prob-review-needs-implementations`): An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.
- Uninformed judgement (`prob-solution-skipped-in-a-broad-pass`): A matter that concerns several solutions is judged in one broad pass, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.
- Relevant solutions unknown (`prob-relevant-solutions-not-named`): A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.
- Relevant specifications not found (`prob-intent-specs-not-found-for-new-input`): Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.
- Correction out of reach (`prob-spec-hand-editing-is-hard`): An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.
- and 6 more: all 16 are in [problems](#problems) of the full specifications below

**Ideals**

- Reasoned approach choice (`ideal-reasoned-approach-choice`): Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.
- Principled behaviour (`ideal-principled-behaviour`): A principle exists to the degree that it is acted on. Work by an AI that acts by ESOI's principles, where they call for action and where they call for restraint, can be trusted without being read.
- Known structure (`ideal-found-structure`): Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.
- Glanceable intent (`ideal-glanceable-intent`): Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.
- Informed judgement (`ideal-each-solution-considered`): A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.
- Relevant awareness (`ideal-no-solution-skipped`): Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
- Focused attention (`ideal-right-spec-at-the-right-time`): Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.
- Effortless correction (`ideal-specs-edited-where-people-work`): A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- Exact specification (`ideal-exact-specification`): An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.
- Calibrated judgement (`ideal-calibrated-judging`): A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.
- and 2 more: all 12 are in [ideals](#ideals) of the full specifications below

## Metrics and their leaders

- Approach choice quality (`metric-approach-choice`): Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
- Behaviour adherence (`metric-esoi-behaviour-adherence`): Ensures an AI's work acts by ESOI's principles, in restraint as much as in action,.: leader `reference_good`, 52 of 52 cases
- Orientation accuracy (`metric-local-index-lookup`): Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew.: leader `live_index`, 10 of 10 cases
- Page fidelity (`metric-readme-fidelity`): Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.: leader `live_readme`, 10 of 10 cases
- Understanding at a glance (`metric-readme-glanceability`): Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next.: leader `at_a_glance`, 2 of 4 cases
- Sync fidelity (`metric-remote-sync-fidelity`): Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.
- Review coverage (`metric-review-coverage`): Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept.: leader `live_tracker`, 10 of 10 cases
- Consideration soundness (`metric-solution-consideration`): Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.: leader `network_tiered`, 22 of 22 cases
- Metric fit (`metric-solution-consideration-fit`): Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
- Relevance completeness (`metric-solution-relevance`): Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.: leader `index_with_links`, 53 of 86 cases
- and 8 more: all 18 are in [metrics](#metrics) of the full specifications below

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Specifications beside the code: [implementations/python/esoi/understanding/approach_choice](approach_choice/README.md), [implementations/python/esoi/understanding/esoi_for_ai](esoi_for_ai/README.md), [implementations/python/esoi/understanding/local_application_index](local_application_index/README.md), [implementations/python/esoi/understanding/readable_specs](readable_specs/README.md), [implementations/python/esoi/understanding/remote_copy_sync](remote_copy_sync/README.md), [implementations/python/esoi/understanding/review_tracker](review_tracker/README.md), [implementations/python/esoi/understanding/solution_consideration](solution_consideration/README.md), [implementations/python/esoi/understanding/solution_relevance](solution_relevance/README.md), [implementations/python/esoi/understanding/spec_search](spec_search/README.md), [implementations/python/esoi/understanding/specification_correction](specification_correction/README.md), [implementations/python/esoi/understanding/specification_writing](specification_writing/README.md), [implementations/python/esoi/understanding/the_standard](the_standard/README.md), [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge](esoi_for_ai/esoi_behaviour_judge/README.md), [implementations/python/esoi/understanding/spec_search/word_ranking](spec_search/word_ranking/README.md), [implementations/python/esoi/understanding/the_standard/skill_distribution](the_standard/skill_distribution/README.md), [implementations/python/esoi/understanding/the_standard/the_steps](the_standard/the_steps/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

---

## The full specifications

### Problems

- Approaches chosen by impression (`prob-approaches-chosen-by-impression`): When problems and ideals are turned into solutions, which approaches to have is decided by impression: a candidate seems promising, familiar or well presented, and is adopted, compared or dropped without a stated judgement of how likely it is to work for this intent.
- AI behaviour drifts from principles (`prob-ai-behaviour-drifts-from-principles`): An AI given ESOI's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.
- Applied structure rediscovered (`prob-applied-structure-is-rediscovered`): Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.
- Specifications unreadable at a glance (`prob-specs-unreadable-at-a-glance`): An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.
- Copies of a specification drift apart (`prob-remote-copy-drifts`): An intent's specification is read and corrected in more than one system, and the copies drift apart: a correction made in one doesn't reach the others, or a later change from elsewhere overwrites it.
- Review requires reading implementations (`prob-review-needs-implementations`): An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.
- Uninformed judgement (`prob-solution-skipped-in-a-broad-pass`): A matter that concerns several solutions is judged in one broad pass, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.
- Relevant solutions unknown (`prob-relevant-solutions-not-named`): A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.
- Relevant specifications not found (`prob-intent-specs-not-found-for-new-input`): Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.
- Correction out of reach (`prob-spec-hand-editing-is-hard`): An intent owner who notices that a specification doesn't say what they mean can't correct it at the moment and place they notice, because where a specification is read and where it is kept differ.
- Intent lost in its specification (`prob-intent-lost-in-specification`): A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
- Corrections repeated (`prob-owner-corrections-unlearned`): A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.
- Framework bound to its author (`prob-others-cannot-adopt`): ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- Uncalibrated judgement (`prob-behaviour-verdicts-uncalibrated`): A judgement that stands in for the author's own, on whether work acts by ESOI's principles, may disagree with the author in ways that are not known.
- Guidance unsafe to share (`prob-skill-cannot-be-reached-safely`): Guidance is maintained where its author works, among what is private, so the copy others receive is incomplete, out of date, or carries what was not meant to be shared.
- No order to follow (`prob-no-order-to-follow`): Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.

### Ideals

- Reasoned approach choice (`ideal-reasoned-approach-choice`): Which solutions an intent has is a judgement, and a judgement is worth what its reasoning is worth. An approach chosen for stated reasons, each a likelihood that outcomes can test, can be trusted as far as those reasons have held before.
- Principled behaviour (`ideal-principled-behaviour`): A principle exists to the degree that it is acted on. Work by an AI that acts by ESOI's principles, where they call for action and where they call for restraint, can be trusted without being read.
- Known structure (`ideal-found-structure`): Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.
- Glanceable intent (`ideal-glanceable-intent`): Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.
- Informed judgement (`ideal-each-solution-considered`): A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.
- Relevant awareness (`ideal-no-solution-skipped`): Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
- Focused attention (`ideal-right-spec-at-the-right-time`): Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.
- Effortless correction (`ideal-specs-edited-where-people-work`): A correction is made when it costs no more than noticing the fault, and it holds its value when it changes only what was meant and reaches everywhere the intent is read.
- Exact specification (`ideal-exact-specification`): An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.
- Calibrated judgement (`ideal-calibrated-judging`): A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.
- Faithful guidance (`ideal-installable-skill`): Guidance serves when those who apply it hold what its author means now, whole, and nothing the author did not mean for them.
- Evident next step (`ideal-followable-process`): Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.

### Solutions

| Solution | Handle | Selected | Metric |
|---|---|---|---|
| Approach choice: Rate each candidate on the three parts with a level and a reason, combine them with approach_forecast into a likelihood with a stated prior, and compare candidates by it; record outcomes as they come and update the prior by calibration. | `approach-choice` | Foundation scales and forecast (`foundation-scales`) | none yet |
| Approach choice quality: See the metric's record and cascading conditionals. | `measure-approach-choice` | none selected | none yet |
| ESOI applied to AI behaviour: Give an AI that carries out an intent the framework's principles, and measure by one judge whether it acts by them. | `esoi-for-ai` | Standing instructions (`skill-as-standing-instructions`) | none yet |
| Behaviour adherence: See the metric's record and cascading conditionals. | `measure-esoi-behaviour-adherence` | none selected | none yet |
| Intent orientation: Point whoever begins work, from the place where they begin (a folder, a file or a request), to the intent that work belongs to, what to read first in its specification, and the intents it relates to. | `local-application-index` | Index kept by the person (`live_index`) | none yet |
| Orientation accuracy: See the metric's record and cascading conditionals. | `measure-local-index-lookup` | none selected | none yet |
| Readable specifications: Generate, from the specifications, pages that give a reader first what they need first, and report any page that differs from its specifications. | `readable-specs` | At a glance, full specification below (`at_a_glance`) | none yet |
| Page fidelity: See the metric's record and cascading conditionals. | `measure-readme-fidelity` | none selected | none yet |
| Understanding at a glance: See the metric's record and cascading conditionals. | `measure-readme-glanceability` | none selected | none yet |
| Remote copy sync: Keep a copy of an intent's specification in the system where people already work, and bring each correction made there to the source of truth, and each change at the source to the copy, with no text lost. | `remote-copy-sync` | Two-way sync through an adapter (`adapter_sync`) | none yet |
| Sync fidelity: See the metric's record and cascading conditionals. | `measure-remote-sync-fidelity` | none selected | none yet |
| Review tracker: Bring each specification of an intent before its owner beside its latest result, where they already review, and keep what they note with the specification it concerns. | `review-tracker` | Spreadsheet of the whole network (`tracker-and-sheet`) | none yet |
| Review coverage: See the metric's record and cascading conditionals. | `measure-review-coverage` | none selected | none yet |
| Solution consideration: Prepare, for each solution a matter concerns, a briefing of what that solution has specified, measured and learned, placing what decides the judgement first within the attention available. | `solution-consideration` | Network by closeness (`network_tiered`) | none yet |
| Consideration soundness: See the metric's record and cascading conditionals. | `measure-solution-consideration` | none selected | none yet |
| Metric fit: See the metric's record and cascading conditionals. | `measure-solution-consideration-fit` | none selected | none yet |
| Solution relevance: Compare a matter, in its own words, with what an intent's specifications say, and return the solutions it most concerns, best first, with the level above each. | `solution-relevance` | Word matches weighted by connections (`index_with_links`) | none yet |
| Relevance completeness: See the metric's record and cascading conditionals. | `measure-solution-relevance` | none selected | none yet |
| Specification search: Rank an intent's specifications by their bearing on a task, and return the few that rank highest, each with what it connects to, or nothing where none bears. | `spec-search` | Staged search with a confidence gate (`lexical-vector-gated`) | none yet |
| Search relevance: See the metric's record and cascading conditionals. | `measure-spec-search` | none selected | none yet |
| Specification correction: Write each correction into the one field it changes, wherever the specification is read, marked with who made it and merged with any change made elsewhere in the meantime. | `specification-correction` | Field-by-field correction (`specs_page`) | none yet |
| Specification editability: See the metric's record and cascading conditionals. | `measure-spec-editability` | none selected | none yet |
| Specification writing: Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing. | `specification-writing` | Rated writing taught by corrections (`rate-and-rewrite`) | none yet |
| Specification quality: See the metric's record and cascading conditionals. | `measure-specification-quality` | none selected | none yet |
| Framework guidance: Convey ESOI as its author states it in a form a newcomer can act on alone, and improve that form wherever a newcomer had to ask. | `the-standard` | Documentation by reader need (`documentation-folder`) | none yet |
| Guidance sufficiency: See the metric's record and cascading conditionals. | `measure-docs-and-templates` | none selected | none yet |
| ESOI behaviour judge: Judge each piece of work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the author's own verdicts. | `esoi-behaviour-judge` | AI judge by stated criteria (`model-judge-on-the-rubric`) | none yet |
| Judge agreement: See the metric's record and cascading conditionals. | `measure-esoi-judge-agreement` | none selected | none yet |
| Word ranking: Rank every specification by the words it shares with the task, propose the few that rank highest, and keep one line of each for scanning. | `word-ranking` | Weighted words (`weighted-tfidf`) | none yet |
| Candidate recall: See the metric's record and cascading conditionals. | `measure-spec-index-recall` | none selected | none yet |
| Guidance distribution: Derive every shared copy from the author's one source, verify that each copy equals what the source produces now and holds nothing private, and offer it in a form that needs nothing else to receive. | `skill-distribution` | Generated public copy (`generated-public-copy`) | none yet |
| Shared copy fidelity: See the metric's record and cascading conditionals. | `measure-skill-copy-agreement` | none selected | none yet |
| Application steps: State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change. | `the-steps` | Complete ordered steps (`esoi-steps`) | none yet |
| Steps followed: See the metric's record and cascading conditionals. | `measure-steps-followed` | none selected | none yet |

### Implementations

| Implementation | Handle | Where | Sub-intent |
|---|---|---|---|
| Foundation scales and forecast | `approach-choice:foundation-scales` | [implementations/python/esoi/optimization/leaderboard/rating_scale.py::approach_forecast](../optimization/leaderboard/rating_scale.py) |  |
| Standing instructions | `esoi-for-ai:skill-as-standing-instructions` | [implementations/python/esoi/understanding/esoi_for_ai/interface.py::SkillAsStandingInstructions](esoi_for_ai/interface.py) |  |
| Principles on request | `esoi-for-ai:skill-on-request` | [implementations/python/evaluation/components/behave_by_esoi/impls/skill_on_request.py](../../evaluation/components/behave_by_esoi/impls/skill_on_request.py) |  |
| Principles held by reviewers | `esoi-for-ai:perspective-review` |  |  |
| Index kept by the person | `local-application-index:live_index` | [implementations/python/esoi/understanding/local_application_index/interface.py::LiveIndex](local_application_index/interface.py) |  |
| Routing written into the guidance | `local-application-index:skill_rows` | [implementations/python/evaluation/components/index_projects/impls/skill_rows.py](../../evaluation/components/index_projects/impls/skill_rows.py) |  |
| Each intent's own specifications only | `local-application-index:specs_only` | [implementations/python/evaluation/components/index_projects/impls/specs_only.py](../../evaluation/components/index_projects/impls/specs_only.py) |  |
| Whole specification in order | `readable-specs:full_page` | [implementations/python/esoi/understanding/readable_specs/interface.py::FullPageReadme](readable_specs/interface.py) |  |
| At a glance, full specification below | `readable-specs:at_a_glance` | [implementations/python/esoi/understanding/readable_specs/interface.py::AtAGlanceReadme](readable_specs/interface.py) |  |
| Compact page of links | `readable-specs:links_page` | [implementations/python/esoi/understanding/readable_specs/interface.py::LinksPageReadme](readable_specs/interface.py) |  |
| Two-way sync through an adapter | `remote-copy-sync:adapter_sync` | [implementations/python/esoi/understanding/remote_copy_sync/interface.py::AdapterSync](remote_copy_sync/interface.py) |  |
| One-way export | `remote-copy-sync:export_only` |  |  |
| Spreadsheet of the whole network | `review-tracker:tracker-and-sheet` | [implementations/python/esoi/understanding/review_tracker/interface.py::TrackerAndSheet](review_tracker/interface.py) |  |
| Review where changes are proposed | `review-tracker:pull-request-review` |  |  |
| Network by closeness | `solution-consideration:network_tiered` | [implementations/python/esoi/understanding/solution_consideration/fan_out.py](solution_consideration/fan_out.py) |  |
| Specification alone | `solution-consideration:definition_only` | [implementations/python/evaluation/components/solution_consideration/impls/definition_only.py](../../evaluation/components/solution_consideration/impls/definition_only.py) |  |
| All knowledge included | `solution-consideration:all_knowledge` | [implementations/python/evaluation/components/solution_consideration/impls/all_knowledge.py](../../evaluation/components/solution_consideration/impls/all_knowledge.py) |  |
| No knowledge included | `solution-consideration:no_knowledge` | [implementations/python/evaluation/components/solution_consideration/impls/no_knowledge.py](../../evaluation/components/solution_consideration/impls/no_knowledge.py) |  |
| Word matches weighted by connections | `solution-relevance:index_with_links` | [implementations/python/esoi/understanding/solution_relevance/relevance.py](solution_relevance/relevance.py) |  |
| Word matches alone | `solution-relevance:lexical_index` | [implementations/python/esoi/understanding/solution_relevance/relevance.py](solution_relevance/relevance.py) |  |
| AI reads every solution | `solution-relevance:model_classifier` | [implementations/python/evaluation/components/solution_relevance/impls/model_classifier.py](../../evaluation/components/solution_relevance/impls/model_classifier.py) |  |
| Word matches, then an AI | `solution-relevance:lexical_then_model` | [implementations/python/evaluation/components/solution_relevance/impls/lexical_then_model.py](../../evaluation/components/solution_relevance/impls/lexical_then_model.py) |  |
| Staged search with a confidence gate | `spec-search:lexical-vector-gated` | [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search/spec_search.py) |  |
| Words alone | `spec-search:weighted-tfidf` | [implementations/python/esoi/understanding/spec_search/spec_search.py::lexical_only](spec_search/spec_search.py) |  |
| Field-by-field correction | `specification-correction:specs_page` | [implementations/python/esoi/understanding/specification_correction/interface.py::EditablePage](specification_correction/interface.py) |  |
| Rated writing taught by corrections | `specification-writing:rate-and-rewrite` | [implementations/python/esoi/understanding/specification_writing/interface.py::RateAndRewrite](specification_writing/interface.py) |  |
| Owner reads and teaches | `specification-writing:owner-reads-every-spec` |  |  |
| Single reference document | `the-standard:standard-document` | [implementations/python/esoi/understanding/the_standard/interface.py::StandardDocument](the_standard/interface.py) |  |
| Worked example alone | `the-standard:worked-example-repository` |  |  |
| Documentation by reader need | `the-standard:documentation-folder` | [implementations/python/esoi/understanding/the_standard/interface.py::DocumentationFolder](the_standard/interface.py) |  |
| Guided questions | `the-standard:guided-questionnaire` |  |  |
| AI judge by stated criteria | `esoi-behaviour-judge:model-judge-on-the-rubric` | [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/interface.py::ModelJudgeOnTheRubric](esoi_for_ai/esoi_behaviour_judge/interface.py) |  |
| Fixed patterns only | `esoi-behaviour-judge:regex-checks-only` | [implementations/python/evaluation/components/judge_esoi_behaviour/impls/regex_only.py](../../evaluation/components/judge_esoi_behaviour/impls/regex_only.py) |  |
| Author judges all work | `esoi-behaviour-judge:human-review-of-every-reply` |  |  |
| Weighted words | `word-ranking:weighted-tfidf` | [implementations/python/esoi/understanding/spec_search/spec_index.py::weighted_tfidf](spec_search/spec_index.py) |  |
| Plain overlap of words | `word-ranking:term-overlap` | [implementations/python/esoi/understanding/spec_search/spec_index.py::term_overlap](spec_search/spec_index.py) |  |
| Generated public copy | `skill-distribution:generated-public-copy` | [implementations/python/esoi/understanding/the_standard/skill_distribution/interface.py::GeneratedPublicCopy](the_standard/skill_distribution/interface.py) |  |
| Copy made by hand | `skill-distribution:hand-copied-folder` |  |  |
| Complete ordered steps | `the-steps:esoi-steps` | [implementations/python/esoi/understanding/the_standard/the_steps/interface.py::EsoiSteps](the_standard/the_steps/interface.py) |  |
| Project documentation checklist | `the-steps:board-checklist` |  |  |

### Investigations behind the knowledge

- `i-research-standard` (review, standard, done 2026-11-10, revisit 2027-11-10): Which established review practices (reporting, protocol, question framing, evidence grading, rapid and software engineering adaptations) can ESOI adopt for every knowledge search, and where does it need its own part? Applied: i1: document:docs/reference/knowledge-search-standard.md; i2: document:docs/reference/knowledge-search-standard.md; i3: document:docs/reference/knowledge-search-standard.md; i4: document:docs/reference/knowledge-search-standard.md; i5: document:docs/reference/knowledge-search-standard.md; i6: document:docs/reference/knowledge-search-standard.md; i7: document:docs/reference/knowledge-search-standard.md; i8: document:docs/reference/knowledge-search-standard.md.

### Experiments

- `x-research-standard` (running, from 2026-11-10, reevaluate 2026-12-10): How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? Held fixed: specification format = research.csv and research_items.csv beside knowledge.csv; grade = the A to D rule of esoi evidence; check = advice only.

### Metrics

- Approach choice quality (`metric-approach-choice`): Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.; `none`
- Behaviour adherence (`metric-esoi-behaviour-adherence`): Ensures an AI's work acts by ESOI's principles, in restraint as much as in action,.; `esoi run behave_by_esoi --impl standing_instructions`
- Orientation accuracy (`metric-local-index-lookup`): Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew.; `esoi run index_projects --impl live_index; esoi run index_projects --impl skill_rows; esoi run index_projects --impl specs_only`
- Page fidelity (`metric-readme-fidelity`): Ensures a generated page says exactly what its specifications say, and that a page which differs is reported.; `esoi run readable_specs --impl live_readme`
- Understanding at a glance (`metric-readme-glanceability`): Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next.; `esoi run readme_at_a_glance --impl at_a_glance; esoi run readme_at_a_glance --impl full_page; esoi run readme_at_a_glance --impl links_page`
- Sync fidelity (`metric-remote-sync-fidelity`): Ensures a correction made in either copy of an intent's specification reaches the other whole, and that no text either side wrote is lost.; `python -m pytest implementations/python/tests/test_remote_sync.py -q`
- Review coverage (`metric-review-coverage`): Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept.; `esoi run review_tracker --impl live_tracker`
- Consideration soundness (`metric-solution-consideration`): Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else.; `esoi run solution_consideration --impl network_tiered; esoi run solution_consideration --impl definition_only; esoi run solution_consideration --impl all_knowledge; esoi run solution_consideration --impl no_knowledge; esoi run consideration_verdicts --impl network_prompt_model; esoi run consideration_verdicts --impl spec_alone_model`
- Metric fit (`metric-solution-consideration-fit`): Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.; `none`
- Relevance completeness (`metric-solution-relevance`): Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.; `esoi run solution_relevance --impl index_with_links; esoi run solution_relevance --impl lexical_index; esoi run solution_relevance --impl model_classifier; esoi run solution_relevance --impl lexical_then_model`
- Search relevance (`metric-spec-search`): Ensures each reader receives the specifications that bear on their task, and an indication when none do.; `esoi run spec_search --impl gated; esoi run spec_search --impl lexical_only`
- Specification editability (`metric-spec-editability`): Ensures an intent owner's correction takes effect with as little effort as noticing the fault, changing only what they changed, with nothing lost.; `python -m pytest implementations/python/tests/test_row_edit.py implementations/python/tests/test_spec_pages.py -q`
- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.; `none`
- Guidance sufficiency (`metric-docs-and-templates`): Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.; `none`
- Judge agreement (`metric-esoi-judge-agreement`): Ensures a judge's verdicts on an AI's work agree with those ESOI's author would give.; `esoi run judge_esoi_behaviour --impl model_judge`
- Candidate recall (`metric-spec-index-recall`): Ensures the specifications a task concerns are among the few proposed before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full.; `esoi run spec_index --impl weighted_tfidf; esoi run spec_index --impl term_overlap`
- Shared copy fidelity (`metric-skill-copy-agreement`): Ensures a copy of an author's guidance is shared only when it holds what the author says now, whole, with nothing private in it.; `esoi run sync_the_skill --impl live_skill`
- Steps followed (`metric-steps-followed`): Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.; `none`


*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
