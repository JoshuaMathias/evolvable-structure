# Evolvable Structure that Optimizes Intent (ESOI)

**Vision statement:** A design framework for pragmatic understanding serves as a root structure to operationalize human intentions and scale the value of contributions.

Breadcrumb: Top

Opportunities: A root design framework improves AI's effectiveness in carrying out human intentions and continues to progress on its own with little human input required.

## How the solutions fit together

Apply the framework walks an intent owner from where they are to a sufficient specification, and puts the other five solutions to work along the way. It starts from Design the framework, which establishes the framework's design decisions in its author's own words. Apply the framework takes the owner's words through Communicate intent, which turns them into an intent specification that those who carry out the intent can act on as the owner would. It places that specification, and what is built toward it, in the structure that Ensure structure keeps, where everything built serves a solution and the next priority is clear. Apply the framework gives each solution an authoritative metric through Optimize intent, which determines the best implementation of each and so scales the value of every contribution. Apply the framework connects every dependent through Operate ESOI, which serves the selected implementation to everyone who depends on its solution, so each improvement reaches them without their doing anything. Because the next priority and the measure of better are both specified, an owner sees the whole keep progressing with little of their input.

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
    s0 -->|"philosophy, assumptions, instruction"| s5
    s1 -->|"intent_specification"| s5
    s2 -->|"esoi_status, next_priority"| s5
    s3 -->|"best_implementations"| s5
    s4 -->|"outputs"| s5
