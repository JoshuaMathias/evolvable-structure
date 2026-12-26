# Specifications of ui

**ESOI User Interface**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/SPECS.md#esoi)

## Intent

### ui

<!-- esoi-base: name=d2f9133a vision_statement=c0f86f4d opportunities=2c70c6b7 solution_coherence=fee14fc2 solution_diagram=cfe5f59b implements=1c678717 description=703c91b1 advantages=91c90623 disadvantages=33b65949 artifacts=0dd1f4c8 uses_solution_ids=39eff20c -->

**Name:** ESOI User Interface

**Vision statement:** The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.

**Opportunities:** Each intent owner could meet the framework through the entry that fits where they are now, and a wealth of solutions fitted automatically to that moment could replace one fixed path for everyone. Each integration of the framework into another system could improve the path for every owner that system serves.

**Solution coherence:** An owner reaches the framework from where they are when the entry fits their present moment and the order of the work follows from it. Start where the owner is gives each owner the best entry, beginning with their whole life and then each new intention underneath the intention it serves. Follow application steps gives the order of the work, in the author's own steps. Both are made of the framework's own solutions, so the path improves as their metrics improve them. Follow application steps begins, for any person who lacks what a topic needs, with Learn ESOI, which explains just that topic and is run only when the context-sufficiency judge says the person lacks it. Follow application steps then turns, for each intent, to Define the intent, which states the intent that the specifications are written under. Follow application steps next relies on Brainstorm specifications to propose one-liners for a type and on Write specifications to write full fields for what the owner kept. Follow application steps repeats them as a loop in which each iteration decides what is next to specify, does only that step and takes the owner's feedback on just that output, so the order is not fixed and the loop ends when the owner confirms the whole set. Follow application steps relies on Review intents with their results and on Correct specifications in place for that feedback. Last, once the specifications are confirmed, Follow application steps hands the solutions over to Write the implementations, which gives each of them ways to compete on its metric, driven by the intent's next milestone. Share a session gives the owner of an intent and the AI acting for them one view of the work while it runs: a page of where it stands, drawn from the specifications, and a page of their own on which what the next step asked them and what they answered is kept.

**Solution diagram:** flowchart LR; A["Start where the owner is"]; B["Follow application steps"]; L["Learn ESOI"]; D["Define the intent"]; W["Write specifications"]; K["Brainstorm specifications"]; X["Write the implementations"]; L --> B; D --> B; K --> B; W --> B; X --> B

