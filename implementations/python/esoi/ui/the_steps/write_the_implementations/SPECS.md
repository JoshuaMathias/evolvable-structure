# Specifications of write_the_implementations

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-implementation-without-alternative

<!-- esoi-base: name=979ac365 description=b4df49d4 who_has_it=1b49a4d8 significance=a51675e6 impediment=061c74ac constraints=e4f1f191 workarounds=7ffd1a82 solution_ids=19618df7 ideal_ids=07a592bf -->

**Name:** Implementation without alternative

**Description:** A solution has one implementation and no other to compare it with, so the one written is used whether or not it is best.

**Who has it:** Owners, and the AIs and people who choose what to build.

**Significance:** Without an alternative a metric has no choice to make, so a weak implementation stays and a better idea goes untried.

**Impediment:** One plan feels sufficient, and an alternative looks like extra work before the first has been built.

**Constraints:** Every solution has at least one alternative; the alternative competes on the same metric.

**Workarounds:** Building the one plan and comparing it with an impression.

**Solution ids:**
- [write-implementations](#write-implementations) (Write the implementations)

**Ideal ids:**
- [ideal-alternatives-compete](#ideal-alternatives-compete) (Alternatives compete)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Ideals

### ideal-alternatives-compete

<!-- esoi-base: name=eb5b8853 principle=1196a4a2 state_description=473d3e6c hints_of_measurement=652df83f problem_ids=514a2b0e solution_ids=19618df7 -->

**Name:** Alternatives compete

**Principle:** The way in use for each job is the best of those tried, and what the choice rests on can be read.

**State description:** I look at any job and can read which ways of doing it have been tried and how each scored, and the way in use is the best of them. When a better way is proposed, it comes with numbers beside it, and a new idea is welcome because it can be tried at small cost.

**Hints of measurement:** The share of solutions with at least one alternative; the share of alternatives that have been measured.

**Problem ids:**
- [prob-implementation-without-alternative](#prob-implementation-without-alternative) (Implementation without alternative)

**Solution ids:**
- [write-implementations](#write-implementations) (Write the implementations)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### write-implementations

<!-- esoi-base: name=970c27f1 approach=9e93eaaf purpose=0ac7c14d description=0872ed6c out_of_scope=9ab640b5 measures_of_success=55ffc0ea milestones=f354b655 limitations=743340f7 knowledge=3b12f86a parameters=789ed8ca inputs=424868da outputs=4b1e53ea effects=0265d52d usage_notes=b2660f65 application_question=776456d4 problem_ids=514a2b0e ideal_ids=07a592bf metric_ids=67a24f5a implementations=9e2a8893 selected=74f44413 parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=67a24f5a milestones_sentence=84cda85a -->

> Chosen now: [Planned Implementation and an Alternative](#write-implementationsplanned-plus-alternative) (it is the one selected).

**Name:** Write the implementations

**Approach:** Write the implementation planned for a solution and at least one alternative to compete with it on the same metric, using a simple one such as do nothing when there is no second idea.

**Purpose:** Give each solution more than one way to do its job, so that a measurement and not a preference decides.

**Description:** With one implementation there is nothing for a metric to decide between, so the plan stays whether or not it is best. Writing the planned implementation and at least one alternative, including a simple one such as do nothing or the current way, lets the same metric choose by measurement, and the alternative wins when the metric says so.

**Out of scope:** Building, measuring or choosing between implementations.

**Measures of success:** Whether each implementation meets its definition, and the share of solutions with a planned implementation and at least one alternative that competes on the same metric. The measure of written implementations gives equal shares to how well each meets its definition and to the share of solutions that have a planned implementation and an alternative competing on the same metric.

**Milestones:**
- alternative-present-one [metric=metric-write-implementations@tier-3]
  - **Sentence:** One solution has a planned implementation and an alternative.
- alternatives-present-thirty [metric=metric-write-implementations@tier-4]
  - **Sentence:** Thirty solutions have a planned implementation and an alternative.

**Limitations:** An alternative that is only a baseline shows the planned one beats doing nothing, and not that it is the best that could be found.

**Knowledge:**
- Writing the implementations is an AI step, with at least one alternative such as do nothing. Building, measuring, selecting, improving and retiring are covered by Measure implementations on real cases, Promote the best implementation and Explore alternatives. *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI.)* <!-- k-write-implementations-1 -->
- Not every alternative needs to be built in full before it is measured once. *(assumption; The author's steps.)* <!-- k-write-implementations-2 -->
- Each solution has the implementation you plan plus at least one alternative to compare it against. When there is no second idea yet, use a simple one such as do nothing or the current way: it competes on the same metric like any other, and wins when the metric says so. *(assumption; The author's steps (steps.md), step 16.)* <!-- k-write-implementations-3 -->

**Parameters:** work_size (the size of the work, which sets how many alternatives each solution has)

**Inputs:** solution (its interface and milestones, from Write specifications), metric (the authoritative metric and its cases, from Write specifications)

**Outputs:** implementations (each with its name, what it is, its advantages and its disadvantages), alternatives (at least one alternative to the planned implementation, such as do nothing), ready_to_measure (whether each implementation can be run on the metric's cases behind the solution's interface)

**Effects:** None beyond the specifications written.

**Usage notes:** Run it after the specifications are confirmed, and not as part of the loop that writes them. It is driven by the intent's next milestone across all of its solutions. Write the alternative before the first build, so the first run already has something to beat. Ask of each solution: what is the planned way to do this, and what is at least one other way it should compete with?

**Application question:** How much is it worth looking for a better way than the first one?

**Problem ids:**
- [prob-implementation-without-alternative](#prob-implementation-without-alternative) (Implementation without alternative)

**Ideal ids:**
- [ideal-alternatives-compete](#ideal-alternatives-compete) (Alternatives compete)

**Metric ids:**
- [metric-write-implementations](#metric-for-write-the-implementations)

**Implementations:**
- [planned-plus-alternative](#write-implementationsplanned-plus-alternative) (Planned Implementation and an Alternative)
- [plan-only](#write-implementationsplan-only) (Planned Implementation Only)

**Selected:** [planned-plus-alternative](#write-implementationsplanned-plus-alternative) (Planned Implementation and an Alternative)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-write-implementations](#metric-for-write-the-implementations)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Interface name, Governs metric ids.

## Implementations

### write-implementations:planned-plus-alternative

<!-- esoi-base: name=364796c2 description=007f6d90 advantages=ca4a6bf8 disadvantages=dd1e4c08 artifacts=ff3d7cba solution_id=19618df7 uses_solution_ids=87353973 -->

**Name:** Planned Implementation and an Alternative

**Description:** The AI writes the planned implementation and at least one alternative, with a baseline such as do nothing where there is no second idea, each with its advantages and disadvantages.

**Advantages:** Because an alternative is always present, the metric always has something to decide between. Because a baseline is allowed, an alternative never waits for a second idea.

**Disadvantages:** A baseline alternative does not show that a better one exists.

**Artifacts:**
- Applied by hand or by an AI from the section of the skill's steps named Write the implementations

**Solution id:** [write-implementations](#write-implementations) (Write the implementations)

**Uses solution ids:**
- [brainstorm-specifications](../../../understanding/brainstorm_specifications/SPECS.md#brainstorm-specifications) (Brainstorm specifications)
- [alternative-exploration](../../../optimization/alternative_exploration/SPECS.md#alternative-exploration) (Explore alternatives)
- [evolve-way-of-working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### write-implementations:plan-only

<!-- esoi-base: name=72aed4a1 description=5c24936b advantages=74d1a7a9 disadvantages=214505c2 solution_id=19618df7 baseline=56ac0522 -->

**Name:** Planned Implementation Only

**Description:** Only the planned implementation is written.

**Advantages:** It is the least to write.

**Disadvantages:** Nothing competes with it, so the metric cannot choose.

**Solution id:** [write-implementations](#write-implementations) (Write the implementations)

**Baseline:** 2026-12-18: the baseline of one implementation, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Write the implementations

<!-- esoi-base: cascading_conditionals=c472506a formula=321dba7e solution_ids=19618df7 measuring_solution_ids=7a0f7973 run_policy_ids=a8083038 cascading_conditionals_instruction=136a0291 cascading_conditionals_pass=7c6afb3a cascading_conditionals_when=da7eab5d parameters=491999f9 -->

**Metric id:** metric-write-implementations · **Measures:** [write-implementations](#write-implementations)

**Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]

> **Measured by:**
>
> - **Rate a field against its definition** ([measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating)): Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would give each solution a planned implementation and an alternative that competes on its metric.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-solution [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One solution's implementations are written and checked.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-solutions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty solutions' implementations are written and checked.
  - **Pass:** Every case passes.
  - **When:** After the one-solution stage passes.

**Solution ids:**
- [write-implementations](#write-implementations) (Write the implementations)

**Measuring solution ids:**
- [measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating) (Rate a field against its definition)
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Rate a field against its definition** ([measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating))
  - **Question:** How good does something written have to be before you'd leave it as it is?
  - **Answer:** Sufficient line: Sound on the scale specification-quality, for each field an implementation has. Holder: ai or human.
- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the solution has the implementation planned and at least one alternative that can be measured on the same metric. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
