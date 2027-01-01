# esoi

Breadcrumb: [Top](../../../esoi/README.md) > esoi

Part of [Evolvable Structure that Optimizes Intent (ESOI)](../../../esoi/README.md)

## [Design the framework](README.md) ([`design-framework`](SPECS.md#design-framework))

**Purpose:** Establish what the design framework is.

**Approach:** Communicate the framework's design decisions through a coherent artwork of instruction that embodies its architect.

**Application question:** What can the framework learn from the author to achieve its purpose?

**Out of scope:** How the framework applies to a particular intent or project.

- **Problems:**
  - **[Intent lost in translation](SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **Ideals:**
  - **[Understood intent](SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Select implementations by context](runtime/implementation_selection/README.md), [Distribute guidance](structure/skill_distribution/README.md), [Evolve a philosophy](structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy), [Apply philosophy](standards/apply_philosophy/README.md), [Instruct as the author](standards/instruct_as_author/README.md), [Interpret philosophy](standards/interpret_philosophy/README.md), [Convey framework guidance](standards/the_standard/README.md)
- **Used by:** [Apply the framework](README.md)
- **Entry call:** `esoi.run("design-framework", '.')`
- **Selected implementation:** **[ESOI Standards](standards/README.md):** The root philosophy, the assumptions that follow from it and the instruction of the framework, kept as the author's words, with the solutions that interpret the philosophy and apply it to decisions. Following the current state of ESOI principles, AI extrapolates as much as possible based on what the author provides and does so with the highest quality reasonably possible according to metrics. Framework guidance teaches the instruction to everyone who applies the framework.
- **Declared, but not returned by the entry call yet:** `philosophy`, `assumptions`, `instruction`. The call returns a report on the parts of the solution
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-design-the-framework):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the author. Specification: the root instruction, SKILL.md. Decisions: the decisions AI makes at moments and contexts where ESOI is applied, each rated by the author against what they would have decided.
- Implemented by: [`implementations/python/esoi/standards/flow.py`](standards/flow.py), [`implementations/python/esoi/standards/interface.py`](standards/interface.py)

### Top implementations of Design the framework

