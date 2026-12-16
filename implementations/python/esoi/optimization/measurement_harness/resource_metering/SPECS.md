# Specifications of resource_metering

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### resource-metering

<!-- esoi-base: name=f246c4fc approach=0aa55794 purpose=52f24358 description=2d792e51 out_of_scope=c3e599d3 measures_of_success=36d2a6a1 milestones=d896ed8e limitations=7a0d6fa4 knowledge=53f61299 parameters=771a484c inputs=ff851c75 outputs=1f002c33 application_question=12e03fe0 problem_ids=4ac3ed85 ideal_ids=d27fc6ad metric_ids=093c6887 interface_name=3ff50978 implementations=4919bc37 selected=4919bc37 authoritative_metric_id=093c6887 delegates_to=a8083038 -->

> Chosen now: [Call meter and run cost](#resource-meteringcall-meter-and-run-cost) (it is the one selected).

**Name:** Resource metering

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

**Parameters:**
- Time bound: The seconds per case beyond which a case fails, in seconds.
- Cost bound: The dollars per case beyond which a case fails, in US dollars.
- Prices: The fixed prices chosen before any run, in dollars per million input tokens and per million output tokens of each model, used to turn tokens into money.

**Inputs:**
- Cases: The cases to run, each run one or more times.
- Provider report: The tokens in and out, the model used and any cost the provider reports, for each run.

**Outputs:**
- Seconds: The seconds each case took, with the machine and its load recorded beside each time.
- Model calls: The number of model calls each case made.
- Money: What each case cost at the fixed prices, blank when a price is unknown, never zero.
- Time kept: How much of the Time bound a case leaves unspent, from 0 to 1, higher is better, 0 at or over the bound.
- Cost kept: How much of the Cost bound a case leaves unspent, from 0 to 1, higher is better, 0 at or over the bound.
- Within bounds share: The share of cases within every bound, from 0 to 1, higher is better.
- Cases over a bound: The ids of the cases that exceed a bound, as a list.
- Unstable cases: The ids of the cases whose repeated runs fall on both sides of a bound, as a list.

**Application question:** What is the most seconds and the most dollars one case may cost, and how many runs and which prices should settle it?

**Problem ids:**
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids:**
- [metric-resource-metering](#metric-for-resource-metering)

**Interface name:** ResourceMetering

**Implementations:**
- [call-meter-and-run-cost](#resource-meteringcall-meter-and-run-cost) (Call meter and run cost)

**Selected:** [call-meter-and-run-cost](#resource-meteringcall-meter-and-run-cost) (Call meter and run cost)

**Authoritative metric id:** [metric-resource-metering](#metric-for-resource-metering)

**Delegates to:**
- [when-metrics-are-run](../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Effects, Usage notes, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

## Implementations

### resource-metering:call-meter-and-run-cost

<!-- esoi-base: name=62669b08 description=04f14dfa advantages=c963ab43 disadvantages=8c6b1440 artifacts=67fe069b solution_id=525be86f -->

**Name:** Call meter and run cost

**Description:** CallMeter counts the model calls, tokens and source reads of a run and replays calls from a cassette (recorded model answers replayed, so a run makes no paid call); run_cost gives the dollar cost to record, from what the provider reported or else tokens times the configured price, and never a zero that reads as free when the cost is unknown.

**Advantages:** What a case costs is counted as the run happens, at prices kept in configuration.

**Disadvantages:** It counts and prices a run; failing a case that exceeds a bound, and marking a case whose repeats fall on both sides of a bound as unstable, are not part of it.

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/interface.py::CallMeterAndRunCost](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/call_meter.py::CallMeter](call_meter.py)
- [implementations/python/esoi/optimization/measurement_harness/resource_metering/run_cost.py::run_cost](run_cost.py)

**Solution id:** [resource-metering](#resource-metering) (Resource metering)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Resource metering

<!-- esoi-base: purpose=c418932b cascading_conditionals=275d6f14 solution_ids=525be86f measuring_solution_ids=2b88aaea parent_metric_ids=15b06dda cascading_conditionals_instruction=276bd423 -->

**Metric id:** metric-resource-metering · **Measures:** [resource-metering](#resource-metering)

> **Formula:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Formula:**

> **Measured by:**
>
> - **Measurement quality** ([measure-measurement-quality](../../metric_refinement/measurement-quality/measure_measurement_quality/SPECS.md#measure-measurement-quality)): Ensures that people who rely on a measure, such as intent owners and metric authors, can trust its result to show whether a solution fulfils its role, repeatably and economically.

**Purpose:** Per method: a level and reason for validity, reliability and economy on the measurement-quality scale; the weighted number and whether it passes.

**Cascading conditionals:**
- self-rating [kind=idea | scale=measurement-quality | tier=1 | by=either]
  - **Instruction:** The writer of the method rates it on the measurement-quality scale.
- review [kind=idea | scale=measurement-quality | tier=2 | by=either]
  - **Instruction:** A rater who did not write the method rates it blind on the same scale.

**Solution ids:**
- [resource-metering](#resource-metering) (Resource metering)

**Measuring solution ids:**
- [measure-measurement-quality](../../metric_refinement/measurement-quality/measure_measurement_quality/SPECS.md#measure-measurement-quality) (Measurement quality)

**Parent metric ids:**
- [metric-measurement-quality](../../metric_refinement/measurement-quality/measure_rating/SPECS.md#metric-for-measure-rating)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Expiration, Command, Run policy ids.
