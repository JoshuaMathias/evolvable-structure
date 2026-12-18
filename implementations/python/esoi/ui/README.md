# ESOI User Interface

**Vision statement:** The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI User Interface

This sub-intent is an implementation of the solution `apply-framework` of its parent intent [`esoi`](../../../../esoi/README.md).

Opportunities: Each intent owner could meet the framework through the entry that fits where they are now, and a wealth of solutions fitted automatically to that moment could replace one fixed path for everyone. Each integration of the framework into another system, such as Quest or AHOHS, could improve the path for every owner that system serves.

## How the solutions fit together

An owner reaches the framework from where they are when the entry fits their present moment and the order of the work follows from it. Start where the owner is gives each owner the best entry, beginning with their whole life and then each new intention underneath the intention it serves. Follow application steps gives the order of the work, in the author's own steps. Both are made of the framework's own solutions, so the path improves as their metrics improve them. Follow application steps begins, for any person who lacks what a topic needs, with Learn ESOI, which explains just that topic and is run only when the context-sufficiency judge says the person lacks it. Follow application steps then turns, for each intent, to Define the intent, which states the intent that the specifications are written under. Follow application steps next relies on Write specifications, once for the problems, which say what is true today under that intent, then for the ideals, which state what opposes each critical problem, then for the solutions, which say how the problems are addressed toward the ideals. Each type needs the one before it, and what reuse finds while the solutions are written can send the work back to an earlier type, until a pass adds or changes nothing or the owner says it is done. Follow application steps then depends, for the metric, on Apply measures, which decides what best means for the solution written. Last, Follow application steps hands the planned solution over to Write the implementations, which gives it ways to compete on its metric.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Follow application steps<br/>(the-steps)"]
    s1["Apply measures<br/>(apply-measures)"]
    s2["Define the intent<br/>(define-intent)"]
    s3["Learn ESOI<br/>(learn-esoi)"]
    s4["Write the implementations<br/>(write-implementations)"]
    s1 -->|"metric, cases, cascade, blind_spots, confirmation"| s0
    s2 -->|"intent, served, timeframe, index_match"| s0
    s3 -->|"explanation"| s0
    s4 -->|"implementations, alternatives, ready_to_measure"| s0
```

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
intent = start_where_owner_is(owner, current_focus, starting_point=starting_point)
next_step = the_steps(intent_or_change, work_size=work_size)
metric, cases, cascade, blind_spots, confirmation = apply_measures(solution, ideals, measuring_solutions, work_size=work_size)
intent, served, timeframe, index_match = define_intent(owner_words, esoi_index, work_size=work_size)
explanation = learn_esoi(topic)
implementations, alternatives, ready_to_measure = write_implementations(solution, metric, work_size=work_size)
```

## Problems and ideals

**Problems**

