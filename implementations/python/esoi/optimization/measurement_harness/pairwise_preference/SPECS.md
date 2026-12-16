# Specifications of pairwise_preference

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### pairwise-preference

<!-- esoi-base: name=55f553ba description=2709a4d5 purpose=a2cc0f56 approach=d52fb821 out_of_scope=36fb1d7b measures_of_success=28ec114e milestones=eedd134b limitations=ee305b07 knowledge=543e0c65 parameters=4c42f50d inputs=a2d60cdf outputs=90328890 application_question=090ce9fe problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=06fa84db implementations=9a4f51e4 authoritative_metric_id=06fa84db delegates_to=e3b121c9 -->

> No implementation is selected yet.

**Name**: Pairwise preference

**Description**: Decides, for each case, which of two implementations' outputs a reader prefers when the outputs have no pass or fail, so a challenger can be set against the current implementation. Show the reader the two outputs for the same case once in each order, count a win for an implementation only when it is preferred in both orders, and otherwise record a tie.

**Purpose**: Decides, for each case, which of two implementations' outputs a reader prefers when the outputs have no pass or fail, so a challenger can be set against the current implementation.

**Approach**: Show the reader the two outputs for the same case once in each order, count a win for an implementation only when it is preferred in both orders, and otherwise record a tie.

**Out of scope**: Whether a reader's preferences repeat, which Second reading measures.

**Measures of success**: How often the two orders give the same preference, and agreement between the reader and a person on a sample.

**Milestones**: 1. A first implementation runs on one metric's cases. No code exists yet.

**Limitations**: A preference between two outputs says nothing about whether either is good enough; the metric's pass rule says what a tie counts as.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-pairwise-preference-1 -->

**Parameters**: The criterion of preference; the cases; and the reader, a person or a pinned model, with second reading on a sample.

**Inputs**: Two implementations' outputs per case.

**Outputs**: Per case, a win for one implementation, a loss, or a tie; how often the two orders disagreed.

**Application question**: What should the reader prefer, and on which cases?

**Problem ids**:
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-pairwise-preference](#metric-pairwise-preference)

**Implementations**:
- [both-orders](#pairwise-preferenceboth-orders) (Each pair read in both orders)

**Authoritative metric id**: [metric-pairwise-preference](#metric-pairwise-preference)

**Delegates to**:
- [second-reading](../../metric_refinement/measurement-quality/SPECS.md#second-reading) (Second reading)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### pairwise-preference:both-orders

<!-- esoi-base: solution_id=e08f4705 name=55787d2e description=f9cc2ec4 advantages=67aed9cd disadvantages=744ed7c2 -->

**Solution id**: [pairwise-preference](#pairwise-preference) (Pairwise preference)

**Name**: Each pair read in both orders

**Description**: Not yet built. A reader sees the two outputs for a case once in each order; an implementation wins the case only when it is preferred in both orders, and otherwise the case is a tie.

**Advantages**: Because a win needs both orders, the reader's preference for a position does not decide a case.

**Disadvantages**: Each case costs two readings, and a preference says nothing about whether either output is good enough.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-pairwise-preference

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=e08f4705 measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [pairwise-preference](#pairwise-preference) (Pairwise preference)

**Measuring solution ids**:
- [measure-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids**:
- [metric-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
