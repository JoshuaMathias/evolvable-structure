# Follow application steps

**Purpose:** Guide anyone applying ESOI to their next step.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI User Interface](../README.md) > Follow application steps

Part of [ESOI User Interface](../README.md)

## [Follow application steps](README.md) ([`the-steps`](SPECS.md#the-steps))

**Approach:** State one order of application, sized to the work, that makes the next step evident at every point and marks where a person is needed, from the first step to the return after a change.

**Application question:** How big is this piece of work, and how carefully should it be done?

**Out of scope:** What each specification asks for; this solution is only the order in which specifications are written and applied. It's also not a schedule: it says what comes next, not when.

- **Problems:**
  - **[No order to follow](SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Evident next step](SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Distribute guidance](../../structure/skill_distribution/README.md), [Learn ESOI](learn_esoi/README.md), [Define the intent](define_the_intent/README.md), [Brainstorm specifications](../../understanding/brainstorm_specifications/README.md), [Write specifications](../../understanding/specification_writing/README.md), [Review intents with their results](../../understanding/review_tracker/README.md), [Correct specifications in place](../../understanding/specification_correction/README.md), [Write the implementations](write_the_implementations/README.md), [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Understand next focus](../../optimization/keep_metric_record/README.md), [Convey framework guidance](../../standards/the_standard/README.md), [Apply the framework](../../README.md)
