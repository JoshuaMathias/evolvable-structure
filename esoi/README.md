# Evolvable Structure that Optimizes Intent (ESOI)

**Vision statement:** A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the impact of contributions.

Breadcrumb: Top

Opportunities: A root design framework improves AI's effectiveness in carrying out human intentions and continues to progress on its own with little human input required.

## How the solutions fit together

Framework application establishes the framework as the root structure of an intent by putting each of the other four solutions in place, after which the four work with each other directly. It begins with the intent in its owner's words, which Pragmatic understanding turns into an intent specification that others can act on as the owner would. It places that specification, and what is built toward it, in the network of Evolvable structure, where everything implemented has a purpose and the next priority is clear. It gives each solution an authoritative metric through Pragmatic optimization, which determines the best implementation of each and so raises the value of every contribution. It connects those who depend on each solution through Adaptable operation, which puts the selected implementation to use for all of them and so extends the reach of every contribution. Understanding writes, finds and corrects specifications in the network that structure holds, has its own ways of specifying compared by optimization, and receives the best of them through operation. Structure is kept readable and correctable for people by understanding, checks that each metric's tiers and results agree with their solutions before optimization acts on them, and through operation both verifies each selection and receives the best implementation of its own solutions. Optimization reads each solution, its implementations and its metric from structure, measures every alternative as operation would serve it, and finds through understanding the specifications that a piece of work concerns. Operation reads each solution's selection from structure and relies on optimization to confirm, on a dependent's own metric, that a newly selected implementation serves that dependent. An intention that is understood and held in a root structure is operationalized, and the impact of each contribution scales as its value rises and it reaches all who depend on it; because the next priority and the measure of better are both specified, an intent owner sees the whole continue to progress with little of their input.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Framework application<br/>(apply-esoi)"]
    s1["Pragmatic understanding<br/>(esoi-understanding)"]
    s2["Evolvable structure<br/>(esoi-structure)"]
    s3["Pragmatic optimization<br/>(esoi-optimization)"]
    s4["Adaptable operation<br/>(esoi-runtime)"]
    s1 -->|"The intent specification, understood as its owner means it"| s0
    s2 -->|"A network in which every specification and everything implemented has its place"| s0
    s3 -->|"The current best implementations of intent solutions"| s0
    s4 -->|"The implementation selected as best, in use by all who depend on the solution"| s0
