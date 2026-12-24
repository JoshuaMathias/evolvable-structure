# Evolvable Approaches

**Vision statement:** Anything a solution is made of can change without its dependents noticing.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > Evolvable Approaches

This sub-intent is an implementation of the solution `provide-evolvable-approaches` of its parent intent [`structure`](../../README.md).

**Opportunities:** An approach improved once could improve every solution that specializes it. An approach that works for one kind of material, such as reading stored data through an interface, could be tried on another that has none.

**Owner:** Joshua Mathias

**Description:** Each approach is a solution that says, for one kind of material, what stays stable, what is free to change, how dependents are bound to the stable part only, how a change reaches them, and what shows that they still work. All of them specialize Evolve without breaking dependents. A narrower kind, such as one programming language, specializes the broader one and adds only what differs.

**Advantages:** The way to stay changeable is found by what a solution is made of, so it is decided once for each kind and not again for each solution. What has no approach is seen at once.

**Disadvantages:** Naming an approach does not show that it is followed. One more field has to be understood by whoever specifies a solution, and a solution made of several materials has to choose the one its dependents rely on.

## Code view

Each solution as a function call: inputs by position, parameters by name, outputs on the left.

```python
evolve_without_breaking_dependents(stable_part=stable_part, changeable_part=changeable_part, binding=binding, change_path=change_path, evidence=evidence)
evolve_philosophy()
evolve_design()
evolve_data_model()
evolve_code()
evolve_python_code()
evolve_documentation()
evolve_way_of_working()
evolve_research()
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

**Application question:** What do dependents rely on that must stay, and what do you want to be free to change?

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

#### Top implementations of Evolve without breaking dependents


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve a philosophy](SPECS.md#evolve-philosophy) ([`evolve-philosophy`](SPECS.md#evolve-philosophy))

**Purpose:** Let an assumption change while every judgement that rests on it can be found and made again.

**Approach:** State each assumption once under a name, have every judgement cite the names it rests on, and make again only the judgements whose assumptions changed.

**Application question:** Which assumption might change, and which judgements rest on it?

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

#### Top implementations of Evolve a philosophy


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve a design](SPECS.md#evolve-design) ([`evolve-design`](SPECS.md#evolve-design))

**Purpose:** Let how something looks and behaves change without those who use it having to learn it again.

**Approach:** Name the role of each element and value, have every screen use the names and never the values, and change what a name stands for in one place.

**Application question:** What have people learned to expect here, and which values and arrangements only fill that expectation?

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

**Application question:** Which questions are asked of this data and which facts are stated to it, whatever its stored shape?

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Provide evolvable approaches](../README.md)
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

#### Top implementations of Evolve code


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve Python code](SPECS.md#evolve-python-code) ([`evolve-python-code`](SPECS.md#evolve-python-code))

**Purpose:** Let an implementation in Python be replaced without its callers changing.

**Approach:** Declare the interface with `@solution` and each implementation with `@implementation`, call through `esoi.run` or the assembler, and change the implementation by promoting it on the metric.

**Application question:** Which function or Protocol do callers use, and which implementations answer it?

- **Problems:**
  - **[Change breaks dependents](SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Used by:** [Provide evolvable approaches](../README.md)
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

**Application question:** Which question does this answer, who points to it, and which of its facts are stated elsewhere?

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

#### Top implementations of Evolve documentation


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve a way of working](SPECS.md#evolve-way-of-working) ([`evolve-way-of-working`](SPECS.md#evolve-way-of-working))

**Purpose:** Let how work is done change while those who hand work in and those who receive it can still count on it.

**Approach:** State what comes in, what goes out and by when, let whoever does the work choose the steps, try a new way on a few pieces of work beside the current one, and switch when what goes out is at least as good.

**Application question:** What do people hand in, what do they count on getting back, and which steps between are only how it is done today?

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

#### Top implementations of Evolve a way of working


*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure evolvability](SPECS.md#metric-for-evolve-without-breaking-dependents)**. Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

### [Evolve research](SPECS.md#evolve-research) ([`evolve-research`](SPECS.md#evolve-research))

**Purpose:** Let a method, a source or a conclusion change while everything that rests on the finding can be found and judged again.

**Approach:** State the question before the method, record with each finding its sources, method, certainty and the date to look again, and list what was decided from it so a changed finding reaches those decisions.

**Application question:** Which question does the finding answer, and what was decided because of it?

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