**Implements:** [apply-framework](../SPECS.md#apply-framework) (Apply the framework)

**Description:** The intent is specified from its owner's own words through the framework's guidance and specification templates, each part first in its simplest form, and the open-source ESOI library then carries out what can be automated in each part. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. Products that integrate ESOI are solutions in this sub-intent. Life Design and the creation of a new intention are the interfaces to the starting point: Life Design is recommended first, after which each new intention starts underneath the top intention it serves.

**Advantages:** Because verification and selection are automated, specifications stay consistent as the intent grows and the best implementation is used without anyone attending to it. Because AI can run the library's tools continually, progress continues with little human input. Because the library reads specifications written from the templates alone, an intent can be established before the library is taken up.

**Disadvantages:** Its automation reaches only what a program can run, which favors intents built as software. The library must be installed, and specifications kept where and how it reads them, before it returns that cost. What is automated can be trusted more than it deserves: a passing check says specifications are consistent, not that they say what the intent owner means.

**Artifacts:**
- [implementations/python/esoi/ui/apply_esoi.py::EsoiUserInterface](apply_esoi.py) | the entry that calls each other sub-intent in turn
- [implementations/python/esoi/](..) | the library, one folder per solution
- $ esoi check | verifies an intent's specifications and what is built from them
- [docs/how-to/](../../../../docs/how-to) | how each tool is applied
- [implementations/python/esoi/ui/the_steps/](the_steps) | Application steps, the written order of the work

**Uses solution ids:**
- [design-framework](../SPECS.md#design-framework) (Design the framework)
- [communicate-intent](../SPECS.md#communicate-intent) (Communicate intent)
- [ensure-structure](../SPECS.md#ensure-structure) (Ensure structure)
- [optimize-intent](../SPECS.md#optimize-intent) (Optimize intent)
- [operate-esoi](../SPECS.md#operate-esoi) (Operate ESOI)
- [skill-distribution](../structure/skill_distribution/SPECS.md#skill-distribution) (Distribute guidance)
- [evolve-way-of-working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Definitions:** text` to fill one): Definitions.

## Problems

None yet.

## Ideals

None yet.

## Solutions

None yet.

> **Solutions of this intent at a glance** (generated)
>
> - [share-a-session](share_a_session/SPECS.md#share-a-session): Keep two pages for a session, one mainly written by each side. Renew from the specifications what they hold, keep as it stands what a side wrote, and let the owner's page be the record of what was asked, decided and answered. Tell the AI what the owner changed once they stop saving, and nothing of what it wrote itself. Chosen now: [Two pages, renewed in place](share_a_session/SPECS.md#share-a-sessiontwo_pages) (it is the one selected and it leads the metric, 18 of 18 cases).
> - [start-where-owner-is](start_where_owner_is/SPECS.md#start-where-owner-is): Take the owner's prompt as the answer to the one question, ask it aloud once and only when nothing was given, and begin from what the owner says they are trying to do now; an empty answer or I don't know goes straight to Life Design, with no second ask. Chosen now: [Product ESOI Integration](start_where_owner_is/SPECS.md#start-where-owner-isproduct-esoi-integration) (it is the one selected).
> - [specify-integrated-self](start_where_owner_is/SPECS.md#specify-integrated-self): Start from what they would say at the end of their life, gather everything they want and must do, propose the areas that cover it, and let them reshape and confirm; then create the one top intent with a solution and a placed intent for each confirmed area. Chosen now: [Life design flow](start_where_owner_is/SPECS.md#specify-integrated-selflife-design-flow) (it is the one selected).
> - [the-steps](the_steps/SPECS.md#the-steps): State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change. Chosen now: [Complete Ordered Steps](the_steps/SPECS.md#the-stepsesoi-steps) (it is the one selected).
> - [define-intent](the_steps/define_the_intent/SPECS.md#define-intent): Draft the intent's name, its present-tense vision, who it serves and its next milestone from the owner's own words, and ask the owner to confirm each before anything below is written. Chosen now: [Draft from the Owner's Words, with Questions](the_steps/define_the_intent/SPECS.md#define-intentdraft-and-ask) (it is the one selected).
> - [learn-esoi](the_steps/learn_esoi/SPECS.md#learn-esoi): Take what needs to be learned in this moment and explain just that topic in a short text drawn from ESOI's existing explanation text: what it is, what it is not and what it connects to. Run only when the context-sufficiency judge says the person lacks what the topic needs. Chosen now: [The Topic's Part of ESOI's Text](the_steps/learn_esoi/SPECS.md#learn-esoiexplain-the-topic) (it is the one selected).
> - [judge-context-sufficiency](the_steps/learn_esoi/SPECS.md#judge-context-sufficiency): Ask the caller's judge, a model, whether the person lacks what the topic needs, and where there is none ask the person one question with exact commands; remember what they say they know. Chosen now: [Remembered First Answer](the_steps/learn_esoi/SPECS.md#judge-context-sufficiencyask-then-remember) (it is the one selected).
> - [write-implementations](the_steps/write_the_implementations/SPECS.md#write-implementations): Write the implementation planned for a solution and at least one alternative to compete with it on the same metric, using a simple one such as do nothing when there is no second idea. Chosen now: [Planned Implementation and an Alternative](the_steps/write_the_implementations/SPECS.md#write-implementationsplanned-plus-alternative) (it is the one selected).
