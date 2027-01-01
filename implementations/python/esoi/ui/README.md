# ESOI User Interface

**Vision statement:** The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI User Interface

This sub-intent is an implementation of the solution `apply-framework` of its parent intent [`esoi`](../../../../esoi/README.md).

**Opportunities:** Each intent owner could meet the framework through the entry that fits where they are now, and a wealth of solutions fitted automatically to that moment could replace one fixed path for everyone. Each integration of the framework into another system could improve the path for every owner that system serves.

**Description:** The intent is specified from its owner's own words through the framework's guidance and specification templates, each part first in its simplest form, and the open-source ESOI library then carries out what can be automated in each part. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. Products that integrate ESOI are solutions in this sub-intent. Life Design and the creation of a new intention are the interfaces to the starting point: Life Design is recommended first, after which each new intention starts underneath the top intention it serves.

**Advantages:** Because verification and selection are automated, specifications stay consistent as the intent grows and the best implementation is used without anyone attending to it. Because AI can run the library's tools continually, progress continues with little human input. Because the library reads specifications written from the templates alone, an intent can be established before the library is taken up.

**Disadvantages:** Its automation reaches only what a program can run, which favors intents built as software. The library must be installed, and specifications kept where and how it reads them, before it returns that cost. What is automated can be trusted more than it deserves: a passing check says specifications are consistent, not that they say what the intent owner means.

**Artifacts:** [implementations/python/esoi/ui/apply_esoi.py::EsoiUserInterface](apply_esoi.py) | the entry that calls each other sub-intent in turn; [implementations/python/esoi/](..) | the library, one folder per solution; $ esoi check | verifies an intent's specifications and what is built from them; [docs/how-to/](../../../../docs/how-to) | how each tool is applied; [implementations/python/esoi/ui/the_steps/](the_steps) | Application steps, the written order of the work

## How the solutions fit together

An owner reaches the framework from where they are when the entry fits their present moment and the order of the work follows from it. Start where the owner is gives each owner the best entry, beginning with their whole life and then each new intention underneath the intention it serves. Follow application steps gives the order of the work, in the author's own steps. Both are made of the framework's own solutions, so the path improves as their metrics improve them. Follow application steps begins, for any person who lacks what a topic needs, with Learn ESOI, which explains just that topic and is run only when the context-sufficiency judge says the person lacks it. Follow application steps then turns, for each intent, to Define the intent, which states the intent that the specifications are written under. Follow application steps next relies on Brainstorm specifications to propose one-liners for a type and on Write specifications to write full fields for what the owner kept. Follow application steps repeats them as a loop in which each iteration decides what is next to specify, does only that step and takes the owner's feedback on just that output, so the order is not fixed and the loop ends when the owner confirms the whole set. Follow application steps relies on Review intents with their results and on Correct specifications in place for that feedback. Last, once the specifications are confirmed, Follow application steps hands the solutions over to Write the implementations, which gives each of them ways to compete on its metric, driven by the intent's next milestone. Share a session gives the owner of an intent and the AI acting for them one view of the work while it runs: a page of where it stands, drawn from the specifications, and a page of their own on which what the next step asked them and what they answered is kept.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of ESOI User Interface connect
    accDescr: 6 solutions and 4 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Start where the owner is<br/>(start-where-owner-is)"]
    s1["Specify an integrated self<br/>(specify-integrated-self)"]
    s2["Follow application steps<br/>(the-steps)"]
    s3["Define the intent<br/>(define-intent)"]
    s4["Learn ESOI<br/>(learn-esoi)"]
    s5["Write the implementations<br/>(write-implementations)"]
    s1 -->|"top_intent"| s0
    s3 -->|"intent, served, timeframe, index_match"| s2
    s4 -->|"explanation"| s2
    s5 -->|"implementations, alternatives, ready_to_measure"| s2
```

The same in words:

- Specify an integrated self gives top intent to Start where the owner is
- Define the intent gives intent, served, timeframe, index match to Follow application steps
- Learn ESOI gives explanation to Follow application steps
- Write the implementations gives implementations, alternatives, ready to measure to Follow application steps

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
status_page, answers_page, needs, facts = share_a_session(solution_id, person, page, surface=surface)
intent = start_where_owner_is(owner, top_of_mind, existing_material, default_entry=default_entry)
top_intent = specify_integrated_self(end_statement, everything, existing_intents, feedback, owner=owner, suggestion_count=suggestion_count)
next_step = the_steps(intent_or_change, work_size=work_size)
intent, served, timeframe, index_match = define_intent(owner_words, esoi_index, work_size=work_size)
explanation = learn_esoi(topic)
lacks, asked = judge_context_sufficiency(person, topic)
implementations, alternatives, ready_to_measure = write_implementations(solution, metric, work_size=work_size)
```

