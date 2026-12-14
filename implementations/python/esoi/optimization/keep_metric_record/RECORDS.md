# Records of keep_metric_record

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Solutions

### keep-metric-record

<!-- esoi-base: name=8e56e1ac description=3d930e8e purpose=92f8f35f approach=88d3e854 application_question=57f2f8b6 out_of_scope=d254737d measures_of_success=4f02f581 milestones=b93e6190 knowledge=ae8a4e84 tags=5c7bc81a parameters=0a6051e3 inputs=dd33bfac outputs=2ffc97f7 effects=0430897d usage_notes=92bd7184 problem_ids=f4bd6eab ideal_ids=92916a86 metric_ids=c12fd2ba interface_name=1bc9c8ae implementations=048c4b71 selected=976f0c60 authoritative_metric_id=c12fd2ba delegates_to=d96dea04 change_driver=fdf9ba08 ideal_ids_limitations=6ae5467c -->

> Chosen now: [Readings taken by a program](#keep-metric-recordlibrary-modules) (it is the one selected). The metric's leader is `live_record`.

**Name**: Measured improvement

**Description**: Work on an implementation creates value only where it moves the metric of the solution it serves, and whoever does the work is the least independent witness of whether it did. Each piece of work is given the solution it serves and that solution's next priority before it begins, so direction needs no further instruction. The solution's metric is read before the work and again after it, by a means independent of whoever does the work, and both readings are kept. Progress is then judged from what the metric showed, and what the worker reports is kept beside it, so any disagreement between the two is evident. Reading the metric never holds the work back: where a reading would take more than a moment, the work goes on without it.

**Purpose**: Direct each piece of work to its solution's next priority, and show what it changed.

**Approach**: Give each piece of work the next milestone of the solution it serves, read that solution's metric independently before and after the work, and keep both readings beside what the worker reports.

**Application question**: How will you know what each piece of work changed in the metric it serves?

**Out of scope**: The work itself, and the judgement of whether it was good; this solution gives direction and keeps what the metric showed. It's also not a new measurement of the implementation: a reading takes what can be known at once, and a metric that is costly to run stays unread until running it is worthwhile.

**Measures of success**: The share of pieces of work whose direction and effect on the metric are known independently of whoever did the work.

**Milestones**:
1. Every prepared piece of work with a known right outcome is accounted for, at no cost. [met]
2. For one real piece of work, its intent owner confirms the priority it was given and both readings of the metric.
3. Across 30 real pieces of work in 5 diverse solutions, more are accounted for than through the best available baseline of the worker's own report, and each one that was not has improved how work is accounted.
4. Human intent owners of 5 intents find that the accounts of work on their intents match what they then observed.

**Knowledge**:
- Most changes believed to be improvements are found, when measured, not to improve the metric they were meant for, so each piece of work is measured before and after. *(evidence; Kohavi, Tang and Xu, Trustworthy Online Controlled Experiments, 2020)* <!-- k-keep-metric-record-1 -->
- A specific goal with feedback on progress raises performance more than an urging to do one's best, so each piece of work is given its next milestone and shown what it changed. *(evidence; Locke and Latham, Building a Practically Useful Theory of Goal Setting and Task Motivation, 2002)* <!-- k-keep-metric-record-2 -->
- Every application of ESOI reports the relevant metric result before and after the change, and a solution's milestones are the priorities that all effort serves. *(assumption; Chosen by the author; the Purpose section and principle 1 in the skill)* <!-- k-keep-metric-record-3 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: For one piece of work: where its readings are kept, a name for the work, the request and the folder worked in, the source of the intent specification, the means of reading a metric (its latest current result, or an offline run that calls no model), and the time a reading may take (15 seconds by default).

**Inputs**: The request for the work, the intent specification, and the results already kept for the solution's metric.

**Outputs**: Before the work: the solution the request serves, its next milestone and its metric, for the worker's brief. After the work: for each metric, its reading before and after, the difference, what the worker reported, and whether the two disagree.

**Effects**: Writes one file of readings for each piece of work. An offline reading runs the metric's command with no call to a model and within a time limit, and only for an implementation that cannot spend money.

**Usage notes**: Create one `MetricIteration` for each piece of work; call `begin` before the first attempt and `finish` after the last. A request that fits no single solution is given no direction, and a metric that cannot be read at once is given no reading. See docs/how-to/measure-before-and-after.md.

**Problem ids**:
- [prob-improvement-unaccounted](../RECORDS.md#prob-improvement-unaccounted) (Unaccounted improvement)

**Ideal ids**:
- [ideal-trustworthy-evidence](../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Realized improvement)
  - **Limitations**: Whether an improvement comes into use for those who depend on the solution is outside the measurement, which ends at what the work changed in the metric.

**Metric ids**:
- [metric-keep-metric-record](#metric-keep-metric-record) (Improvement accounting)

**Interface name**: MetricRecordKeeping;MetricMeter;MetricLedger;SliceSource

**Implementations**:
- [library-modules](#keep-metric-recordlibrary-modules) (Readings taken by a program)
- [worker-reported](#keep-metric-recordworker-reported) (Values the worker reports)

**Selected**: [library-modules](#keep-metric-recordlibrary-modules) (Readings taken by a program)

**Authoritative metric id**: [metric-keep-metric-record](#metric-keep-metric-record) (Improvement accounting)

**Delegates to**:
- [spec-search](../../understanding/spec_search/RECORDS.md#spec-search) (Specification search)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### keep-metric-record:library-modules

<!-- esoi-base: solution_id=afdb9271 name=91afa695 description=de5c8716 advantages=5d3b35b7 disadvantages=26bc490e artifacts=723c03a8 uses_solution_ids=d96dea04 -->

**Solution id**: [keep-metric-record](#keep-metric-record) (Measured improvement)

**Name**: Readings taken by a program

**Description**: A program stands around each piece of work and calls no model. Before the work, it finds in the intent specification the solution the request serves and that solution's next milestone, and reads the solution's metric from its latest current result or from an offline run within a time limit. After the work, it reads the metric again, writes both readings to a ledger of its own, and sets them beside what the worker reported. The source of the specification, the means of reading and the ledger are each given to it, so each can be replaced alone.

**Advantages**: Because a program takes the readings, they depend neither on the worker's account nor on any model's judgement. Because a reading is bounded in time and never raises an error into the work, it can stand around any work without risk to it. Because each part is given to it, it fits systems that keep their specifications and results differently.

**Disadvantages**: A metric with no current result and no offline run gets no reading, so work on the costliest metrics, which most needs measuring, is most often left with one value or none. It finds the solution a request serves without a model, so a request worded unlike the specification is given no direction. It attributes the whole difference between two readings to the work.

**Artifacts**:
- [implementations/python/esoi/optimization/keep_metric_record/interface.py::LibraryModules](interface.py)

**Uses solution ids**:
- [spec-search](../../understanding/spec_search/RECORDS.md#spec-search) (Specification search)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### keep-metric-record:worker-reported

<!-- esoi-base: solution_id=afdb9271 name=48a8c45b description=d198d631 advantages=cc69d15e disadvantages=67d5c0a6 -->

**Solution id**: [keep-metric-record](#keep-metric-record) (Measured improvement)

**Name**: Values the worker reports

**Description**: Whoever does the work states in their own closing account which solution and priority the work served and what the metric was before and after, and a reviewer verifies the account when they choose to.

**Advantages**: Because the worker reads the metric with full understanding of the work, they can report a metric no program can read at once, and explain what a number alone does not. Nothing needs to be built.

**Disadvantages**: The account comes from the one whose work is judged, and it is given whether or not anything was measured. Accounts differ in form from one piece of work to the next, so progress cannot be gathered across them without reading each.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-keep-metric-record

<!-- esoi-base: name=1c5eb1e2 purpose=72c818f8 record=b171bfe9 limitations=66933b4e cascading_conditionals=8d6612c3 expiration=28d5b20d solution_ids=afdb9271 command=97037595 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=20dbad69 cascading_conditionals_pass=d750c3ba cascading_conditionals_when=d569a936 -->

**Name**: Improvement accounting

**Purpose**: Ensures every piece of work is directed to its solution's next priority, and that its effect on the solution's metric is known independently of whoever did the work.

**Record**: The share of pieces of work that are accounted for, over all work evaluated: a piece of work is accounted for when it was given the right solution and next priority, and the readings kept before and after it are the values the metric truly had.

**Limitations**: It sees whether the right metric was read rightly, not whether the work was worth doing. A metric too costly to read at once leaves a piece of work with one reading or none, which counts against the share although nothing went wrong. A difference between two readings may have a cause other than the work.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Prepared pieces of work with a known right outcome are accounted at no cost: finding the solution a request serves and its next milestone, reading the metric within a time limit, keeping both readings, and reconciling them with what the worker reported.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-work [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One real piece of work is accounted, and its intent owner verifies the solution and priority it was given and both readings of the metric.
  - **Pass**: The intent owner confirms all of them.
  - **When**: After the cases pass.
- thirty-works [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty real pieces of work across five or more diverse solutions are accounted and verified in the same way, an AI acting as intent owner where no person is available, stopping at the first that is not confirmed.
  - **Pass**: All are confirmed.
  - **When**: After one piece of work passes. No separate run is needed: the work is the case.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents compare the accounts of work on their intents with what they then observed; each account that did not match improves how work is accounted.
  - **When**: After thirty pieces of work pass.

**Expiration**: Results expire when how work is directed, or how a metric is read, changes; a tier's result otherwise stands.

**Solution ids**:
- [keep-metric-record](#keep-metric-record) (Measured improvement)

**Command**: esoi run keep_metric_record --impl live_record

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../RECORDS.md#metric-intent-owner-value-efficiency) (Intent owner value efficiency)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
