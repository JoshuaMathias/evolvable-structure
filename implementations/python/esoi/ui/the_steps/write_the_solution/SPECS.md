# Specifications of write_the_solution

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-solution-reinvented-or-underspecified

<!-- esoi-base: name=f65a5e8a description=ff8b0719 who_has_it=d3f8670d significance=7ab85b5d impediment=3f423ac3 constraints=9aac106b workarounds=5d7f17f8 solution_ids=736ffdfd ideal_ids=47b65ad6 -->

**Name:** Solution reinvented or underspecified

**Description:** A solution is written without looking for one that already does the job, or without an interface and milestones, so work is rebuilt and the owner or delegate cannot tell what to do next.

**Who has it:** Owners, and the AIs and people who carry out their solutions.

**Significance:** Rebuilt structure is a second thing to maintain and measure, and a solution without milestones or an interface cannot be carried out or changed safely.

**Impediment:** Existing solutions are specified in other intents and are hard to find from the need, and writing a new one is more direct than looking.

**Constraints:** An existing solution is applied before a new one is written; each field is written as the template asks; the inputs and outputs are named so that they connect.

**Workarounds:** Searching by memory, and describing a solution as a task list.

**Solution ids:**
- [write-solution](#write-solution) (Write the solution)

**Ideal ids:**
- [ideal-solution-ready-to-carry-out](#ideal-solution-ready-to-carry-out) (Solution ready to carry out)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

## Ideals

### ideal-solution-ready-to-carry-out

<!-- esoi-base: name=04e208a3 principle=f6e6d176 state_description=95990372 hints_of_measurement=c6082658 problem_ids=03f12a45 solution_ids=736ffdfd -->

**Name:** Solution ready to carry out

**Principle:** Each solution builds on what exists and is specified so that its owner or a delegate knows what to do next.

**State description:** I hand a solution to someone who has not met the work. Its milestones, in order, tell them what to do next, its interface says what to give it and what comes back, and it names the existing solutions it builds on and the parameters it set on them. Nothing in it duplicates what the library already holds.

**Hints of measurement:** The share of needs for which an existing solution that could do the job was found; whether a delegate can say what to do next from the solution alone.

**Problem ids:**
- [prob-solution-reinvented-or-underspecified](#prob-solution-reinvented-or-underspecified) (Solution reinvented or underspecified)

**Solution ids:**
- [write-solution](#write-solution) (Write the solution)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### write-solution

<!-- esoi-base: name=92355e3e approach=2c192def purpose=76d5515f description=c061918f out_of_scope=28f7e28e measures_of_success=7da69eda milestones=a34a3ea5 limitations=7632b056 knowledge=6c1fcb1a parameters=f5dbd448 inputs=b103acb1 outputs=01653765 effects=81bec53f usage_notes=ed283fe1 application_question=b9801d72 problem_ids=03f12a45 ideal_ids=47b65ad6 metric_ids=23884f18 implementations=0653d0b9 selected=45e19283 parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=23884f18 milestones_sentence=5f9b7986 -->

> Chosen now: [Consider Existing Solutions, Then Write the Rest](#write-solutionapply-or-write) (it is the one selected).

**Name:** Write the solution

**Approach:** Find and apply an existing solution where one fits, and write only what is left as a solution with its interface, milestones and knowledge, so that implementations can change behind it.

**Purpose:** Say how the problems will be addressed toward the ideals, reusing a solution that already serves the need.

**Description:** A solution written without looking for one that exists duplicates structure that must then be maintained and measured separately, and a solution written without an interface and milestones cannot be carried out or changed safely. Applying an existing solution where one fits, and writing only what is left with named inputs and outputs, ordered milestones and its knowledge, keeps the structure small and lets implementations change behind a stable interface. Each solution's outputs are named so that the next step can take them as its inputs.

**Out of scope:** Building any solution that an existing one already does.

**Measures of success:** Whether each field of the solution meets its definition, and the share of needs an existing solution could meet that were found and applied. The weighted measure of a written solution: how well its fields meet their definitions (0.5) and whether an existing solution that could do the job was found and applied (0.5), the two things the step is for.

**Milestones:**
- existing-applied [metric=metric-write-solution@tier-3]
  - **Sentence:** One solution is written that applies an existing solution where one fits.
- solutions-written-thirty [metric=metric-write-solution@tier-4]
  - **Sentence:** Thirty solutions are written with their interfaces and milestones.

**Limitations:** Finding an existing solution depends on how well the existing solutions are specified, and an applicable one that is poorly described is missed.

**Knowledge:**
- Writing the solution is an AI step that finds and applies an existing solution where one fits, using Consider existing solutions, Find an applicable solution, Identify relevant solutions and applying a solution defined elsewhere, and then writes the rest with its interface, milestones and knowledge. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI.)* <!-- k-write-solution-1 -->
- A solution is a new one only when a part has a different definition of best that could affect the intent's success; risks and uncertainties alone never justify a sub-intent. *(assumption; The author's steps and SKILL.md, "When to split into sub-intents".)* <!-- k-write-solution-2 -->
- Build on a solution that already serves the need. A solution holds alternatives that do the SAME job; arms with different purposes split by purpose. Scope its role against its siblings. *(assumption; The author's steps (steps.md), step 11.)* <!-- k-write-solution-3 -->
- Give a part its own solution only when it has a different definition of best that could impact the intent's success. A sub-intent also needs an opportunity that does not emerge from its parent, worth its upkeep before the next milestone; risks and uncertainties alone never justify one. *(assumption; The author's steps (steps.md), step 11 and SKILL.md, When to split into sub-intents.)* <!-- k-write-solution-4 -->
- Milestones are ordered priorities, each a value of a metric related to the authoritative one; a condition that must keep holding belongs in measures of success, or in its own intent when shared. *(assumption; The author's steps (steps.md), step 11.)* <!-- k-write-solution-5 -->
- Choose which solutions to have by critical thinking, not impression: before a candidate has runs, rate it on approach-choice for a forecast that outcomes later test. *(assumption; The author's steps (steps.md), step 11.)* <!-- k-write-solution-6 -->
- Write the interface (parameters, inputs, outputs, effects) so implementations can change behind it without breaking what depends on it, and decide which parts are meant to stay stable and which are meant to change, from the purpose and what is likely to change next: this is the structure's niche of changeability. *(assumption; The author's steps (steps.md), step 12.)* <!-- k-write-solution-7 -->

**Parameters:** work_size (the size of the work, which sets how many solutions it needs and how much each says)

**Inputs:** intent (from Define the intent), problems (from Write the problems), ideals (from Write the ideals), existing_solutions (candidates for the need, each with its purpose, problems and ideals)

**Outputs:** solution (every field of the solution template), interface (the named parameters, inputs, outputs and effects, with which stay stable), adaptation (the existing solution applied, if any, with the parameters that fit it), split_decision (whether a part became a sub-intent or a separate solution, and why)

**Effects:** Applies an existing solution to the intent where one fits, and records which; asks a person only where the choice sets direction.

**Usage notes:** Consider existing solutions first, and write a new one only for what none of them does.

**Application question:** What would address these problems toward these ideals, and does a solution already do it?

**Problem ids:**
- [prob-solution-reinvented-or-underspecified](#prob-solution-reinvented-or-underspecified) (Solution reinvented or underspecified)

**Ideal ids:**
- [ideal-solution-ready-to-carry-out](#ideal-solution-ready-to-carry-out) (Solution ready to carry out)

**Metric ids:**
- [metric-write-solution](#metric-for-write-the-solution)

**Implementations:**
- [apply-or-write](#write-solutionapply-or-write) (Consider Existing Solutions, Then Write the Rest)
- [write-new](#write-solutionwrite-new) (Write the Solution From the Intent Alone)

**Selected:** [apply-or-write](#write-solutionapply-or-write) (Consider Existing Solutions, Then Write the Rest)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-write-solution](#metric-for-write-the-solution)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Interface name, Governs metric ids.

## Implementations

### write-solution:apply-or-write

<!-- esoi-base: name=11a5236c description=768d7a9b advantages=01385fe2 disadvantages=cc1b6462 artifacts=e16a89ff solution_id=736ffdfd uses_solution_ids=e8e7baec -->

**Name:** Consider Existing Solutions, Then Write the Rest

**Description:** The AI considers existing solutions with the intent's problems and ideals, applies one where it fits, and writes the remainder as a solution with an interface, milestones and knowledge, recording what it applied and the parameters.

**Advantages:** Because existing solutions are considered first, structure is reused and not rebuilt. Because the interface is named, the next step's inputs are the previous step's outputs.

**Disadvantages:** Its result is only as good as the specification of the existing solutions it finds.

**Artifacts:**
- Applied by hand or by an AI from the section of the skill's steps named Write the solution

**Solution id:** [write-solution](#write-solution) (Write the solution)

**Uses solution ids:**
- [solution-consideration](../../../understanding/solution_consideration/SPECS.md#solution-consideration) (Consider existing solutions)
- [find-applicable-solution](../../../understanding/find_applicable_solution/SPECS.md#find-applicable-solution) (Find an applicable solution)
- [solution-relevance](../../../understanding/solution_relevance/SPECS.md#solution-relevance) (Identify relevant solutions)
- [library-adoption](../../../structure/library_adoption/SPECS.md#library-adoption) (Adopt solutions defined elsewhere)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### write-solution:write-new

<!-- esoi-base: name=e178702e description=ab8af17d advantages=39c27f84 disadvantages=e201950f solution_id=736ffdfd baseline=02a0f4be -->

**Name:** Write the Solution From the Intent Alone

**Description:** The AI writes the solution from the intent's problems and ideals and does not look for existing solutions.

**Advantages:** It is direct and needs no search.

**Disadvantages:** Existing structure is rebuilt, and the new solution competes with it without anyone noticing.

**Solution id:** [write-solution](#write-solution) (Write the solution)

**Baseline:** 2026-12-18: the baseline of writing without considering existing solutions, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Write the solution

<!-- esoi-base: cascading_conditionals=c472506a formula=fc57e38a solution_ids=736ffdfd measuring_solution_ids=6f039266 run_policy_ids=a8083038 cascading_conditionals_instruction=c3903b9e cascading_conditionals_pass=7c6afb3a cascading_conditionals_when=da7eab5d -->

**Metric id:** metric-write-solution · **Measures:** [write-solution](#write-solution)

**Formula:** [(measure-field-rating, 0.5), (measure-solution-applicability, 0.5)]

> **Measured by:**
>
> - **Rate a field against its definition** ([measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating)): Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
> - **Measure solution applicability** ([measure-solution-applicability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability)): Tell those about to create something whether an existing solution could already do the job.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would apply an existing solution where one fits and write the rest with its interface, milestones and knowledge.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-solution [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One solution is written for an intent with a known existing solution that fits.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-solutions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty solutions are written, some with an existing solution that fits and some with none.
  - **Pass:** Every case passes.
  - **When:** After the one-solution stage passes.

**Solution ids:**
- [write-solution](#write-solution) (Write the solution)

**Measuring solution ids:**
- [measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating) (Rate a field against its definition)
- [measure-solution-applicability](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-solution-applicability) (Measure solution applicability)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
