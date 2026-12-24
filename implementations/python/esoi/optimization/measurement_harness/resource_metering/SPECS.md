# Specifications of resource_metering

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../../SPECS.md#optimization)

## Solutions

### resource-metering

<!-- esoi-base: name=c0b8726c approach=0aa55794 purpose=52f24358 description=2d792e51 out_of_scope=c3e599d3 measures_of_success=36d2a6a1 milestones=d896ed8e limitations=7a0d6fa4 knowledge=53f61299 parameters=803e9bb0 inputs=07a9c556 outputs=8d46a2c1 application_question=b8864a2e specializes=585c7005 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=093c6887 interface_name=3ff50978 implementations=4919bc37 selected=4919bc37 authoritative_metric_id=093c6887 -->

> Chosen now: [Call Meter and Run Cost](#resource-meteringcall-meter-and-run-cost) (it is the one selected).

**Name:** Meter case resources

**Approach:** Fail any case whose seconds or money pass a bound the owner set in advance. Price money at fixed prices, so a result never depends on a price that moved.

**Purpose:** Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.

**Description:** Keeps every case within the time and money the owner accepts, and shows which results were cheap only by chance. Each case gets a recorded cost: seconds with the machine and its load beside them (a slow machine changes seconds), model calls, and money. Money is tokens times fixed prices, and an unknown price leaves money blank, never zero, so an unpriced case cannot look free. The owner sets one time bound and one cost bound before any run, and a case over either fails. Each case may be run several times, and a case whose runs land on both sides of a bound is reported as unstable, because one run alone could pass or fail by chance. The report shows how much of each bound a case keeps and the share of cases within every bound.

**Out of scope:** Judging whether a result is worth what it cost, or ranking methods by value for money.

**Measures of success:** Every case has its seconds, model calls and money recorded with the machine and load, a case over a bound always fails, and cases whose repeated runs cross a bound are listed as unstable.

**Milestones [human]:**
1. Within bounds share is reported for every measured case.
2. The economy rating of Measurement quality (metric-resource-metering), read from a blind review on the measurement-quality scale, reaches tier 2. Gap: no bar is decided by Weighing yet for a higher tier, so none is stated.
3. Unstable cases is an empty list for every case of a measured method.

**Limitations:**
- Within the bounds, a dearer or slower implementation is not told apart, because the bounds are where the owner says time and cost stop mattering.
- Money is only as current as the fixed prices.
- A loaded machine makes seconds noisy.

**Knowledge:**
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-resource-metering-1 -->

**Parameters:** time_bound (The seconds per case beyond which a case fails, in seconds), cost_bound (The dollars per case beyond which a case fails, in US dollars), prices (The fixed prices chosen before any run, in dollars per million input tokens and per million output tokens of each model, used to turn tokens into money; optional, looked up by whoever runs it)

**Inputs:** cases (The cases to run, each run one or more times), provider_report (The tokens in and out, the model used and any cost the provider reports, for each run)

**Outputs:** seconds (The seconds each case took, with the machine and its load recorded beside each time), model_calls (The number of model calls each case made), money (What each case cost at the fixed prices, blank when a price is unknown, never zero), time_kept (How much of the Time bound a case leaves unspent, from 0 to 1, higher is better, 0 at or over the bound), cost_kept (How much of the Cost bound a case leaves unspent, from 0 to 1, higher is better, 0 at or over the bound), within_bounds_share (The share of cases within every bound, from 0 to 1, higher is better), cases_over_a_bound (The ids of the cases that exceed a bound, as a list), unstable_cases (The ids of the cases whose repeated runs fall on both sides of a bound, as a list)

**Application question:** How long would people wait for one result, and how much may it cost?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids:**
- [metric-resource-metering](#metric-for-meter-case-resources)

**Interface name:** ResourceMetering

**Implementations:**
- [call-meter-and-run-cost](#resource-meteringcall-meter-and-run-cost) (Call Meter and Run Cost)

**Selected:** [call-meter-and-run-cost](#resource-meteringcall-meter-and-run-cost) (Call Meter and Run Cost)

**Authoritative metric id:** [metric-resource-metering](#metric-for-meter-case-resources)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### resource-metering:call-meter-and-run-cost

<!-- esoi-base: name=1248d39f description=04f14dfa advantages=c963ab43 disadvantages=8c6b1440 artifacts=67fe069b solution_id=525be86f uses_solution_ids=06474cab -->

**Name:** Call Meter and Run Cost

**Description:** CallMeter counts the model calls, tokens and source reads of a run and replays calls from a cassette (recorded model answers replayed, so a run makes no paid call); run_cost gives the dollar cost to record, from what the provider reported or else tokens times the configured price, and never a zero that reads as free when the cost is unknown.

**Advantages:** What a case costs is counted as the run happens, at prices kept in configuration.

**Disadvantages:** It counts and prices a run; failing a case that exceeds a bound, and marking a case whose repeats fall on both sides of a bound as unstable, are not part of it.

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/interface.py::CallMeterAndRunCost](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/call_meter.py::CallMeter](call_meter.py)
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/run_cost.py::run_cost](run_cost.py)

**Solution id:** [resource-metering](#resource-metering) (Meter case resources)

**Uses solution ids:**
- [evolve-python-code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Meter case resources

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 formula=acf0d50a solution_ids=525be86f measuring_solution_ids=4cab97d8 parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 parameters=42d8527f -->

**Metric id:** metric-resource-metering · **Measures:** [resource-metering](#resource-metering)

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
- [resource-metering](#resource-metering) (Meter case resources)

**Measuring solution ids:**
- [measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating) (Rate a measure's specification)

**Parent metric ids:**
- [metric-measurement-quality](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#metric-for-rate-a-measures-specification)

**Parameters:**

- **Rate a measure's specification** ([measure-rating](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/SPECS.md#measure-rating))
  - **Question:** What measure do you rely on, and what is it meant to measure?
  - **Answer:** Measure: metering the time and money of each case. Intended measurement: what running an implementation costs. Scale: measurement-quality. Rater: whoever wrote it, then someone who did not. Holder: ai or human.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
