# Evolvable Approaches

**Vision statement:** Anything a solution is made of can change without its dependents noticing.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > Evolvable Approaches

This sub-intent is an implementation of the solution `provide-evolvable-approaches` of its parent intent [`structure`](../../README.md).

**Opportunities:** An approach improved once could improve every implementation that applies it. An approach that works for one kind of material, such as reading stored data through an interface, could be tried on another that has none.

**Owner:** Joshua Mathias

**Description:** Each approach is a solution that says, for one kind of material, what stays stable, what is free to change, how dependents are bound to the stable part only, how a change reaches them, and what shows that they still work. All of them specialize Evolve without breaking dependents. A narrower kind, such as one programming language, specializes the broader one and adds only what differs.

**Advantages:** The way to stay changeable is found by what a solution is made of, so it is decided once for each kind and not again for each solution. What has no approach is seen at once.

**Disadvantages:** Naming an approach does not show that it is followed. One more field has to be understood by whoever specifies a solution, and a solution made of several materials has to choose the one its dependents rely on.

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
evolve_without_breaking_dependents(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_philosophy(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_design(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_data_model(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_code(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_python_code(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_documentation(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_way_of_working(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_research(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
```

## Problems and ideals

**Problems**

- **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.

**Ideals**

- **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.

## Solutions

### [Evolve without breaking dependents](SPECS.md#evolve-without-breaking-dependents) ([`evolve-without-breaking-dependents`](SPECS.md#evolve-without-breaking-dependents))

**Purpose:** Let what a solution is made of change without effort or risk for those who depend on it.

**Approach:** Name the stable part and bind every dependent to it alone, then change the rest behind it, one reversible step at a time, with evidence that dependents still work at each step.

**Application question:** What do others count on here, and what should stay free to change?

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Check answers against labels](../../../optimization/measurement_harness/labelled_answer_check/README.md), [Prefer outputs pairwise](../../../optimization/measurement_harness/pairwise_preference/README.md), [Replay real use](../../../optimization/measurement_harness/real_use_replay/README.md), [Check returned sets against references](../../../optimization/measurement_harness/reference_set_check/README.md), [Refine metrics toward owner value](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/README.md), [Measure content representation](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation/README.md), [Calibrate likelihoods](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/SPECS.md#likelihood-calibration), [Rate a measure's specification](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md), [Apply a measure across intents](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/metric_application/README.md), [Define rating scales](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/rating_scales/README.md), [Provide measuring solutions](../../../optimization/provide_measuring_solutions/README.md), [Provide evolvable approaches](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve without breaking dependents


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve a philosophy](SPECS.md#evolve-philosophy) ([`evolve-philosophy`](SPECS.md#evolve-philosophy))

**Purpose:** Let an assumption change while every judgement that rests on it can be found and made again.

**Approach:** State each assumption once under a name, have every judgement cite the names it rests on, and make again only the judgements whose assumptions changed.

**Application question:** What might you come to see differently, and what rests on how you see it now?

**Inherited:** parameters from evolve-without-breaking-dependents

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Apply philosophy](../../../standards/apply_philosophy/README.md), [Interpret philosophy](../../../standards/interpret_philosophy/README.md), [Settle what counts as evidence](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/epistemology/README.md), [Set measure priorities from ideals](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy/README.md), [Design the framework](../../../README.md), [Provide evolvable approaches](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve a philosophy


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve a design](SPECS.md#evolve-design) ([`evolve-design`](SPECS.md#evolve-design))

**Purpose:** Let how something looks and behaves change without those who use it having to learn it again.

**Approach:** Name the role of each element and value, have every screen use the names and never the values, and change what a name stands for in one place.

**Application question:** What have people learned to expect here, and what could look different without surprising them?

**Inherited:** parameters from evolve-without-breaking-dependents

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Provide evolvable approaches](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve a design


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve a data model](SPECS.md#evolve-data-model) ([`evolve-data-model`](SPECS.md#evolve-data-model))

**Purpose:** Let the shape of stored data change while everything that reads or writes it keeps working.

**Approach:** Give readers and writers named questions and facts to use instead of the stored shape, then change the shape by adding the new beside the old, filling it from the old, moving readers over, and removing the old only when nothing reads it.

**Application question:** What do people need to find out from this data, however it is stored?

**Inherited:** parameters from evolve-without-breaking-dependents

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Hold intent specifications](../../intent_registry/README.md), [Label cases](../../intent_registry/label_cases/README.md), [Record the latest interaction](../../intent_registry/record_the_latest_interaction/README.md), [Follow the specification template](../../intent_registry/template_sync/README.md), [Hold knowledge in context](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/contextual_knowledge/README.md), [Observe outcomes of results](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/likelihood_calibration/SPECS.md#outcome-observation), [Provide evolvable approaches](../README.md)
- **Entry call:** `esoi.run("evolve-data-model")`
- **Selected implementation:** **[Facts over Shapes](SPECS.md#evolve-data-modelfacts-over-shapes):** The facts are written once as a type that readers receive and writers fill in. Each way the facts have been stored is a shape that says how to recognise it and how to read facts from it, and the newest also says how to write them. A reader asks for the facts and gets the same ones whichever shape held them. Real stored examples, with the facts each one holds, show for every shape that readers get what they got before, and that moving old data to the newest shape loses nothing.
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve a data model

| Implementation | Result | In use |
|---|---|---|
| Facts over Shapes (`facts-over-shapes`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve code](SPECS.md#evolve-code) ([`evolve-code`](SPECS.md#evolve-code))

**Purpose:** Let an implementation in code be replaced without its callers changing.

**Approach:** Declare the interface apart from its implementations, have callers name only the interface, run every implementation on the same cases, and select one outside the code that calls it.

**Application question:** What do callers need to know, and what could be different the next time it is written?

**Inherited:** parameters from evolve-without-breaking-dependents

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Run a solution flow](../../../runtime/run_a_solution_flow/README.md), [Evaluate a condition](../../intent_registry/README.md), [Provide evolvable approaches](../README.md), [Share a session](../../../ui/share_a_session/README.md), [Choose approaches by likelihood](../../../understanding/approach_choice/README.md), [Import existing material](../../intent_registry/import_existing_material/README.md), [Retrofit an existing project](../../intent_registry/import_existing_material/README.md), [Interpret a request](../../intent_registry/interpret_a_request/README.md), [Retire a specification](../../intent_registry/lifecycle/README.md), [Override a selection](../../intent_registry/lifecycle/README.md), [Review the impact of a change](../../intent_registry/review_the_impact_of_a_change/README.md), [Roll back a change](../../intent_registry/roll_back_a_change/README.md), [Judge context sufficiency](../../../ui/the_steps/learn_esoi/README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve code


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve Python code](SPECS.md#evolve-python-code) ([`evolve-python-code`](SPECS.md#evolve-python-code))

**Purpose:** Let an implementation in Python be replaced without its callers changing.

**Approach:** Declare the interface with `@solution` and each implementation with `@implementation`, call through `esoi.run` or the assembler, and change the implementation by promoting it on the metric.

**Application question:** What does other code call here, and what behind it may change?

**Inherited:** parameters from evolve-without-breaking-dependents

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Work toward the next milestone](../../../optimization/keep_metric_record/README.md), [Understand next focus](../../../optimization/keep_metric_record/README.md), [Know which scope applies now](../../../optimization/keep_metric_record/README.md), [Compare implementations by metric](../../../optimization/leaderboard/README.md), [Measure implementations on real cases](../../../optimization/measurement_harness/README.md), [Choose the highest leverage step](../../../optimization/plan_in_periods/README.md), [Keep next dates true](../../../optimization/plan_in_periods/README.md), [Settle what is next in a period](../../../optimization/plan_in_periods/README.md), [Promote the best implementation](../../../optimization/promote_the_winner/README.md), [Run metrics when they can change a decision](../../../optimization/when_metrics_are_run/README.md), [Assemble systems by interface](../../../runtime/assemble_by_name/README.md), [Verify dependent systems](../../../runtime/consumer_check/README.md), [Select implementations by context](../../../runtime/implementation_selection/README.md), [Reuse unchanged outputs](../../../runtime/reuse_outputs/README.md), [Adopt solutions defined elsewhere](../../library_adoption/README.md), [Map parts to purposes](../../ownership_map/README.md), [Weigh structure against its cost](../../structure_budget/README.md), [Check the structure rules](../../structure_check/README.md), [Assess how a structure divides work](../../structure_quality/README.md), [Apply a solution to an intent](../../../understanding/apply_solution/README.md), [Brainstorm specifications](../../../understanding/brainstorm_specifications/README.md), [Apply ESOI in AI behaviour](../../../understanding/esoi_for_ai/README.md), [Orient to where intents are specified](../../../understanding/local_application_index/README.md), [Ground problems in context](../../../understanding/problem_context/README.md), [Display specifications readably](../../../understanding/readable_specs/README.md), [Sync remote copies](../../../understanding/remote_copy_sync/README.md), [Review intents with their results](../../../understanding/review_tracker/README.md), [Find the risk tags](../../../understanding/risk_tags/README.md), [Apply the risk tags](../../../understanding/risk_tags/README.md), [Consider existing solutions](../../../understanding/solution_consideration/README.md), [Identify relevant solutions](../../../understanding/solution_relevance/README.md), [Search specifications](../../../understanding/spec_search/README.md), [Correct specifications in place](../../../understanding/specification_correction/README.md), [Write specifications](../../../understanding/specification_writing/README.md), [Confirm against the parent metric](../../../optimization/leaderboard/parent_confirmation/README.md), [Test metrics with known-worse implementations](../../../optimization/measurement_harness/discriminating_cases/README.md), [Meter case resources](../../../optimization/measurement_harness/resource_metering/README.md), [Check promises with scripts](../../../optimization/measurement_harness/scripted_check/README.md), [Weigh metric parts](../../../optimization/measurement_harness/weighing/README.md), [Measure perspective coverage](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage), [Check result freshness](../../../optimization/when_metrics_are_run/know_what_a_result_measures/README.md), [Derive facts from what is built](../../intent_registry/specify_from_code/README.md), [Judge ESOI behaviour](../../../understanding/esoi_for_ai/esoi_behaviour_judge/README.md), [Measure change quality](../../../optimization/provide_measuring_solutions/measuring/change_quality/README.md), [Measure leverage](../../../optimization/provide_measuring_solutions/measuring/leverage/README.md), [Measure screen quality](../../../optimization/provide_measuring_solutions/measuring/screen_quality/README.md), [Measure structure fit](../../../optimization/provide_measuring_solutions/measuring/structure_fit/README.md), [Compare second readings](../../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/second_reading/README.md), [Operate ESOI](../../../README.md), [Ensure structure](../../../README.md), [Provide evolvable approaches](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Declared Interface](SPECS.md#evolve-python-codedeclared-interface):** The interface is a function that says what it takes and returns, marked with the solution it stands for. Each implementation is a function beside its own code, marked with the same solution and a name of its own. Callers call the interface, and the implementation that is selected runs. One that needs another solution calls that solution's interface in the same way, so its needs can be read from its code.
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve Python code

| Implementation | Result | In use |
|---|---|---|
| Declared Interface (`declared-interface`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve documentation](SPECS.md#evolve-documentation) ([`evolve-documentation`](SPECS.md#evolve-documentation))

**Purpose:** Let what is written be rewritten and rearranged while those who rely on it still find it and are still told the truth.

**Approach:** Give each page one question and a lasting address, state each fact in one place and generate or link it everywhere else, and leave a pointer wherever a page moves.

**Application question:** What does a reader come here to find out, and who sends them here?

**Inherited:** parameters from evolve-without-breaking-dependents

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Instruct as the author](../../../standards/instruct_as_author/README.md), [Convey framework guidance](../../../standards/the_standard/README.md), [Distribute guidance](../../skill_distribution/README.md), [Communicate intent](../../../README.md), [Provide evolvable approaches](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve documentation


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve a way of working](SPECS.md#evolve-way-of-working) ([`evolve-way-of-working`](SPECS.md#evolve-way-of-working))

**Purpose:** Let how work is done change while those who hand work in and those who receive it can still count on it.

**Approach:** State what comes in, what goes out and by when, let whoever does the work choose the steps, try a new way on a few pieces of work beside the current one, and switch when what goes out is at least as good.

**Application question:** What do people hand in here, and what do they count on getting back?

**Inherited:** parameters from evolve-without-breaking-dependents

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Explore alternatives](../../../optimization/alternative_exploration/README.md), [Start where the owner is](../../../ui/start_where_owner_is/README.md), [Specify an integrated self](../../../ui/start_where_owner_is/README.md), [Follow application steps](../../../ui/the_steps/README.md), [Place a new solution](../../../understanding/solution_placement/README.md), [Define the intent](../../../ui/the_steps/define_the_intent/README.md), [Learn ESOI](../../../ui/the_steps/learn_esoi/README.md), [Write the implementations](../../../ui/the_steps/write_the_implementations/README.md), [Optimize intent](../../../README.md), [Apply the framework](../../../README.md), [Provide evolvable approaches](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve a way of working


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve research](SPECS.md#evolve-research) ([`evolve-research`](SPECS.md#evolve-research))

**Purpose:** Let a method, a source or a conclusion change while everything that rests on the finding can be found and judged again.

**Approach:** State the question before the method, record with each finding its sources, method, certainty and the date to look again, and list what was decided from it so a changed finding reaches those decisions.

**Application question:** What did you decide because of this finding?

**Inherited:** parameters from evolve-without-breaking-dependents

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Grade public evidence](../../../optimization/when_metrics_are_run/public_evidence/README.md), [Provide evolvable approaches](../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** None selected
- **Metric:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
  - **Formula:** [(measure-evolvability, 1)]
  - **Measured by:**
    - **[Measure evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability):** Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
      - **Parameters:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

#### Top implementations of Evolve research


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

This intent is implemented by the sub-intents and solutions below it; each shows whether it goes deeper. A link to SPECS.md goes to a solution with no page of its own: its full specification, with its implementations, is there.

- **[Evolve without breaking dependents](SPECS.md#evolve-without-breaking-dependents)**: Let what a solution is made of change without effort or risk for those who depend on it.
- **[Evolve a philosophy](SPECS.md#evolve-philosophy)**: Let an assumption change while every judgement that rests on it can be found and made again.
- **[Evolve a design](SPECS.md#evolve-design)**: Let how something looks and behaves change without those who use it having to learn it again.
- **[Evolve a data model](SPECS.md#evolve-data-model)**: Let the shape of stored data change while everything that reads or writes it keeps working.
- **[Evolve code](SPECS.md#evolve-code)**: Let an implementation in code be replaced without its callers changing.
- **[Evolve Python code](SPECS.md#evolve-python-code)**: Let an implementation in Python be replaced without its callers changing.
- **[Evolve documentation](SPECS.md#evolve-documentation)**: Let what is written be rewritten and rearranged while those who rely on it still find it and are still told the truth.
- **[Evolve a way of working](SPECS.md#evolve-way-of-working)**: Let how work is done change while those who hand work in and those who receive it can still count on it.
- **[Evolve research](SPECS.md#evolve-research)**: Let a method, a source or a conclusion change while everything that rests on the finding can be found and judged again.

## Specification files

- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)
- Specifications: [intent.csv](intent.csv), [problems.csv](problems.csv), [ideals.csv](ideals.csv), [solutions.csv](solutions.csv), [implementations.csv](implementations.csv), [metrics.csv](metrics.csv)

*Generated from the CSV files beside this page by `esoi readmes`. Edit the CSV files, not this page.*
