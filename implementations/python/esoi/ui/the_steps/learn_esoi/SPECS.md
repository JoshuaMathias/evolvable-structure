# Specifications of learn_esoi

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-newcomer-misapplies-esoi

<!-- esoi-base: name=04a1f188 description=2612ac63 who_has_it=84a96364 significance=8d1e9c1b impediment=64e4b9a6 constraints=fa34a5f8 workarounds=e7eea1b1 solution_ids=b98c2d17 ideal_ids=9559d5f8 -->

**Name:** Newcomers misapply ESOI

**Description:** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.

**Who has it:** People and AIs applying ESOI for the first time.

**Significance:** A misplaced item is not caught by the structure check, which only sees links, so the error spreads to everything written under it.

**Impediment:** The types resemble each other in everyday words, and each is easy to read as one already known.

**Constraints:** Learn it once, in a time a newcomer can give before starting on real work, without a person at hand each time.

**Workarounds:** Copying an existing intent's specifications, which transfers its wording and not the understanding.

**Solution ids:**
- [learn-esoi](#learn-esoi) (Learn ESOI)

**Ideal ids:**
- [ideal-newcomer-applies-correctly](#ideal-newcomer-applies-correctly) (Correct first application)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

## Ideals

### ideal-newcomer-applies-correctly

<!-- esoi-base: name=0fb203c7 principle=d8d88034 state_description=b4939ace hints_of_measurement=b82efc16 problem_ids=488d36db solution_ids=b98c2d17 -->

**Name:** Correct first application

**Principle:** A newcomer's first application of ESOI is correct, so what they build on is sound from the start.

**State description:** A newcomer sits down with a small piece of their own work and writes it as an intent. Each item they write is the kind it is called: the problem names what is true today, the ideal names a state, the solution names a way. A reviewer reading it finds nothing to move from one type to another, and the newcomer starts their next intent without rereading the templates.

**Hints of measurement:** The share of first applications a reviewer finds correct; the number of items moved from one type to another.

**Problem ids:**
- [prob-newcomer-misapplies-esoi](#prob-newcomer-misapplies-esoi) (Newcomers misapply ESOI)

**Solution ids:**
- [learn-esoi](#learn-esoi) (Learn ESOI)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### learn-esoi

<!-- esoi-base: name=23a2c39b approach=852f2f03 purpose=1452fc49 description=9ad2dc06 out_of_scope=077e088f measures_of_success=3ee6d319 milestones=ead59e09 limitations=f49c88bd knowledge=ae0d5cff parameters=2243e72b inputs=0093fa48 outputs=256997b5 effects=67dac4bb usage_notes=9585d2c8 application_question=9786aab6 problem_ids=488d36db ideal_ids=9559d5f8 metric_ids=27b03c7b implementations=cfb010ba selected=d1aea0c8 parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=27b03c7b milestones_sentence=1444cb9a -->

> Chosen now: [Read, Then Try One Small Intent](#learn-esoiguided-reading) (it is the one selected).

**Name:** Learn ESOI

**Approach:** Teach what each specification type is, is not and connects to, and which of risks, uncertainties and opportunities it carries, so that no problem is written as a task and no solution as code.

**Purpose:** Give a newcomer the understanding to apply ESOI correctly the first time.

**Description:** A newcomer who has read the specification types still mistakes one for another, so what they write looks complete and is not. Learning ESOI once, on one small intent of their own, with a reviewer who corrects type by type, shows each boundary while a mistake is cheap, and every intent the newcomer applies ESOI to afterward starts from sound understanding and not from copying. It is done once per person or AI, so its cost is not paid again for each intent.

**Out of scope:** Applying ESOI to a particular intent, which is done as many times as there are intents.

**Measures of success:** The share of newcomers whose first application of ESOI is correct, with the time and attention it took them. The weighted measure of whether newcomers apply ESOI correctly after learning it. Most weight goes to whether the first application is correct, since that is the purpose; the rest to the owner's time and attention it took, so a correct result bought with much help scores less.

**Milestones:**
- first-intent-correct [metric=metric-learn-esoi@tier-3]
  - **Sentence:** A newcomer's first small intent is judged correct by a reviewer.
- correct-without-help [metric=metric-learn-esoi@tier-4]
  - **Sentence:** Thirty simulated newcomers apply ESOI correctly with little help.

**Limitations:** Reading and one small trial show whether a type is understood, not whether the newcomer will keep applying it under pressure of time.

**Knowledge:**
- A newcomer learns ESOI once, before the first intent, and not as part of the order applied to each intent. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI (Learning ESOI, steps 2 and the learning side of 3, is its own solution done once, with the metric that a newcomer then applies ESOI correctly, and is not part of the per-intent flow).)* <!-- k-learn-esoi-1 -->
- An intent brings insights on risks, uncertainties and opportunities: risks are addressed by the disadvantages of implementations and metrics, uncertainties by metrics, opportunities by solutions. Read what each type is, what it is not and what it connects to, so problems are not written as tasks and solutions are not written as code. *(assumption; The author's steps (steps.md), step 2.)* <!-- k-learn-esoi-2 -->

**Parameters:** newcomer_kind (a person or an AI, and what they have already applied)

**Inputs:** newcomer (who is learning, and what they have applied before), guidance (the specification templates and principles to read)

**Outputs:** understanding (for each specification type, what it is, what it is not and what it connects to, in the newcomer's words), first_application (one small intent specified by the newcomer, with each place a reviewer found a problem written as a task, a solution as code or an ideal as a tool)

**Effects:** None beyond the newcomer's own notes and the small intent they wrote.

**Usage notes:** Done once per person or AI. After it, each new intent starts at its definition.

**Application question:** Who is applying ESOI for the first time, and what have they applied it to so far?

**Problem ids:**
- [prob-newcomer-misapplies-esoi](#prob-newcomer-misapplies-esoi) (Newcomers misapply ESOI)

**Ideal ids:**
- [ideal-newcomer-applies-correctly](#ideal-newcomer-applies-correctly) (Correct first application)

**Metric ids:**
- [metric-learn-esoi](#metric-for-learn-esoi)

**Implementations:**
- [guided-reading](#learn-esoiguided-reading) (Read, Then Try One Small Intent)
- [read-only](#learn-esoiread-only) (Read the Templates Only)

**Selected:** [guided-reading](#learn-esoiguided-reading) (Read, Then Try One Small Intent)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-learn-esoi](#metric-for-learn-esoi)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Interface name, Governs metric ids.

## Implementations

### learn-esoi:guided-reading

<!-- esoi-base: name=d0902cb8 description=18ac06cf advantages=57dba7b1 disadvantages=c3eedd02 artifacts=8496d339 solution_id=b98c2d17 -->

**Name:** Read, Then Try One Small Intent

**Description:** Each type is read in the templates and explained by what it is not and what it connects to, and the newcomer then writes one small intent of their own, which a reviewer corrects type by type before the newcomer starts real work.

**Advantages:** Because the reading is tried at once on the newcomer's own work, a misunderstood type shows while it is cheap to fix. Because the reviewer corrects by type, the newcomer learns the boundaries and not only the definitions.

**Disadvantages:** It needs a reviewer's time for the first intent, and a newcomer can write a small intent correctly without having met the harder cases.

**Artifacts:**
- Applied by hand or by an AI from the section of the skill's steps named Learn ESOI

**Solution id:** [learn-esoi](#learn-esoi) (Learn ESOI)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### learn-esoi:read-only

<!-- esoi-base: name=09843682 description=e14c088f advantages=6d3ac8b6 disadvantages=d18734b7 solution_id=b98c2d17 baseline=705a4090 -->

**Name:** Read the Templates Only

**Description:** The newcomer reads the specification templates and principles and begins on a real intent.

**Advantages:** It costs no reviewer time and begins real work at once.

**Disadvantages:** Nothing shows a misunderstood type until it has spread through the intent's specifications.

**Solution id:** [learn-esoi](#learn-esoi) (Learn ESOI)

**Baseline:** 2026-12-18: the baseline of reading with no trial, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Learn ESOI

<!-- esoi-base: cascading_conditionals=3472c274 formula=19424ba1 solution_ids=b98c2d17 measuring_solution_ids=d1e246bc run_policy_ids=a8083038 cascading_conditionals_instruction=31ac8a77 cascading_conditionals_pass=6dc9d5d7 cascading_conditionals_when=dcfadedc -->

**Metric id:** metric-learn-esoi · **Measures:** [learn-esoi](#learn-esoi)

**Formula:** [(measure-success-share, 0.7), (measure-adoption-effort, 0.3)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
> - **Measure application effort** ([measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely a newcomer who followed it would then apply ESOI correctly.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-newcomer [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One newcomer learns by the implementation and writes one small intent, which a reviewer judges.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-newcomers [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty newcomers, simulated AIs of differing background, do the same and a reviewer judges each first application.
  - **Pass:** Every case passes.
  - **When:** After the one-newcomer stage passes.

**Solution ids:**
- [learn-esoi](#learn-esoi) (Learn ESOI)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)
- [measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
