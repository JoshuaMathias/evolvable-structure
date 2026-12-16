# Specifications of real_use_replay

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### real-use-replay

<!-- esoi-base: name=20652c04 description=e66c18ba purpose=a264d05f approach=314eab41 out_of_scope=11e902c0 measures_of_success=ab02ee3c milestones=eedd134b limitations=95a2a54c knowledge=3c6c9ec4 parameters=60115f2e inputs=5f0984a5 outputs=1ff43a62 application_question=9d77e8bf problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=05fa6094 implementations=26314b00 authoritative_metric_id=05fa6094 delegates_to=e3b121c9 -->

> No implementation is selected yet.

**Name**: Real-use replay

**Description**: Judges a system's handling of what people really asked, request by request, without moving their words outside the deployment that holds them. Replay recorded real requests, tagged by a reader with what each needed, through the implementation inside the deployment, have a reader the deployment's privacy terms allow (a person, or a pinned model with second reading on a sample) read each result against its tag, and keep only ids, tags and verdicts outside the deployment.

**Purpose**: Judges a system's handling of what people really asked, request by request, without moving their words outside the deployment that holds them.

**Approach**: Replay recorded real requests, tagged by a reader with what each needed, through the implementation inside the deployment, have a reader the deployment's privacy terms allow (a person, or a pinned model with second reading on a sample) read each result against its tag, and keep only ids, tags and verdicts outside the deployment.

**Out of scope**: Judging a request whose state was not kept beyond what the request alone determines; and the readers' disagreement, which Second reading measures.

**Measures of success**: The share of recorded requests that may be replayed and are tagged, and agreement between two readers on a sample of tags.

**Milestones**: 1. A first implementation runs on one metric's cases. No code exists yet.

**Limitations**: A request whose state was not kept is judged only on what the request alone determines; only what the deployment recorded is seen.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-real-use-replay-1 -->

**Parameters**: The deployment's request store and its privacy terms; the tags and who gave them, with a sample of tags given again by a second reader; and the state each request saw, where the deployment kept it, a request without it tagged "state not kept".

**Inputs**: The implementation to run.

**Outputs**: Each request's verdict by id; the readers' disagreement on tags and, where a model reads the results, its disagreement with a person (from second reading).

**Application question**: Which recorded requests may be replayed, and what did each one need?

**Problem ids**:
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-real-use-replay](#metric-real-use-replay)

**Implementations**:
- [inside-the-deployment](#real-use-replayinside-the-deployment) (Replay inside the deployment)

**Authoritative metric id**: [metric-real-use-replay](#metric-real-use-replay)

**Delegates to**:
- [second-reading](../../metric_refinement/measurement-quality/SPECS.md#second-reading) (Second reading)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### real-use-replay:inside-the-deployment

<!-- esoi-base: solution_id=8229315c name=ce1b9c5f description=69d5c5a7 advantages=8dde2c72 disadvantages=b5df8a0d -->

**Solution id**: [real-use-replay](#real-use-replay) (Real-use replay)

**Name**: Replay inside the deployment

**Description**: Not yet built. Recorded requests, tagged with what each needed, are replayed through the implementation inside the deployment and read there; only ids, tags and verdicts leave it.

**Advantages**: Real requests are judged without their words leaving the deployment that holds them.

**Disadvantages**: Only what the deployment recorded is seen, and a request whose state was not kept is judged on the request alone.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-real-use-replay

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=8229315c measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [real-use-replay](#real-use-replay) (Real-use replay)

**Measuring solution ids**:
- [measure-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids**:
- [metric-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
