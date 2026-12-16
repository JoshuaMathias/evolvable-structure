# Specifications of resource_metering

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### resource-metering

<!-- esoi-base: name=f246c4fc description=21dea8ab purpose=77df7830 approach=22540640 out_of_scope=d49a54dc measures_of_success=6215f090 milestones=769c953d limitations=04b10f28 knowledge=53f61299 parameters=9a5f8f1b inputs=9dee3719 outputs=e08d5c7f application_question=ee671279 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=093c6887 interface_name=3ff50978 implementations=4919bc37 selected=4919bc37 authoritative_metric_id=093c6887 delegates_to=a8083038 -->

> Chosen now: [Call meter and run cost](#resource-meteringcall-meter-and-run-cost) (it is the one selected).

**Name**: Resource metering

**Description**: Counts what each case costs in time, model calls and money, and fails a case that exceeds the bounds a person will wait and pay for. Meter each case's seconds, model calls and money at committed prices, and fail the case when it exceeds a bound.

**Purpose**: Counts what each case costs in time, model calls and money, and fails a case that exceeds the bounds a person will wait and pay for.

**Approach**: Meter each case's seconds, model calls and money at committed prices, and fail the case when it exceeds a bound.

**Out of scope**: Whether a run is worth its cost, which Measurement policy decides.

**Measures of success**: Cases whose seconds, model calls and money are recorded with the machine and its load, and bounds that stay where the owner set them.

**Milestones**: 1. A metric names resource-metering with its bounds and prices, and a case over a bound fails.

**Limitations**: Within the bounds, a dearer or slower implementation is not told apart, because the bounds are where the owner says time and cost stop mattering.

**Knowledge**:
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-resource-metering-1 -->

**Parameters**: The time and cost bounds per case, and the committed prices.

**Inputs**: Each case's run.

**Outputs**: Seconds, model calls and money per case, with the machine and its load beside each time; cases over a bound; cases whose repeats fall on both sides of a bound, as unstable.

**Application question**: How long will a person wait for one case, and how much may it cost?

**Problem ids**:
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-resource-metering](#metric-resource-metering)

**Interface name**: ResourceMetering

**Implementations**:
- [call-meter-and-run-cost](#resource-meteringcall-meter-and-run-cost) (Call meter and run cost)

**Selected**: [call-meter-and-run-cost](#resource-meteringcall-meter-and-run-cost) (Call meter and run cost)

**Authoritative metric id**: [metric-resource-metering](#metric-resource-metering)

**Delegates to**:
- [when-metrics-are-run](../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### resource-metering:call-meter-and-run-cost

<!-- esoi-base: solution_id=525be86f name=62669b08 description=04f14dfa advantages=c963ab43 disadvantages=8c6b1440 artifacts=67fe069b -->

**Solution id**: [resource-metering](#resource-metering) (Resource metering)

**Name**: Call meter and run cost

**Description**: CallMeter counts the model calls, tokens and source reads of a run and replays calls from a cassette (recorded model answers replayed, so a run makes no paid call); run_cost gives the dollar cost to record, from what the provider reported or else tokens times the configured price, and never a zero that reads as free when the cost is unknown.

**Advantages**: What a case costs is counted as the run happens, at prices kept in configuration.

**Disadvantages**: It counts and prices a run; failing a case that exceeds a bound, and marking a case whose repeats fall on both sides of a bound as unstable, are not part of it.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/interface.py::CallMeterAndRunCost](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/call_meter.py::CallMeter](call_meter.py)
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/run_cost.py::run_cost](run_cost.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-resource-metering

<!-- esoi-base: record=c418932b cascading_conditionals=275d6f14 solution_ids=525be86f measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Record**: Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals**:
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction**: The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction**: A rater who did not write the method rates it blind on the same scale.

**Solution ids**:
- [resource-metering](#resource-metering) (Resource metering)

**Measuring solution ids**:
- [measure-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids**:
- [metric-measurement-quality](../../metric_refinement/measurement-quality/SPECS.md#metric-measurement-quality)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Expiration**: text` to fill one): Expiration, Command, Run policy ids.
