# Specifications of pairwise_preference

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../../SPECS.md#optimization)

## Solutions

### pairwise-preference

<!-- esoi-base: name=17fdfd37 approach=6675c37f purpose=13e5f290 description=ad30e376 out_of_scope=681b2444 measures_of_success=80f82362 milestones=ce29fc61 limitations=22dcf575 knowledge=543e0c65 parameters=bd262f7b inputs=52d2726a outputs=c11cfaf2 application_question=85a16b4f specializes=585c7005 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=06fa84db implementations=9a4f51e4 authoritative_metric_id=06fa84db -->

> Chosen now: [Each Pair Read in Both Orders](#pairwise-preferenceboth-orders) (it is the one selected).

**Name:** Prefer outputs pairwise

**Approach:** Prefer an output only when it wins in both presentation orders, so position cannot decide a case.

**Purpose:** Decide which of two implementations' outputs a reader prefers when outputs have no pass or fail.

**Description:** A preference between two outputs is easily swayed by which one is shown first. This solution shows the reader the two outputs for the same case twice, once in each order. An implementation wins a case only if it is preferred both times. If the preference flips with the order or the reader has none, the case is a tie, so a win reflects the outputs and not their position. It works where outputs have no pass or fail and each case yields only a relative judgment, and it reports ties instead of hiding the reader's uncertainty.

**Out of scope:** Judging whether either output is good enough on its own.

**Measures of success:** How often the two orders give the same preference (Order agreement), how rarely the tie rule is needed, and the share of cases each implementation won (Win share).

**Milestones:** 1. One metric's cases are run with both orders and the method is rated on the measurement-quality scale (validity, reliability and economy). Gap: no bar is decided by Weighing yet, so none is stated.

**Limitations:** A preference between two outputs says nothing about whether either is good enough. Position bias can remain inside one reader, and a tie discards the information in a weak preference.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-pairwise-preference-1 -->

**Parameters:** criterion (What the reader is asked to prefer on, such as clarity or fit to the case), cases (The cases both implementations are run on), reader (Who prefers, a person or a pinned model (a model fixed to one version)), repeat_sample (The share of cases read again by a second reader, the delegate that checks whether preferences repeat)

**Inputs:** cases (The cases to judge), outputs (The outputs of the two implementations for each case)

**Outputs:** case_preferences (Per case, a win, a loss or a tie for each implementation; a win needs it to be preferred in both orders of showing, otherwise the case is a tie), win_share (The share of all cases, ties included, that the implementation won, from 0 to 1, higher is better; a tie is not a win), order_agreement (1 minus how often the two orders gave different preferences, from 0 to 1, higher is better)

**Application question:** When you compare two results, what makes one better, and whose judgement counts?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids:**
- [metric-pairwise-preference](#metric-for-prefer-outputs-pairwise)

**Implementations:**
- [both-orders](#pairwise-preferenceboth-orders) (Each Pair Read in Both Orders)

**Authoritative metric id:** [metric-pairwise-preference](#metric-for-prefer-outputs-pairwise)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### pairwise-preference:both-orders

<!-- esoi-base: name=7a92492e description=f9cc2ec4 advantages=67aed9cd disadvantages=744ed7c2 solution_id=e08f4705 uses_solution_ids=cd5d3589 -->

**Name:** Each Pair Read in Both Orders

**Description:** Not yet built. A reader sees the two outputs for a case once in each order; an implementation wins the case only when it is preferred in both orders, and otherwise the case is a tie.

**Advantages:** Because a win needs both orders, the reader's preference for a position does not decide a case.

**Disadvantages:** Each case costs two readings, and a preference says nothing about whether either output is good enough.

**Solution id:** [pairwise-preference](#pairwise-preference) (Prefer outputs pairwise)

**Uses solution ids:**
- [evolve-without-breaking-dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

## Metrics

### Metric for Prefer outputs pairwise

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=e08f4705 measuring_solution_ids=4cab97d8 parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 parameters=b0328575 -->

**Metric id:** metric-pairwise-preference · **Measures:** [pairwise-preference](#pairwise-preference)

**Formula:** [(measure-rating, 1)]

> **Measured by:**
>
> - **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating)): Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

**Purpose:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction:** The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the method rates it blind on the same scale.

**Solution ids:**
- [pairwise-preference](#pairwise-preference) (Prefer outputs pairwise)

**Measuring solution ids:**
- [measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parent metric ids:**
- [metric-measurement-quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: a reader preferring one of two results on one criterion. Intended measurement: which of two implementations a reader would rather have. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
