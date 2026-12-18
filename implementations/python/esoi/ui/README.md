# ESOI User Interface

**Vision statement:** The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI User Interface

This sub-intent is an implementation of the solution `apply-framework` of its parent intent [`esoi`](../../../../esoi/README.md).

Opportunities: Each intent owner could meet the framework through the entry that fits where they are now, and a wealth of solutions fitted automatically to that moment could replace one fixed path for everyone. Each integration of the framework into another system, such as Quest or AHOHS, could improve the path for every owner that system serves.

## How the solutions fit together

An owner reaches the framework from where they are when the entry fits their present moment and the order of the work follows from it. Start where the owner is gives each owner the best entry, beginning with their whole life and then each new intention underneath the intention it serves. Follow application steps gives the order of the work, in the author's own steps. Both are made of the framework's own solutions, so the path improves as their metrics improve them. Follow application steps begins, for any newcomer, with Learn ESOI, done once. Follow application steps then turns, for each intent, to Define the intent, which states the intent that the problems are written under. Follow application steps next relies on Write the problems to say what is true today under that intent. Follow application steps afterward goes on to ask for Write the ideals, which state what opposes each critical problem. For each solution of the intent, Follow application steps also draws directly on Write the solution to say how the problems are addressed toward the ideals. Follow application steps then depends, for the metric, on Apply measures, which decides what best means for the solution written. Last, Follow application steps hands the planned solution over to Write the implementations, which gives it ways to compete on its metric.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Follow application steps<br/>(the-steps)"]
    s1["Apply measures<br/>(apply-measures)"]
    s2["Define the intent<br/>(define-intent)"]
    s3["Learn ESOI<br/>(learn-esoi)"]
    s4["Write the ideals<br/>(write-ideals)"]
    s5["Write the implementations<br/>(write-implementations)"]
    s6["Write the problems<br/>(write-problems)"]
    s7["Write the solution<br/>(write-solution)"]
    s1 -->|"metric, cases, cascade, blind_spots, confirmation"| s0
    s2 -->|"intent, served, timeframe, index_match"| s0
    s3 -->|"understanding, first_application"| s0
    s4 -->|"ideals, coverage, wont_do"| s0
    s5 -->|"implementations, alternatives, ready_to_measure"| s0
    s6 -->|"problems, knowledge, open_questions, shared_constraints"| s0
    s7 -->|"solution, interface, adaptation, split_decision"| s0
```

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
intent = start_where_owner_is(owner, current_focus, starting_point=starting_point)
next_step = the_steps(intent_or_change, work_size=work_size)
metric, cases, cascade, blind_spots, confirmation = apply_measures(solution, ideals, measuring_solutions, work_size=work_size)
intent, served, timeframe, index_match = define_intent(owner_words, esoi_index, work_size=work_size)
understanding, first_application = learn_esoi(newcomer, guidance, newcomer_kind=newcomer_kind)
ideals, coverage, wont_do = write_ideals(intent, problems, work_size=work_size)
implementations, alternatives, ready_to_measure = write_implementations(solution, metric, work_size=work_size)
problems, knowledge, open_questions, shared_constraints = write_problems(intent, known, difficulties, work_size=work_size)
solution, interface, adaptation, split_decision = write_solution(intent, problems, ideals, existing_solutions, work_size=work_size)
```

## Problems and ideals

**Problems**