```

## Running experiments

1. `x-research-standard` (intent `understanding`) One research standard: How should every knowledge search and every experiment's research be done and recorded so that its findings are checked, applied and revisited? (reevaluate 2026-12-10)

## Problems and ideals

**Problems**

- **[Intent lost in translation](../implementations/python/esoi/SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **[Missing root structure](../implementations/python/esoi/SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **[Short-lived work](../implementations/python/esoi/SPECS.md#prob-work-does-not-last):** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
- **[Best alternative unknown](../implementations/python/esoi/SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- **[Contributions stay local](../implementations/python/esoi/SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
- **[Progress waits on people](../implementations/python/esoi/SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **[Duplicate solution](../implementations/python/esoi/SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **[Existing solution unused](../implementations/python/esoi/SPECS.md#prob-existing-solution-unused):** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- **[Unseen dependencies](../implementations/python/esoi/SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **[Solution misused](../implementations/python/esoi/SPECS.md#prob-solution-misused):** A solution is applied to a case it was not meant for.

**Ideals**

- **[Understood intent](../implementations/python/esoi/SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **[Rooted intention](../implementations/python/esoi/SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **[Lasting progress](../implementations/python/esoi/SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **[Optimized human value](../implementations/python/esoi/SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- **[Scaled impact](../implementations/python/esoi/SPECS.md#ideal-effortless-substitution):** The impact of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- **[Self-sustaining progress](../implementations/python/esoi/SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
- **[Leveraged structure](../implementations/python/esoi/SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.

## Solutions

### [Framework application](../implementations/python/esoi/README.md) (`apply-esoi`)

**Purpose:** Establish ESOI as the root structure of any intent.

**Approach:** Begin from the intent owner's own words and put each part of the framework in place in the simplest form that serves the intent, so that everything added later builds on what is already specified.

**Application question:** What intent do you want to start from, in your own words, and who owns it?

**Out of scope:** What the intent is for: its owner decides that, and this solution begins once there is an intention to specify. It's also not what the framework does for an intent once it is established; this solution ends where ESOI is the intent's root structure.

- **Entry call:** `esoi.run("apply-esoi", '.')`
- **Selected implementation:** **[ESOI library applied to every part](../implementations/python/esoi/SPECS.md#apply-esoithrough-the-four-containers):** The intent is specified from its owner's own words through the framework's guidance and specification templates, each part first in its simplest form, and the open-source ESOI library then carries out what can be automated in each part. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. **Uses:** [Pragmatic understanding](../implementations/python/esoi/README.md), [Evolvable structure](../implementations/python/esoi/README.md), [Pragmatic optimization](../implementations/python/esoi/README.md), [Adaptable operation](../implementations/python/esoi/README.md).
- **Metric:** **[Application effort](../implementations/python/esoi/SPECS.md#metric-for-framework-application):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Application effort](../implementations/python/esoi/README.md):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### [Pragmatic understanding](../implementations/python/esoi/README.md) (`esoi-understanding`)

**Purpose:** Convey the intent owner's meaning to all who carry out the intent.

**Approach:** Establish specification that represents an intent with precision, efficiency and clarity, provides each reader only what is relevant to them, and improves through the intent owner's corrections.

**Application question:** What intent do you want understood as you mean it, and who owns it?

**Out of scope:** The content of any particular intent; this solution is how an intent is specified and understood, not what is intended. It's also not agreement with the intent: an intent that is understood may or may not be worthwhile.

- **Entry call:** `esoi.run("esoi-understanding", '.')`
- **Selected implementation:** **ESOI library's understanding tools:** An open-source library of documentation, specification templates and automation tools, applicable to any system and intent. The documentation explains ESOI's definitions, principles and steps in its author's words, and is distributed whole as instructions an AI loads before it works; whether an AI then acts by the principles is measured, by a judge whose agreement with the author is itself measured. Specification templates, kept in step with the author's words, give every field a prompt for the role it serves. Specifications are rated for precision, efficiency and clarity, displayed as pages that people read at a glance and correct in place, kept in step with copies held in other systems, and gathered with their latest results for review in one place. An intent owner's corrections are retained and learned from in later writing. Search brings a reader only the specifications relevant to the task at hand, names the solutions a matter concerns with what each has already learned, and orients whoever begins work to where each intent is specified. **Uses:** [Intent registry](../implementations/python/esoi/structure/intent_registry/README.md), [Template following](../implementations/python/esoi/structure/intent_registry/template_sync/README.md), [Cascading comparison](../implementations/python/esoi/optimization/leaderboard/README.md), [Real measurement](../implementations/python/esoi/optimization/measurement_harness/README.md), [Contextual selection](../implementations/python/esoi/runtime/implementation_selection/README.md), [Approach choice](../implementations/python/esoi/understanding/approach_choice/README.md), [Approach choice quality](../implementations/python/esoi/understanding/approach_choice/README.md), [ESOI applied to AI behaviour](../implementations/python/esoi/understanding/esoi_for_ai/README.md), [Intent orientation](../implementations/python/esoi/understanding/local_application_index/README.md), [Readable specifications](../implementations/python/esoi/understanding/readable_specs/README.md), [Remote copy sync](../implementations/python/esoi/understanding/remote_copy_sync/README.md), [Review tracker](../implementations/python/esoi/understanding/review_tracker/README.md), [Solution consideration](../implementations/python/esoi/understanding/solution_consideration/README.md), [Metric fit](../implementations/python/esoi/understanding/solution_consideration/README.md), [Solution relevance](../implementations/python/esoi/understanding/solution_relevance/README.md), [Specification search](../implementations/python/esoi/understanding/spec_search/README.md), [Specification correction](../implementations/python/esoi/understanding/specification_correction/README.md), [Specification writing](../implementations/python/esoi/understanding/specification_writing/README.md), [Specification quality](../implementations/python/esoi/understanding/specification_writing/README.md), [Framework guidance](../implementations/python/esoi/understanding/the_standard/README.md), [Guidance sufficiency](../implementations/python/esoi/understanding/the_standard/README.md), [ESOI behaviour judge](../implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/README.md), [Word ranking](../implementations/python/esoi/understanding/spec_search/word_ranking/README.md), [Guidance distribution](../implementations/python/esoi/understanding/the_standard/skill_distribution/README.md), [Application steps](../implementations/python/esoi/understanding/the_standard/the_steps/README.md), [Steps followed](../implementations/python/esoi/understanding/the_standard/the_steps/README.md).
- **Metric:** **[Intent fidelity](../implementations/python/esoi/SPECS.md#metric-for-pragmatic-understanding-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Intent fidelity](../implementations/python/esoi/README.md):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **Metric:** **[Scripted check](../implementations/python/esoi/SPECS.md#metric-for-pragmatic-understanding-solution-coherence):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Scripted check](../implementations/python/esoi/optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every connection the solutions of an intent declare is stated in its solution coherence and its solution diagram, and no connection they do not declare is stated. Scripts: python3 -m esoi.structure.structure_check.coherence --gate, run over every intent, where repeated runs must agree. Ensures: Ensures a reader of an intent is told how its solutions truly connect, with every real connection stated and none invented. Limits: A connection exists for it only where a selected implementation declares that it uses another solution, so a flow that is real and undeclared is not seen. A paragraph can state every connection and still not read as one line of thought toward the vision statement; only a rating of that field on Specification quality sees that.

### [Evolvable structure](../implementations/python/esoi/README.md) (`esoi-structure`)

**Purpose:** Provide every intent a stable foundation that evolves with it.

**Approach:** Establish a network of intent specifications that defines what is stable and what is changeable, places everything implemented under a solution, and makes the next highest priority improvement clear.

**Application question:** What intent do you want a lasting structure for, and what in it is likely to change?

**Out of scope:** What fills the structure; this solution is the form that specifications and their connections take, not what any of them say. It's also not structure for its own sake: where the disadvantages of a structure outweigh its advantages for a purpose, less is applied.

- **Entry call:** `esoi.run("esoi-structure", '.')`
- **Selected implementation:** **ESOI library's structure tools:** An open-source library of automation tools and documentation, applicable to any system and intent. It holds an intent's specifications as one network, with sub-intents arising as implementations of solutions. Each solution's specification is what stays stable for those who depend on it, its implementations are what may change, and its milestones give its priorities in order. It traces everything implemented to the solution it serves, verifies on each change that the network is whole and consistent against the structure's own rules, each stated with the risk it mitigates, and reports what falls short with the next action to take. It measures how well the structure divides its work and whether the structure is worth its cost, and lets an intent build on solutions defined under another intent instead of defining them again. **Uses:** [Readable specifications](../implementations/python/esoi/understanding/readable_specs/README.md), [Specification correction](../implementations/python/esoi/understanding/specification_correction/README.md), [Review tracker](../implementations/python/esoi/understanding/review_tracker/README.md), [Contextual selection](../implementations/python/esoi/runtime/implementation_selection/README.md), [Cascading comparison](../implementations/python/esoi/optimization/leaderboard/README.md), [Intent registry](../implementations/python/esoi/structure/intent_registry/README.md), [Solution adoption](../implementations/python/esoi/structure/library_adoption/README.md), [Purpose map](../implementations/python/esoi/structure/ownership_map/README.md), [Structure weighing](../implementations/python/esoi/structure/structure_budget/README.md), [Structure return for cost](../implementations/python/esoi/structure/structure_budget/README.md), [Structure check](../implementations/python/esoi/structure/structure_check/README.md), [Division quality](../implementations/python/esoi/structure/structure_quality/README.md), [Fact derivation](../implementations/python/esoi/structure/intent_registry/specify_from_code/README.md), [Template following](../implementations/python/esoi/structure/intent_registry/template_sync/README.md).
- **Metric:** **[Evolvability](../implementations/python/esoi/SPECS.md#metric-for-evolvable-structure):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Evolvability](../implementations/python/esoi/README.md):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

### [Pragmatic optimization](../implementations/python/esoi/README.md) (`esoi-optimization`)

**Purpose:** Scale the value of the intent owner's contributions.

**Approach:** Establish structure that optimizes a metric's representation of the intent owner, leverages metrics to improve implementations, and prioritizes real world value through immediate improvement and a pragmatic balance of exploration vs decision.

**Application question:** What intent do you want to make progress on, and who will own its progress?

**Out of scope:** The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

- **Entry call:** `esoi.run("esoi-optimization", '.')`
- **Selected implementation:** **ESOI library's optimization tools:** An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked. **Uses:** [Intent registry](../implementations/python/esoi/structure/intent_registry/README.md), [Contextual selection](../implementations/python/esoi/runtime/implementation_selection/README.md), [Specification search](../implementations/python/esoi/understanding/spec_search/README.md), [Alternative exploration](../implementations/python/esoi/optimization/alternative_exploration/README.md), [Exploration yield](../implementations/python/esoi/optimization/alternative_exploration/README.md), [Measured improvement](../implementations/python/esoi/optimization/keep_metric_record/README.md), [Cascading comparison](../implementations/python/esoi/optimization/leaderboard/README.md), [Real measurement](../implementations/python/esoi/optimization/measurement_harness/README.md), [Measurement fidelity](../implementations/python/esoi/optimization/measurement_harness/README.md), [Metric refinement](../implementations/python/esoi/optimization/metric_refinement/README.md), [Owner representation](../implementations/python/esoi/optimization/metric_refinement/README.md), [Automatic promotion](../implementations/python/esoi/optimization/promote_the_winner/README.md), [Measurement policy](../implementations/python/esoi/optimization/when_metrics_are_run/README.md), [Parent confirmation](../implementations/python/esoi/optimization/leaderboard/parent_confirmation/README.md), [Known-worse implementations](../implementations/python/esoi/optimization/measurement_harness/discriminating_cases/README.md), [Metric discrimination](../implementations/python/esoi/optimization/measurement_harness/discriminating_cases/README.md), [Labelled-answer check](../implementations/python/esoi/optimization/measurement_harness/labelled_answer_check/README.md), [Pairwise preference](../implementations/python/esoi/optimization/measurement_harness/pairwise_preference/README.md), [Real-use replay](../implementations/python/esoi/optimization/measurement_harness/real_use_replay/README.md), [Reference-set check](../implementations/python/esoi/optimization/measurement_harness/reference_set_check/README.md), [Resource metering](../implementations/python/esoi/optimization/measurement_harness/resource_metering/README.md), [Scripted check](../implementations/python/esoi/optimization/measurement_harness/scripted_check/README.md), [Weighing](../implementations/python/esoi/optimization/measurement_harness/weighing/README.md), [Result freshness](../implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/README.md), [Public evidence](../implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/README.md).
- **Metric:** **[Intent owner value efficiency](../implementations/python/esoi/SPECS.md#metric-for-pragmatic-optimization):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Intent owner value efficiency](../implementations/python/esoi/README.md):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

### [Adaptable operation](../implementations/python/esoi/README.md) (`esoi-runtime`)

**Purpose:** Deliver every improvement to all who depend on a solution.

**Approach:** Connect dependents to solutions through stable interfaces, so that the best implementation for each context is used automatically and dependencies remain sound as implementations change.

**Application question:** What solution do others depend on, and in what contexts of use do they need something different from it?

**Out of scope:** The interfaces and implementations themselves; this solution is how they connect in operation. It's also not the decision of which implementation is best, in general or for a context: each solution's metric decides that, and this solution ensures that what is decided is what is used.

- **Entry call:** `esoi.run("esoi-runtime", 'structure-check')`
- **Selected implementation:** **ESOI library's operation tools:** An open-source library that a program uses while it runs, applicable to any software system and intent. Each use of a solution's interface is served the implementation selected as best, or the choice made for the context of that use. Whole systems are assembled from parts that state what they need as solutions' interfaces, in the order of those needs, and what each part requires of its environment is verified before anything runs. A system built on another's solutions verifies from its own side that it still depends on them soundly, and judges by its own metric each implementation they newly select. **Uses:** [Intent registry](../implementations/python/esoi/structure/intent_registry/README.md), [Real measurement](../implementations/python/esoi/optimization/measurement_harness/README.md), [Cascading comparison](../implementations/python/esoi/optimization/leaderboard/README.md), [Assembly by interface](../implementations/python/esoi/runtime/assemble_by_name/README.md), [Dependent verification](../implementations/python/esoi/runtime/consumer_check/README.md), [Contextual selection](../implementations/python/esoi/runtime/implementation_selection/README.md).
- **Metric:** **[Contribution reach](../implementations/python/esoi/SPECS.md#metric-for-adaptable-operation):** Ensures an improvement to a solution benefits all who depend on it, without them changing.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Contribution reach](../implementations/python/esoi/README.md):** Ensures an improvement to a solution benefits all who depend on it, without them changing.

### [Application effort](../implementations/python/esoi/README.md) (`measure-adoption-effort`)

**Purpose:** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Approach:** Follow each owner from first stating an intent until the structure holds and one later change is carried through, count the time and attention spent, and divide it by what the same intent costs with the best available baseline.

**Application question:** Which intent and which later change does the owner carry through, and which baseline framework do you divide by?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Intent fidelity](../implementations/python/esoi/README.md) (`measure-intent-fidelity`)

**Purpose:** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Approach:** Have delegates decide from the intent specification alone, have the owner judge each decision against what they would have decided, and divide the match rate by the attention both spent reaching understanding.

**Application question:** Which decisions do delegates make, and what does the owner count as the same decision?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Evolvability](../implementations/python/esoi/README.md) (`measure-evolvability`)

**Purpose:** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

**Approach:** Carry each change of an intent through its structure, estimate the share of earlier benefit that remains, and divide it by the human input the change required.

**Application question:** Which change of the intent is carried through, and what is the benefit its owner counts as retained?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Intent owner value efficiency](../implementations/python/esoi/README.md) (`measure-intent-owner-value-efficiency`)

**Purpose:** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

**Approach:** Divide the normalized increase in an intent's fulfilment by the normalized resources its owner spent, and average over owners, each owner over their intents.

**Application question:** Which resources does the owner spend, and what is the fulfilment of the intent at the start and the end?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

### [Contribution reach](../implementations/python/esoi/README.md) (`measure-contribution-reach`)

**Purpose:** Ensures an improvement to a solution benefits all who depend on it, without them changing.

**Approach:** Follow each improvement of a solution to every known dependent, and count the dependents that benefit without changing against those that fail because of it.

**Application question:** Which improvement is followed, and how are the dependents of the solution found?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[ESOI library's optimization tools](../implementations/python/esoi/optimization/README.md)** (sub-intent): The best known implementation of every solution is selected automatically by a metric that represents its intent owner, all who depend on the solution benefit by default, and real world value is prioritized through immediate improvement and a pragmatic balance of exploration vs decision.
- **[ESOI library's operation tools](../implementations/python/esoi/runtime/README.md)** (sub-intent): Each use of a solution is served the best implementation for its context, with no change to what depends on it, and every dependence stays sound as implementations change.
- **[ESOI library's structure tools](../implementations/python/esoi/structure/README.md)** (sub-intent): Every intent stands on a network of specifications that keeps the benefit of what is built as the intent changes, shows its next highest priority improvement, and improves by its own metrics.
- **[ESOI library's understanding tools](../implementations/python/esoi/understanding/README.md)** (sub-intent): An intent is understood as its owner means it by everyone who carries it out.
- **[Framework application](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Establish ESOI as the root structure of any intent.
- **[Application effort](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **[Intent fidelity](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **[Evolvability](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- **[Intent owner value efficiency](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
- **[Contribution reach](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Ensures an improvement to a solution benefits all who depend on it, without them changing.

## Where to go next

- Sub-intent: **[ESOI library's optimization tools](../implementations/python/esoi/optimization/README.md)**: The best known implementation of every solution is selected automatically by a metric that represents its intent owner, all who depend on the solution benefit by default, and real world value is prioritized through immediate improvement and a pragmatic balance of exploration vs decision.
- Sub-intent: **[ESOI library's operation tools](../implementations/python/esoi/runtime/README.md)**: Each use of a solution is served the best implementation for its context, with no change to what depends on it, and every dependence stays sound as implementations change.
- Sub-intent: **[ESOI library's structure tools](../implementations/python/esoi/structure/README.md)**: Every intent stands on a network of specifications that keeps the benefit of what is built as the intent changes, shows its next highest priority improvement, and improves by its own metrics.
- Sub-intent: **[ESOI library's understanding tools](../implementations/python/esoi/understanding/README.md)**: An intent is understood as its owner means it by everyone who carries it out.
- Repository: [top README](../README.md)
- Specifications beside the code: [implementations/python/esoi](../implementations/python/esoi/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