## Problems and ideals

**Problems**

- **[Session out of view](share_a_session/SPECS.md#prob-session-out-of-view):** While an AI works on an intent, its owner can't see at a glance what the work serves and where it stands, and what they say to it is lost in a conversation that ends.
- **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **[Intent left unstated](the_steps/define_the_intent/SPECS.md#prob-intent-unstated):** Work begins without a stated intent, so those carrying it out cannot tell which problems matter, what better would be, or when to stop.
- **[Parts of ESOI misapplied](the_steps/learn_esoi/SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
- **[Implementation without alternative](the_steps/write_the_implementations/SPECS.md#prob-implementation-without-alternative):** A solution has one implementation and no other to compare it with, so the one written is used whether or not it is best.

**Ideals**

- **[Shared view](share_a_session/SPECS.md#ideal-shared-view):** An owner and an AI that see the same purpose, state and answers correct each other early and never ask twice.
- **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **[Stated intent](the_steps/define_the_intent/SPECS.md#ideal-stated-intent):** Work begins from a stated intent, so that every later choice is accountable to what the work is for.
- **[Correct first application](the_steps/learn_esoi/SPECS.md#ideal-newcomer-applies-correctly):** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.
- **[Alternatives compete](the_steps/write_the_implementations/SPECS.md#ideal-alternatives-compete):** The way in use for each job is the best of those tried, and what the choice rests on can be read.

## Solutions

### [Share a session](share_a_session/README.md) ([`share-a-session`](share_a_session/SPECS.md#share-a-session))

**Purpose:** Give an intent owner and the AI that acts for them one shared view of the work.

**Approach:** Keep two pages for a session, one mainly written by each side. Renew from the specifications what they hold, keep as it stands what a side wrote, and let the owner's page be the record of what was asked, decided and answered. Tell the AI what the owner changed once they stop saving, and nothing of what it wrote itself.

**Application question:** Where do you want to see what your AI is working on, and answer it?

**Out of scope:** Choosing the next step, starting an AI, and moving a page between machines.

- **Problems:**
  - **[Session out of view](share_a_session/SPECS.md#prob-session-out-of-view):** While an AI works on an intent, its owner can't see at a glance what the work serves and where it stands, and what they say to it is lost in a conversation that ends.
- **Ideals:**
  - **[Shared view](share_a_session/SPECS.md#ideal-shared-view):** An owner and an AI that see the same purpose, state and answers correct each other early and never ask twice.
- **Uses:** [Record the latest interaction](../structure/intent_registry/record_the_latest_interaction/README.md), [Evolve code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Apply the framework](../README.md)
- **Entry call:** `esoi.run("share-a-session", ('.', 'the-steps'))`
- **Selected implementation:** **[Two pages, renewed in place](share_a_session/SPECS.md#share-a-sessiontwo_pages):** The AI's page has six sections. Three are written again from the specifications at every renewal, together with the milestone line under the title: Containing solution, Top intent and Current milestone. Three are the session's own and are never touched: To review, Now and History, with any section somebody adds. The owner's page is added to, and an empty answer is filled in; nothing else on it changes. What the owner types behind "Answer:" is carried out by the questions and commands of `esoi next`, once; a changed answer replaces the earlier one, which is kept. `esoi next` is the command that tells an owner their next step as a question: each question it asked is put at the end of the page once, whole, with its choices, and an answer given on the command line is written where the answer is still empty. `esoi session wait` compares the page with a copy of it as the AI read it last. Whatever a command writes for the AI is written into that copy too, so only the owner's own edits differ. What needs the owner is worked out from their page: a decision with "Needs you:" waits until words stand in it that no command wrote, whatever they are and however they are labelled. The page is put in groups, what stops work first, by the order that `esoi next` has for a person, with their own factors first where they set them. Whole decisions move, once the page has not been saved for a minute, and nothing is written when a line would get lost. One that waits has the place to type right under its title. An id and the last number the owner has seen stand in a comment on the page. It looks once a second and needs no service that runs in the background.
- **Latest result:** Two pages, renewed in place (`two_pages`), 100% (18 of 18 cases), 2026-12-25
- **Metric:** **[Measure the share of tries that turned out right](share_a_session/SPECS.md#metric-for-share-a-session):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the page says what the work serves, where it stands and what is asked, and keeps every word a side wrote. Perspective: the intent owner.

### [Start where the owner is](start_where_owner_is/README.md) ([`start-where-owner-is`](start_where_owner_is/SPECS.md#start-where-owner-is))

**Purpose:** Give every intent owner the best entry into the framework for where they are now.

**Approach:** Take the owner's prompt as the answer to the one question, ask it aloud once and only when nothing was given, and begin from what the owner says they are trying to do now; an empty answer or I don't know goes straight to Life Design, with no second ask.

**Application question:** Where should someone begin who doesn't know yet what they want?

**Out of scope:** Steps after the entry; the rest of the path belongs to the solution this sub-intent implements.

- **Problems:**
  - **[Missing root structure](../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Rooted intention](../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Specify an integrated self](start_where_owner_is/README.md), [Evolve a way of working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Apply the framework](../README.md)
- **Entry call:** `esoi next --prompt "WORDS"`
- **Selected implementation:** **[Product ESOI Integration](start_where_owner_is/SPECS.md#start-where-owner-isproduct-esoi-integration):** A product that applies ESOI is where the owner enters. It asks the one entry question of the solution, and when the owner does not know or does not say, Life Design comes first, where the owner's top intentions are specified once through Specify an integrated self. A new intention is created as its own top-level intent with no parent. Both are interfaces of the product over the framework's solutions, so each improves as the solutions beneath it improve.
- **Latest result:** not measured yet
- **Metric:** **[Measure application effort](start_where_owner_is/SPECS.md#metric-for-start-where-the-owner-is):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
      - **Parameters:** Followed intent: what the owner first says they want, until it is specified as an intent of their own. Later change: the owner changes what they want. Baseline: the alternative path, entering without the question.

### [Specify an integrated self](start_where_owner_is/README.md) ([`specify-integrated-self`](start_where_owner_is/SPECS.md#specify-integrated-self))

**Purpose:** Give a person one integrated self: a coherent set of top-level intents that what they want and must do all falls under.

**Approach:** Start from what they would say at the end of their life, gather everything they want and must do, propose the areas that cover it, and let them reshape and confirm; then create the one top intent with a solution and a placed intent for each confirmed area.

**Application question:** Whose life is this about?

**Out of scope:** What happens after the intents exist (the Specify loop for each intent); placing existing work under the intents; the first piece of work.

- **Problems:**
  - **[Missing root structure](../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Rooted intention](../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Evolve a way of working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Start where the owner is](start_where_owner_is/README.md), [Apply the framework](../README.md)
- **Entry call:** `implements`
- **Selected implementation:** **[Life design flow](start_where_owner_is/SPECS.md#specify-integrated-selflife-design-flow):** Translated from the life design flow of a product that applies ESOI: one answer from the end of life, one list of everything wanted and needed, a proposal of about four top-level intents, reshaping by the person with the AI rewriting only the intents that need it, and one batch that creates the confirmed intents. The answers are kept so a changed answer resumes at the first changed step.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](start_where_owner_is/SPECS.md#metric-for-specify-an-integrated-self):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: an item the person listed falls under an area they confirmed, and an area proposed to them is kept. Perspective: the person whose life it is. Holder: human.

### [Follow application steps](the_steps/README.md) ([`the-steps`](the_steps/SPECS.md#the-steps))

**Purpose:** Guide anyone applying ESOI to their next step.

**Approach:** State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change.

**Application question:** How big is this piece of work, and how carefully should it be done?

**Out of scope:** What each specification asks for; this solution is only the order in which specifications are written and applied. It's also not a schedule: it says what comes next, not when.

- **Problems:**
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Distribute guidance](../structure/skill_distribution/README.md), [Learn ESOI](the_steps/learn_esoi/README.md), [Define the intent](the_steps/define_the_intent/README.md), [Brainstorm specifications](../understanding/brainstorm_specifications/README.md), [Write specifications](../understanding/specification_writing/README.md), [Review intents with their results](../understanding/review_tracker/README.md), [Correct specifications in place](../understanding/specification_correction/README.md), [Write the implementations](the_steps/write_the_implementations/README.md), [Evolve a way of working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Understand next focus](../optimization/keep_metric_record/README.md), [Convey framework guidance](../standards/the_standard/README.md), [Apply the framework](../README.md)
- **Entry call:** `esoi.run("the-steps", '.')`
- **Selected implementation:** **[Complete Ordered Steps](the_steps/SPECS.md#the-stepsesoi-steps):** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. The order is composed of solutions whose inputs and outputs connect, and the specifying is a loop and not a fixed sequence. Learn ESOI runs when a topic is needed and the context-sufficiency judge says the person lacks it, with that topic as its input and a short explanation of it as its output. For each intent, Define the intent gives the intent that the Specify loop reads. Each iteration of the loop first decides what is next to specify from the current state (no existing solution does this, since Work toward the next milestone directs work to a solution's next milestone and not what to specify next, so the composition does it). It then does only that step: Brainstorm specifications gives one-liners for a type, marking each reused, applied or new, and for solutions the one-line purposes of their measures; or Write specifications gives full fields, only for the one-liners the owner kept and only for the new ones, and links them. Last, the owner gives feedback on just that output, through Review intents with their results and Correct specifications in place. The next iteration starts from what the owner said. What reuse finds, such as an existing solution's own problems and ideals or a need already met, can send the work back to an earlier type, and specifications the owner already wrote are skipped. The loop ends when the owner confirms the whole set. Perspectives enter through the metrics, by applying Measure perspective coverage, and not as a step. For the solutions, Brainstorm specifications also breaks each solution's measures of success into purposes and finds, applies or creates a metric solution for each, and Write specifications combines them into the solution's metric. Write the implementations then runs for the intent's next milestone across all its solutions, reading each solution and its metric; it is not part of the loop that writes the specifications. The steps are the readable form of those solutions.
- **Latest result:** not measured yet
- **Metric:** **[Measure steps followed](the_steps/SPECS.md#metric-for-follow-application-steps):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
  - **Formula:** [(measure-steps-followed, 1)]
  - **Measured by:**
    - **[Measure steps followed](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-steps-followed):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

### [Define the intent](the_steps/define_the_intent/README.md) ([`define-intent`](the_steps/define_the_intent/SPECS.md#define-intent))

**Purpose:** Give the work one stated top intent so that everything below it can be judged by what it is for.

**Approach:** Draft the intent's name, its present-tense vision, who it serves and its next milestone from the owner's own words, and ask the owner to confirm each before anything below is written.

**Application question:** How big is what you're setting out to do?

**Out of scope:** Anything written below the intent, and sizes, dates and budgets beyond its next milestone, which follow or have a default.

- **Problems:**
  - **[Intent left unstated](the_steps/define_the_intent/SPECS.md#prob-intent-unstated):** Work begins without a stated intent, so those carrying it out cannot tell which problems matter, what better would be, or when to stop.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Stated intent](the_steps/define_the_intent/SPECS.md#ideal-stated-intent):** Work begins from a stated intent, so that every later choice is accountable to what the work is for.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Evolve a way of working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Draft from the Owner's Words, with Questions](the_steps/define_the_intent/SPECS.md#define-intentdraft-and-ask):** Each field is drafted from the owner's words, together with everything else those words answer, and the index is checked for an existing intent. The owner sees all of it at once, with the words each part came from, and confirms or changes it in one reply. Saying what is on their mind and confirming have a required operator, the intent's owner (human); the drafting can be worked out by anyone. Without anyone to read their words, a person is asked one field at a time.
- **Latest result:** not measured yet
- **Metric:** **[Rate a field against its definition](the_steps/define_the_intent/SPECS.md#metric-for-define-the-intent):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
      - **Parameters:** Sufficient line: Sound on the scale specification-quality, for each field an intent has. Holder: ai or human.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the owner confirms the intent as what they meant. Perspective: the intent owner. Holder: human.

### [Learn ESOI](the_steps/learn_esoi/README.md) ([`learn-esoi`](the_steps/learn_esoi/SPECS.md#learn-esoi))

**Purpose:** Give whoever is about to apply a part of ESOI the understanding of just that part.

**Approach:** Take what needs to be learned in this moment and explain just that topic in a short text drawn from ESOI's existing explanation text: what it is, what it is not and what it connects to. Run only when the context-sufficiency judge says the person lacks what the topic needs.

**Out of scope:** Applying ESOI to a particular intent, and judging whether the person lacks what the topic needs, which the context-sufficiency judge does.

- **Problems:**
  - **[Parts of ESOI misapplied](the_steps/learn_esoi/SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Correct first application](the_steps/learn_esoi/SPECS.md#ideal-newcomer-applies-correctly):** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Evolve a way of working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[The Topic's Part of ESOI's Text](the_steps/learn_esoi/SPECS.md#learn-esoiexplain-the-topic):** The topic is matched to the passages of ESOI's explanation text and templates that bear on it, and those are condensed into a short explanation of what the topic is, what it is not and what it connects to. It is shown only when the context-sufficiency judge says the person lacks what the topic needs.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](the_steps/learn_esoi/SPECS.md#metric-for-learn-esoi):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 0.5), (measure-adoption-effort, 0.5)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: after the explanation the person applies the topic correctly to work of their own. Perspective: the person learning.
    - **[Measure application effort](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
      - **Parameters:** Followed intent: the topic explained, applied to work of their own. Later change: the same topic applied a second time. Baseline: reading the page of the topic without the explanation.

### [Judge context sufficiency](the_steps/learn_esoi/README.md) ([`judge-context-sufficiency`](the_steps/learn_esoi/SPECS.md#judge-context-sufficiency))

**Purpose:** Say whether a person lacks what a topic needs, so ESOI explains only then.

**Approach:** Ask the caller's judge, a model, whether the person lacks what the topic needs, and where there is none ask the person one question with exact commands; remember what they say they know.

**Out of scope:** Explaining the topic (Learn ESOI) and reading the person's words.

- **Problems:**
  - **[Parts of ESOI misapplied](the_steps/learn_esoi/SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
- **Ideals:**
  - **[Correct first application](the_steps/learn_esoi/SPECS.md#ideal-newcomer-applies-correctly):** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.
- **Uses:** [Evolve code](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Remembered First Answer](the_steps/learn_esoi/SPECS.md#judge-context-sufficiencyask-then-remember):** `esoi learn TOPIC --person KEY` asks the one question, `--known --apply` records the answer in the person's record, and ESOI_JUDGE (paid unless the caller approves it) replaces the question.
- **Latest result:** not measured yet
- **Metric:** **[Measure the share of tries that turned out right](the_steps/learn_esoi/SPECS.md#metric-for-judge-context-sufficiency):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: after an explanation that was needed, what the person writes on the topic is right. Perspective: the person learning.

### [Write the implementations](the_steps/write_the_implementations/README.md) ([`write-implementations`](the_steps/write_the_implementations/SPECS.md#write-implementations))

**Purpose:** Give each solution more than one way to do its job, so that a measurement and not a preference decides.

**Approach:** Write the implementation planned for a solution and at least one alternative to compete with it on the same metric, using a simple one such as do nothing when there is no second idea.

**Application question:** How much is it worth looking for a better way than the first one?

**Out of scope:** Building, measuring or choosing between implementations.

- **Problems:**
  - **[Implementation without alternative](the_steps/write_the_implementations/SPECS.md#prob-implementation-without-alternative):** A solution has one implementation and no other to compare it with, so the one written is used whether or not it is best.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Alternatives compete](the_steps/write_the_implementations/SPECS.md#ideal-alternatives-compete):** The way in use for each job is the best of those tried, and what the choice rests on can be read.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Brainstorm specifications](../understanding/brainstorm_specifications/README.md), [Explore alternatives](../optimization/alternative_exploration/README.md), [Evolve a way of working](../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Planned Implementation and an Alternative](the_steps/write_the_implementations/SPECS.md#write-implementationsplanned-plus-alternative):** The AI writes the planned implementation and at least one alternative, with a baseline such as do nothing where there is no second idea, each with its advantages and disadvantages.
- **Latest result:** not measured yet
- **Metric:** **[Rate a field against its definition](the_steps/write_the_implementations/SPECS.md#metric-for-write-the-implementations):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
      - **Parameters:** Sufficient line: Sound on the scale specification-quality, for each field an implementation has. Holder: ai or human.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the solution has the implementation planned and at least one alternative that can be measured on the same metric. Holder: code.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Share a session](share_a_session/README.md)** (solution with implementations): Give an intent owner and the AI that acts for them one shared view of the work.
- **[Start where the owner is](start_where_owner_is/README.md)** (solution with implementations): Give every intent owner the best entry into the framework for where they are now.
- **[Specify an integrated self](start_where_owner_is/README.md)** (solution with implementations): Give a person one integrated self: a coherent set of top-level intents that what they want and must do all falls under.
- **[Follow application steps](the_steps/README.md)** (solution with implementations and parts below it): Guide anyone applying ESOI to their next step.

## Specification files

- Specifications beside the code: [implementations/python/esoi/ui/share_a_session](share_a_session/README.md), [implementations/python/esoi/ui/start_where_owner_is](start_where_owner_is/README.md), [implementations/python/esoi/ui/the_steps](the_steps/README.md), [implementations/python/esoi/ui/the_steps/define_the_intent](the_steps/define_the_intent/README.md), [implementations/python/esoi/ui/the_steps/learn_esoi](the_steps/learn_esoi/README.md), [implementations/python/esoi/ui/the_steps/write_the_implementations](the_steps/write_the_implementations/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