- **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **[Best undefined before build](the_steps/apply_measures/SPECS.md#prob-best-undefined-before-build):** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.
- **[Intent left unstated](the_steps/define_the_intent/SPECS.md#prob-intent-unstated):** Work begins without a stated intent, so those carrying it out cannot tell which problems matter, what better would be, or when to stop.
- **[Parts of ESOI misapplied](the_steps/learn_esoi/SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
- **[Implementation without alternative](the_steps/write_the_implementations/SPECS.md#prob-implementation-without-alternative):** A solution has one implementation and no other to compare it with, so the one written is used whether or not it is best.

**Ideals**

- **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **[Best decided first](the_steps/apply_measures/SPECS.md#ideal-best-decided-first):** What is best is decided, as a number, before anything is built to be the best.
- **[Stated intent](the_steps/define_the_intent/SPECS.md#ideal-stated-intent):** Work begins from a stated intent, so that every later choice is accountable to what the work is for.
- **[Correct first application](the_steps/learn_esoi/SPECS.md#ideal-newcomer-applies-correctly):** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.
- **[Alternatives compete](the_steps/write_the_implementations/SPECS.md#ideal-alternatives-compete):** The way in use for each job is the best of those tried, and what the choice rests on can be read.

## Solutions

### [Start where the owner is](start_where_owner_is/README.md) (`start-where-owner-is`)

**Purpose:** Give every intent owner the best entry into the framework for where they are now.

**Approach:** Begin from what the owner wants for their whole life, and start each new intention underneath the intention it serves.

**Application question:** What do you want now?

**Out of scope:** Steps after the entry; the rest of the path belongs to the solution this sub-intent implements.

- **Problems:**
  - **[Missing root structure](../SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Rooted intention](../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Used by:** [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure application effort](start_where_owner_is/SPECS.md#metric-for-start-where-the-owner-is):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### [Follow application steps](the_steps/README.md) (`the-steps`)

**Purpose:** Guide anyone applying ESOI to their next step.

**Approach:** State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change.

**Application question:** What intent or change are you starting, and how large is the work?

**Out of scope:** What each specification asks for; this solution is only the order in which specifications are written and applied. It's also not a schedule: it says what comes next, not when.

- **Problems:**
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Distribute guidance](../structure/skill_distribution/README.md), [Learn ESOI](the_steps/learn_esoi/README.md), [Define the intent](the_steps/define_the_intent/README.md), [Write specifications](../understanding/specification_writing/README.md), [Apply measures](the_steps/apply_measures/README.md), [Write the implementations](the_steps/write_the_implementations/README.md)
- **Used by:** [Convey framework guidance](../standards/the_standard/README.md), [Apply the framework](../README.md)
- **Entry call:** `esoi.run("the-steps", '.')`
- **Selected implementation:** **[Complete Ordered Steps](the_steps/SPECS.md#the-stepsesoi-steps):** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. The order is composed of solutions whose inputs and outputs connect. Learn ESOI runs when a topic is needed and the context-sufficiency judge says the person lacks it, with that topic as its input and a short explanation of it as its output. For each intent, Define the intent gives the intent that Write specifications reads. Write specifications runs for the problems, then the ideals, which need the problems, then the solutions, which need both. Each pass decides the set (starting from the candidates that Brainstorm specifications proposes), writes each specification, links them and reuses what exists. What reuse finds, such as an existing solution's own problems and ideals or a need already met, returns the work to an earlier type until a pass adds or changes nothing or the owner says it is done. For each solution of the intent, Apply measures reads the solution Write specifications wrote, and Write the implementations reads the solution and its metric. The steps are the readable form of those solutions.
- **Metric:** **[Measure steps followed](the_steps/SPECS.md#metric-for-follow-application-steps):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure steps followed](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-steps-followed):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

### [Apply measures](the_steps/apply_measures/README.md) (`apply-measures`)

**Purpose:** Decide what best means for a solution, before anything is built to win it.

**Approach:** State the solution's metric as applications of foundational measuring solutions with this solution's values and cases, and ask the owner to confirm them.

**Application question:** What would show that this solution is best, and on which cases?

**Out of scope:** Running the metric on any implementation.

- **Problems:**
  - **[Best undefined before build](the_steps/apply_measures/SPECS.md#prob-best-undefined-before-build):** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Best decided first](the_steps/apply_measures/SPECS.md#ideal-best-decided-first):** What is best is decided, as a number, before anything is built to be the best.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Apply Foundational Measures With This Solution's Cases](the_steps/apply_measures/SPECS.md#apply-measuresapply-foundations):** The AI writes the metric as a formula over foundational measuring solutions, sets their parameters to this solution's values, writes cases including do-less cases, orders the cascade cheapest first, and asks the owner to confirm.
- **Metric:** **[Rate a field against its definition](the_steps/apply_measures/SPECS.md#metric-for-apply-measures):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Define the intent](the_steps/define_the_intent/README.md) (`define-intent`)

**Purpose:** Give the work one stated top intent so that everything below it can be judged by what it is for.

**Approach:** Draft the intent's name, its present-tense vision, who it serves and its next milestone from the owner's own words, and ask the owner to confirm each before anything below is written.

**Application question:** What is this work for, and who is it for?

**Out of scope:** Anything written below the intent, and sizes, dates and budgets beyond its next milestone, which follow or have a default.

- **Problems:**
  - **[Intent left unstated](the_steps/define_the_intent/SPECS.md#prob-intent-unstated):** Work begins without a stated intent, so those carrying it out cannot tell which problems matter, what better would be, or when to stop.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Stated intent](the_steps/define_the_intent/SPECS.md#ideal-stated-intent):** Work begins from a stated intent, so that every later choice is accountable to what the work is for.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Draft From the Owner's Words, Then Ask](the_steps/define_the_intent/SPECS.md#define-intentdraft-and-ask):** The AI drafts each field from the owner's words, checks the index for an existing intent, and asks the owner to confirm or change one field at a time at the level of the intent.
- **Metric:** **[Rate a field against its definition](the_steps/define_the_intent/SPECS.md#metric-for-define-the-intent):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Learn ESOI](the_steps/learn_esoi/README.md) (`learn-esoi`)

**Purpose:** Give whoever is about to apply a part of ESOI the understanding of just that part.

**Approach:** Take what needs to be learned in this moment and explain just that topic in a short text drawn from ESOI's existing explanation text: what it is, what it is not and what it connects to. Run only when the context-sufficiency judge says the person lacks what the topic needs.

**Application question:** What needs to be learned in this moment?

**Out of scope:** Applying ESOI to a particular intent, and judging whether the person lacks what the topic needs, which the context-sufficiency judge does.

- **Problems:**
  - **[Parts of ESOI misapplied](the_steps/learn_esoi/SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Correct first application](the_steps/learn_esoi/SPECS.md#ideal-newcomer-applies-correctly):** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Explain Just the Topic From ESOI's Text](the_steps/learn_esoi/SPECS.md#learn-esoiexplain-the-topic):** The topic is matched to the passages of ESOI's explanation text and templates that bear on it, and those are condensed into a short explanation of what the topic is, what it is not and what it connects to. It is shown only when the context-sufficiency judge says the person lacks what the topic needs.
- **Metric:** **[Measure the share of tries that turned out right](the_steps/learn_esoi/SPECS.md#metric-for-learn-esoi):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 0.5), (measure-adoption-effort, 0.5)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
    - **[Measure application effort](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### [Write the implementations](the_steps/write_the_implementations/README.md) (`write-implementations`)

**Purpose:** Give each solution more than one way to do its job, so that a measurement and not a preference decides.

**Approach:** Write the implementation planned for a solution and at least one alternative to compete with it on the same metric, using a simple one such as do nothing when there is no second idea.

**Application question:** What is the planned way to do this, and what is at least one other way it should compete with?

**Out of scope:** Building, measuring or choosing between implementations.

- **Problems:**
  - **[Implementation without alternative](the_steps/write_the_implementations/SPECS.md#prob-implementation-without-alternative):** A solution has one implementation and no other to compare it with, so the one written is used whether or not it is best.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Alternatives compete](the_steps/write_the_implementations/SPECS.md#ideal-alternatives-compete):** The way in use for each job is the best of those tried, and what the choice rests on can be read.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Write the Plan and an Alternative](the_steps/write_the_implementations/SPECS.md#write-implementationsplanned-plus-alternative):** The AI writes the planned implementation and at least one alternative, with a baseline such as do nothing where there is no second idea, each with its advantages and disadvantages.
- **Metric:** **[Rate a field against its definition](the_steps/write_the_implementations/SPECS.md#metric-for-write-the-implementations):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Start where the owner is](start_where_owner_is/README.md)** (solution with implementations): Give every intent owner the best entry into the framework for where they are now.
- **[Follow application steps](the_steps/README.md)** (solution with implementations and parts below it): Guide anyone applying ESOI to their next step.

## Specification files

- Specifications beside the code: [implementations/python/esoi/ui/start_where_owner_is](start_where_owner_is/README.md), [implementations/python/esoi/ui/the_steps](the_steps/README.md), [implementations/python/esoi/ui/the_steps/apply_measures](the_steps/apply_measures/README.md), [implementations/python/esoi/ui/the_steps/define_the_intent](the_steps/define_the_intent/README.md), [implementations/python/esoi/ui/the_steps/learn_esoi](the_steps/learn_esoi/README.md), [implementations/python/esoi/ui/the_steps/write_the_implementations](the_steps/write_the_implementations/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