- **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **[Best undefined before build](the_steps/apply_measures/SPECS.md#prob-best-undefined-before-build):** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.
- **[Intent left unstated](the_steps/define_the_intent/SPECS.md#prob-intent-unstated):** Work begins without a stated intent, so those carrying it out cannot tell which problems matter, what better would be, or when to stop.
- **[Newcomers misapply ESOI](the_steps/learn_esoi/SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
- **[Ideals leave problems unopposed](the_steps/write_the_ideals/SPECS.md#prob-ideals-leave-problems-unopposed):** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.
- **[Implementation without alternative](the_steps/write_the_implementations/SPECS.md#prob-implementation-without-alternative):** A solution has one implementation and no other to compare it with, so the one written is used whether or not it is best.
- **[Problems missing or untrue](the_steps/write_the_problems/SPECS.md#prob-problems-missing-or-untrue):** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.
- **[Solution reinvented or underspecified](the_steps/write_the_solution/SPECS.md#prob-solution-reinvented-or-underspecified):** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.

**Ideals**

- **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **[Best decided first](the_steps/apply_measures/SPECS.md#ideal-best-decided-first):** What is best is decided, as a number, before anything is built to be the best.
- **[Stated intent](the_steps/define_the_intent/SPECS.md#ideal-stated-intent):** Work begins from a stated intent, so that every later choice is accountable to what the work is for.
- **[Correct first application](the_steps/learn_esoi/SPECS.md#ideal-newcomer-applies-correctly):** A newcomer's first application of ESOI is correct, so what they build on is sound from the start.
- **[Every critical problem opposed](the_steps/write_the_ideals/SPECS.md#ideal-every-critical-problem-opposed):** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.
- **[Alternatives compete](the_steps/write_the_implementations/SPECS.md#ideal-alternatives-compete):** The way in use for each job is the best of those tried, and what the choice rests on can be read.
- **[True problems](the_steps/write_the_problems/SPECS.md#ideal-true-problems):** Each problem says what is true today, so that what is built answers something real.
- **[Solution ready to carry out](the_steps/write_the_solution/SPECS.md#ideal-solution-ready-to-carry-out):** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.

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
- **Uses:** [Distribute guidance](../structure/skill_distribution/README.md), [Define the intent](the_steps/define_the_intent/README.md), [Write the problems](the_steps/write_the_problems/README.md), [Write the ideals](the_steps/write_the_ideals/README.md), [Write the solution](the_steps/write_the_solution/README.md), [Apply measures](the_steps/apply_measures/README.md), [Write the implementations](the_steps/write_the_implementations/README.md), [Learn ESOI](the_steps/learn_esoi/README.md)
- **Used by:** [Convey framework guidance](../standards/the_standard/README.md), [Apply the framework](../README.md)
- **Entry call:** `esoi.run("the-steps", '.')`
- **Selected implementation:** **[Complete Ordered Steps](the_steps/SPECS.md#the-stepsesoi-steps):** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. The order is composed of solutions, one for each step, whose inputs and outputs connect: Learn ESOI is done once; then, for each intent, Define the intent gives the intent that Write the problems reads, whose problems Write the ideals reads; and, for each solution of the intent, Write the solution reads the intent, problems and ideals, Apply measures reads the solution it wrote and Write the implementations reads the solution and its metric. The steps are the readable form of those solutions.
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
  - **Formula:** [(measure-field-rating, 0.6), (measure-success-share, 0.4)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Learn ESOI](the_steps/learn_esoi/README.md) (`learn-esoi`)

**Purpose:** Give a newcomer the understanding to apply ESOI correctly the first time.

**Approach:** Teach what each specification type is, is not and connects to, and which of risks, uncertainties and opportunities it carries, so that no problem is written as a task and no solution as code.

**Application question:** Who is applying ESOI for the first time, and what have they applied it to so far?

**Out of scope:** Applying ESOI to a particular intent, which is done as many times as there are intents.

- **Problems:**
  - **[Newcomers misapply ESOI](the_steps/learn_esoi/SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Correct first application](the_steps/learn_esoi/SPECS.md#ideal-newcomer-applies-correctly):** A newcomer's first application of ESOI is correct, so what they build on is sound from the start.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Read, Then Try One Small Intent](the_steps/learn_esoi/SPECS.md#learn-esoiguided-reading):** Each type is read in the templates and explained by what it is not and what it connects to, and the newcomer then writes one small intent of their own, which a reviewer corrects type by type before the newcomer starts real work.
- **Metric:** **[Measure the share of tries that turned out right](the_steps/learn_esoi/SPECS.md#metric-for-learn-esoi):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 0.7), (measure-adoption-effort, 0.3)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
    - **[Measure application effort](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### [Write the ideals](the_steps/write_the_ideals/README.md) (`write-ideals`)

**Purpose:** Say what better would be, as a state that whoever is affected would recognize, and leave no critical problem unopposed.

**Approach:** Draft one ideal for each direction of improvement as the state wanted, and check that every critical problem is opposed by at least one ideal, asking the owner to confirm both.

**Application question:** What would it be like if each of these problems were gone?

**Out of scope:** Naming how an ideal will be reached.

- **Problems:**
  - **[Ideals leave problems unopposed](the_steps/write_the_ideals/SPECS.md#prob-ideals-leave-problems-unopposed):** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Every critical problem opposed](the_steps/write_the_ideals/SPECS.md#ideal-every-critical-problem-opposed):** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Draft the Ideals, Then Check Coverage](the_steps/write_the_ideals/SPECS.md#write-idealsdraft-with-coverage):** The AI drafts an ideal for each direction of improvement, links each critical problem to the ideal that opposes it, writes a new ideal or a won't-do entry for any left over, and asks the owner to confirm.
- **Metric:** **[Rate a field against its definition](the_steps/write_the_ideals/SPECS.md#metric-for-write-the-ideals):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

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

### [Write the problems](the_steps/write_the_problems/README.md) (`write-problems`)

**Purpose:** Say what is true today that is not as good as it could be, with what makes it hard and what is already known.

**Approach:** Write each problem as a plain statement of what is missing, for whom and at what cost, with its difficulties, constraints, workarounds and the knowledge and existing structure already found for it.

**Application question:** What is not as good as it could be today, for whom, and what makes it hard to fix?

**Out of scope:** Choosing or describing how a problem will be solved.

- **Problems:**
  - **[Problems missing or untrue](the_steps/write_the_problems/SPECS.md#prob-problems-missing-or-untrue):** Problems are written as tasks, sweeping claims or strawmen, or left unwritten, so a solution is built for something that is not true or not the one that matters.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[True problems](the_steps/write_the_problems/SPECS.md#ideal-true-problems):** Each problem says what is true today, so that what is built answers something real.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Gather What Exists, Then Draft and Review](the_steps/write_the_problems/SPECS.md#write-problemsdraft-from-what-exists):** The AI gathers knowledge and existing structure first, drafts each problem from it with its difficulties and workarounds, and reviews the list again, dropping or rewording what the gathering contradicted.
- **Metric:** **[Rate a field against its definition](the_steps/write_the_problems/SPECS.md#metric-for-write-the-problems):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.6), (measure-success-share, 0.4)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure the share of tries that turned out right](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Write the solution](the_steps/write_the_solution/README.md) (`write-solution`)

**Purpose:** Say how the problems will be addressed toward the ideals, reusing a solution that already serves the need.

**Approach:** Find and apply an existing solution where one fits, and write only what is left as a solution with its interface, milestones and knowledge, so that implementations can change behind it.

**Application question:** What would address these problems toward these ideals, and does a solution already do it?

**Out of scope:** Building any solution that an existing one already does.

- **Problems:**
  - **[Solution reinvented or underspecified](the_steps/write_the_solution/SPECS.md#prob-solution-reinvented-or-underspecified):** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.
  - **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Solution ready to carry out](the_steps/write_the_solution/SPECS.md#ideal-solution-ready-to-carry-out):** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.
  - **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Consider existing solutions](../understanding/solution_consideration/README.md), [Find an applicable solution](../understanding/find_applicable_solution/README.md), [Identify relevant solutions](../understanding/solution_relevance/README.md), [Adopt solutions defined elsewhere](../structure/library_adoption/README.md)
- **Used by:** [Follow application steps](the_steps/README.md), [Apply the framework](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Consider Existing Solutions, Then Write the Rest](the_steps/write_the_solution/SPECS.md#write-solutionapply-or-write):** The AI considers existing solutions with the intent's problems and ideals, applies one where it fits, and writes the remainder as a solution with an interface, milestones and knowledge, recording what it applied and the parameters.
- **Metric:** **[Rate a field against its definition](the_steps/write_the_solution/SPECS.md#metric-for-write-the-solution):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-solution-applicability, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
    - **[Measure solution applicability](../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability):** Tell those about to create something whether an existing solution could already do the job.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Start where the owner is](start_where_owner_is/README.md)** (solution with implementations): Give every intent owner the best entry into the framework for where they are now.
- **[Follow application steps](the_steps/README.md)** (solution with implementations and parts below it): Guide anyone applying ESOI to their next step.

## Specification files

- Specifications beside the code: [implementations/python/esoi/ui/start_where_owner_is](start_where_owner_is/README.md), [implementations/python/esoi/ui/the_steps](the_steps/README.md), [implementations/python/esoi/ui/the_steps/apply_measures](the_steps/apply_measures/README.md), [implementations/python/esoi/ui/the_steps/define_the_intent](the_steps/define_the_intent/README.md), [implementations/python/esoi/ui/the_steps/learn_esoi](the_steps/learn_esoi/README.md), [implementations/python/esoi/ui/the_steps/write_the_ideals](the_steps/write_the_ideals/README.md), [implementations/python/esoi/ui/the_steps/write_the_implementations](the_steps/write_the_implementations/README.md), [implementations/python/esoi/ui/the_steps/write_the_problems](the_steps/write_the_problems/README.md), [implementations/python/esoi/ui/the_steps/write_the_solution](the_steps/write_the_solution/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
