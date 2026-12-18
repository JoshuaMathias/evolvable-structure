# Specifications of write_the_ideals

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-ideals-leave-problems-unopposed

<!-- esoi-base: name=a60f1f16 description=c2f4c61f who_has_it=b9ae3ef4 significance=80c21885 impediment=b46d3ede constraints=d3fb20f4 workarounds=1d35d39b solution_ids=2846f15f ideal_ids=a833e6b6 -->

**Name:** Ideals leave problems unopposed

**Description:** Ideals are written as means, or too few are written, so a critical problem has no direction of improvement that opposes it and progress against it goes unmeasured.

**Who has it:** Owners, and the AIs and people who write solutions toward the ideals.

**Significance:** A critical problem with no ideal has no measure of progress, so solutions tend to be chosen by what is easy to build, and a means written as an ideal makes a solution that differs seem wrong.

**Impediment:** A means is easier to name than a state, and a problem that no ideal opposes is not flagged.

**Constraints:** Absolutes are expected in an ideal; the owner confirms each ideal, since it sets the direction.

**Workarounds:** A wish list of features.

**Solution ids:**
- [write-ideals](#write-ideals) (Write the ideals)

**Ideal ids:**
- [ideal-every-critical-problem-opposed](#ideal-every-critical-problem-opposed) (Every critical problem opposed)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

## Ideals

### ideal-every-critical-problem-opposed

<!-- esoi-base: name=64a87487 principle=1ff63053 state_description=bb82e756 hints_of_measurement=115e8f57 problem_ids=b27cb8a8 solution_ids=2846f15f -->

**Name:** Every critical problem opposed

**Principle:** Every critical problem is opposed by an ideal, which states what is wanted and not how to get it.

**State description:** I lay the problems on one side of a table and the ideals on the other and draw a line from each critical problem to an ideal that opposes it. No critical problem is without a line. Each ideal reads as a place I would like to be, and none names a tool I would have to use to get there.

**Hints of measurement:** The share of critical problems opposed by an ideal; the number of ideals later found to be means.

**Problem ids:**
- [prob-ideals-leave-problems-unopposed](#prob-ideals-leave-problems-unopposed) (Ideals leave problems unopposed)

**Solution ids:**
- [write-ideals](#write-ideals) (Write the ideals)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### write-ideals

<!-- esoi-base: name=69402687 approach=24454e62 purpose=1ccad02b description=61cd07cb out_of_scope=1c73fa42 measures_of_success=47d6cfb2 milestones=c395a06a limitations=f6e1736e knowledge=71a29418 parameters=495aec9d inputs=dd463a0f outputs=867e9de5 effects=e934ee75 usage_notes=af90bfca application_question=7d1dcc9b problem_ids=b27cb8a8 ideal_ids=a833e6b6 metric_ids=99cf24cc implementations=4ccf98fe selected=f6283e70 parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=99cf24cc milestones_sentence=9df47605 -->

> Chosen now: [Draft the Ideals, Then Check Coverage](#write-idealsdraft-with-coverage) (it is the one selected).

**Name:** Write the ideals

**Approach:** Draft one ideal for each direction of improvement as the state wanted, and check that every critical problem is opposed by at least one ideal, asking the owner to confirm both.

**Purpose:** Say what better would be, as a state that whoever is affected would recognize, and leave no critical problem unopposed.

**Description:** Ideals written as features leave the direction of improvement unstated, and problems no ideal opposes are never measured. Writing each ideal as the state wanted, seen by whoever is affected, and checking that every critical problem is opposed by one, gives every solution a direction and every critical problem a measure of progress. The owner confirms them because they set the direction that the rest of the work answers to.

**Out of scope:** Naming how an ideal will be reached.

**Measures of success:** Whether each ideal meets its definition and is a state and not a means, and the share of critical problems opposed by an ideal or moved with a reason. The weighted measure of written ideals: how well each meets its definition as a state (0.5) and the share of critical problems opposed by an ideal or moved with a reason (0.5), the two things the step is for.

**Milestones:**
- covered-one [metric=metric-write-ideals@tier-3]
  - **Sentence:** One intent's ideals are confirmed by the owner and every critical problem is opposed.
- covered-thirty [metric=metric-write-ideals@tier-4]
  - **Sentence:** Thirty intents' ideals meet their definitions and cover their critical problems.

**Limitations:** A check that every problem is opposed cannot say whether the opposing ideal is the right one.

**Knowledge:**
- Writing the ideals is a step for the owner, with the coverage check: an AI drafts it and asks. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI (Write the ideals is a human step with the coverage check that every critical problem is opposed; a separate coverage step is dropped).)* <!-- k-write-ideals-1 -->
- An ideal is the state you want, seen by whoever is affected; absolutes are expected here, since it is the limit case. It is never a means: a tool, mechanism, component or role (use one router, build a dashboard) is a solution. *(assumption; The author's steps (steps.md), step 8.)* <!-- k-write-ideals-2 -->
- Every critical problem is opposed by at least one ideal. A problem left uncovered gets a new ideal, or moves to probably-won't-be-done with a reason. *(assumption; The author's steps (steps.md), step 9.)* <!-- k-write-ideals-3 -->

**Parameters:** work_size (the size of the work, which sets how many ideals and how much each says)

**Inputs:** intent (from Define the intent), problems (each with its significance, from Write the problems)

**Outputs:** ideals (each with a name, its principle, its state description, its hints of measurement and the problems it opposes), coverage (for each critical problem, the ideals that oppose it), wont_do (each problem moved to the list of what will probably not be done, with its reason)

**Effects:** Asks the owner to confirm each ideal and any problem moved to the list of what will not be done.

**Usage notes:** Run the check again whenever a problem is added.

**Application question:** What would it be like if each of these problems were gone?

**Problem ids:**
- [prob-ideals-leave-problems-unopposed](#prob-ideals-leave-problems-unopposed) (Ideals leave problems unopposed)

**Ideal ids:**
- [ideal-every-critical-problem-opposed](#ideal-every-critical-problem-opposed) (Every critical problem opposed)

**Metric ids:**
- [metric-write-ideals](#metric-for-write-the-ideals)

**Implementations:**
- [draft-with-coverage](#write-idealsdraft-with-coverage) (Draft the Ideals, Then Check Coverage)
- [ideals-only](#write-idealsideals-only) (Write Ideals Without a Coverage Check)

**Selected:** [draft-with-coverage](#write-idealsdraft-with-coverage) (Draft the Ideals, Then Check Coverage)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-write-ideals](#metric-for-write-the-ideals)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Interface name, Governs metric ids.

## Implementations

### write-ideals:draft-with-coverage

<!-- esoi-base: name=bd122c0e description=56282843 advantages=2842eddc disadvantages=1571be73 artifacts=22815068 solution_id=2846f15f -->

**Name:** Draft the Ideals, Then Check Coverage

**Description:** The AI drafts an ideal for each direction of improvement, links each critical problem to the ideal that opposes it, writes a new ideal or a won't-do entry for any left over, and asks the owner to confirm.

**Advantages:** Because coverage is checked against the problems, no critical problem is left without direction. Because the owner confirms, the direction is the owner's.

**Disadvantages:** It rests on which problems are called critical, which only the owner can confirm.

**Artifacts:**
- Applied by hand or by an AI from the section of the skill's steps named Write the ideals

**Solution id:** [write-ideals](#write-ideals) (Write the ideals)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### write-ideals:ideals-only

<!-- esoi-base: name=a3731b49 description=f56a17f7 advantages=d0fc89a3 disadvantages=58570582 solution_id=2846f15f baseline=e7e2654d -->

**Name:** Write Ideals Without a Coverage Check

**Description:** The AI writes ideals from the intent and does not check them against the problems.

**Advantages:** It is quick and reads well.

**Disadvantages:** A critical problem can be left unopposed without anyone noticing.

**Solution id:** [write-ideals](#write-ideals) (Write the ideals)

**Baseline:** 2026-12-18: the baseline of writing ideals without checking coverage, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Write the ideals

<!-- esoi-base: cascading_conditionals=7f6ef259 formula=321dba7e solution_ids=2846f15f measuring_solution_ids=7a0f7973 run_policy_ids=a8083038 cascading_conditionals_instruction=10973219 cascading_conditionals_pass=fc8ffed5 cascading_conditionals_when=6d87945d -->

**Metric id:** metric-write-ideals · **Measures:** [write-ideals](#write-ideals)

**Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]

> **Measured by:**
>
> - **Rate a field against its definition** ([measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating)): Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would produce ideals that are states and that leave no critical problem unopposed.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** The ideals and coverage of one intent are drafted and the owner is asked.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-intents [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** The ideals and coverage of thirty intents are drafted and checked.
  - **Pass:** Every case passes.
  - **When:** After the one-intent stage passes.

**Solution ids:**
- [write-ideals](#write-ideals) (Write the ideals)

**Measuring solution ids:**
- [measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating) (Rate a field against its definition)
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