| Implementation | Result | In use |
|---|---|---|
| ESOI Standards (`standards`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent fidelity](SPECS.md#metric-for-design-the-framework)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Communicate intent](README.md) ([`communicate-intent`](SPECS.md#communicate-intent))

**Purpose:** Convey the intent owner's meaning to all who carry out the intent.

**Approach:** Leverage the framework's structure to optimize the writing of intents.

**Application question:** What do you intend?

**Out of scope:** Deciding what the intent should be.

- **Problems:**
  - **[Intent lost in translation](SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Duplicate solution](SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
  - **[Existing solution unused](SPECS.md#prob-existing-solution-unused):** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
  - **[Solution misused](SPECS.md#prob-solution-misused):** A solution is applied to a case it was not meant for.
- **Ideals:**
  - **[Understood intent](SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
  - **[Leveraged structure](SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Hold intent specifications](structure/intent_registry/README.md), [Follow the specification template](structure/intent_registry/template_sync/README.md), [Compare implementations by metric](optimization/leaderboard/README.md), [Measure implementations on real cases](optimization/measurement_harness/README.md), [Select implementations by context](runtime/implementation_selection/README.md), [Evolve documentation](structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-documentation), [Apply a solution to an intent](understanding/apply_solution/README.md), [Choose approaches by likelihood](understanding/approach_choice/README.md), [Brainstorm specifications](understanding/brainstorm_specifications/README.md), [Apply ESOI in AI behaviour](understanding/esoi_for_ai/README.md), [Find an applicable solution](understanding/find_applicable_solution/README.md), [Orient to where intents are specified](understanding/local_application_index/README.md), [Ground problems in context](understanding/problem_context/README.md), [Display specifications readably](understanding/readable_specs/README.md), [Sync remote copies](understanding/remote_copy_sync/README.md), [Review intents with their results](understanding/review_tracker/README.md), [Find the risk tags](understanding/risk_tags/README.md), [Apply the risk tags](understanding/risk_tags/README.md), [Consider existing solutions](understanding/solution_consideration/README.md), [Place a new solution](understanding/solution_placement/README.md), [Identify relevant solutions](understanding/solution_relevance/README.md), [Search specifications](understanding/spec_search/README.md), [Correct specifications in place](understanding/specification_correction/README.md), [Write specifications](understanding/specification_writing/README.md), [Judge ESOI behaviour](understanding/esoi_for_ai/esoi_behaviour_judge/README.md)
- **Used by:** [Apply the framework](README.md)
- **Entry call:** `esoi.run("communicate-intent", '.')`
- **Selected implementation:** **[Pragmatic Understanding](understanding/README.md):** An open-source library of documentation, specification templates and automation tools, applicable to any system and intent. The documentation explains ESOI's definitions, principles and steps in its author's words, and is distributed whole as instructions an AI loads before it works; whether an AI then acts by the principles is measured, by a judge whose agreement with the author is itself measured. Specification templates, kept in step with the author's words, give every field a prompt for the role it serves. Specifications are rated for precision, efficiency and clarity, displayed as pages that people read at a glance and correct in place, kept in step with copies held in other systems, and gathered with their latest results for review in one place. An intent owner's corrections are retained and learned from in later writing. Search brings a reader only the specifications relevant to the task at hand, names the solutions a matter concerns with what each has already learned, and orients whoever begins work to where each intent is specified.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-communicate-intent-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-communicate-intent-solution-coherence):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every connection the solutions of an intent declare is stated in its solution coherence and its solution diagram, and no connection they do not declare is stated. Scripts: python3 -m esoi.structure.structure_check.coherence --gate, run over every intent, where repeated runs must agree. Ensures: Ensures a reader of an intent is told how its solutions truly connect, with every real connection stated and none invented. Limits: A connection exists for it only where a selected implementation declares that it uses another solution, so a flow that is real and undeclared is not seen. A paragraph can state every connection and still not read as one line of thought toward the vision statement; only a rating of that field on Specification quality sees that.
- Implemented by: [`implementations/python/esoi/understanding/flow.py`](understanding/flow.py), [`implementations/python/esoi/understanding/interface.py`](understanding/interface.py)

### Top implementations of Communicate intent

| Implementation | Result | In use |
|---|---|---|
| Pragmatic Understanding (`understanding`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent fidelity](SPECS.md#metric-for-communicate-intent-intent-fidelity)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Ensure structure](README.md) ([`ensure-structure`](SPECS.md#ensure-structure))

**Purpose:** Provide every intent a stable foundation that evolves with it.

**Approach:** Establish solutions that distinguish structure and system recursively.

**Application question:** Where is your intent's work kept, and which version of the standards does it follow?

**Out of scope:** Choosing which implementation of a solution is best.

- **Problems:**
  - **[Short-lived work](SPECS.md#prob-work-does-not-last):** What is built to finish the task at hand serves only that task: when the purpose changes it is rebuilt or stands in the way, so effort does not accumulate into progress over time.
  - **[Missing root structure](SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[Unseen dependencies](SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **Ideals:**
  - **[Lasting progress](SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
  - **[Self-sustaining progress](SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
  - **[Leveraged structure](SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Display specifications readably](understanding/readable_specs/README.md), [Correct specifications in place](understanding/specification_correction/README.md), [Review intents with their results](understanding/review_tracker/README.md), [Select implementations by context](runtime/implementation_selection/README.md), [Compare implementations by metric](optimization/leaderboard/README.md), [Evolve Python code](structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code), [Hold intent specifications](structure/intent_registry/README.md), [Evaluate a condition](structure/intent_registry/README.md), [Adopt solutions defined elsewhere](structure/library_adoption/README.md), [Map parts to purposes](structure/ownership_map/README.md), [Provide evolvable approaches](structure/provide_evolvable_approaches/README.md), [Reach an intended state](structure/reach_an_intended_state/README.md), [Distribute guidance](structure/skill_distribution/README.md), [Weigh structure against its cost](structure/structure_budget/README.md), [Check the structure rules](structure/structure_check/README.md), [Assess how a structure divides work](structure/structure_quality/README.md), [Import existing material](structure/intent_registry/import_existing_material/README.md), [Retrofit an existing project](structure/intent_registry/import_existing_material/README.md), [Interpret a request](structure/intent_registry/interpret_a_request/README.md), [Label cases](structure/intent_registry/label_cases/README.md), [Retire a specification](structure/intent_registry/lifecycle/README.md), [Override a selection](structure/intent_registry/lifecycle/README.md), [Record the latest interaction](structure/intent_registry/record_the_latest_interaction/README.md), [Review the impact of a change](structure/intent_registry/review_the_impact_of_a_change/README.md), [Roll back a change](structure/intent_registry/roll_back_a_change/README.md), [Derive facts from what is built](structure/intent_registry/specify_from_code/README.md), [Follow the specification template](structure/intent_registry/template_sync/README.md)
- **Used by:** [Apply the framework](README.md)
- **Entry call:** `esoi.run("ensure-structure", '.')`
- **Selected implementation:** **[Structure Tools](structure/README.md):** An open-source library of automation tools and documentation, applicable to any system and intent. It holds an intent's specifications as one network, with sub-intents arising as implementations of solutions. Each solution's specification is what stays stable for those who depend on it, its implementations are what may change, and its milestones give its priorities in order. It traces everything implemented to the solution it serves, verifies on each change that the network is whole and consistent against the structure's own rules, each stated with the risk it mitigates, and reports what falls short with the next action to take. It measures how well the structure divides its work and whether the structure is worth its cost, and lets an intent build on solutions defined under another intent instead of defining them again.
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-ensure-structure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- **Metric:** **[Measure by an agent trial](SPECS.md#metric-for-ensure-structure-structure-completeness):** Ensures a trial that an AI can carry out is handed to one, with a fixed result form that is validated.
  - **Formula:** [(measure-by-agent-trial, 1)]
  - **Measured by:**
    - **[Measure by an agent trial](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-by-agent-trial):** Ensures a trial that an AI can carry out is handed to one, with a fixed result form that is validated.
      - **Parameters:** Trial: one held-out scenario, walked step by step with the real next command and nothing but the specifications. Result form: a verdict for the scenario, and for a failure the step, the document section, the missing handler and a suggested fix. Pass rule: every step has a named handler, and nothing is ambiguous or contradictory. Perspective: blind-walker. Holder: ai.
- Implemented by: [`implementations/python/esoi/structure/flow.py`](structure/flow.py), [`implementations/python/esoi/structure/interface.py`](structure/interface.py), [`implementations/python/evaluation/components/structure_completeness/__init__.py`](../evaluation/components/structure_completeness/__init__.py), [`implementations/python/evaluation/components/structure_completeness/broken/__init__.py`](../evaluation/components/structure_completeness/broken/__init__.py), [`implementations/python/evaluation/components/structure_completeness/broken/rubber_stamp.py`](../evaluation/components/structure_completeness/broken/rubber_stamp.py), [`implementations/python/evaluation/components/structure_completeness/cases.csv`](../evaluation/components/structure_completeness/cases.csv), [`implementations/python/evaluation/components/structure_completeness/fixtures.py`](../evaluation/components/structure_completeness/fixtures.py), [`implementations/python/evaluation/components/structure_completeness/impls/__init__.py`](../evaluation/components/structure_completeness/impls/__init__.py) and 31 more

### Top implementations of Ensure structure

| Implementation | Result | In use |
|---|---|---|
| Structure Tools (`structure`) | not measured | selected |
| Blind agent walk of the scenarios (`blind_agent_walk`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-ensure-structure-evolvability)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Optimize intent](README.md) ([`optimize-intent`](SPECS.md#optimize-intent))

**Purpose:** Scale the value of the intent owner's contributions.

**Approach:** Establish structure that optimizes a metric's representation of the intent owner and then optimizes the operation of the intent through the metric.

**Application question:** How well proven must something better be before it replaces what you use now?

**Out of scope:** The instance of the metric and implementation itself; this solution is structure and adaptable standard. It's also not the actor who makes improvements the metrics inform, but it does give them direction and awareness of when to work.

- **Problems:**
  - **[Best alternative unknown](SPECS.md#prob-best-alternative-unknown):** There may be a better way to achieve an intention, which is not considered or effectively compared with alternatives.
  - **[Progress waits on people](SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **Ideals:**
  - **[Optimized human value](SPECS.md#ideal-review-by-metric):** An intent owner's most practical value may be at any part of a structure, to optimize a system's intended outcomes. An optimized structure makes it more likely for the greatest value opportunities to be at the root metric.
  - **[Self-sustaining progress](SPECS.md#ideal-self-evolving-structure):** Where it is clear how to improve and what the next highest priority improvement is, progress continues without further instruction.
- **Uses:** [Hold intent specifications](structure/intent_registry/README.md), [Select implementations by context](runtime/implementation_selection/README.md), [Search specifications](understanding/spec_search/README.md), [Evolve a way of working](structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working), [Explore alternatives](optimization/alternative_exploration/README.md), [Work toward the next milestone](optimization/keep_metric_record/README.md), [Understand next focus](optimization/keep_metric_record/README.md), [Know which scope applies now](optimization/keep_metric_record/README.md), [Compare implementations by metric](optimization/leaderboard/README.md), [Measure implementations on real cases](optimization/measurement_harness/README.md), [Plan toward a milestone in periods](optimization/plan_in_periods/README.md), [Choose the highest leverage step](optimization/plan_in_periods/README.md), [Keep next dates true](optimization/plan_in_periods/README.md), [Settle what is next in a period](optimization/plan_in_periods/README.md), [Promote the best implementation](optimization/promote_the_winner/README.md), [Provide measuring solutions](optimization/provide_measuring_solutions/README.md), [Run metrics when they can change a decision](optimization/when_metrics_are_run/README.md), [Run a tier before the one below has passed](optimization/when_metrics_are_run/README.md), [Run an arm that cannot do better than one already kept](optimization/when_metrics_are_run/README.md), [Run although a public result exists](optimization/when_metrics_are_run/README.md), [Run the whole set while failed cases are unsolved](optimization/when_metrics_are_run/README.md), [Pay to repeat cases already settled](optimization/when_metrics_are_run/README.md), [Confirm against the parent metric](optimization/leaderboard/parent_confirmation/README.md), [Test metrics with known-worse implementations](optimization/measurement_harness/discriminating_cases/README.md), [Check answers against labels](optimization/measurement_harness/labelled_answer_check/README.md), [Prefer outputs pairwise](optimization/measurement_harness/pairwise_preference/README.md), [Replay real use](optimization/measurement_harness/real_use_replay/README.md), [Check returned sets against references](optimization/measurement_harness/reference_set_check/README.md), [Meter case resources](optimization/measurement_harness/resource_metering/README.md), [Check promises with scripts](optimization/measurement_harness/scripted_check/README.md), [Weigh metric parts](optimization/measurement_harness/weighing/README.md), [Check result freshness](optimization/when_metrics_are_run/know_what_a_result_measures/README.md), [Grade public evidence](optimization/when_metrics_are_run/public_evidence/README.md)
- **Used by:** [Apply the framework](README.md)
- **Entry call:** `esoi.run("optimize-intent", '.')`
- **Selected implementation:** **[Pragmatic Optimization](optimization/README.md):** An open-source library of automation tools and documentation, applicable to any system and intent. For each solution it keeps one authoritative metric, runs the metric's cascading tiers from least to most costly, and automatically selects the implementation with the best value, so all who depend on the solution benefit by default. Metrics are themselves solutions in their own intent hierarchy, reused through parameters and improved to better represent the intent owner. Exploration draws on systematic diversity of consideration and perspective and is weighed against the intention at hand, with immediate improvement placed before further measurement. ESOI specifications are displayed for people, and their corrections are tracked.
- **Metric:** **[Measure intent owner value efficiency](SPECS.md#metric-for-optimize-intent):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
  - **Formula:** [(measure-intent-owner-value-efficiency, 1)]
  - **Measured by:**
    - **[Measure intent owner value efficiency](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
- Implemented by: [`implementations/python/esoi/optimization/flow.py`](optimization/flow.py), [`implementations/python/esoi/optimization/interface.py`](optimization/interface.py)

### Top implementations of Optimize intent

| Implementation | Result | In use |
|---|---|---|
| Pragmatic Optimization (`optimization`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent owner value efficiency](SPECS.md#metric-for-optimize-intent)**. Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Operate ESOI](README.md) ([`operate-esoi`](SPECS.md#operate-esoi))

**Purpose:** Deliver every improvement to all who depend on a solution.

**Approach:** Establish stable interfaces through which end users are served the best implementation for their context automatically.

**Out of scope:** Deciding which implementation is best.

- **Problems:**
  - **[Contributions stay local](SPECS.md#prob-switching-means-editing-code):** An improvement to a solution benefits only those who notice it and change what they do, so most who depend on the solution go without it.
  - **[Unseen dependencies](SPECS.md#prob-dependents-unaware-of-change):** Something changes, and the solutions that need to change their definition or implementation as a result are not known.
- **Ideals:**
  - **[Scaled value](SPECS.md#ideal-effortless-substitution):** The value of a contribution is the sum of all that benefits from it. A contribution made once, where many depend on it, can benefit them all.
- **Uses:** [Hold intent specifications](structure/intent_registry/README.md), [Measure implementations on real cases](optimization/measurement_harness/README.md), [Compare implementations by metric](optimization/leaderboard/README.md), [Evolve Python code](structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code), [Assemble systems by interface](runtime/assemble_by_name/README.md), [Verify dependent systems](runtime/consumer_check/README.md), [Select implementations by context](runtime/implementation_selection/README.md), [Reuse unchanged outputs](runtime/reuse_outputs/README.md), [Run a solution flow](runtime/run_a_solution_flow/README.md)
- **Used by:** [Apply the framework](README.md)
- **Entry call:** `esoi.run("operate-esoi", 'structure-check')`
- **Selected implementation:** **[ESOI Runtime](runtime/README.md):** An open-source library that a program uses while it runs, applicable to any software system and intent. Each use of a solution's interface is served the implementation selected as best, or the choice made for the context of that use. Whole systems are assembled from parts that state what they need as solutions' interfaces, in the order of those needs, and what each part requires of its environment is verified before anything runs. A system built on another's solutions verifies from its own side that it still depends on them soundly, and judges by its own metric each implementation they newly select.
- **Declared, but not returned by the entry call yet:** `outputs`. The call returns a report on the parts of the solution
- **Metric:** **[Measure contribution reach](SPECS.md#metric-for-operate-esoi):** Ensures an improvement to a solution benefits all who depend on it, without them changing.
  - **Formula:** [(measure-contribution-reach, 1)]
  - **Measured by:**
    - **[Measure contribution reach](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-contribution-reach):** Ensures an improvement to a solution benefits all who depend on it, without them changing.
- Implemented by: [`implementations/python/esoi/runtime/flow.py`](runtime/flow.py), [`implementations/python/esoi/runtime/interface.py`](runtime/interface.py)

### Top implementations of Operate ESOI

| Implementation | Result | In use |
|---|---|---|
| ESOI Runtime (`runtime`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure contribution reach](SPECS.md#metric-for-operate-esoi)**. Ensures an improvement to a solution benefits all who depend on it, without them changing.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Apply the framework](README.md) ([`apply-framework`](SPECS.md#apply-framework))

**Purpose:** Increase the value of the design framework.

**Approach:** Walk an intent owner through the most efficient path to sufficient specification such that every next effort leverages the past.

**Out of scope:** Specifying more than the owner's next step needs.

- **Problems:**
  - **[Missing root structure](SPECS.md#prob-structure-reinvented):** An intention is pursued with no root structure beneath it, so what its owner means, what already exists and has been built toward it, which way of achieving it is best, who depends on each contribution and what must wait for a person are known only as far as someone's attention holds them.
  - **[Progress waits on people](SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **Ideals:**
  - **[Rooted intention](SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
  - **[Lasting progress](SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Communicate intent](README.md), [Design the framework](README.md), [Ensure structure](README.md), [Optimize intent](README.md), [Operate ESOI](README.md), [Distribute guidance](structure/skill_distribution/README.md), [Evolve a way of working](structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working), [Share a session](ui/share_a_session/README.md), [Start where the owner is](ui/start_where_owner_is/README.md), [Specify an integrated self](ui/start_where_owner_is/README.md), [Follow application steps](ui/the_steps/README.md), [Define the intent](ui/the_steps/define_the_intent/README.md), [Learn ESOI](ui/the_steps/learn_esoi/README.md), [Judge context sufficiency](ui/the_steps/learn_esoi/README.md), [Write the implementations](ui/the_steps/write_the_implementations/README.md)
- **Entry call:** `esoi.run("apply-framework", '.')`
- **Selected implementation:** **[ESOI User Interface](ui/README.md):** The intent is specified from its owner's own words through the framework's guidance and specification templates, each part first in its simplest form, and the open-source ESOI library then carries out what can be automated in each part. It displays and searches specifications, verifies that they stay connected to each other and to what is built, runs metrics by their cascading tiers, selects the best implementation, and serves that selection wherever the solution is used. Products that integrate ESOI are solutions in this sub-intent. Life Design and the creation of a new intention are the interfaces to the starting point: Life Design is recommended first, after which each new intention starts underneath the top intention it serves.
- **Metric:** **[Measure application effort](SPECS.md#metric-for-apply-the-framework):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
  - **Formula:** [(measure-adoption-effort, 1)]
  - **Measured by:**
    - **[Measure application effort](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **Metric:** **[Measure the share of tries that turned out right](optimization/keep_metric_record/SPECS.md#metric-for-understand-next-focus):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the person rates what is proposed 0.75 or more (I knew, or I had not seen it) against the best other thing they could do now. Perspective: the intent owner. Holder: ai, then human.
- Implemented by: [`implementations/python/esoi/esoi_selection.json`](esoi_selection.json), [`implementations/python/esoi/optimization/__init__.py`](optimization/__init__.py), [`implementations/python/esoi/optimization/keep_metric_record/__init__.py`](optimization/keep_metric_record/__init__.py), [`implementations/python/esoi/optimization/leaderboard/__init__.py`](optimization/leaderboard/__init__.py), [`implementations/python/esoi/optimization/leaderboard/parent_confirmation/__init__.py`](optimization/leaderboard/parent_confirmation/__init__.py), [`implementations/python/esoi/optimization/leaderboard/second_reading/__init__.py`](optimization/leaderboard/second_reading/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/__init__.py`](optimization/measurement_harness/__init__.py), [`implementations/python/esoi/optimization/measurement_harness/discriminating_cases/__init__.py`](optimization/measurement_harness/discriminating_cases/__init__.py) and 113 more

### Top implementations of Apply the framework

| Implementation | Result | In use |
|---|---|---|
| ESOI User Interface (`ui`) | not measured | selected |
| Documentation Applied by Hand (`documents-only`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure application effort](SPECS.md#metric-for-apply-the-framework)**. Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Pragmatic Optimization](optimization/README.md)** (sub-intent): The best known implementation of every solution is selected automatically by a metric, and the best metric is selected according to root philosophy.
- **[ESOI Runtime](runtime/README.md)** (sub-intent): Systems running ESOI leverage the evolving best across all areas without additional effort.
- **[ESOI Standards](standards/README.md)** (sub-intent): ESOI's instructions are sufficient for AI to embody the ESOI philosophy at every moment and context.
- **[Structure Tools](structure/README.md)** (sub-intent): ESOI projects automatically benefit from ESOI standards.
- **[ESOI User Interface](ui/README.md)** (sub-intent): The experience of intent owners is optimized through a wealth of solutions that are automatically fit to their present moment.
- **[Pragmatic Understanding](understanding/README.md)** (sub-intent): An intent specification provides a full picture of the intent from every angle necessary to delegate its fulfilment.
- **[Explore alternatives](optimization/alternative_exploration/README.md)** (solution with implementations): Widen the alternatives compared for a solution beyond what its contributors already know.
- **[Work toward the next milestone](optimization/keep_metric_record/README.md)** (solution with implementations): Direct each piece of work to its solution's next priority, and show what it changed.
- **[Understand next focus](optimization/keep_metric_record/README.md)** (solution with implementations): Direct present attention where it's most useful.
- **[Know which scope applies now](optimization/keep_metric_record/README.md)** (solution with implementations): Keep what is next fitting the time of day and week it is asked in.
- **[Compare implementations by metric](optimization/leaderboard/README.md)** (solution with implementations and parts below it): Determine the best implementation of each solution by its metric.
- **[Measure implementations on real cases](optimization/measurement_harness/README.md)** (solution with implementations and parts below it): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
- **[Plan toward a milestone in periods](optimization/plan_in_periods/README.md)** (solution with implementations): Show what to reach in each period, from now until a milestone is due.
- **[Choose the highest leverage step](optimization/plan_in_periods/README.md)** (solution with implementations): Keep what would change the most from being crowded out of a period by what merely presses.
- **[Keep next dates true](optimization/plan_in_periods/README.md)** (solution with implementations): Keep the order of what comes next right without asking a person to maintain it.
- **[Settle what is next in a period](optimization/plan_in_periods/README.md)** (solution with implementations): Let anyone look at any length of time and leave knowing what comes first in it.
- **[Promote the best implementation](optimization/promote_the_winner/README.md)** (solution with implementations): Make the best implementation of each solution its selection, for all who depend on it.
- **[Provide measuring solutions](optimization/provide_measuring_solutions/README.md)** (solution with implementations and parts below it): Give every metric a measuring solution to apply, found in one place apart from the solution it measures.
- **[Run metrics when they can change a decision](optimization/when_metrics_are_run/README.md)** (solution with implementations and parts below it): Spare the people who run metrics from paying for measurements that cannot change a decision, and from skipping the ones a decision needs.
- **[Run a tier before the one below has passed](optimization/when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Run an arm that cannot do better than one already kept](optimization/when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Run although a public result exists](optimization/when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Run the whole set while failed cases are unsolved](optimization/when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Pay to repeat cases already settled](optimization/when_metrics_are_run/README.md)** (solution with implementations and parts below it): Let the person or AI who is about to override see whether something else should be done instead.
- **[Assemble systems by interface](runtime/assemble_by_name/README.md)** (solution with implementations): Compose any system from parts that depend only on each other's interfaces.
- **[Verify dependent systems](runtime/consumer_check/README.md)** (solution with implementations): Show every system built on another's solutions whether its dependence on them is sound.
- **[Select implementations by context](runtime/implementation_selection/README.md)** (solution with implementations): Serve every use of a solution with the implementation decided as best for its context.
- **[Reuse unchanged outputs](runtime/reuse_outputs/README.md)** (solution with implementations): Spare callers the cost of recomputing outputs that would come out the same, such as derived assumptions.
- **[Run a solution flow](runtime/run_a_solution_flow/README.md)** (solution with implementations): Let what an intent's flow shows, does and records be one and the same, re-running only what changed.
- **[Apply philosophy](standards/apply_philosophy/README.md)** (solution with implementations): Give every decision in the framework a judgement traced to its philosophy.
- **[Instruct as the author](standards/instruct_as_author/README.md)** (solution with implementations): Give everyone who applies the framework the author's own direction, which no other instruction overrides.
- **[Interpret philosophy](standards/interpret_philosophy/README.md)** (solution with implementations): Let anyone judge as a philosophy would, without its holder.
- **[Convey framework guidance](standards/the_standard/README.md)** (solution with implementations): Enable anyone to apply ESOI without its author.
- **[Hold intent specifications](structure/intent_registry/README.md)** (solution with implementations and parts below it): Hold an intent's specifications as one source of truth for all who work on it.
- **[Evaluate a condition](structure/intent_registry/README.md)** (solution with implementations and parts below it): Let a flow, a cascade and a milestone state a condition once and get the same exact answer everywhere.
- **[Adopt solutions defined elsewhere](structure/library_adoption/README.md)** (solution with implementations): Let an intent build on solutions defined elsewhere while specifying only what is its own.
- **[Map parts to purposes](structure/ownership_map/README.md)** (solution with implementations): Give every part of what is built a known purpose.
- **[Provide evolvable approaches](structure/provide_evolvable_approaches/README.md)** (solution with implementations and parts below it): Give every solution an approach that lets its implementations change without effort or risk for those who depend on it.
- **[Reach an intended state](structure/reach_an_intended_state/README.md)** (solution with implementations and parts below it): Move something from the state it is in to the state its owner intends.
- **[Distribute guidance](structure/skill_distribution/README.md)** (solution with implementations): Deliver an author's current guidance, whole and safe, to all who would apply it.
- **[Weigh structure against its cost](structure/structure_budget/README.md)** (solution with implementations): Keep a structure worth more than it costs those who contribute to it.
- **[Check the structure rules](structure/structure_check/README.md)** (solution with implementations): Keep a structure true to its own rules as it changes.
- **[Assess how a structure divides work](structure/structure_quality/README.md)** (solution with implementations): Show those who shape a structure how well it divides its work, and where to improve it next.
- **[Share a session](ui/share_a_session/README.md)** (solution with implementations): Give an intent owner and the AI that acts for them one shared view of the work.
- **[Start where the owner is](ui/start_where_owner_is/README.md)** (solution with implementations): Give every intent owner the best entry into the framework for where they are now.
- **[Specify an integrated self](ui/start_where_owner_is/README.md)** (solution with implementations): Give a person one integrated self: a coherent set of top-level intents that what they want and must do all falls under.
- **[Follow application steps](ui/the_steps/README.md)** (solution with implementations and parts below it): Guide anyone applying ESOI to their next step.
- **[Apply a solution to an intent](understanding/apply_solution/README.md)** (solution with implementations): Let an intent use a solution that already exists, in its own terms, instead of writing a new one.
- **[Choose approaches by likelihood](understanding/approach_choice/README.md)** (solution with implementations): Choose which solutions an intent has by a stated, comparable likelihood instead of by impression.
- **[Brainstorm specifications](understanding/brainstorm_specifications/README.md)** (solution with implementations): Put in front of whoever decides a set of specifications every candidate worth considering, reused where one exists and new where none does, including those they had not named.
- **[Apply ESOI in AI behaviour](understanding/esoi_for_ai/README.md)** (solution with implementations and parts below it): Ensure AI acts by ESOI's principles in its own work.
- **[Find an applicable solution](understanding/find_applicable_solution/README.md)** (solution with implementations): Let anyone about to create a solution, or to implement a job, find the existing solution that could do it instead.
- **[Orient to where intents are specified](understanding/local_application_index/README.md)** (solution with implementations): Orient those who carry out intents to where each intent is specified.
- **[Ground problems in context](understanding/problem_context/README.md)** (solution with implementations): Direct an intent to the problems people meet, so the work that follows is spent where it is needed.
- **[Display specifications readably](understanding/readable_specs/README.md)** (solution with implementations): Display an intent specification for people to understand at a glance.
- **[Sync remote copies](understanding/remote_copy_sync/README.md)** (solution with implementations): Let people correct an intent specification in the system where they already work.
- **[Review intents with their results](understanding/review_tracker/README.md)** (solution with implementations): Bring the whole of an intent and its latest results before its owner for review.
- **[Find the risk tags](understanding/risk_tags/README.md)** (solution with implementations): Name every known risk that a solution or a change is exposed to, without its author having to think of it.
- **[Apply the risk tags](understanding/risk_tags/README.md)** (solution with implementations): Bring what is known about a risk to whoever works on a solution exposed to it, at the moment it matters.
- **[Consider existing solutions](understanding/solution_consideration/README.md)** (solution with implementations): Inform every judgement about a solution, and everyone who carries it out, with what that solution has already learned.
- **[Place a new solution](understanding/solution_placement/README.md)** (solution with implementations): Put each new solution in the intent that implements the solution it belongs beneath.
- **[Identify relevant solutions](understanding/solution_relevance/README.md)** (solution with implementations): Identify every solution a matter concerns.
- **[Search specifications](understanding/spec_search/README.md)** (solution with implementations): Bring each reader the specifications that bear on their task.
- **[Correct specifications in place](understanding/specification_correction/README.md)** (solution with implementations): Let an intent owner correct a specification at the moment and place they notice a fault.
- **[Write specifications](understanding/specification_writing/README.md)** (solution with implementations): Represent the intent owner's meaning exactly in every specification.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    accTitle: How the solutions of esoi connect
    accDescr: 6 solutions and 5 arrows. Each arrow runs from a solution to one that uses what it gives. The list below the diagram says the same in words.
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

The same in words:

- Design the framework gives philosophy, assumptions, instruction to Apply the framework
- Communicate intent gives intent specification to Apply the framework
- Ensure structure gives esoi status, next priority to Apply the framework
- Optimize intent gives best implementations to Apply the framework
- Operate ESOI gives outputs to Apply the framework

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Documentation Applied by Hand](SPECS.md#apply-frameworkdocuments-only)** | `apply-framework:documents-only` | The intent owner, or an AI on their behalf, establishes the framework by following its guidance and filling in its specification templates. Only Pragmatic understanding is used as built; the rest of the framework is kept by hand in the intent specification, which is the structure that what is built is placed under, the place where each comparison of alternatives is written down, and the statement of which implementation those who depend on a solution are to use. Specifications are kept wherever the intent already keeps its writing, and no tool is required. | [`apply_esoi.py`](ui/apply_esoi.py) |  | [Communicate intent](README.md) |
| **[Blind agent walk of the scenarios](SPECS.md#ensure-structureblind_agent_walk)** | `ensure-structure:blind_agent_walk` | An agent that has only the repository walks each scenario people can carry out through the Apply ESOI flow with the real next command and specifications, and says for each whether every step has a named handler, nothing is ambiguous and nothing contradicts. | [`blind_agent_walk.py`](../evaluation/components/structure_completeness/impls/blind_agent_walk.py) |  | none |

## Metrics

- **[Measure application effort](SPECS.md#metric-for-apply-the-framework):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
- **[Measure intent fidelity](SPECS.md#metric-for-communicate-intent-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **[Measure evolvability](SPECS.md#metric-for-ensure-structure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
- **[Measure intent owner value efficiency](SPECS.md#metric-for-optimize-intent):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
- **[Measure contribution reach](SPECS.md#metric-for-operate-esoi):** Ensures an improvement to a solution benefits all who depend on it, without them changing.
- **[Check promises with scripts](SPECS.md#metric-for-communicate-intent-solution-coherence):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
- **[Measure intent fidelity](SPECS.md#metric-for-design-the-framework):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
- **[Measure by an agent trial](SPECS.md#metric-for-ensure-structure-structure-completeness):** Ensures a trial that an AI can carry out is handed to one, with a fixed result form that is validated. (no result recorded)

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
- Repository: [top README](../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
