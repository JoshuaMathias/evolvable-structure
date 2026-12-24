# Specifications of evolvability

**Evolvable Approaches**
*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Parent intent: [Structure Tools](../../SPECS.md#structure)

## Intent

### evolvability

<!-- esoi-base: name=6c533143 vision_statement=111cd90e opportunities=0460f346 owner=e6545957 implements=066b6e42 description=ff46209f advantages=42cc97d3 disadvantages=047c776a uses_solution_ids=c757cc66 -->

**Name:** Evolvable Approaches

**Vision statement:** Anything a solution is made of can change without its dependents noticing.

**Opportunities:** An approach improved once could improve every implementation that applies it. An approach that works for one kind of material, such as reading stored data through an interface, could be tried on another that has none.

**Owner:** Joshua Mathias

**Implements:** [provide-evolvable-approaches](../SPECS.md#provide-evolvable-approaches) (Provide evolvable approaches)

**Description:** Each approach is a solution that says, for one kind of material, what stays stable, what is free to change, how dependents are bound to the stable part only, how a change reaches them, and what shows that they still work. All of them specialize Evolve without breaking dependents. A narrower kind, such as one programming language, specializes the broader one and adds only what differs.

**Advantages:** The way to stay changeable is found by what a solution is made of, so it is decided once for each kind and not again for each solution. What has no approach is seen at once.

**Disadvantages:** Naming an approach does not show that it is followed. One more field has to be understood by whoever specifies a solution, and a solution made of several materials has to choose the one its dependents rely on.

**Uses solution ids:**
- [library-adoption](../../library_adoption/SPECS.md#library-adoption) (Adopt solutions defined elsewhere)
- [measure-evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability) (Measure evolvability)

> Not filled in (add a line such as `**Background:** text` to fill one): Background, Solution coherence, Solution diagram, Definitions, Artifacts.

## Problems

### prob-change-breaks-dependents

<!-- esoi-base: name=dbbc5cef description=4a62138e who_has_it=2b8b7d36 significance=f6c2b81d impediment=04fefd28 constraints=57c84cd4 workarounds=c9ef22b0 solution_ids=d5b6ae35 ideal_ids=eef9597a parent_problem_ids=0b66cc83 -->

**Name:** Change breaks dependents

**Description:** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.

**Who has it:** Intent owners who want to improve an implementation, and those who depend on it.

**Significance:** On one extreme, an implementation that should be replaced is kept because no one knows what would break; on the other extreme, it is replaced and those who depend on it find out by failing.

**Impediment:** A function has an interface by nature, so its implementation can be swapped. Data, designs, documents and ways of working have none unless someone gives them one, and nothing shows that it is missing.

**Constraints:** Bind dependents only to what is meant to stay. Leave room for materials no one has yet described. Ask no more of a small solution than the approach returns.

**Workarounds:** Never changing what others use, announcing a change and fixing what breaks, and keeping the old and the new side by side without an end.

**Solution ids:**
- [provide-evolvable-approaches](../SPECS.md#provide-evolvable-approaches) (Provide evolvable approaches)
- [evolve-without-breaking-dependents](#evolve-without-breaking-dependents) (Evolve without breaking dependents)
- [evolve-philosophy](#evolve-philosophy) (Evolve a philosophy)
- [evolve-design](#evolve-design) (Evolve a design)
- [evolve-data-model](#evolve-data-model) (Evolve a data model)
- [evolve-code](#evolve-code) (Evolve code)
- [evolve-python-code](#evolve-python-code) (Evolve Python code)
- [evolve-documentation](#evolve-documentation) (Evolve documentation)
- [evolve-way-of-working](#evolve-way-of-working) (Evolve a way of working)
- [evolve-research](#evolve-research) (Evolve research)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Parent problem ids:**
- [prob-change-reach-unknown](../../SPECS.md#prob-change-reach-unknown) (Reach of a change unknown)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-change-reaches-no-dependent

<!-- esoi-base: name=dc166ec0 principle=f47d09e3 state_description=5cfca755 hints_of_measurement=51ec93df problem_ids=adc7e0f2 solution_ids=d5b6ae35 parent_ideal_ids=357834a0 -->

**Name:** Change without disturbance

**Principle:** What others rely on stays still while everything beneath it is free to become better.

**State description:** You replace the foundation of a house while the family upstairs has dinner. The table does not shake and no one looks up. The next morning the floor is warmer, and nobody had to be told why.

**Hints of measurement:** The effort a change asks of those who depend on a solution declines toward none, and so do the improvements that are known and not made.

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Solution ids:**
- [provide-evolvable-approaches](../SPECS.md#provide-evolvable-approaches) (Provide evolvable approaches)
- [evolve-without-breaking-dependents](#evolve-without-breaking-dependents) (Evolve without breaking dependents)
- [evolve-philosophy](#evolve-philosophy) (Evolve a philosophy)
- [evolve-design](#evolve-design) (Evolve a design)
- [evolve-data-model](#evolve-data-model) (Evolve a data model)
- [evolve-code](#evolve-code) (Evolve code)
- [evolve-python-code](#evolve-python-code) (Evolve Python code)
- [evolve-documentation](#evolve-documentation) (Evolve documentation)
- [evolve-way-of-working](#evolve-way-of-working) (Evolve a way of working)
- [evolve-research](#evolve-research) (Evolve research)

**Parent ideal ids:**
- [ideal-lasting-progress](../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

> **Solutions of this intent at a glance** (generated)
>
> - [evolve-without-breaking-dependents](#evolve-without-breaking-dependents): Name the stable part and bind every dependent to it alone, then change the rest behind it, one reversible step at a time, with evidence that dependents still work at each step. No implementation is selected yet.
> - [evolve-philosophy](#evolve-philosophy): State each assumption once under a name, have every judgement cite the names it rests on, and make again only the judgements whose assumptions changed. No implementation is selected yet.
> - [evolve-design](#evolve-design): Name the role of each element and value, have every screen use the names and never the values, and change what a name stands for in one place. No implementation is selected yet.
> - [evolve-data-model](#evolve-data-model): Give readers and writers named questions and facts to use instead of the stored shape, then change the shape by adding the new beside the old, filling it from the old, moving readers over, and removing the old only when nothing reads it. Chosen now: [Facts over Shapes](#evolve-data-modelfacts-over-shapes) (it is the one selected).
> - [evolve-code](#evolve-code): Declare the interface apart from its implementations, have callers name only the interface, run every implementation on the same cases, and select one outside the code that calls it. No implementation is selected yet.
> - [evolve-python-code](#evolve-python-code): Declare the interface with `@solution` and each implementation with `@implementation`, call through `esoi.run` or the assembler, and change the implementation by promoting it on the metric. Chosen now: [Declared Interface](#evolve-python-codedeclared-interface) (it is the one selected).
> - [evolve-documentation](#evolve-documentation): Give each page one question and a lasting address, state each fact in one place and generate or link it everywhere else, and leave a pointer wherever a page moves. No implementation is selected yet.
> - [evolve-way-of-working](#evolve-way-of-working): State what comes in, what goes out and by when, let whoever does the work choose the steps, try a new way on a few pieces of work beside the current one, and switch when what goes out is at least as good. No implementation is selected yet.
> - [evolve-research](#evolve-research): State the question before the method, record with each finding its sources, method, certainty and the date to look again, and list what was decided from it so a changed finding reaches those decisions. No implementation is selected yet.

### evolve-without-breaking-dependents

<!-- esoi-base: name=da1dfc75 approach=4463c9c3 purpose=4fc8d4c0 description=26ec0518 measures_of_success=214322c0 milestones=fdb1db12 limitations=f97c8612 parameters=8afc0202 application_question=752116a0 problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf authoritative_metric_id=923da6cf milestones_sentence=02d50960 -->

> No implementation is selected yet.

**Name:** Evolve without breaking dependents

**Approach:** Name the stable part and bind every dependent to it alone, then change the rest behind it, one reversible step at a time, with evidence that dependents still work at each step.

**Purpose:** Let what a solution is made of change without effort or risk for those who depend on it.

**Description:** Whatever a solution is made of, the same five answers keep it changeable: what stays stable, what is free to change, how dependents are bound to the stable part alone, how a change reaches them, and what shows that they still work. Every approach to staying changeable specializes this one and answers the five for its own kind of material.

**Measures of success:** How often an implementation is replaced with no change made by any dependent.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** The five answers are written for one kind of material, and one real change is carried through with no change made by a dependent.

**Limitations:** It says what must be answered, not how: a material with no approach of its own has to answer the five from the beginning. A stable part chosen badly is as hard to change as if none had been chosen.

**Parameters:** stable_part (what dependents may rely on), changeable_part (what may differ between implementations), binding (how dependents reach the stable part and nothing else), change_path (the steps by which a change reaches dependents, each reversible), evidence (what shows that dependents still work after each step)

**Application question:** What do dependents rely on that must stay, and what do you want to be free to change?

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Inputs, Outputs, Effects, Usage notes, Specializes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### evolve-philosophy

<!-- esoi-base: name=83d62b2b approach=6578bd92 purpose=fabb4b98 description=bb2272c7 measures_of_success=4be2de4f milestones=fdb1db12 limitations=130e7a03 application_question=3f2b29f4 specializes=cd5d3589 problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf authoritative_metric_id=923da6cf milestones_sentence=b7d9003a -->

> No implementation is selected yet.

> Inherited, and not written here: parameters from evolve-without-breaking-dependents.

**Name:** Evolve a philosophy

**Approach:** State each assumption once under a name, have every judgement cite the names it rests on, and make again only the judgements whose assumptions changed.

**Purpose:** Let an assumption change while every judgement that rests on it can be found and made again.

**Description:** A philosophy is relied on through the judgements made from it. When each judgement names the assumptions it rests on, an assumption can change and only the judgements that rest on it are made again; when it does not, a changed assumption leaves old judgements standing with nothing beneath them.

**Measures of success:** The share of judgements that can be traced to the assumptions they rest on.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** One assumption is changed, and the judgements that rest on it are found and made again while the others stand.

**Limitations:** An assumption no one noticed is cited by nothing, so changing it goes unseen. A judgement made again may surprise those who acted on the earlier one.

**Application question:** Which assumption might change, and which judgements rest on it?

**Specializes:** evolve-without-breaking-dependents

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### evolve-design

<!-- esoi-base: name=e80f18c5 approach=9e449565 purpose=68cef465 description=6578204c measures_of_success=c9a0c63e milestones=fdb1db12 limitations=4ebc6c85 application_question=10572108 specializes=cd5d3589 problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf authoritative_metric_id=923da6cf milestones_sentence=aca46038 -->

> No implementation is selected yet.

> Inherited, and not written here: parameters from evolve-without-breaking-dependents.

**Name:** Evolve a design

**Approach:** Name the role of each element and value, have every screen use the names and never the values, and change what a name stands for in one place.

**Purpose:** Let how something looks and behaves change without those who use it having to learn it again.

**Description:** People depend on a design through what they have learned: what a thing is for, where it is and what happens next. Those roles are the stable part. Colors, spacing, components and layout are values and arrangements that fill the roles, so they can change together from one place.

**Measures of success:** The share of a design change made in one place, and whether people still do what they came to do without help after it.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** One value or arrangement is changed in one place, and those who use the design finish what they came to do without help.

**Limitations:** A role that people never noticed can be learned by habit all the same, so a change that keeps every role may still disturb. Roles are named from the designs at hand, and a new kind of screen may need others.

**Application question:** What have people learned to expect here, and which values and arrangements only fill that expectation?

**Specializes:** evolve-without-breaking-dependents

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### evolve-data-model

<!-- esoi-base: name=c356adff approach=e36fa883 purpose=5b1ec119 description=1c78c8d8 measures_of_success=751d1e7e milestones=fdb1db12 limitations=2d4b71ae application_question=9cbafec0 specializes=cd5d3589 problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf interface_name=cdfa9c25 implementations=f806ec3b selected=f806ec3b authoritative_metric_id=923da6cf milestones_sentence=98726a67 -->

> Chosen now: [Facts over Shapes](#evolve-data-modelfacts-over-shapes) (it is the one selected).

> Inherited, and not written here: parameters from evolve-without-breaking-dependents.

**Name:** Evolve a data model

**Approach:** Give readers and writers named questions and facts to use instead of the stored shape, then change the shape by adding the new beside the old, filling it from the old, moving readers over, and removing the old only when nothing reads it.

**Purpose:** Let the shape of stored data change while everything that reads or writes it keeps working.

**Description:** Stored data has no interface of its own: a reader that names a column is bound to the shape, and the data outlives the code that wrote it. The questions that readers ask and the facts that writers state are the stable part, given names in one place. The stored shape is one implementation of them, and a migration is the path from one implementation to the next.

**Measures of success:** The share of readers and writers that needed no change when the stored shape changed, and whether each step could be undone without losing data.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** One stored shape is changed by adding, filling, moving and removing, with no reader changed and each step undone once as a trial.

**Limitations:** While both shapes are kept, every write costs twice and the two can disagree. Those who read the stored data directly are not protected. A fact that was never stored cannot be filled from the old shape.

**Application question:** Which questions are asked of this data and which facts are stated to it, whatever its stored shape?

**Specializes:** evolve-without-breaking-dependents

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Interface name:** evolve_data_model

**Implementations:**
- [facts-over-shapes](#evolve-data-modelfacts-over-shapes) (Facts over Shapes)

**Selected:** [facts-over-shapes](#evolve-data-modelfacts-over-shapes) (Facts over Shapes)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### evolve-code

<!-- esoi-base: name=06cdf69f approach=e4469c70 purpose=dd997d7d description=a64ba96c measures_of_success=03744ea3 milestones=fdb1db12 limitations=f7c9497c application_question=ee6b764d specializes=cd5d3589 problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf authoritative_metric_id=923da6cf milestones_sentence=7fb6848c -->

> No implementation is selected yet.

> Inherited, and not written here: parameters from evolve-without-breaking-dependents.

**Name:** Evolve code

**Approach:** Declare the interface apart from its implementations, have callers name only the interface, run every implementation on the same cases, and select one outside the code that calls it.

**Purpose:** Let an implementation in code be replaced without its callers changing.

**Description:** Callers depend on what a function takes, returns and promises. When that is declared apart from any implementation and callers name only the declaration, an implementation can be added, compared and selected without a caller knowing. Each language or framework has its own way to declare and to select, which a narrower approach describes.

**Measures of success:** How often a selection changes with no edit to a caller, and the share of implementations that pass the same cases.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** One implementation is replaced by another through selection alone, and the shared cases pass for both.

**Limitations:** A caller can rely on what the interface does not say, such as speed or order, and only the shared cases can show it. An interface that fits its first implementation too closely keeps others out.

**Application question:** What do callers need to know, and what could be different the next time it is written?

**Specializes:** evolve-without-breaking-dependents

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### evolve-python-code

<!-- esoi-base: name=7b08cd81 approach=8ba5271e purpose=530d57ae description=7749fc4b measures_of_success=57d3af92 milestones=fdb1db12 limitations=6f0c717a application_question=c4a24a19 specializes=b4c2e16c problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf interface_name=8270f282 implementations=a3c080f8 selected=a3c080f8 authoritative_metric_id=923da6cf milestones_sentence=391c8b94 -->

> Chosen now: [Declared Interface](#evolve-python-codedeclared-interface) (it is the one selected).

> Inherited, and not written here: parameters from evolve-without-breaking-dependents.

**Name:** Evolve Python code

**Approach:** Declare the interface with `@solution` and each implementation with `@implementation`, call through `esoi.run` or the assembler, and change the implementation by promoting it on the metric.

**Purpose:** Let an implementation in Python be replaced without its callers changing.

**Description:** In Python the interface is a Protocol or a function signature declared with `@solution`, and each implementation is declared beside its code with `@implementation`. Callers ask for the solution by its id, and the selection decides which implementation answers.

**Measures of success:** The share of calls to a solution that go through its declared interface.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** One solution in Python changes its selected implementation with no edit to a caller.

**Limitations:** Python does not stop a caller from importing an implementation directly, so only a check can show it. The package has to be installed wherever the code runs.

**Application question:** Which function or Protocol do callers use, and which implementations answer it?

**Specializes:** evolve-code

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Interface name:** solution

**Implementations:**
- [declared-interface](#evolve-python-codedeclared-interface) (Declared Interface)

**Selected:** [declared-interface](#evolve-python-codedeclared-interface) (Declared Interface)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### evolve-documentation

<!-- esoi-base: name=60ff635e approach=71715462 purpose=f6721c59 description=8295c119 measures_of_success=440d171a milestones=fdb1db12 limitations=e5ef7306 application_question=f1bd20fb specializes=cd5d3589 problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf authoritative_metric_id=923da6cf milestones_sentence=587c363a -->

> No implementation is selected yet.

> Inherited, and not written here: parameters from evolve-without-breaking-dependents.

**Name:** Evolve documentation

**Approach:** Give each page one question and a lasting address, state each fact in one place and generate or link it everywhere else, and leave a pointer wherever a page moves.

**Purpose:** Let what is written be rewritten and rearranged while those who rely on it still find it and are still told the truth.

**Description:** Readers and other pages depend on a page through its address, the question it answers and the facts it states. When each fact has one source and each page keeps its address and its question, the words and the arrangement can change freely.

**Measures of success:** The share of links and generated facts that hold after a rewrite, and whether a reader still finds the answer they came for.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** One page is rewritten and moved, every link to it still holds, and a reader finds the same answer.

**Limitations:** Links from outside cannot all be known. A generated fact is only as true as its source, and a reader who remembers the words, not the question, may still be lost.

**Application question:** Which question does this answer, who points to it, and which of its facts are stated elsewhere?

**Specializes:** evolve-without-breaking-dependents

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### evolve-way-of-working

<!-- esoi-base: name=2cef3a5f approach=8263f5b0 purpose=f6ce868e description=8f00d82e measures_of_success=0cc7b7bc milestones=fdb1db12 limitations=fc54e275 application_question=60ea1562 specializes=cd5d3589 problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf authoritative_metric_id=923da6cf milestones_sentence=e6c73f26 -->

> No implementation is selected yet.

> Inherited, and not written here: parameters from evolve-without-breaking-dependents.

**Name:** Evolve a way of working

**Approach:** State what comes in, what goes out and by when, let whoever does the work choose the steps, try a new way on a few pieces of work beside the current one, and switch when what goes out is at least as good.

**Purpose:** Let how work is done change while those who hand work in and those who receive it can still count on it.

**Description:** People depend on a way of working through what they hand over, what they get back and when. That agreement is the stable part. The steps, the tools and who does each are free to change, whether the work is done by people, by AI or by both.

**Measures of success:** How often a way of working changes with no change asked of those who hand work in or receive it.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** One way of working is changed after a trial beside the current one, with nothing asked of those who hand work in or receive it.

**Limitations:** People also depend on habits and relationships that no agreement states. A trial on a few pieces of work can miss what is rare.

**Application question:** What do people hand in, what do they count on getting back, and which steps between are only how it is done today?

**Specializes:** evolve-without-breaking-dependents

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

### evolve-research

<!-- esoi-base: name=a3480a34 approach=8930f151 purpose=60f8aa7f description=e42d763c measures_of_success=466c7935 milestones=fdb1db12 limitations=6b5a72ea application_question=556ba407 specializes=cd5d3589 problem_ids=adc7e0f2 ideal_ids=eef9597a metric_ids=923da6cf authoritative_metric_id=923da6cf milestones_sentence=68a62d06 -->

> No implementation is selected yet.

> Inherited, and not written here: parameters from evolve-without-breaking-dependents.

**Name:** Evolve research

**Approach:** State the question before the method, record with each finding its sources, method, certainty and the date to look again, and list what was decided from it so a changed finding reaches those decisions.

**Purpose:** Let a method, a source or a conclusion change while everything that rests on the finding can be found and judged again.

**Description:** Others depend on a finding through the question it answers and how certain it is. The question and the stated certainty are the stable part. The method, the sources and the conclusion are what the next evidence may change, so each finding keeps what it was made from and what was decided because of it.

**Measures of success:** The share of decisions that can be traced to the finding they rest on, and of changed findings that reached every such decision.

**Milestones:**
- one-change-carried [metric=metric-dependents-undisturbed@tier-3]
  - **Sentence:** One finding is changed by new evidence, and every decision that rested on it is looked at again.

**Limitations:** A decision taken without saying what it rests on is not reached. A new method may answer a slightly different question, and then the findings cannot replace one another.

**Application question:** Which question does the finding answer, and what was decided because of it?

**Specializes:** evolve-without-breaking-dependents

**Problem ids:**
- [prob-change-breaks-dependents](#prob-change-breaks-dependents) (Change breaks dependents)

**Ideal ids:**
- [ideal-change-reaches-no-dependent](#ideal-change-reaches-no-dependent) (Change without disturbance)

**Metric ids:**
- [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

**Authoritative metric id:** [metric-dependents-undisturbed](#metric-for-evolve-without-breaking-dependents)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Out of scope:** text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

## Implementations

### evolve-data-model:facts-over-shapes

<!-- esoi-base: name=28c8f0be description=e62dd367 advantages=b13a6c1a disadvantages=a4b5e926 artifacts=68b9b20f solution_id=623144ea -->

**Name:** Facts over Shapes

**Description:** The facts are written once as a type that readers receive and writers fill in. Each way the facts have been stored is a shape that says how to recognise it and how to read facts from it, and the newest also says how to write them. A reader asks for the facts and gets the same ones whichever shape held them. Real stored examples, with the facts each one holds, show for every shape that readers get what they got before, and that moving old data to the newest shape loses nothing.

**Advantages:** A shape is changed by adding one beside the others, with no reader edited. Old data keeps working without being rewritten first, so moving it can wait or be undone.

**Disadvantages:** Every shape that may still be stored has to be kept. A reader that opens the stored data itself gets no protection. An example has to be written for each shape, and what no example shows stays unknown.

**Artifacts:**
- [implementations/python/esoi/structure/provide_evolvable_approaches/evolvability/data_model.py::facts_over_shapes](data_model.py)

**Solution id:** [evolve-data-model](#evolve-data-model) (Evolve a data model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### evolve-python-code:declared-interface

<!-- esoi-base: name=26e2aefb description=d20d670b advantages=de570c32 disadvantages=e1560e4f artifacts=c12f1934 solution_id=06474cab -->

**Name:** Declared Interface

**Description:** The interface is a function that says what it takes and returns, marked with the solution it stands for. Each implementation is a function beside its own code, marked with the same solution and a name of its own. Callers call the interface, and the implementation that is selected runs. One that needs another solution calls that solution's interface in the same way, so its needs can be read from its code.

**Advantages:** An implementation reads and is called like any other function, and replacing one changes only a selection. What a solution needs is never written a second time.

**Disadvantages:** A call goes through a choice, which costs a little time and is one more step when following the code by hand. Something that has to stay open between calls still needs a class.

**Artifacts:**
- [implementations/python/esoi/runtime/implementation_selection/declare.py::solution](../../../runtime/implementation_selection/declare.py)

**Solution id:** [evolve-python-code](#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Evolve without breaking dependents

<!-- esoi-base: cascading_conditionals=f3db5cb1 formula=ec63cf01 expiration=5fb3d9a9 solution_ids=26de5471 measuring_solution_ids=276845af cascading_conditionals_instruction=9a79aa02 cascading_conditionals_pass=21e26ed5 cascading_conditionals_when=0f21d380 parameters=9dd701e7 -->

**Metric id:** metric-dependents-undisturbed · **Measures:** [evolve-without-breaking-dependents](#evolve-without-breaking-dependents)

**Formula:** [(measure-evolvability, 1)]

> **Measured by:**
>
> - **Measure evolvability** ([measure-evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability)): Ensures a structure retains the benefits of its past as its intent changes, with as little human input as possible.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an approach is taken up.
- one-change [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real change is carried through a solution that takes up the approach, and what its dependents had to do is recorded.
  - **Pass:** No dependent was changed, and all still work.
  - **When:** When a solution that takes up the approach next changes its implementation.
- thirty-changes [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4]
  - **Instruction:** Thirty real changes, across solutions that take up the approach, are carried through and recorded in the same way.
  - **Pass:** In nine of ten changes no dependent was changed, and all still work.
  - **When:** After one change passes.

**Expiration:** Results expire when the approach changes.

**Solution ids:**
- [evolve-without-breaking-dependents](#evolve-without-breaking-dependents) (Evolve without breaking dependents)
- [evolve-philosophy](#evolve-philosophy) (Evolve a philosophy)
- [evolve-design](#evolve-design) (Evolve a design)
- [evolve-data-model](#evolve-data-model) (Evolve a data model)
- [evolve-code](#evolve-code) (Evolve code)
- [evolve-python-code](#evolve-python-code) (Evolve Python code)
- [evolve-documentation](#evolve-documentation) (Evolve documentation)
- [evolve-way-of-working](#evolve-way-of-working) (Evolve a way of working)
- [evolve-research](#evolve-research) (Evolve research)

**Measuring solution ids:**
- [measure-evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability) (Measure evolvability)

**Parameters:**

- **Measure evolvability** ([measure-evolvability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability))
  - **Question:** Which change of the intent is carried through, and what is the benefit its owner counts as retained?
  - **Answer:** Change: an implementation of a solution that takes up the approach is replaced. Benefit: every dependent works as before. Human input: whatever a dependent had to change or be told.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Parent metric ids, Run policy ids.
