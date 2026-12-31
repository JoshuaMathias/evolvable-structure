# Specifications of reach_an_intended_state

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../SPECS.md#structure)

## Solutions

### reach-an-intended-state

<!-- esoi-base: name=adabc655 approach=de2c2390 purpose=a2629843 description=2b6e7954 out_of_scope=cbf9efd2 measures_of_success=4ad4bcf7 milestones=d90b6588 limitations=b8d2f491 parameters=fe3f6534 inputs=d4a84f3f outputs=d9a4343a usage_notes=21f37c84 application_question=89062aaa problem_ids=70d75155 ideal_ids=624188dc metric_ids=3a4e090f implementations=8076b9f6 selected=b11c17aa authoritative_metric_id=3a4e090f milestones_sentence=04509e6b -->

> Chosen now: [Theory-guided Strategy](theory-guided-strategy/SPECS.md#theory-guided-strategy) (it is the one selected).

**Name:** Reach an intended state

**Approach:** Find what the intended state depends on, act on it in the direction that helps, and compare the state reached with the one intended.

**Purpose:** Move something from the state it is in to the state its owner intends.

**Description:** Whoever wants something to be different asks what its state depends on, acts on that, and looks again. This is the root of every strategy: a plan for a harvest, a course of treatment, a business and a person's own development each move something from the state it is in to the state its owner intends.

**Out of scope:** Deciding what is worth intending, which belongs to the owner.

**Measures of success:** How far the state has come toward the one intended, for what its owner spent.

**Milestones:**
- one-owner [metric=metric-reach-an-intended-state@tier-3]
  - **Sentence:** One owner reaches a state they named beforehand.

**Limitations:** A state that depends on what no one can act on is not reached, however good the strategy.

**Parameters:** intended_state (the state the owner wants, in words that say when it is reached), owner (whose intention it is)

**Inputs:** state (as it is now)

**Outputs:** state (as it is once acted on)

**Usage notes:** Name the intended state first. Where a strategy exists already, begin with what it does and ask of each part which cause it acts on.

**Application question:** What do you want to be different, and how will you know that it is?

**Problem ids:**
- [prob-effort-apart-from-intention](../SPECS.md#prob-effort-apart-from-intention) (Effort apart from intention)

**Ideal ids:**
- [ideal-every-step-has-its-reason](theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason) (Reasoned action)

**Metric ids:**
- [metric-reach-an-intended-state](#metric-for-reach-an-intended-state)

**Implementations:**
- [theory-guided-strategy](theory-guided-strategy/SPECS.md#theory-guided-strategy) (Theory-guided Strategy)
- [expert-program](#reach-an-intended-stateexpert-program) (An Expert's Program)
- [trial-and-error](#reach-an-intended-statetrial-and-error) (Trial and Error)

**Selected:** [theory-guided-strategy](theory-guided-strategy/SPECS.md#theory-guided-strategy) (Theory-guided Strategy)

**Authoritative metric id:** [metric-reach-an-intended-state](#metric-for-reach-an-intended-state)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Knowledge:** text` to fill one): Knowledge, Tags, Effects, Specializes, Interface name, Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

## Implementations

### reach-an-intended-state:expert-program

<!-- esoi-base: name=c1587550 description=ec0cc7a9 advantages=b0c5bd47 disadvantages=fc7413b6 artifacts=464130e5 solution_id=3e4e0e92 -->

**Name:** An Expert's Program

**Description:** Someone who has reached the state, or has helped others reach it, says what to do in what order, and it is followed as given.

**Advantages:** Work begins at once, and the parts of the program are known to go together for the one who made it.

**Disadvantages:** Why each part works is seldom said, so a person whose situation differs can't tell what to change.

**Artifacts:**
- in words: a course, a treatment plan or a recipe followed as written

**Solution id:** [reach-an-intended-state](#reach-an-intended-state) (Reach an intended state)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### reach-an-intended-state:trial-and-error

<!-- esoi-base: name=6fd98ca2 description=89cfff92 advantages=54fd3e86 disadvantages=994e56b8 artifacts=980c3bbc solution_id=3e4e0e92 -->

**Name:** Trial and Error

**Description:** Something is tried, its result is noticed, and what helped is kept.

**Advantages:** It needs no explanation and can find what no one expected.

**Disadvantages:** Each trial teaches only about itself. Where a result takes months to show, few trials fit in a life.

**Artifacts:**
- in words: change one thing, notice what follows, keep what helped

**Solution id:** [reach-an-intended-state](#reach-an-intended-state) (Reach an intended state)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Reach an intended state

<!-- esoi-base: cascading_conditionals=b4a36de1 formula=740fdc59 expiration=24dc11b8 solution_ids=3e4e0e92 measuring_solution_ids=f9028ead cascading_conditionals_instruction=066ffcfc cascading_conditionals_pass=c1c12608 cascading_conditionals_when=ca3aacf5 parameters=96f36d5e -->

**Metric id:** metric-reach-an-intended-state · **Measures:** [reach-an-intended-state](#reach-an-intended-state)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective. How likely the implementation is to achieve its purpose is informed by Measure fit with theory, where a theory exists.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before a strategy is begun.
- one-owner [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One owner names a state and a date, and follows the strategy.
  - **Pass:** They reach the state they named.
  - **When:** After the idea tier passes.
- thirty-owners [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty owners across diverse fields do the same.
  - **Pass:** Each reaches the state they named.
  - **When:** After one owner passes.
- hundred-owners [sample=sample:100 | real=yes | gate=all-pass | tier=5]
  - **Instruction:** A hundred owners do the same, covering the fields, situations and lengths of time that matter.
  - **Pass:** Each reaches the state they named, and more often than with the best available alternative.
  - **When:** After thirty owners pass.

**Expiration:** Results expire when the strategy or what the state depends on changes.

**Solution ids:**
- [reach-an-intended-state](#reach-an-intended-state) (Reach an intended state)

**Measuring solution ids:**
- [measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the state that the owner named beforehand is reached by the date they set. Period: from the start of the strategy to that date.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Command, Parent metric ids, Run policy ids.
