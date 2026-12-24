# Specifications of real_use_replay

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../../SPECS.md#optimization)

## Solutions

### real-use-replay

<!-- esoi-base: name=7e26ed51 approach=8dc4da10 purpose=58193f50 description=44cdf228 out_of_scope=cccef781 measures_of_success=9fa059b7 milestones=c2bae211 limitations=ac44850a knowledge=3c6c9ec4 parameters=c1782243 inputs=67a8d75e outputs=905aabda application_question=8f6a73df specializes=585c7005 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=05fa6094 implementations=26314b00 authoritative_metric_id=05fa6094 -->

> Chosen now: [Deployment Replay](#real-use-replayinside-the-deployment) (it is the one selected).

**Name:** Replay real use

**Approach:** Replay tagged real requests inside the deployment, read each result against its tag, and release only ids, tags and verdicts.

**Purpose:** Show developers and reviewers whether a system serves what people actually asked, rather than what its authors imagined.

**Description:** Judges a system on requests people really made, taken from a deployment's own record. A reader tags each request with what it needed. The system is run on the request inside the deployment. A reader whom the deployment's privacy terms allow compares the result with the tag. That reader is a person, or a pinned model whose verdicts a person rechecks on a sample. Only request ids, tags and verdicts leave the deployment, never the requests' words.

**Out of scope:** Requests whose state was not recorded, beyond what the request alone shows; requests the deployment's privacy terms do not allow to be replayed.

**Measures of success:** The share of recorded requests that may be replayed and are tagged. Agreement between two readers on a sample of tags. Agreement between a model reader and a person on a sample of verdicts. The share of verdicts a person finds faithful to what the request needed, on a sample.

**Milestones:** 1. Measurement-quality tier 1 (self-rating, passing weighted number) on metric-real-use-replay, with no code built yet.

**Limitations:** Only what the deployment recorded is seen. Tags and verdicts carry their readers' bias, and a model reader may share the biases of the system it judges.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-real-use-replay-1 -->

**Parameters:** request_store (The deployment's record of real requests, replayed only as its privacy terms allow), tags (What each request needed, and who gave each tag), tag_check (A sample of tags given again by a second reader), request_state (The state each request saw, if the deployment kept it. A request without it is tagged "state not kept"), reader (A person, or a pinned model whose verdicts a person rechecks on a sample)

**Inputs:** implementation (The system to run on the requests), requests (The recorded requests that may be replayed), tags (What each request needed)

**Outputs:** verdicts (Each request's verdict, by request id. Only ids, tags and verdicts leave the deployment), tag_agreement (1 minus how often two readers' tags disagree on the sample, from 0 to 1, higher is better), model_agreement_with_a_person (Where a model reads the results, 1 minus how often it disagrees with a person on a sample, from 0 to 1, higher is better)

**Application question:** What real requests do you keep, and what did the people behind them agree to?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids:**
- [metric-real-use-replay](#metric-for-replay-real-use)

**Implementations:**
- [inside-the-deployment](#real-use-replayinside-the-deployment) (Deployment Replay)

**Authoritative metric id:** [metric-real-use-replay](#metric-for-replay-real-use)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### real-use-replay:inside-the-deployment

<!-- esoi-base: name=8661435c description=69d5c5a7 advantages=8dde2c72 disadvantages=b5df8a0d solution_id=8229315c uses_solution_ids=cd5d3589 -->

**Name:** Deployment Replay

**Description:** Not yet built. Recorded requests, tagged with what each needed, are replayed through the implementation inside the deployment and read there; only ids, tags and verdicts leave it.

**Advantages:** Real requests are judged without their words leaving the deployment that holds them.

**Disadvantages:** Only what the deployment recorded is seen, and a request whose state was not kept is judged on the request alone.

**Solution id:** [real-use-replay](#real-use-replay) (Replay real use)

**Uses solution ids:**
- [evolve-without-breaking-dependents](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

## Metrics

### Metric for Replay real use

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=8229315c measuring_solution_ids=4cab97d8 parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 parameters=92c06ff0 -->

**Metric id:** metric-real-use-replay · **Measures:** [real-use-replay](#real-use-replay)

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
- [real-use-replay](#real-use-replay) (Replay real use)

**Measuring solution ids:**
- [measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parent metric ids:**
- [metric-measurement-quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: replaying recorded real requests. Intended measurement: how an implementation does on what people truly ask. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