```

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
philosophy, assumptions, instruction = design_framework(author_inputs, scope, author=author)
intent_specification = communicate_intent(owner_inputs, corrections, area_of_intention, owner=owner)
esoi_status, next_priority = ensure_structure(intent_specification, built_work, project=project, standards_version=standards_version)
best_implementations = optimize_intent(intent, intent_owner, switching_tier=switching_tier)
outputs = operate_esoi(solution_name, call_inputs, call_parameters, context, switching_tier=switching_tier, confirmation_tier=confirmation_tier)
next_step, intent = apply_framework(owner, current_focus, starting_point=starting_point)
next_focus = understand_next_focus(recipient, intent, current_focus, scope=scope)
chosen, arm = interpret_a_request(person, text, candidates, classifier=classifier, paid_ok=paid_ok)
dependents, review = review_the_impact_of_a_change(change, why, change=change, why=why)
material = import_existing_material(intent, source, intent=intent, source=source)
components, configuration = retrofit_an_existing_project(path, intent, path=path, intent=intent)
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
- **[Scaled value](../implementations/python/esoi/SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- **[Self-sustaining progress](../implementations/python/esoi/SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
- **[Leveraged structure](../implementations/python/esoi/SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.

## Solutions

### [Design the framework](../implementations/python/esoi/README.md) ([`design-framework`](../implementations/python/esoi/SPECS.md#design-framework))

**Purpose:** Establish what the design framework is.

**Approach:** Communicate the framework's design decisions through a coherent artwork of instruction that embodies its architect.

**Application question:** What can the framework learn from the author to achieve its purpose?

**Out of scope:** How the framework applies to a particular intent or project.

- **Problems:**
  - **[Intent lost in translation](../implementations/python/esoi/SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **Ideals:**
  - **[Understood intent](../implementations/python/esoi/SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Select implementations by context](../implementations/python/esoi/runtime/implementation_selection/README.md), [Distribute guidance](../implementations/python/esoi/structure/skill_distribution/README.md), [Apply philosophy](../implementations/python/esoi/standards/apply_philosophy/README.md), [Instruct as the author](../implementations/python/esoi/standards/instruct_as_author/README.md), [Interpret philosophy](../implementations/python/esoi/standards/interpret_philosophy/README.md), [Convey framework guidance](../implementations/python/esoi/standards/the_standard/README.md)
- **Used by:** [Apply the framework](../implementations/python/esoi/README.md)
- **Entry call:** `esoi.run("design-framework", '.')`
- **Selected implementation:** **[ESOI Standards](../implementations/python/esoi/standards/README.md):** The root philosophy, the assumptions that follow from it and the instruction of the framework, kept as the author's words, with the solutions that interpret the philosophy and apply it to decisions. Following the current state of ESOI principles, AI extrapolates as much as possible based on what the author provides and does so with the highest quality reasonably possible according to metrics. Framework guidance teaches the instruction to everyone who applies the framework.
- **Metric:** **[Measure intent fidelity](../implementations/python/esoi/SPECS.md#metric-for-design-the-framework):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the author. Specification: the root instruction, SKILL.md. Decisions: the decisions AI makes at moments and contexts where ESOI is applied, each rated by the author against what they would have decided.

### [Communicate intent](../implementations/python/esoi/README.md) ([`communicate-intent`](../implementations/python/esoi/SPECS.md#communicate-intent))

**Purpose:** Convey the intent owner's meaning to all who carry out the intent.

**Approach:** Leverage the framework's structure to optimize the writing of intents.

**Application question:** What do you intend?

**Out of scope:** Deciding what the intent should be.

- **Problems:**
  - **[Intent lost in translation](../implementations/python/esoi/SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Duplicate solution](../implementations/python/esoi/SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
  - **[Existing solution unused](../implementations/python/esoi/SPECS.md#prob-existing-solution-unused):** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
  - **[Solution misused](../implementations/python/esoi/SPECS.md#prob-solution-misused):** A solution is applied to a case it was not meant for.
- **Ideals:**
  - **[Understood intent](../implementations/python/esoi/SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
  - **[Leveraged structure](../implementations/python/esoi/SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Hold intent specifications](../implementations/python/esoi/structure/intent_registry/README.md), [Follow the specification template](../implementations/python/esoi/structure/intent_registry/template_sync/README.md), [Compare implementations by metric](../implementations/python/esoi/optimization/leaderboard/README.md), [Measure implementations on real cases](../implementations/python/esoi/optimization/measurement_harness/README.md), [Select implementations by context](../implementations/python/esoi/runtime/implementation_selection/README.md), [Apply a solution to an intent](../implementations/python/esoi/understanding/apply_solution/README.md), [Choose approaches by likelihood](../implementations/python/esoi/understanding/approach_choice/README.md), [Brainstorm specifications](../implementations/python/esoi/understanding/brainstorm_specifications/README.md), [Apply ESOI in AI behaviour](../implementations/python/esoi/understanding/esoi_for_ai/README.md), [Find an applicable solution](../implementations/python/esoi/understanding/find_applicable_solution/README.md), [Orient to where intents are specified](../implementations/python/esoi/understanding/local_application_index/README.md), [Display specifications readably](../implementations/python/esoi/understanding/readable_specs/README.md), [Sync remote copies](../implementations/python/esoi/understanding/remote_copy_sync/README.md), [Review intents with their results](../implementations/python/esoi/understanding/review_tracker/README.md), [Consider existing solutions](../implementations/python/esoi/understanding/solution_consideration/README.md), [Place a new solution](../implementations/python/esoi/understanding/solution_placement/README.md), [Identify relevant solutions](../implementations/python/esoi/understanding/solution_relevance/README.md), [Search specifications](../implementations/python/esoi/understanding/spec_search/README.md), [Correct specifications in place](../implementations/python/esoi/understanding/specification_correction/README.md), [Write specifications](../implementations/python/esoi/understanding/specification_writing/README.md), [Judge ESOI behaviour](../implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/README.md)
- **Used by:** [Apply the framework](../implementations/python/esoi/README.md)
- **Entry call:** `esoi.run("communicate-intent", '.')`
- **Selected implementation:** **[Pragmatic Understanding](../implementations/python/esoi/understanding/README.md):** An open-source library of documentation, specification templates and automation tools, applicable to any system and intent. The documentation explains ESOI's definitions, principles and steps in its author's words, and is distributed whole as instructions an AI loads before it works; whether an AI then acts by the principles is measured, by a judge whose agreement with the author is itself measured. Specification templates, kept in step with the author's words, give every field a prompt for the role it serves. Specifications are rated for precision, efficiency and clarity, displayed as pages that people read at a glance and correct in place, kept in step with copies held in other systems, and gathered with their latest results for review in one place. An intent owner's corrections are retained and learned from in later writing. Search brings a reader only the specifications relevant to the task at hand, names the solutions a matter concerns with what each has already learned, and orients whoever begins work to where each intent is specified.
- **Metric:** **[Measure intent fidelity](../implementations/python/esoi/SPECS.md#metric-for-communicate-intent-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure intent fidelity](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **Metric:** **[Check promises with scripts](../implementations/python/esoi/SPECS.md#metric-for-communicate-intent-solution-coherence):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Check promises with scripts](../implementations/python/esoi/optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every connection the solutions of an intent declare is stated in its solution coherence and its solution diagram, and no connection they do not declare is stated. Scripts: python3 -m esoi.structure.structure_check.coherence --gate, run over every intent, where repeated runs must agree. Ensures: Ensures a reader of an intent is told how its solutions truly connect, with every real connection stated and none invented. Limits: A connection exists for it only where a selected implementation declares that it uses another solution, so a flow that is real and undeclared is not seen. A paragraph can state every connection and still not read as one line of thought toward the vision statement; only a rating of that field on Specification quality sees that.

### [Ensure structure](../implementations/python/esoi/README.md) ([`ensure-structure`](../implementations/python/esoi/SPECS.md#ensure-structure))

**Purpose:** Provide every intent a stable foundation that evolves with it.

**Approach:** Establish solutions that distinguish structure and system recursively.

**Application question:** Where is your intent's work kept, and which version of the standards does it follow?

**Out of scope:** Choosing which implementation of a solution is best.

- **Problems:**
  - **[Short-lived work](../implementations/python/esoi/SPECS.md#prob-work-does-not-last):** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
  - **[Missing root structure](../implementations/python/esoi/SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[Unseen dependencies](../implementations/python/esoi/SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **Ideals:**
  - **[Lasting progress](../implementations/python/esoi/SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
  - **[Self-sustaining progress](../implementations/python/esoi/SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
  - **[Leveraged structure](../implementations/python/esoi/SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Display specifications readably](../implementations/python/esoi/understanding/readable_specs/README.md), [Correct specifications in place](../implementations/python/esoi/understanding/specification_correction/README.md), [Review intents with their results](../implementations/python/esoi/understanding/review_tracker/README.md), [Select implementations by context](../implementations/python/esoi/runtime/implementation_selection/README.md), [Compare implementations by metric](../implementations/python/esoi/optimization/leaderboard/README.md), [Hold intent specifications](../implementations/python/esoi/structure/intent_registry/README.md), [Evaluate a condition](../implementations/python/esoi/structure/intent_registry/README.md), [Adopt solutions defined elsewhere](../implementations/python/esoi/structure/library_adoption/README.md), [Map parts to purposes](../implementations/python/esoi/structure/ownership_map/README.md), [Distribute guidance](../implementations/python/esoi/structure/skill_distribution/README.md), [Weigh structure against its cost](../implementations/python/esoi/structure/structure_budget/README.md), [Check the structure rules](../implementations/python/esoi/structure/structure_check/README.md), [Assess how a structure divides work](../implementations/python/esoi/structure/structure_quality/README.md), [Label cases](../implementations/python/esoi/structure/intent_registry/label_cases/README.md), [Retire a specification](../implementations/python/esoi/structure/intent_registry/lifecycle/README.md), [Override a selection](../implementations/python/esoi/structure/intent_registry/lifecycle/README.md), [Record the latest interaction](../implementations/python/esoi/structure/intent_registry/record_the_latest_interaction/README.md), [Roll back a change](../implementations/python/esoi/structure/intent_registry/roll_back_a_change/README.md), [Derive facts from what is built](../implementations/python/esoi/structure/intent_registry/specify_from_code/README.md), [Follow the specification template](../implementations/python/esoi/structure/intent_registry/template_sync/README.md)
- **Used by:** [Apply the framework](../implementations/python/esoi/README.md)
- **Entry call:** `esoi.run("ensure-structure", '.')`
- **Selected implementation:** **[Structure Tools](../implementations/python/esoi/structure/README.md):** An open-source library of automation tools and documentation, applicable to any system and intent. It holds an intent's specifications as one network, with sub-intents arising as implementations of solutions. Each solution's specification is what stays stable for those who depend on it, its implementations are what may change, and its milestones give its priorities in order. It traces everything implemented to the solution it serves, verifies on each change that the network is whole and consistent against the structure's own rules, each stated with the risk it mitigates, and reports what falls short with the next action to take. It measures how well the structure divides its work and whether the structure is worth its cost, and lets an intent build on solutions defined under another intent instead of defining them again.
- **Metric:** **[Measure evolvability](../implementations/python/esoi/SPECS.md#metric-for-ensure-structure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure evolvability](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- **Metric:** **[Measure structure completeness](../implementations/python/esoi/SPECS.md#metric-for-ensure-structure-structure-completeness):** Ensures everything people can do through a structure has a named handler at every step, with nothing ambiguous or contradictory.
  - **Formula:** [(measure-structure-completeness, 1)]
  - **Measured by:**
    - **[Measure structure completeness](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-structure-completeness):** Ensures everything people can do through a structure has a named handler at every step, with nothing ambiguous or contradictory.
    - **[Measure by an agent trial](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-by-agent-trial):** Ensures a trial that an AI can carry out is handed to one, with a fixed result form that is validated.
    - **[Measure from a perspective](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-by-perspective):** Ensures everyone who applies a measuring solution is told from which perspective and by whom.

### [Optimize intent](../implementations/python/esoi/README.md) ([`optimize-intent`](../implementations/python/esoi/SPECS.md#optimize-intent))

**Purpose:** Scale the value of the intent owner's contributions.

**Approach:** Establish structure that optimizes a metric's representation of the intent owner and then optimizes the operation of the intent through the metric.

**Application question:** What intent do you want to make progress on, and who will own its progress?

**Out of scope:** The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

- **Problems:**
  - **[Best alternative unknown](../implementations/python/esoi/SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
  - **[Progress waits on people](../implementations/python/esoi/SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **Ideals:**
  - **[Optimized human value](../implementations/python/esoi/SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
  - **[Self-sustaining progress](../implementations/python/esoi/SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
- **Uses:** [Hold intent specifications](../implementations/python/esoi/structure/intent_registry/README.md), [Select implementations by context](../implementations/python/esoi/runtime/implementation_selection/README.md), [Search specifications](../implementations/python/esoi/understanding/spec_search/README.md), [Explore alternatives](../implementations/python/esoi/optimization/alternative_exploration/README.md), [Work toward the next milestone](../implementations/python/esoi/optimization/keep_metric_record/README.md), [Compare implementations by metric](../implementations/python/esoi/optimization/leaderboard/README.md), [Measure implementations on real cases](../implementations/python/esoi/optimization/measurement_harness/README.md), [Plan toward a milestone in periods](../implementations/python/esoi/optimization/plan_in_periods/README.md), [Promote the best implementation](../implementations/python/esoi/optimization/promote_the_winner/README.md), [Provide measuring solutions](../implementations/python/esoi/optimization/provide_measuring_solutions/README.md), [Run metrics when they can change a decision](../implementations/python/esoi/optimization/when_metrics_are_run/README.md), [Confirm against the parent metric](../implementations/python/esoi/optimization/leaderboard/parent_confirmation/README.md), [Test metrics with known-worse implementations](../implementations/python/esoi/optimization/measurement_harness/discriminating_cases/README.md), [Check answers against labels](../implementations/python/esoi/optimization/measurement_harness/labelled_answer_check/README.md), [Prefer outputs pairwise](../implementations/python/esoi/optimization/measurement_harness/pairwise_preference/README.md), [Replay real use](../implementations/python/esoi/optimization/measurement_harness/real_use_replay/README.md), [Check returned sets against references](../implementations/python/esoi/optimization/measurement_harness/reference_set_check/README.md), [Meter case resources](../implementations/python/esoi/optimization/measurement_harness/resource_metering/README.md), [Check promises with scripts](../implementations/python/esoi/optimization/measurement_harness/scripted_check/README.md), [Weigh metric parts](../implementations/python/esoi/optimization/measurement_harness/weighing/README.md), [Check result freshness](../implementations/python/esoi/optimization/when_metrics_are_run/know_what_a_result_measures/README.md), [Grade public evidence](../implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/README.md)
- **Used by:** [Apply the framework](../implementations/python/esoi/README.md)
- **Entry call:** `esoi.run("optimize-intent", '.')`
- **Selected implementation:** **[Pragmatic Optimization](../implementations/python/esoi/optimization/README.md):** An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked.
- **Metric:** **[Intent owner value efficiency](../implementations/python/esoi/SPECS.md#metric-for-optimize-intent):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Intent owner value efficiency](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.

### [Operate ESOI](../implementations/python/esoi/README.md) ([`operate-esoi`](../implementations/python/esoi/SPECS.md#operate-esoi))

**Purpose:** Deliver every improvement to all who depend on a solution.

**Approach:** Establish stable interfaces through which end users are served the best implementation for their context automatically.

**Out of scope:** Deciding which implementation is best.

- **Problems:**
  - **[Contributions stay local](../implementations/python/esoi/SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
  - **[Unseen dependencies](../implementations/python/esoi/SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **Ideals:**
  - **[Scaled value](../implementations/python/esoi/SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- **Uses:** [Hold intent specifications](../implementations/python/esoi/structure/intent_registry/README.md), [Measure implementations on real cases](../implementations/python/esoi/optimization/measurement_harness/README.md), [Compare implementations by metric](../implementations/python/esoi/optimization/leaderboard/README.md), [Assemble systems by interface](../implementations/python/esoi/runtime/assemble_by_name/README.md), [Verify dependent systems](../implementations/python/esoi/runtime/consumer_check/README.md), [Select implementations by context](../implementations/python/esoi/runtime/implementation_selection/README.md), [Reuse unchanged outputs](../implementations/python/esoi/runtime/reuse_outputs/README.md), [Run a solution flow](../implementations/python/esoi/runtime/run_a_solution_flow/README.md)
- **Used by:** [Apply the framework](../implementations/python/esoi/README.md)
- **Entry call:** `esoi.run("operate-esoi", 'structure-check')`
- **Selected implementation:** **[ESOI Runtime](../implementations/python/esoi/runtime/README.md):** An open-source library that a program uses while it runs, applicable to any software system and intent. Each use of a solution's interface is served the implementation selected as best, or the choice made for the context of that use. Whole systems are assembled from parts that state what they need as solutions' interfaces, in the order of those needs, and what each part requires of its environment is verified before anything runs. A system built on another's solutions verifies from its own side that it still depends on them soundly, and judges by its own metric each implementation they newly select.
- **Metric:** **[Measure contribution reach](../implementations/python/esoi/SPECS.md#metric-for-operate-esoi):** Ensures an improvement to a solution benefits all who depend on it, without them changing.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure contribution reach](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-contribution-reach):** Ensures an improvement to a solution benefits all who depend on it, without them changing.

### [Apply the framework](../implementations/python/esoi/README.md) ([`apply-framework`](../implementations/python/esoi/SPECS.md#apply-framework))

**Purpose:** Increase the value of the design framework.

**Approach:** Walk an intent owner through the most efficient path to sufficient specification such that every next effort leverages the past.

**Out of scope:** Specifying more than the owner's next step needs.

- **Problems:**
  - **[Missing root structure](../implementations/python/esoi/SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[Progress waits on people](../implementations/python/esoi/SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **Ideals:**
  - **[Rooted intention](../implementations/python/esoi/SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
  - **[Lasting progress](../implementations/python/esoi/SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Communicate intent](../implementations/python/esoi/README.md), [Design the framework](../implementations/python/esoi/README.md), [Ensure structure](../implementations/python/esoi/README.md), [Optimize intent](../implementations/python/esoi/README.md), [Operate ESOI](../implementations/python/esoi/README.md), [Distribute guidance](../implementations/python/esoi/structure/skill_distribution/README.md), [Start where the owner is](../implementations/python/esoi/ui/start_where_owner_is/README.md), [Specify an integrated self](../implementations/python/esoi/ui/start_where_owner_is/README.md), [Follow application steps](../implementations/python/esoi/ui/the_steps/README.md), [Define the intent](../implementations/python/esoi/ui/the_steps/define_the_intent/README.md), [Learn ESOI](../implementations/python/esoi/ui/the_steps/learn_esoi/README.md), [Judge context sufficiency](../implementations/python/esoi/ui/the_steps/learn_esoi/README.md), [Write the implementations](../implementations/python/esoi/ui/the_steps/write_the_implementations/README.md)
- **Entry call:** `esoi.run("apply-framework", '.')`
- **Selected implementation:** **[ESOI User Interface](../implementations/python/esoi/ui/README.md):** The intent is specified from its owner's own words through the framework's guidance and specification templates, each part first in its simplest form, and the open-source ESOI library then carries out what can be automated in each part. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. Quest and AHOHS integrate ESOI as solutions in this sub-intent. Life Design and Quest creation are the interfaces to the starting point: Life Design is recommended first, after which Quest creation starts each new intention underneath the top intention it serves.
- **Metric:** **[Measure application effort](../implementations/python/esoi/SPECS.md#metric-for-apply-the-framework):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure application effort](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### [Understand next focus](../implementations/python/esoi/README.md) ([`understand-next-focus`](../implementations/python/esoi/SPECS.md#understand-next-focus))

**Purpose:** Direct present attention where it's most useful.

**Approach:** Take the recipient and the intent, find the next milestone of the intent's solutions and the first measurement toward it that this recipient can make, and return it as a solution interface to apply; choose by ESOI's ideals and metric, not by guess.

**Out of scope:** Doing the focus (the recipient does it, through the solution returned); the entry for a person with no intent (start-where-owner-is).

- **Problems:**
  - **[Progress waits on people](../implementations/python/esoi/SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
  - **[Missing root structure](../implementations/python/esoi/SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Lasting progress](../implementations/python/esoi/SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
  - **[Rooted intention](../implementations/python/esoi/SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Entry call:** No entry declared
- **Selected implementation:** **[esoi next](../implementations/python/esoi/SPECS.md#understand-next-focusesoi-next):** The command line `esoi next [solution / intent / milestone id]` is the interface: it finds the subject, its first milestone not met, and the first measurement toward it, and prints it, with --json for an AI. No code changes for this specification.
- **Metric:** **[Measure intent fidelity](../implementations/python/esoi/SPECS.md#metric-for-understand-next-focus):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

### [Interpret a request](../implementations/python/esoi/README.md) ([`interpret-a-request`](../implementations/python/esoi/SPECS.md#interpret-a-request))

**Purpose:** Take a request in the person's own words to the act or solution it means, without ESOI reading the words.

**Approach:** Give the text and the candidates to the caller's classifier, accept only an answer that names a candidate, and otherwise ask one question whose choices are exact commands.

**Application question:** Which of these do you mean?

**Out of scope:** Understanding the words (the classifier's), and doing what the request asks (the chosen act's).

- **Problems:**
  - **[Progress waits on people](../implementations/python/esoi/SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **Ideals:**
  - **[Rooted intention](../implementations/python/esoi/SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Entry call:** No entry declared
- **Selected implementation:** **[One question with the candidates as commands](../implementations/python/esoi/SPECS.md#interpret-a-requestquestion-with-commands):** `esoi interpret --person KEY TEXT` builds the candidates from the person's open acts and `esoi focus`, calls the classifier named by ESOI_CLASSIFIER when there is one and it is allowed, and otherwise prints the question and a numbered list of exact commands.
- **Metric:** **[Measure the share of tries that turned out right](../implementations/python/esoi/SPECS.md#metric-for-interpret-a-request):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Review the impact of a change](../implementations/python/esoi/README.md) ([`review-the-impact-of-a-change`](../implementations/python/esoi/SPECS.md#review-the-impact-of-a-change))

**Purpose:** Make sure what depends on a specification is looked at when it changes.

**Approach:** Walk the links from the changed specification to what depends on it, nearest first, record a review on each dependent solution and intent with why, and close each with what was decided.

**Application question:** Which specification changed, and why?

**Out of scope:** Deciding what to change in a dependent, and the change itself.

- **Problems:**
  - **[Unseen dependencies](../implementations/python/esoi/SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **Ideals:**
  - **[Lasting progress](../implementations/python/esoi/SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Entry call:** No entry declared
- **Selected implementation:** **[Link walk with recorded reviews](../implementations/python/esoi/SPECS.md#review-the-impact-of-a-changelink-walk):** `esoi affects ID [--why TEXT --apply]` follows the link columns outward to four steps, `esoi reviewed ID --of CHANGED --why TEXT --apply` closes a review, and `esoi next` returns the open review as an act.
- **Metric:** **[Measure the share of tries that turned out right](../implementations/python/esoi/SPECS.md#metric-for-review-the-impact-of-a-change):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

### [Import existing material](../implementations/python/esoi/README.md) ([`import-existing-material`](../implementations/python/esoi/SPECS.md#import-existing-material))

**Purpose:** Bring what already exists into an intent as material to specify from, without writing specifications for the owner.

**Approach:** Split the document at blank lines, keep each paragraph as knowledge on the intent with its source, and write no specification.

**Application question:** Which document, for which intent?

**Out of scope:** Proposing problems, ideals or solutions from the material (a model or the owner), and importing code (retrofit).

- **Problems:**
  - **[Missing root structure](../implementations/python/esoi/SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Rooted intention](../implementations/python/esoi/SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Entry call:** No entry declared
- **Selected implementation:** **[Paragraphs as knowledge](../implementations/python/esoi/SPECS.md#import-existing-materialparagraphs-as-knowledge):** `esoi import INTENT --from FILE [--apply]` is a dry run first and shows the paragraphs and the digest; `esoi next INTENT` then shows the material.
- **Metric:** **[Measure application effort](../implementations/python/esoi/SPECS.md#metric-for-import-existing-material):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### [Retrofit an existing project](../implementations/python/esoi/README.md) ([`retrofit-an-existing-project`](../implementations/python/esoi/SPECS.md#retrofit-an-existing-project))

**Purpose:** Give a project that is already built the minimum structure to start applying ESOI, without guessing what its parts are for.

**Approach:** Write only what is missing: a clean configuration, an empty intent file and one component per top-level folder with its path and no role, and say what the owner and a model must supply.

**Application question:** Which project, already built?

**Out of scope:** In-depth retrofit: what the code is for and which solution each part serves.

- **Problems:**
  - **[Missing root structure](../implementations/python/esoi/SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
- **Ideals:**
  - **[Rooted intention](../implementations/python/esoi/SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Entry call:** No entry declared
- **Selected implementation:** **[One component per folder](../implementations/python/esoi/SPECS.md#retrofit-an-existing-projectone-component-per-folder):** `esoi retrofit PATH [--intent ID] [--apply]` is a dry run first and lists the components it would write; the next steps are `esoi intent add` and the owner's roles.
- **Metric:** **[Measure application effort](../implementations/python/esoi/SPECS.md#metric-for-retrofit-an-existing-project):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](../implementations/python/esoi/optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper.

- **[Pragmatic Optimization](../implementations/python/esoi/optimization/README.md)** (sub-intent): The best known implementation of every solution is selected automatically by a metric, and the best metric is selected according to root philosophy.
- **[ESOI Runtime](../implementations/python/esoi/runtime/README.md)** (sub-intent): Systems running ESOI leverage the evolving best across all areas without additional effort.
- **[ESOI Standards](../implementations/python/esoi/standards/README.md)** (sub-intent): ESOI's instructions are sufficient for AI to embody the ESOI philosophy at every moment and context.
- **[Structure Tools](../implementations/python/esoi/structure/README.md)** (sub-intent): ESOI projects automatically benefit from ESOI standards.
- **[ESOI User Interface](../implementations/python/esoi/ui/README.md)** (sub-intent): The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.
- **[Pragmatic Understanding](../implementations/python/esoi/understanding/README.md)** (sub-intent): An intent specification provides a full picture of the intent from every angle necessary to delegate its fulfilment.
- **[Understand next focus](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Direct present attention where it's most useful.
- **[Interpret a request](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Take a request in the person's own words to the act or solution it means, without ESOI reading the words.
- **[Review the impact of a change](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Make sure what depends on a specification is looked at when it changes.
- **[Import existing material](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Bring what already exists into an intent as material to specify from, without writing specifications for the owner.
- **[Retrofit an existing project](../implementations/python/esoi/README.md)** (solution with implementations and parts below it): Give a project that is already built the minimum structure to start applying ESOI, without guessing what its parts are for.

## Specification files

- Specifications beside the code: [implementations/python/esoi](../implementations/python/esoi/README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv)
- This intent's solutions, problems and ideals are kept in the folders beside the code listed above; `esoi specs where ID` names the file of any specification
- Diagram page: [diagram.md](diagram.md)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
