# Records of keep_metric_record

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Solutions

### keep-metric-record

<!-- esoi-base: name=6bcb6089 description=64ff10e6 purpose=56c3af6b approach=19b1d373 out_of_scope=72245cbb measures_of_success=cb88acd1 milestones=1b5570a3 knowledge=8e4f1e95 parameters=3b500642 inputs=159c9333 outputs=97effc30 effects=f78444c3 usage_notes=39831baf problem_ids=97efeebd ideal_ids=d27fc6ad metric_ids=c12fd2ba interface_name=1bc9c8ae implementations=048c4b71 selected=976f0c60 delegates_to=d96dea04 change_driver=fdf9ba08 -->

> Chosen now: [Library modules](#keep-metric-recordlibrary-modules) (it is the one selected). The metric's leader is `live_record`.

**Name**: Keep a Metric Record

**Description**: Lets a program keep a piece of work's metric value before and after the change itself, so the record never rests on the worker's closing words.

**Purpose**: Keep the relevant metric's value before and after each piece of work, so the change can be judged later.

**Approach**: Find the solution a request serves and its next milestone, read the metric with a bounded meter before and after the work, and keep the readings as rows in a ledger that the worker's own claims can sit beside.

**Out of scope**: Choosing the metric; finding the slice of the specification; calling a model.

**Measures of success**: Every offline case of the live record implementation passes. Standing conditions: A reading never holds the work back past its budget; a reading with no number writes no row; the slice lookup, the meters and the ledger never raise into the work they record and never call a model.

**Milestones**: 1. Metric record correctness: every offline case of the live record implementation passes (slice, milestone, reading, result, reconcile, iteration and arm cases).

**Knowledge**:
- ESOI's rule for work is the relevant metric result before and after the change. *(best guess; the solution's knowledge field of keep-metric-record, migrated 2026-11-08)* <!-- k-keep-metric-record-1 -->
- a worker's closing words are only a claim, so a program takes the reading. *(best guess; the solution's knowledge field of keep-metric-record, migrated 2026-11-08)* <!-- k-keep-metric-record-2 -->
- a recorded row says nothing about a tree that has changed since, so a reading after the work is taken from the tree as it is now. *(best guess; the solution's knowledge field of keep-metric-record, migrated 2026-11-08)* <!-- k-keep-metric-record-3 -->

**Parameters**: MetricIteration: ledger, run_id, source, meters, measures, task_id, request, working_dir, status, budget_seconds (15 by default), closing, statuses. meters_from_names(names, environ) builds the meters (recorded_row, offline_arm).

**Inputs**: A ledger directory and a run id, the request text and working folder, a slice source and the meters; the repository's records and results log are read through them.

**Outputs**: From begin, the NEXT PRIORITY block for the brief; from finish, the reconciled MetricResult rows (solution_id, metric_id, name, milestone, before, after, delta, source, reason, disagrees) and whether the work did anything for them to describe.

**Effects**: Writes one JSON-lines file per run in the ledger directory. The offline_arm meter runs the metric's esoi run command with zero model calls and a time limit, and only for an arm that cannot spend money.

**Usage notes**: Create one MetricIteration per piece of work, call begin before the first attempt and finish after the last. With no source it adds nothing, a source alone gives the slice for the brief, and a source with meters also reads the metric before and after; an ambiguous request gets no slice and a metric no meter can read gets no reading. See docs/how-to/measure-before-and-after.md.

**Problem ids**:
- [prob-measurements-untrusted](../RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-faithful-measurement](../../RECORDS.md#ideal-faithful-measurement) (Faithful measurement)

**Metric ids**:
- [metric-keep-metric-record](#metric-keep-metric-record) (Metric record kept)

**Interface name**: MetricRecordKeeping;MetricMeter;MetricLedger;SliceSource

**Implementations**:
- [library-modules](#keep-metric-recordlibrary-modules) (Library modules)
- [worker-reported](#keep-metric-recordworker-reported) (Values the worker reports)

**Selected**: [library-modules](#keep-metric-recordlibrary-modules) (Library modules)

**Delegates to**:
- [spec-search](../../understanding/spec_search/RECORDS.md#spec-search) (Spec Search)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### keep-metric-record:library-modules

<!-- esoi-base: solution_id=afdb9271 name=20014d64 description=8f335738 advantages=48fd7c41 disadvantages=b54b5931 artifacts=723c03a8 -->

**Solution id**: [keep-metric-record](#keep-metric-record) (Keep a Metric Record)

**Name**: Library modules

**Description**: The spec_slice, metric_meter, metric_results and iteration modules wired for one piece of work: a slice of the specification, meters that read the metric, a ledger of rows and MetricIteration around them.

**Advantages**: A program reads the values, so the record does not depend on a model or on the worker's word; every setting is an argument and nothing is read from the environment; the slice source, the meters and the ledger can each be replaced alone.

**Disadvantages**: A metric that has no current recorded row and no offline arm gets no reading after the work, and a reading that exceeds its budget is dropped, so some work is recorded with only one of the two values.

**Artifacts**:
- [implementations/python/esoi/optimization/keep_metric_record/interface.py::LibraryModules](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### keep-metric-record:worker-reported

<!-- esoi-base: solution_id=afdb9271 name=48a8c45b description=923ef24c advantages=d58a2f43 disadvantages=a71d10bb -->

**Solution id**: [keep-metric-record](#keep-metric-record) (Keep a Metric Record)

**Name**: Values the worker reports

**Description**: The worker states the metric before and after in its closing message, and a reviewer checks it later.

**Advantages**: Nothing to build; works for any metric a person can read.

**Disadvantages**: The record rests on the worker's own words, which is the problem the solution exists to remove.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-keep-metric-record

<!-- esoi-base: name=0f503f05 purpose=3d2d3aa8 record=4ca47554 limitations=72508597 solution_ids=afdb9271 command=97037595 parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Metric record kept

**Purpose**: Measures whether a piece of work records its metric before and after, as rows in the results log pinned to the commit, so the change can be judged later.

**Record**: Cases passed out of cases run for the live record implementation, one row per run in the results log pinned to the commit and the case hash.

**Limitations**: It sees that the rows exist and carry the slice, not whether the metric chosen for the work was the right one.

**Solution ids**:
- [keep-metric-record](#keep-metric-record) (Keep a Metric Record)

**Command**: esoi run keep_metric_record --impl live_record

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals.
