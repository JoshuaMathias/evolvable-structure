# Specifications of review_the_impact_of_a_change

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Solutions

### review-the-impact-of-a-change

<!-- esoi-base: name=ce4777be approach=b0b85cae purpose=41da53d4 description=0bd9a281 out_of_scope=03d58f44 measures_of_success=ea1095e0 milestones=3fc90efc parameters=903ea500 inputs=5baff6d2 outputs=044e70a3 effects=ae2da795 problem_ids=1c890d80 ideal_ids=357834a0 metric_ids=580f354e implementations=3be59171 authoritative_metric_id=580f354e milestones_sentence=271dec79 -->

> Chosen now: [Link walk with recorded reviews](#review-the-impact-of-a-changelink-walk) (it is the one selected).

**Name:** Review the impact of a change

**Approach:** Walk the links from the changed specification to what depends on it, nearest first, record a review on each dependent solution and intent with why, and close each with what was decided.

**Purpose:** Make sure what depends on a specification is looked at when it changes.

**Description:** A change to an ideal, a problem, a solution or a metric can leave what depends on it no longer fitting, and nobody sees which dependents. The dependency walk lists them by distance with the command that reviews each, records a review on each with why it changed, so `esoi next` returns it, and closes it with what the owner decided. Nothing is rewritten for the owner.

**Out of scope:** Deciding what to change in a dependent, and the change itself.

**Measures of success:** The share of changes after which every dependent was reviewed, and the share of reviews closed with a recorded decision.

**Milestones:**
- walk-and-record
  - **Sentence:** Walk and record.
- reviews-closed
  - **Sentence:** Reviews closed.

**Parameters:** None.

**Inputs:**
- change
- why

**Outputs:**
- dependents (nearest first, each with its review command)
- review (a record on each dependent until closed)

**Effects:** Writes a REVIEW item as knowledge on each dependent solution and intent, and a REVIEWED item when it is closed.

**Problem ids:**
- [prob-change-reach-unknown](../../SPECS.md#prob-change-reach-unknown) (Reach of a change unknown)
- [prob-dependents-unaware-of-change](../../../SPECS.md#prob-dependents-unaware-of-change) (Unseen dependencies)

**Ideal ids:**
- [ideal-lasting-progress](../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

**Metric ids:**
- [metric-review-the-impact-of-a-change](#metric-for-review-the-impact-of-a-change)

**Implementations:**
- [link-walk](#review-the-impact-of-a-changelink-walk) (Link walk with recorded reviews)

**Authoritative metric id:** [metric-review-the-impact-of-a-change](#metric-for-review-the-impact-of-a-change)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### review-the-impact-of-a-change:link-walk

<!-- esoi-base: name=09213d83 description=9ea71c85 advantages=9fe509dd disadvantages=a718936d artifacts=680ab517 solution_id=cc2c9d21 uses_solution_ids=b4c2e16c -->

**Name:** Link walk with recorded reviews

**Description:** `esoi affects ID [--why TEXT --apply]` follows the link columns outward to four steps, `esoi reviewed ID --of CHANGED --why TEXT --apply` closes a review, and `esoi next` returns the open review as an act.

**Advantages:** It needs no new store (the reviews are knowledge on the dependent) and works on any specification.

**Disadvantages:** It follows declared links only, so a dependency nobody wrote down is not found, and it does not look at recorded results made stale.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/review_the_impact_of_a_change/trace.py](trace.py)

**Solution id:** [review-the-impact-of-a-change](#review-the-impact-of-a-change) (Review the impact of a change)

**Uses solution ids:**
- [evolve-code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Review the impact of a change

<!-- esoi-base: purpose=9822b6dd cascading_conditionals=4c72a453 formula=740fdc59 expiration=fd3abcb9 solution_ids=cc2c9d21 measuring_solution_ids=f9028ead parameters=3caed2ce cascading_conditionals_instruction=e3d00057 -->

**Metric id:** metric-review-the-impact-of-a-change · **Measures:** [review-the-impact-of-a-change](#review-the-impact-of-a-change)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of dependents of a changed specification that were reviewed with a recorded decision.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [review-the-impact-of-a-change](#review-the-impact-of-a-change) (Review the impact of a change)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: a dependent of a changed specification was reviewed and the decision recorded. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
