# ESOI User Interface

**Vision statement:** The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.

Breadcrumb: [Top](../../../../esoi/README.md) > ESOI User Interface

This sub-intent is an implementation of the solution `apply-framework` of its parent intent [`esoi`](../../../../esoi/README.md). Opportunities: Each intent owner could meet the framework through the entry that fits where they are now, and a wealth of solutions fitted automatically to that moment could replace one fixed path for everyone. Each integration of the framework into another system, such as Quest or AHOHS, could improve the path for every owner that system serves.

## How the solutions fit together

An owner reaches the framework from where they are when the entry fits their present moment and the order of the work follows from it. Start where the owner is gives each owner the best entry, beginning with their whole life and then each new intention underneath the intention it serves. Application steps gives the order of the work, in the author's own steps. Both are made of the framework's own solutions, so the path improves as their metrics improve them.

## Problems and ideals

**Problems**

- **[No order to follow](the_steps/SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.

**Ideals**

- **[Evident next step](the_steps/SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.

## Solutions

### [Start where the owner is](start_where_owner_is/README.md) (`start-where-owner-is`)

**Purpose:** Give every intent owner the best entry into the framework for where they are now.

**Approach:** Begin from what the owner wants for their whole life, and start each new intention underneath the intention it serves.

**Application question:** What do you want now?

**Out of scope:** Steps after the entry; the rest of the path belongs to the solution this sub-intent implements.

- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Application effort](start_where_owner_is/SPECS.md#metric-for-start-where-the-owner-is):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Application effort](../README.md):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### [Application steps](the_steps/README.md) (`the-steps`)

**Purpose:** Guide anyone applying ESOI to their next step.

**Approach:** State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change.

**Application question:** What intent or change are you starting, and how large is the work?

**Out of scope:** What each specification asks for; this solution is only the order in which specifications are written and applied. It's also not a schedule: it says what comes next, not when.

- **Entry call:** `esoi.run("the-steps", '.')`
- **Selected implementation:** **[Complete ordered steps](the_steps/SPECS.md#the-stepsesoi-steps):** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. **Uses:** [Guidance distribution](../structure/skill_distribution/README.md).
- **Metric:** **[Steps followed](the_steps/SPECS.md#metric-for-application-steps):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Steps followed](the_steps/README.md):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

### [Steps followed](the_steps/README.md) (`measure-steps-followed`)

**Purpose:** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

**Approach:** Have each person apply the standard through its order of steps with one change made partway, and count the steps completed without asking what comes next and without omitting one silently, scoring an incorrect application as zero.

**Application question:** Which order of steps is followed, and which change is made partway?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Start where the owner is](start_where_owner_is/README.md)** (solution with implementations): Give every intent owner the best entry into the framework for where they are now.
- **[Application steps](the_steps/README.md)** (solution with implementations): Guide anyone applying ESOI to their next step.
- **[Steps followed](the_steps/README.md)** (solution with implementations): Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

## Where to go next

- Parent intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../../esoi/README.md)
- Repository: [top README](../../../../README.md)
- Specifications beside the code: [implementations/python/esoi/ui/start_where_owner_is](start_where_owner_is/README.md), [implementations/python/esoi/ui/the_steps](the_steps/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
