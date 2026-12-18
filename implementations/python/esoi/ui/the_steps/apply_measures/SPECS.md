# Specifications of apply_measures

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-best-undefined-before-build

<!-- esoi-base: name=e802a1c9 description=f01febf3 who_has_it=2b2d7057 significance=a8b84f58 impediment=c2c38fcb constraints=a2c31113 workarounds=a5c9975e solution_ids=c52db084 ideal_ids=ee1385f8 -->

**Name:** Best undefined before build

**Description:** What is built is measured by whatever it happens to do well, because best was not defined first or was defined by a metric written for the occasion.

**Who has it:** Owners, and the AIs and people who build and choose between implementations.

**Significance:** A metric written after an implementation favors it, and a metric written new repeats work that a foundational measure already does and checks.

**Impediment:** Building feels like progress, and a measure written after the build costs less thought at the time.

**Constraints:** The owner confirms each metric and its cases; the metric is a formula over foundational measures that exist, so that it is checked where they are.

**Workarounds:** Judging by impression, or by the metric of the nearest solution.

**Solution ids:**
- [apply-measures](#apply-measures) (Apply measures)

**Ideal ids:**
- [ideal-best-decided-first](#ideal-best-decided-first) (Best decided first)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

## Ideals

### ideal-best-decided-first

<!-- esoi-base: name=d0b88582 principle=cb623c82 state_description=b73eb520 hints_of_measurement=ba521c32 problem_ids=19a3b051 solution_ids=c52db084 -->

**Name:** Best decided first

**Principle:** What is best is decided, as a number, before anything is built to be the best.

**State description:** Before a line of anything is written, I can read what the solution's metric is made of, the cases it will run on and the value each stage needs. When an implementation is later built, nobody asks how it should be judged, and when two are built, the number says which is better.

**Hints of measurement:** The share of solutions whose metric was confirmed before their first implementation; the share of metrics that reuse a foundational measure.

**Problem ids:**
- [prob-best-undefined-before-build](#prob-best-undefined-before-build) (Best undefined before build)

**Solution ids:**
- [apply-measures](#apply-measures) (Apply measures)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### apply-measures

<!-- esoi-base: name=4a874ad1 approach=107f3a03 purpose=22ecbcf5 description=1de341f5 out_of_scope=c8a43cf8 measures_of_success=fba2cbeb milestones=b8d2c00e limitations=acfe917d knowledge=6d45bed3 parameters=2483acc5 inputs=8525452b outputs=0909fffd effects=b7ecb5cd usage_notes=94129439 application_question=6dc7d61c problem_ids=19a3b051 ideal_ids=ee1385f8 metric_ids=adc37640 implementations=4131aabc selected=01b8b0d5 parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=adc37640 milestones_sentence=0cd643db -->

> Chosen now: [Apply Foundational Measures With This Solution's Cases](#apply-measuresapply-foundations) (it is the one selected).

**Name:** Apply measures

**Approach:** State the solution's metric as applications of foundational measuring solutions with this solution's values and cases, and ask the owner to confirm them.

**Purpose:** Decide what best means for a solution, before anything is built to win it.

**Description:** A metric written after something is built favors what was built, and a metric written new repeats what a foundational measure already does and checks. Stating the metric as a formula over foundational measuring solutions, with this solution's values and cases, decides what best means before anything is built to win it, and the metric is checked where those measures are checked. The owner confirms each metric and its cases, since this is where people steer from.

**Out of scope:** Running the metric on any implementation.

**Measures of success:** Whether each metric and its cases meet their definitions, and the share of metrics, drawn as formulas over existing foundational measures, that the owner confirms. The measure of an applied metric gives equal shares to how well its fields meet their definitions and to the share of metrics, built from existing foundational measures, that the owner confirms.

**Milestones:**
- metric-confirmed-one [metric=metric-apply-measures@tier-3]
  - **Sentence:** One solution's metric is confirmed by its owner.
- metrics-confirmed-thirty [metric=metric-apply-measures@tier-4]
  - **Sentence:** Thirty solutions' metrics are confirmed and built from existing foundational measures.

**Limitations:** A metric confirmed by the owner is the owner's definition of best, which may later disagree with the outcome in the real world.

**Knowledge:**
- Applying measures is a human-confirmed step: the metric is applications of foundational measuring solutions with this solution's values and cases, and a person confirms it. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI (Apply measures; whether a metric tells good from bad belongs to the foundational measures and not to a step here).)* <!-- k-apply-measures-1 -->
- Metrics come before implementations so that best is decided before anything is built to win it. *(assumption; The author's steps: the order goes from why to what to how.)* <!-- k-apply-measures-2 -->
- Every metric outputs a number, so there are no kinds of metric: a rule that holds or does not is a pass rate, combinable with cost and time. A solution with more than one metric names one as authoritative, measuring the distance to its ideals. Write the cases now, including cases where the right result is to do less. The main solution's metric measures the outcome in the real world, not only task completion. Write down what the metric cannot see. *(assumption; The author's steps (steps.md), step 13.)* <!-- k-apply-measures-3 -->
- Where it costs to run, order its cascading conditionals cheapest first, each with the value needed to move on: a stage that costs nothing, then one case or an end-to-end run, then more cases, and last the most objective measure. Every stage is the same single number at higher fidelity. A person confirms each metric and its cases. *(assumption; The author's steps (steps.md), step 13.)* <!-- k-apply-measures-4 -->
- Decide when the metric is run, and for any run that costs money write the estimate, a staged sample (3, then 10, then 30 cases) and who approves the spend. Say what makes a result expire, such as an implementation that changed or a dataset that aged. *(assumption; The author's steps (steps.md), step 14.)* <!-- k-apply-measures-5 -->

**Parameters:** work_size (the size of the work, which sets how many cases and cascade stages the metric has)

**Inputs:** solution (its measures of success, interface and milestones, from Write specifications), ideals (the ideals the solution works toward, from Write specifications), measuring_solutions (the foundational measuring solutions that exist, each with its parameters and outputs)

**Outputs:** metric (the authoritative metric as a formula over named foundational measuring solutions, with their weights and this solution's parameters), cases (each with its inputs and what a good result looks like, including cases where the right result is to do less), cascade (the stages, cheapest first, each with the value needed to move on), blind_spots (what the metric cannot see), confirmation (the owner's confirmation of the metric and the cases)

**Effects:** Asks the owner to confirm each metric and its cases.

**Usage notes:** Write the metric before any implementation is written, so that best is decided first.

**Application question:** What would show that this solution is best, and on which cases?

**Problem ids:**
- [prob-best-undefined-before-build](#prob-best-undefined-before-build) (Best undefined before build)

**Ideal ids:**
- [ideal-best-decided-first](#ideal-best-decided-first) (Best decided first)

**Metric ids:**
- [metric-apply-measures](#metric-for-apply-measures)

**Implementations:**
- [apply-foundations](#apply-measuresapply-foundations) (Apply Foundational Measures With This Solution's Cases)
- [metric-after](#apply-measuresmetric-after) (Write the Metric After the First Build)

**Selected:** [apply-foundations](#apply-measuresapply-foundations) (Apply Foundational Measures With This Solution's Cases)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-apply-measures](#metric-for-apply-measures)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Interface name, Governs metric ids.

## Implementations

### apply-measures:apply-foundations

<!-- esoi-base: name=1821e0e0 description=d7795e1e advantages=2cfc3a7c disadvantages=13805329 artifacts=a1293488 solution_id=c52db084 -->

**Name:** Apply Foundational Measures With This Solution's Cases

**Description:** The AI writes the metric as a formula over foundational measuring solutions, sets their parameters to this solution's values, writes cases including do-less cases, orders the cascade cheapest first, and asks the owner to confirm.

**Advantages:** Because it applies foundational measures, the metric is checked where they are and not here. Because best is written before any build, no implementation is written to win a metric chosen after.

**Disadvantages:** It depends on a foundational measure existing for what the solution is for.

**Artifacts:**
- Applied by hand or by an AI from the section of the skill's steps named Apply measures

**Solution id:** [apply-measures](#apply-measures) (Apply measures)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### apply-measures:metric-after

<!-- esoi-base: name=91d3962d description=a354f70f advantages=49d63640 disadvantages=37a8c20c solution_id=c52db084 baseline=42e14a59 -->

**Name:** Write the Metric After the First Build

**Description:** The metric is written once an implementation exists, from what that implementation does well.

**Advantages:** It is easy to write because what it measures is in front of the writer.

**Disadvantages:** The metric favors the implementation it was written from.

**Solution id:** [apply-measures](#apply-measures) (Apply measures)

**Baseline:** 2026-12-18: the baseline of defining best after building, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Apply measures

<!-- esoi-base: cascading_conditionals=c472506a formula=321dba7e solution_ids=c52db084 measuring_solution_ids=7a0f7973 run_policy_ids=a8083038 cascading_conditionals_instruction=94beb0d0 cascading_conditionals_pass=7c6afb3a cascading_conditionals_when=da7eab5d -->

**Metric id:** metric-apply-measures · **Measures:** [apply-measures](#apply-measures)

**Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]

> **Measured by:**
>
> - **Rate a field against its definition** ([measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating)): Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would produce a metric the owner confirms that is a formula over existing foundational measures with this solution's values and cases.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-solution [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One solution's metric is applied and the owner is asked.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-solutions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty solutions' metrics are applied and confirmed by their owners.
  - **Pass:** Every case passes.
  - **When:** After the one-solution stage passes.

**Solution ids:**
- [apply-measures](#apply-measures) (Apply measures)

**Measuring solution ids:**
- [measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating) (Rate a field against its definition)
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
