# esoi

Breadcrumb: [Top](../../../esoi/README.md) > esoi

Part of [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/README.md)

## [Design the framework](README.md) (`design-framework`)

**Purpose:** Establish what the design framework is.

**Approach:** Communicate the framework's design decisions through a coherent artwork of instruction that embodies its architect.

**Application question:** What can the framework learn from the author to achieve its purpose?

**Out of scope:** How the framework applies to a particular intent or project.

- **Entry call:** `esoi.run("design-framework", '.')`
- **Selected implementation:** **ESOI Standards:** The root philosophy, the assumptions that follow from it and the instruction of the framework, kept as the author's words, with the solutions that interpret the philosophy and apply it to decisions. Following the current state of ESOI principles, AI extrapolates as much as possible based on what the author provides and does so with the highest quality reasonably possible according to metrics. Framework guidance teaches the instruction to everyone who applies the framework. **Uses:** [Contextual selection](runtime/implementation_selection/README.md), [Guidance distribution](structure/skill_distribution/README.md), [Apply philosophy](standards/apply_philosophy/README.md), [Interpret philosophy](standards/interpret_philosophy/README.md), [Framework guidance](standards/the_standard/README.md), [Guidance sufficiency](standards/the_standard/README.md).
- **Metric:** **[Intent fidelity](SPECS.md#metric-for-design-the-framework):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Intent fidelity](README.md):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the author. Specification: the root instruction, SKILL.md. Decisions: the decisions AI makes at moments and contexts where ESOI is applied, each rated by the author against what they would have decided.
- Implemented by: [`implementations/python/esoi/standards/flow.py`](standards/flow.py), [`implementations/python/esoi/standards/interface.py`](standards/interface.py)

### Top implementations of Design the framework

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Intent fidelity](SPECS.md#metric-for-design-the-framework)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Communicate intent](README.md) (`communicate-intent`)

**Purpose:** Convey the intent owner's meaning to all who carry out the intent.

**Approach:** Leverage the framework's structure to optimize the writing of intents.

**Application question:** What do you intend?

**Out of scope:** Deciding what the intent should be.

- **Entry call:** `esoi.run("communicate-intent", '.')`
- **Selected implementation:** **Pragmatic Understanding:** An open-source library of documentation, specification templates and automation tools, applicable to any system and intent. The documentation explains ESOI's definitions, principles and steps in its author's words, and is distributed whole as instructions an AI loads before it works; whether an AI then acts by the principles is measured, by a judge whose agreement with the author is itself measured. Specification templates, kept in step with the author's words, give every field a prompt for the role it serves. Specifications are rated for precision, efficiency and clarity, displayed as pages that people read at a glance and correct in place, kept in step with copies held in other systems, and gathered with their latest results for review in one place. An intent owner's corrections are retained and learned from in later writing. Search brings a reader only the specifications relevant to the task at hand, names the solutions a matter concerns with what each has already learned, and orients whoever begins work to where each intent is specified. **Uses:** [Intent registry](structure/intent_registry/README.md), [Template following](structure/intent_registry/template_sync/README.md), [Cascading comparison](optimization/leaderboard/README.md), [Real measurement](optimization/measurement_harness/README.md), [Contextual selection](runtime/implementation_selection/README.md), [Approach choice](understanding/approach_choice/README.md), [Approach choice quality](understanding/approach_choice/README.md), [ESOI applied to AI behaviour](understanding/esoi_for_ai/README.md), [Intent orientation](understanding/local_application_index/README.md), [Readable specifications](understanding/readable_specs/README.md), [Remote copy sync](understanding/remote_copy_sync/README.md), [Review tracker](understanding/review_tracker/README.md), [Solution consideration](understanding/solution_consideration/README.md), [Metric fit](understanding/solution_consideration/README.md), [Solution relevance](understanding/solution_relevance/README.md), [Specification search](understanding/spec_search/README.md), [Specification correction](understanding/specification_correction/README.md), [Specification writing](understanding/specification_writing/README.md), [Specification quality](understanding/specification_writing/README.md), [ESOI behaviour judge](understanding/esoi_for_ai/esoi_behaviour_judge/README.md), [Word ranking](understanding/spec_search/word_ranking/README.md).
- **Metric:** **[Intent fidelity](SPECS.md#metric-for-communicate-intent-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Intent fidelity](README.md):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **Metric:** **[Scripted check](SPECS.md#metric-for-communicate-intent-solution-coherence):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Scripted check](optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every connection the solutions of an intent declare is stated in its solution coherence and its solution diagram, and no connection they do not declare is stated. Scripts: python3 -m esoi.structure.structure_check.coherence --gate, run over every intent, where repeated runs must agree. Ensures: Ensures a reader of an intent is told how its solutions truly connect, with every real connection stated and none invented. Limits: A connection exists for it only where a selected implementation declares that it uses another solution, so a flow that is real and undeclared is not seen. A paragraph can state every connection and still not read as one line of thought toward the vision statement; only a rating of that field on Specification quality sees that.
- Implemented by: [`implementations/python/esoi/understanding/flow.py`](understanding/flow.py), [`implementations/python/esoi/understanding/interface.py`](understanding/interface.py)

### Top implementations of Communicate intent

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Intent fidelity](SPECS.md#metric-for-communicate-intent-intent-fidelity)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Ensure structure](README.md) (`ensure-structure`)

**Purpose:** Provide every intent a stable foundation that evolves with it.

**Approach:** Establish solutions that distinguish structure and system recursively.

**Application question:** Where is your intent's work kept, and which version of the standards does it follow?

**Out of scope:** Choosing which implementation of a solution is best.

- **Entry call:** `esoi.run("ensure-structure", '.')`
- **Selected implementation:** **Structure Tools:** An open-source library of automation tools and documentation, applicable to any system and intent. It holds an intent's specifications as one network, with sub-intents arising as implementations of solutions. Each solution's specification is what stays stable for those who depend on it, its implementations are what may change, and its milestones give its priorities in order. It traces everything implemented to the solution it serves, verifies on each change that the network is whole and consistent against the structure's own rules, each stated with the risk it mitigates, and reports what falls short with the next action to take. It measures how well the structure divides its work and whether the structure is worth its cost, and lets an intent build on solutions defined under another intent instead of defining them again. **Uses:** [Readable specifications](understanding/readable_specs/README.md), [Specification correction](understanding/specification_correction/README.md), [Review tracker](understanding/review_tracker/README.md), [Contextual selection](runtime/implementation_selection/README.md), [Cascading comparison](optimization/leaderboard/README.md), [Intent registry](structure/intent_registry/README.md), [Solution adoption](structure/library_adoption/README.md), [Purpose map](structure/ownership_map/README.md), [Guidance distribution](structure/skill_distribution/README.md), [Structure weighing](structure/structure_budget/README.md), [Structure return for cost](structure/structure_budget/README.md), [Structure check](structure/structure_check/README.md), [Division quality](structure/structure_quality/README.md), [Fact derivation](structure/intent_registry/specify_from_code/README.md), [Template following](structure/intent_registry/template_sync/README.md).
- **Metric:** **[Evolvability](SPECS.md#metric-for-ensure-structure):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Evolvability](README.md):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- Implemented by: [`implementations/python/esoi/structure/flow.py`](structure/flow.py), [`implementations/python/esoi/structure/interface.py`](structure/interface.py)

### Top implementations of Ensure structure

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Evolvability](SPECS.md#metric-for-ensure-structure)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Optimize intent](README.md) (`optimize-intent`)

**Purpose:** Scale the value of the intent owner's contributions.

**Approach:** Establish structure that optimizes a metric's representation of the intent owner and then optimizes the operation of the intent through the metric.

**Application question:** What intent do you want to make progress on, and who will own its progress?

**Out of scope:** The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

- **Entry call:** `esoi.run("optimize-intent", '.')`
- **Selected implementation:** **Pragmatic Optimization:** An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked. **Uses:** [Intent registry](structure/intent_registry/README.md), [Contextual selection](runtime/implementation_selection/README.md), [Specification search](understanding/spec_search/README.md), [Alternative exploration](optimization/alternative_exploration/README.md), [Exploration yield](optimization/alternative_exploration/README.md), [Measured improvement](optimization/keep_metric_record/README.md), [Cascading comparison](optimization/leaderboard/README.md), [Real measurement](optimization/measurement_harness/README.md), [Measurement fidelity](optimization/measurement_harness/README.md), [Metric refinement](optimization/metric_refinement/README.md), [Owner representation](optimization/metric_refinement/README.md), [Automatic promotion](optimization/promote_the_winner/README.md), [Measurement policy](optimization/when_metrics_are_run/README.md), [Parent confirmation](optimization/leaderboard/parent_confirmation/README.md), [Known-worse implementations](optimization/measurement_harness/discriminating_cases/README.md), [Metric discrimination](optimization/measurement_harness/discriminating_cases/README.md), [Labelled-answer check](optimization/measurement_harness/labelled_answer_check/README.md), [Pairwise preference](optimization/measurement_harness/pairwise_preference/README.md), [Real-use replay](optimization/measurement_harness/real_use_replay/README.md), [Reference-set check](optimization/measurement_harness/reference_set_check/README.md), [Resource metering](optimization/measurement_harness/resource_metering/README.md), [Scripted check](optimization/measurement_harness/scripted_check/README.md), [Weighing](optimization/measurement_harness/weighing/README.md), [Result freshness](optimization/when_metrics_are_run/know_what_a_result_measures/README.md), [Public evidence](optimization/when_metrics_are_run/public_evidence/README.md).
- **Metric:** **[Intent owner value efficiency](SPECS.md#metric-for-optimize-intent):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Intent owner value efficiency](README.md):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
- Implemented by: [`implementations/python/esoi/optimization/flow.py`](optimization/flow.py), [`implementations/python/esoi/optimization/interface.py`](optimization/interface.py)

### Top implementations of Optimize intent

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Intent owner value efficiency](SPECS.md#metric-for-optimize-intent)**. Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Operate ESOI](README.md) (`operate-esoi`)

**Purpose:** Deliver every improvement to all who depend on a solution.

**Approach:** Establish stable interfaces through which end users are served the best implementation for their context automatically.

**Out of scope:** Deciding which implementation is best.

- **Entry call:** `esoi.run("operate-esoi", 'structure-check')`
- **Selected implementation:** **ESOI Runtime:** An open-source library that a program uses while it runs, applicable to any software system and intent. Each use of a solution's interface is served the implementation selected as best, or the choice made for the context of that use. Whole systems are assembled from parts that state what they need as solutions' interfaces, in the order of those needs, and what each part requires of its environment is verified before anything runs. A system built on another's solutions verifies from its own side that it still depends on them soundly, and judges by its own metric each implementation they newly select. **Uses:** [Intent registry](structure/intent_registry/README.md), [Real measurement](optimization/measurement_harness/README.md), [Cascading comparison](optimization/leaderboard/README.md), [Assembly by interface](runtime/assemble_by_name/README.md), [Dependent verification](runtime/consumer_check/README.md), [Contextual selection](runtime/implementation_selection/README.md), [Reuse unchanged outputs](runtime/reuse_outputs/README.md).
- **Metric:** **[Contribution reach](SPECS.md#metric-for-operate-esoi):** Ensures an improvement to a solution benefits all who depend on it, without them changing.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Contribution reach](README.md):** Ensures an improvement to a solution benefits all who depend on it, without them changing.
- Implemented by: [`implementations/python/esoi/runtime/flow.py`](runtime/flow.py), [`implementations/python/esoi/runtime/interface.py`](runtime/interface.py)

### Top implementations of Operate ESOI

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Contribution reach](SPECS.md#metric-for-operate-esoi)**. Ensures an improvement to a solution benefits all who depend on it, without them changing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Apply the framework](README.md) (`apply-framework`)

**Purpose:** Increase the value of the design framework.

**Approach:** Walk an intent owner through the most efficient path to sufficient specification such that every next effort leverages the past.

**Out of scope:** Specifying more than the owner's next step needs.

- **Entry call:** `esoi.run("apply-framework", '.')`
- **Selected implementation:** **ESOI User Interface:** The intent is specified from its owner's own words through the framework's guidance and specification templates, each part first in its simplest form, and the open-source ESOI library then carries out what can be automated in each part. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. Quest and AHOHS integrate ESOI as solutions in this sub-intent. Life Design and Quest creation are the interfaces to the starting point: Life Design is recommended first, after which Quest creation starts each new intention underneath the top intention it serves. **Uses:** [Design the framework](README.md), [Communicate intent](README.md), [Ensure structure](README.md), [Optimize intent](README.md), [Operate ESOI](README.md), [Guidance distribution](structure/skill_distribution/README.md), [Start where the owner is](ui/start_where_owner_is/README.md), [Application steps](ui/the_steps/README.md), [Steps followed](ui/the_steps/README.md).
- **Metric:** **[Application effort](SPECS.md#metric-for-apply-the-framework):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Application effort](README.md):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- Implemented by: [`implementations/python/esoi/esoi_selection.json`](esoi_selection.json), [`implementations/python/esoi/optimization/__init__.py`](optimization/__init__.py), [`implementations/python/esoi/optimization/keep_metric_record/__init__.py`](optimization/keep_metric_record/__init__.py), [`implementations/python/esoi/optimization/leaderboard/__init__.py`](optimization/leaderboard/__init__.py), [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/__init__.py`](optimization/leaderboard/parent_confirmation/__init__.py), [`implementations/python/esoi/optimization/leaderboard/second_reading/__init__.py`](optimization/leaderboard/second_reading/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/__init__.py`](optimization/measurement_harness/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/discriminating_cases/__init__.py`](optimization/measurement_harness/discriminating_cases/__init__.py) and 88 more

### Top implementations of Apply the framework

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Application effort](SPECS.md#metric-for-apply-the-framework)**. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Application effort](README.md) (`measure-adoption-effort`)

**Purpose:** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Approach:** Follow each owner from first stating an intent until the structure holds and one later change is carried through, count the time and attention spent, and divide it by what the same intent costs with the best available baseline.

**Application question:** Which intent and which later change does the owner carry through, and which baseline framework do you divide by?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## [Intent fidelity](README.md) (`measure-intent-fidelity`)

**Purpose:** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

**Approach:** Have delegates decide from the intent specification alone, have the owner judge each decision against what they would have decided, and divide the match rate by the attention both spent reaching understanding.

**Application question:** Which decisions do delegates make, and what does the owner count as the same decision?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## [Evolvability](README.md) (`measure-evolvability`)

**Purpose:** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

**Approach:** Carry each change of an intent through its structure, estimate the share of earlier benefit that remains, and divide it by the human input the change required.

**Application question:** Which change of the intent is carried through, and what is the benefit its owner counts as retained?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## [Intent owner value efficiency](README.md) (`measure-intent-owner-value-efficiency`)

**Purpose:** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

**Approach:** Divide the normalized increase in an intent's fulfilment by the normalized resources its owner spent, and average over owners, each owner over their intents.

**Application question:** Which resources does the owner spend, and what is the fulfilment of the intent at the start and the end?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## [Contribution reach](README.md) (`measure-contribution-reach`)

**Purpose:** Ensures an improvement to a solution benefits all who depend on it, without them changing.

**Approach:** Follow each improvement of a solution to every known dependent, and count the dependents that benefit without changing against those that fail because of it.

**Application question:** Which improvement is followed, and how are the dependents of the solution found?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## One level below

- **[Pragmatic Optimization](optimization/README.md)** (sub-intent): The best known implementation of every solution is selected automatically by a metric, and the best metric is selected according to root philosophy.
- **[ESOI Runtime](runtime/README.md)** (sub-intent): Systems running ESOI leverage the evolving best across all areas without additional effort.
- **[ESOI Standards](standards/README.md)** (sub-intent): ESOI's instructions are sufficient for AI to embody the ESOI philosophy at every moment and context.
- **[Structure Tools](structure/README.md)** (sub-intent): ESOI projects automatically benefit from ESOI standards.
- **[ESOI User Interface](ui/README.md)** (sub-intent): The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.
- **[Pragmatic Understanding](understanding/README.md)** (sub-intent): An intent specification provides a full picture of the intent from every angle necessary to delegate its fulfilment.
- **[Alternative exploration](optimization/alternative_exploration/README.md)** (solution with implementations): Widen the alternatives compared for a solution beyond what its contributors already know.
- **[Exploration yield](optimization/alternative_exploration/README.md)** (solution with implementations): Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
- **[Measured improvement](optimization/keep_metric_record/README.md)** (solution with implementations): Direct each piece of work to its solution's next priority, and show what it changed.
- **[Cascading comparison](optimization/leaderboard/README.md)** (solution with implementations and parts below it): Determine the best implementation of each solution by its metric.
- **[Real measurement](optimization/measurement_harness/README.md)** (solution with implementations and parts below it): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Measurement fidelity](optimization/measurement_harness/README.md)** (solution with implementations and parts below it): Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- **[Metric refinement](optimization/metric_refinement/README.md)** (solution with implementations and parts below it): Refine each metric toward what its intent owner values.
- **[Owner representation](optimization/metric_refinement/README.md)** (solution with implementations and parts below it): Ensures a metric orders implementations as its intent owner would, so that what is optimized is what the owner values.
- **[Automatic promotion](optimization/promote_the_winner/README.md)** (solution with implementations): Make the best implementation of each solution its selection, for all who depend on it.
- **[Measurement policy](optimization/when_metrics_are_run/README.md)** (solution with implementations and parts below it): Spare the people who run metrics from paying for measurements that cannot change a decision, and from skipping the ones a decision needs.
- **[Assembly by interface](runtime/assemble_by_name/README.md)** (solution with implementations): Compose any system from parts that depend only on each other's interfaces.
- **[Dependent verification](runtime/consumer_check/README.md)** (solution with implementations): Show every system built on another's solutions whether its dependence on them is sound.
- **[Contextual selection](runtime/implementation_selection/README.md)** (solution with implementations): Serve every use of a solution with the implementation decided as best for its context.
- **[Reuse unchanged outputs](runtime/reuse_outputs/README.md)** (solution with implementations): Spare callers the cost of recomputing outputs that would come out the same, such as derived assumptions.
- **[Apply philosophy](standards/apply_philosophy/README.md)** (solution with implementations): Give every decision in the framework a judgement traced to its philosophy.
- **[Interpret philosophy](standards/interpret_philosophy/README.md)** (solution with implementations): Let anyone judge as a philosophy would, without its holder.
- **[Framework guidance](standards/the_standard/README.md)** (solution with implementations): Enable anyone to apply ESOI without its author.
- **[Guidance sufficiency](standards/the_standard/README.md)** (solution with implementations): Ensures a newcomer can apply ESOI as its author would from the guidance alone, with as little of their attention as possible.
- **[Intent registry](structure/intent_registry/README.md)** (solution with implementations and parts below it): Hold an intent's specifications as one source of truth for all who work on it.
- **[Solution adoption](structure/library_adoption/README.md)** (solution with implementations): Let an intent build on solutions defined elsewhere while specifying only what is its own.
- **[Purpose map](structure/ownership_map/README.md)** (solution with implementations): Give every part of what is built a known purpose.
- **[Guidance distribution](structure/skill_distribution/README.md)** (solution with implementations): Deliver an author's current guidance, whole and safe, to all who would apply it.
- **[Structure weighing](structure/structure_budget/README.md)** (solution with implementations): Keep a structure worth more than it costs those who contribute to it.
- **[Structure return for cost](structure/structure_budget/README.md)** (solution with implementations): Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
- **[Structure check](structure/structure_check/README.md)** (solution with implementations): Keep a structure true to its own rules as it changes.
- **[Division quality](structure/structure_quality/README.md)** (solution with implementations): Show those who shape a structure how well it divides its work, and where to improve it next.
- **[Start where the owner is](ui/start_where_owner_is/README.md)** (solution with implementations): Give every intent owner the best entry into the framework for where they are now.
- **[Application steps](ui/the_steps/README.md)** (solution with implementations): Guide anyone applying ESOI to their next step.
- **[Steps followed](ui/the_steps/README.md)** (solution with implementations): Ensures anyone applying ESOI knows their next step at every point, and arrives at a correct application without help.
- **[Approach choice](understanding/approach_choice/README.md)** (solution with implementations): Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.
- **[Approach choice quality](understanding/approach_choice/README.md)** (solution with implementations): Ensures each forecast of an approach rests on reasons that a rater who did not write them would give, and that forecasts match the outcomes later recorded.
- **[ESOI applied to AI behaviour](understanding/esoi_for_ai/README.md)** (solution with implementations and parts below it): Ensure AI acts by ESOI's principles in its own work.
- **[Intent orientation](understanding/local_application_index/README.md)** (solution with implementations): Orient those who carry out intents to where each intent is specified.
- **[Readable specifications](understanding/readable_specs/README.md)** (solution with implementations): Display an intent specification for people to understand at a glance.
- **[Remote copy sync](understanding/remote_copy_sync/README.md)** (solution with implementations): Let people correct an intent specification in the system where they already work.
- **[Review tracker](understanding/review_tracker/README.md)** (solution with implementations): Bring the whole of an intent and its latest results before its owner for review.
- **[Solution consideration](understanding/solution_consideration/README.md)** (solution with implementations): Inform every judgement about a solution with what that solution has already learned.
- **[Metric fit](understanding/solution_consideration/README.md)** (solution with implementations): Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
- **[Solution relevance](understanding/solution_relevance/README.md)** (solution with implementations): Identify every solution a matter concerns.
- **[Specification search](understanding/spec_search/README.md)** (solution with implementations and parts below it): Bring each reader the specifications that bear on their task.
- **[Specification correction](understanding/specification_correction/README.md)** (solution with implementations): Let an intent owner correct a specification at the moment and place they notice a fault.
- **[Specification writing](understanding/specification_writing/README.md)** (solution with implementations): Represent the intent owner's meaning exactly in every specification.
- **[Specification quality](understanding/specification_writing/README.md)** (solution with implementations): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Design the framework<br/>(design-framework)"]
    s1["Communicate intent<br/>(communicate-intent)"]
    s2["Ensure structure<br/>(ensure-structure)"]
    s3["Optimize intent<br/>(optimize-intent)"]
    s4["Operate ESOI<br/>(operate-esoi)"]
    s5["Apply the framework<br/>(apply-framework)"]
    s0 -->|"philosophy assumptions (the philosophy and its assumptions, in the author's words) instruction (SKILL.md)"| s5
    s1 -->|"intent_specification"| s5
    s2 -->|"esoi_status (the intent's specifications checked against the standards, with everything built tied to a solution) next_priority (the next unmet milestone)"| s5
    s3 -->|"best_implementations (The current best implementations of intent solutions.)"| s5
    s4 -->|"outputs (from the implementation selected as best for that context)"| s5
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Documentation applied by hand](SPECS.md#apply-frameworkdocuments-only)** | `apply-framework:documents-only` | The intent owner, or an AI on their behalf, establishes the framework by following its guidance and filling in its specification templates. Only Pragmatic understanding is used as built; the rest of the framework is kept by hand in the intent specification, which is the structure that what is built is placed under, the place where each comparison of alternatives is written down, and the statement of which implementation those who depend on a solution are to use. Specifications are kept wherever the intent already keeps its writing, and no tool is required. | [`apply_esoi.py`](ui/apply_esoi.py) |  | [Communicate intent](README.md) |

## Metrics

- **[Application effort](SPECS.md#metric-for-apply-the-framework):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **[Intent fidelity](SPECS.md#metric-for-communicate-intent-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **[Evolvability](SPECS.md#metric-for-ensure-structure):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- **[Intent owner value efficiency](SPECS.md#metric-for-optimize-intent):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
- **[Contribution reach](SPECS.md#metric-for-operate-esoi):** Ensures an improvement to a solution benefits all who depend on it, without them changing.
- **[Scripted check](SPECS.md#metric-for-communicate-intent-solution-coherence):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
- **[Intent fidelity](SPECS.md#metric-for-design-the-framework):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Problems

- **[Intent lost in translation](SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **[Missing root structure](SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **[Short-lived work](SPECS.md#prob-work-does-not-last):** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
- **[Best alternative unknown](SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
- **[Contributions stay local](SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
- **[Progress waits on people](SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **[Duplicate solution](SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **[Existing solution unused](SPECS.md#prob-existing-solution-unused):** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- **[Unseen dependencies](SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **[Solution misused](SPECS.md#prob-solution-misused):** A solution is applied to a case it was not meant for.

## Ideals

- **[Understood intent](SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **[Rooted intention](SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **[Lasting progress](SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **[Optimized human value](SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
- **[Scaled value](SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- **[Self-sustaining progress](SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
- **[Leveraged structure](SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.

## Where to go next

- Intent: [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/README.md)
- Down: [implementations/python/esoi/optimization/alternative_exploration](optimization/alternative_exploration/README.md)
- Down: [implementations/python/esoi/optimization/keep_metric_record](optimization/keep_metric_record/README.md)
- Down: [implementations/python/esoi/optimization/leaderboard](optimization/leaderboard/README.md)
- Down: [implementations/python/esoi/optimization/measurement_harness](optimization/measurement_harness/README.md)
- Down: [implementations/python/esoi/optimization/metric_refinement](optimization/metric_refinement/README.md)
- Down: [implementations/python/esoi/optimization/promote_the_winner](optimization/promote_the_winner/README.md)
- Down: [implementations/python/esoi/optimization/when_metrics_are_run](optimization/when_metrics_are_run/README.md)
- Down: [implementations/python/esoi/runtime/assemble_by_name](runtime/assemble_by_name/README.md)
- Down: [implementations/python/esoi/runtime/consumer_check](runtime/consumer_check/README.md)
- Down: [implementations/python/esoi/runtime/implementation_selection](runtime/implementation_selection/README.md)
- Down: [implementations/python/esoi/runtime/reuse_outputs](runtime/reuse_outputs/README.md)
- Down: [implementations/python/esoi/standards/apply_philosophy](standards/apply_philosophy/README.md)
- Down: [implementations/python/esoi/standards/interpret_philosophy](standards/interpret_philosophy/README.md)
- Down: [implementations/python/esoi/standards/the_standard](standards/the_standard/README.md)
- Down: [implementations/python/esoi/structure/intent_registry](structure/intent_registry/README.md)
- Down: [implementations/python/esoi/structure/library_adoption](structure/library_adoption/README.md)
- Down: [implementations/python/esoi/structure/ownership_map](structure/ownership_map/README.md)
- Down: [implementations/python/esoi/structure/skill_distribution](structure/skill_distribution/README.md)
- Down: [implementations/python/esoi/structure/structure_budget](structure/structure_budget/README.md)
- Down: [implementations/python/esoi/structure/structure_check](structure/structure_check/README.md)
- Down: [implementations/python/esoi/structure/structure_quality](structure/structure_quality/README.md)
- Down: [implementations/python/esoi/ui/start_where_owner_is](ui/start_where_owner_is/README.md)
- Down: [implementations/python/esoi/ui/the_steps](ui/the_steps/README.md)
- Down: [implementations/python/esoi/understanding/approach_choice](understanding/approach_choice/README.md)
- Down: [implementations/python/esoi/understanding/esoi_for_ai](understanding/esoi_for_ai/README.md)
- Down: [implementations/python/esoi/understanding/local_application_index](understanding/local_application_index/README.md)
- Down: [implementations/python/esoi/understanding/readable_specs](understanding/readable_specs/README.md)
- Down: [implementations/python/esoi/understanding/remote_copy_sync](understanding/remote_copy_sync/README.md)
- Down: [implementations/python/esoi/understanding/review_tracker](understanding/review_tracker/README.md)
- Down: [implementations/python/esoi/understanding/solution_consideration](understanding/solution_consideration/README.md)
- Down: [implementations/python/esoi/understanding/solution_relevance](understanding/solution_relevance/README.md)
- Down: [implementations/python/esoi/understanding/spec_search](understanding/spec_search/README.md)
- Down: [implementations/python/esoi/understanding/specification_correction](understanding/specification_correction/README.md)
- Down: [implementations/python/esoi/understanding/specification_writing](understanding/specification_writing/README.md)
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
