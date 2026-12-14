# Records of public_evidence

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../RECORDS.md#optimization)

## Solutions

### public-evidence

<!-- esoi-base: name=231cca3c description=945ff8f8 purpose=426e667d approach=13253726 out_of_scope=7ed65c6a measures_of_success=f990139b milestones=97e842c2 knowledge=34cbde48 parameters=51791531 inputs=7265d514 outputs=6369d389 effects=3420af57 usage_notes=59b7cd51 problem_ids=97efeebd ideal_ids=bb0687e8 metric_ids=06a0ddb1 interface_name=1a6bd499 implementations=c9c50b9d selected=a20f6f94 delegates_to=6a86dd61 change_driver=fdf9ba08 -->

> Chosen now: [Letter grades by weighted evidence](#public-evidencegraded) (it leads the metric, 11 of 11 cases).

**Name**: Grade Public Evidence

**Description**: Judges what others measured by a visible table of weights, with no model call, so an outside result informs what to measure without replacing the repository's own results.

**Purpose**: Grade what others have measured about a candidate, so a measurement that costs money is made only when outside evidence cannot settle the question.

**Approach**: Group each reported number by measure and comparator, score its source, independence, method, sample, benchmark status, age and confounds, cap the letter by what the sources are, and raise or lower it when sources agree or contradict.

**Out of scope**: Searching the literature for more evidence, merging different measures or comparators, converting units outside the table, and replacing the repository's own results.

**Measures of success**: Every offline case of the graded implementation passes. Standing conditions: Every grade is computed from the recorded columns by the visible table; a malformed row is refused with each problem named and none is dropped silently; a candidate with only vendor-side evidence ranks below every candidate with independent evidence.

**Milestones**: 1. Evidence grading correctness: every offline case of the graded implementation passes (grades and rankings).

**Knowledge**:
- One number is one number; a vendor measured its own product; a benchmark everyone tops separates nothing; a harness difference looks like a model difference. *(best guess; the solution's knowledge field of public-evidence, migrated 2026-11-08)* <!-- k-public-evidence-1 -->
- Each weight of the grading table carries its reason (esoi evidence table). *(best guess; the solution's knowledge field of public-evidence, migrated 2026-11-08)* <!-- k-public-evidence-2 -->

**Parameters**: evidence: Iterable[Evidence], today: Optional[datetime.date]=None, p: Params=DEFAULTS

**Inputs**: Evidence rows, one per reported number, read from a CSV (esoi/evidence.csv by default) with the columns evidence_id, candidate, dimension, measure, value, unit, better, comparator, source_url, source_kind, run_by_independent, method_disclosed, n, benchmark_status, date_published, date_checked, confounds and note.

**Outputs**: Dict[Tuple[str, str], Estimate]

**Effects**: None: grading is computed in memory and no model is called. A malformed file raises EvidenceError naming every problem by line and column.

**Usage notes**: esoi evidence list, grade and rank read the records; evidence.estimates(rows) grades them from code. A conflict with the repository's own results is information, and the own result still decides the selection. See docs/how-to/use-public-evidence.md.

**Problem ids**:
- [prob-measurements-untrusted](../../RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)

**Ideal ids**:
- [ideal-trustworthy-evidence](../../../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

**Metric ids**:
- [metric-public-evidence](#metric-public-evidence) (Public evidence graded)

**Interface name**: grade_evidence;Estimate;Ranking;Agreement

**Implementations**:
- [graded](#public-evidencegraded) (Letter grades by weighted evidence)
- [model-summary](#public-evidencemodel-summary) (A model summarizes the sources)

**Selected**: [graded](#public-evidencegraded) (Letter grades by weighted evidence)

**Delegates to**:
- [leaderboard](../../leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### public-evidence:graded

<!-- esoi-base: solution_id=19f78287 name=e8d175f9 description=73aa5048 advantages=27350ac9 disadvantages=23f922d1 artifacts=a4097037 uses_solution_ids=6a86dd61 -->

**Solution id**: [public-evidence](#public-evidence) (Grade Public Evidence)

**Name**: Letter grades by weighted evidence

**Description**: Grades each candidate and dimension from the evidence rows by the visible weights table: a letter from A to D, the flags raised, and the one run of the repository's own that would settle it.

**Advantages**: No model call and no cost; each weight has its reason and can be replaced with Params; a conflict with the repository's own results is reported, not hidden.

**Disadvantages**: It grades only evidence a person has already collected, and the weights are judgments, so another table can grade the same rows differently.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py](evidence_grading.py)

**Uses solution ids**:
- [leaderboard](../../leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### public-evidence:model-summary

<!-- esoi-base: solution_id=19f78287 name=e46e11eb description=3e620da4 advantages=889e3c48 disadvantages=93f44483 -->

**Solution id**: [public-evidence](#public-evidence) (Grade Public Evidence)

**Name**: A model summarizes the sources

**Description**: A model reads the reported results and writes a verdict per candidate in words.

**Advantages**: Handles sources in any format, including prose and tables the grading table does not know.

**Disadvantages**: Costs a call per question, cannot be reproduced exactly, and may overstate what a weak source shows.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-public-evidence

<!-- esoi-base: name=42be4508 purpose=41f46c3d record=292a0763 limitations=ccbf96e3 solution_ids=19f78287 command=9409680c parent_metric_ids=c6bc4732 run_policy_ids=a8083038 -->

**Name**: Public evidence graded

**Purpose**: Measures whether a public result that bears on a candidate implementation is found and graded before a paid measurement is made.

**Record**: Cases passed out of cases run for the graded implementation, one row per run in the results log pinned to the commit and the case hash.

**Limitations**: It grades the evidence a person has already collected; it does not search the literature for more.

**Solution ids**:
- [public-evidence](#public-evidence) (Grade Public Evidence)

**Command**: esoi run public_evidence --impl graded

**Parent metric ids**:
- [metric-provenance-completeness](../../measurement_harness/RECORDS.md#metric-provenance-completeness) (Provenance completeness)

**Run policy ids**:
- [when-metrics-are-run](../RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals.