- **Entry call:** `esoi.run("the-steps", '.')`
- **Selected implementation:** **[Complete Ordered Steps](SPECS.md#the-stepsesoi-steps):** Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. The order is composed of solutions whose inputs and outputs connect, and the specifying is a loop and not a fixed sequence. Learn ESOI runs when a topic is needed and the context-sufficiency judge says the person lacks it, with that topic as its input and a short explanation of it as its output. For each intent, Define the intent gives the intent that the Specify loop reads. Each iteration of the loop first decides what is next to specify from the current state (no existing solution does this, since Work toward the next milestone directs work to a solution's next milestone and not what to specify next, so the composition does it). It then does only that step: Brainstorm specifications gives one-liners for a type, marking each reused, applied or new, and for solutions the one-line purposes of their measures; or Write specifications gives full fields, only for the one-liners the owner kept and only for the new ones, and links them. Last, the owner gives feedback on just that output, through Review intents with their results and Correct specifications in place. The next iteration starts from what the owner said. What reuse finds, such as an existing solution's own problems and ideals or a need already met, can send the work back to an earlier type, and specifications the owner already wrote are skipped. The loop ends when the owner confirms the whole set. Perspectives enter through the metrics, by applying Measure perspective coverage, and not as a step. For the solutions, Brainstorm specifications also breaks each solution's measures of success into purposes and finds, applies or creates a metric solution for each, and Write specifications combines them into the solution's metric. Write the implementations then runs for the intent's next milestone across all its solutions, reading each solution and its metric; it is not part of the loop that writes the specifications. The steps are the readable form of those solutions.
- **Metric:** **[Measure steps followed](SPECS.md#metric-for-follow-application-steps):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
  - **Formula:** [(measure-steps-followed, 1)]
  - **Measured by:**
    - **[Measure steps followed](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-steps-followed):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
- Implemented by: [`implementations/python/esoi/ui/the_steps/interface.py`](interface.py), [`.claude-plugin/marketplace.json`](../../../../../.claude-plugin/marketplace.json), [`docs/assets/esoi-structure.svg`](../../../../../docs/assets/esoi-structure.svg), [`docs/explanation/a-cascade-runs-one-criterion.md`](../../../../../docs/explanation/a-cascade-runs-one-criterion.md), [`docs/explanation/a-metric-builds-on-its-foundation.md`](../../../../../docs/explanation/a-metric-builds-on-its-foundation.md), [`docs/explanation/a-problem-says-what-is-true.md`](../../../../../docs/explanation/a-problem-says-what-is-true.md), [`docs/explanation/a-solution-holds-alternatives-of-one-job.md`](../../../../../docs/explanation/a-solution-holds-alternatives-of-one-job.md), [`docs/explanation/a-solution-inherits-from-the-one-it-specializes.md`](../../../../../docs/explanation/a-solution-inherits-from-the-one-it-specializes.md) and 208 more

### Top implementations of Follow application steps

| Implementation | Result | In use |
|---|---|---|
| Complete Ordered Steps (`esoi-steps`) | not measured | selected |
| Project Documentation Checklist (`board-checklist`) | not measured |  |
| Every Operation as a Solution Call (AI Hub of Hubs Structure) (`ahohs-solution-calls`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure steps followed](SPECS.md#metric-for-follow-application-steps)**. Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Define the intent](define_the_intent/README.md)** (solution with implementations): Give the work one stated top intent so that everything below it can be judged by what it is for.
- **[Learn ESOI](learn_esoi/README.md)** (solution with implementations): Give whoever is about to apply a part of ESOI the understanding of just that part.
- **[Judge context sufficiency](learn_esoi/README.md)** (solution with implementations): Say whether a person lacks what a topic needs, so ESOI explains only then.
- **[Write the implementations](write_the_implementations/README.md)** (solution with implementations): Give each solution more than one way to do its job, so that a measurement and not a preference decides.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of ui connect
    accDescr: 4 solutions and 3 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
    s0["Follow application steps<br/>(the-steps)"]
    s1["Define the intent<br/>(define-intent)"]
    s2["Learn ESOI<br/>(learn-esoi)"]
    s3["Write the implementations<br/>(write-implementations)"]
    s1 -->|"intent, served, timeframe, index_match"| s0
    s2 -->|"explanation"| s0
    s3 -->|"implementations, alternatives, ready_to_measure"| s0
```

The same in words:

- Define the intent gives intent, served, timeframe, index match to Follow application steps
- Learn ESOI gives explanation to Follow application steps
- Write the implementations gives implementations, alternatives, ready to measure to Follow application steps

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Complete Ordered Steps](SPECS.md#the-stepsesoi-steps)** | `the-steps:esoi-steps` | Every principle of the framework is carried out by at least one step, in one order from purpose to selection by metric and on to continued improvement. The steps where a person is needed are marked, each step says how to size it to the work, a map names the step to return to for each kind of change, and the steps are applied to themselves. A short first pass takes a newcomer through the whole order once, briefly, and ends in a measured choice. The order is composed of solutions whose inputs and outputs connect, and the specifying is a loop and not a fixed sequence. Learn ESOI runs when a topic is needed and the context-sufficiency judge says the person lacks it, with that topic as its input and a short explanation of it as its output. For each intent, Define the intent gives the intent that the Specify loop reads. Each iteration of the loop first decides what is next to specify from the current state (no existing solution does this, since Work toward the next milestone directs work to a solution's next milestone and not what to specify next, so the composition does it). It then does only that step: Brainstorm specifications gives one-liners for a type, marking each reused, applied or new, and for solutions the one-line purposes of their measures; or Write specifications gives full fields, only for the one-liners the owner kept and only for the new ones, and links them. Last, the owner gives feedback on just that output, through Review intents with their results and Correct specifications in place. The next iteration starts from what the owner said. What reuse finds, such as an existing solution's own problems and ideals or a need already met, can send the work back to an earlier type, and specifications the owner already wrote are skipped. The loop ends when the owner confirms the whole set. Perspectives enter through the metrics, by applying Measure perspective coverage, and not as a step. For the solutions, Brainstorm specifications also breaks each solution's measures of success into purposes and finds, applies or creates a metric solution for each, and Write specifications combines them into the solution's metric. Write the implementations then runs for the intent's next milestone across all its solutions, reading each solution and its metric; it is not part of the loop that writes the specifications. The steps are the readable form of those solutions. | [`interface.py`](interface.py) | selected | [Distribute guidance](../../structure/skill_distribution/README.md), [Learn ESOI](learn_esoi/README.md), [Define the intent](define_the_intent/README.md), [Brainstorm specifications](../../understanding/brainstorm_specifications/README.md), [Write specifications](../../understanding/specification_writing/README.md), [Review intents with their results](../../understanding/review_tracker/README.md), [Correct specifications in place](../../understanding/specification_correction/README.md), [Write the implementations](write_the_implementations/README.md), [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |
| **[Project Documentation Checklist](SPECS.md#the-stepsboard-checklist)** | `the-steps:board-checklist` | A checklist of eighteen short items kept beside the work it documents, from purpose, audience and problems through knowledge and ideals to implementations, better alternatives and continued improvement. | no code yet |  | none |
| **[Every Operation as a Solution Call (AI Hub of Hubs Structure)](SPECS.md#the-stepsahohs-solution-calls)** | `the-steps:ahohs-solution-calls` | Where the AI hub of hubs structure (AHOHS) is installed, every operation an AI performs is a call of a solution through its one front door, run(solution, inputs): reading or editing a file, searching the web, asking a model, delegating work, creating a card. The order of application is the order of those calls, and each next call is found from the solution's application question, so the AI enters only the parameters and inputs the solution's interface lists. What the operation does is the selected implementation's, chosen by the solution's metric. Specification search ranks the solutions that bear on a step with the hub's ranking by the similarity of problems and then ideals, and a step with no solution yet is reported as pending and never made up. | no code yet |  | none |

## Metrics

- **[Measure steps followed](SPECS.md#metric-for-follow-application-steps):** Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.

## Problems

- **[No order to follow](SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.

## Ideals

- **[Evident next step](SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI User Interface](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
