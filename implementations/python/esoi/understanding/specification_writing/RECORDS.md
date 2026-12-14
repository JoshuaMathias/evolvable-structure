# Records of specification_writing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-intent-lost-in-specification

<!-- esoi-base: name=a7d78d3c description=6323d281 who_has_it=b8d1ebaf significance=9e26afd6 impediment=4ab88098 constraints=48aee7d1 workarounds=786218cc solution_ids=78c76024 ideal_ids=8f7d156a parent_problem_ids=4013cee1 -->

**Name**: Intent lost in its specification

**Description**: A specification can pass every check of form and still misstate its owner's intent: vague where the intent is specific, padded, silent where a reader needs it, or adding what was not meant.

**Who has it**: Owners whose intent an AI specifies, and whoever builds on the records.

**Significance**: Builds, ratings and selections read the record, not the owner, so a misstated record misdirects the work built on it and a padded one costs every reader time, in every project that uses ESOI.

**Impediment**: Fidelity to an intent cannot be read from a record's form, and judging it takes a reader for every record.

**Constraints**: Any record type, with or without tools; cheap enough for every record; no number without defined levels.

**Workarounds**: The template's field questions; the structure check and its advisory word rules; the owner reading each record, which fails once AI writes more records than the owner can read.

**Solution ids**:
- [specification-writing](#specification-writing) (Specification Writing)

**Ideal ids**:
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-exact-specification

<!-- esoi-base: name=830da3c2 principle=609a4895 state_description=6c699fc2 hints_of_measurement=dafdb52b problem_ids=0437d879 solution_ids=78c76024 parent_ideal_ids=ade3d4a6 -->

**Name**: Exact specification

**Principle**: Every specification says exactly what its owner means: enough for a reader to act alone, and no more.

**State description**: A reader who was not there opens a record and understands it as its owner does. They act without asking, and the owner finds the result is what they meant.

**Hints of measurement**: A reader holding only the records restates the intent and the owner agrees. Questions back to the owner and the owner's corrections become fewer while records do not lengthen.

**Problem ids**:
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

**Solution ids**:
- [specification-writing](#specification-writing) (Specification Writing)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

## Solutions

### specification-writing

<!-- esoi-base: name=4c1dd29f description=f4b72ebc purpose=cfb79e32 approach=2c7cb7b1 out_of_scope=48bf63ad measures_of_success=49509f7b milestones=8ecc5685 knowledge=9906cedd parameters=33d0bf04 inputs=e342b578 outputs=0dc65556 effects=5a437170 usage_notes=1279d69c problem_ids=0437d879 ideal_ids=8f7d156a metric_ids=d7e91467 interface_name=a9ca4842 implementations=e373575f selected=58276dcc parent_problem_ids=4013cee1 parent_ideal_ids=ade3d4a6 authoritative_metric_id=d7e91467 delegates_to=2bf7d23b change_driver=59e094f3 -->

> Chosen now: [Rate and rewrite](#specification-writingrate-and-rewrite) (it is the one selected).

**Name**: Specification Writing

**Description**: Rates each specification for precision, efficiency and clarity against its owner's words, and rewrites it until it passes.

**Purpose**: Help any writer of specifications, an AI above all, say exactly what the owner means, briefly, so a reader can act on it alone.

**Approach**: Judge each specification against the intent it stands for before work proceeds from it.

**Out of scope**: Whether fields are filled and links resolve; whether the intent is worthwhile; how well an implementation or a metric fits its solution.

**Measures of success**: A reader holding only the records acts as the owner would; every record others build on passes; the owner's corrections per record fall.

**Milestones**:
1. Specification quality: every record of this solution passes before anything is built from it.
2. Reliability: ten answers compared with a person's blind rating of the same record, agreement (weighted kappa) at least 0.4.
3. Specification quality: one trial passes: an agent holding only the records acts as the owner meant.

**Knowledge**:
- Useful context can be lost when an intent is translated into written records. *(perspective; the author's skill, definition of Intent)* <!-- k-specification-writing-1 -->
- AI-written records are usually published without a person reading each one, so their content is judged by no one unless the writer judges it. *(assumption; the author's practice in his own projects, 2026-10)* <!-- k-specification-writing-2 -->
- A rating is reviewable only when every level it can take is defined and each answer gives a reason. *(lesson; the tier 1 standard of 0.14.0, 2026-12-12)* <!-- k-specification-writing-3 -->

**Parameters**: The record rated, the owner's own words where there are any, and who rates in which role.

**Inputs**: One specification record of any type, with the records it links to.

**Outputs**: A brief for the rater; a level and a reason per question, the computed score, and whether the record passes.

**Effects**: A row in the ratings file per rating; the writer rewrites a record that does not pass.

**Usage notes**: See the skill's principles/specification_quality.md. Rate when a record is written or changed, and rewrite before building on a record that does not pass.

**Problem ids**:
- [prob-intent-lost-in-specification](#prob-intent-lost-in-specification) (Intent lost in its specification)

**Ideal ids**:
- [ideal-exact-specification](#ideal-exact-specification) (Exact specification)

**Metric ids**:
- [metric-specification-quality](#metric-specification-quality) (Specification quality)

**Interface name**: SpecificationWriting

**Implementations**:
- [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rate and rewrite)
- [template-questions-alone](#specification-writingtemplate-questions-alone) (Template questions alone)
- [form-check-only](#specification-writingform-check-only) (Form check only)
- [owner-reads-every-record](#specification-writingowner-reads-every-record) (Owner reads every record)
- [fresh-reader-restatement](#specification-writingfresh-reader-restatement) (Fresh reader restatement)

**Selected**: [rate-and-rewrite](#specification-writingrate-and-rewrite) (Rate and rewrite)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

**Authoritative metric id**: [metric-specification-quality](#metric-specification-quality) (Specification quality)

**Delegates to**:
- [structure-check](../../structure/structure_check/RECORDS.md#structure-check) (Structure Check)
- [the-steps](../the_standard/the_steps/RECORDS.md#the-steps) (The ESOI Steps)
- [the-standard](../the_standard/RECORDS.md#the-standard) (The Standard)
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Governs metric ids.

## Implementations

### specification-writing:rate-and-rewrite

<!-- esoi-base: solution_id=78c76024 filepath=f918083c name=c4452de2 description=58e88415 advantages=b158fe9c disadvantages=84ae0726 uses_solution_ids=6a86dd61 -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Filepath**: implementations/python/esoi/understanding/specification_writing/interface.py::RateAndRewrite

**Name**: Rate and rewrite

**Description**: The writer rates each record on the metric's three questions, each reason quoting the words in the record that hold it at its level, and rewrites what falls below the pass level; a rater that did not write it rates blind where much else rests on the record.

**Advantages**: Seconds per record, usable by hand, and each rating leaves a reason the next writer learns from. Selected because: a declared decision pending measurement: it alone judges content at a cost every record can bear.

**Disadvantages**: A writer is lenient with its own record until a blind rating says so.

**Uses solution ids**:
- [leaderboard](../../optimization/leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent.

### specification-writing:template-questions-alone

<!-- esoi-base: solution_id=78c76024 name=8c99d8a0 description=a3b121e4 advantages=aa2a1908 disadvantages=03589a7f -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Template questions alone

**Description**: The writer answers the template's field questions and stops.

**Advantages**: No added cost.

**Disadvantages**: Nothing judges the answers, so the problem stays as it is.

> Not filled in (add a line such as `**Filepath**: text` to fill one): Filepath, Artifacts, Sub intent, Uses solution ids.

### specification-writing:form-check-only

<!-- esoi-base: solution_id=78c76024 name=5b5f8df8 description=2c514018 advantages=c7f61847 disadvantages=c7609850 -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Form check only

**Description**: The structure check and its advisory word rules stand in for judging content.

**Advantages**: Free and automatic.

**Disadvantages**: Sees form and a word list, not meaning.

> Not filled in (add a line such as `**Filepath**: text` to fill one): Filepath, Artifacts, Sub intent, Uses solution ids.

### specification-writing:owner-reads-every-record

<!-- esoi-base: solution_id=78c76024 name=a71bef81 description=91787fd8 advantages=11af81bd disadvantages=c544f5f0 -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Owner reads every record

**Description**: The owner reads and corrects each record before anything is built from it.

**Advantages**: Judges the meaning at its source.

**Disadvantages**: Costs the owner's attention on every record, and fails once AI writes more records than the owner can read.

> Not filled in (add a line such as `**Filepath**: text` to fill one): Filepath, Artifacts, Sub intent, Uses solution ids.

### specification-writing:fresh-reader-restatement

<!-- esoi-base: solution_id=78c76024 name=8ddcf415 description=79fcbe00 advantages=87c81c40 disadvantages=391ff69a -->

**Solution id**: [specification-writing](#specification-writing) (Specification Writing)

**Name**: Fresh reader restatement

**Description**: An agent holding only the records restates what it would build, and that is compared with the owner's words.

**Advantages**: Tests directly whether a reader can act alone.

**Disadvantages**: A model call per record; not built or measured yet.

> Not filled in (add a line such as `**Filepath**: text` to fill one): Filepath, Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-specification-quality

<!-- esoi-base: name=d5d4eb8f purpose=d190c422 record=77b9e59d limitations=63be9ae2 cascading_conditionals=831f8682 solution_ids=78c76024 -->

**Name**: Specification quality

**Purpose**: Ensures every specification says all its owner means and nothing else, in the fewest words a reader can act on alone.

**Record**: Per record: a level and a reason for each question, the score, and who rated. To compare ways of writing specifications (this solution's implementations): the share of the records each wrote that pass, a second rater's blind rating counting in place of the writer's wherever both exist.

**Limitations**: It reads the records, not the owner's mind or the world: a wrong intent stated clearly passes. A writer is lenient with its own record until a blind rating says so.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1 | when=each time a record is written or changed: its writer rates it, and a rater that did not write it rates blind where much else rests on the record]
- form [sample=full | real=no | gate=all-pass | tier=2 | when=after the idea stage passes: the structure check passes on the record]
- trial [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=both | when=after the form stage, for one record others build on: an agent holding only the records says what it would do, and the owner finds it is what they meant]
- thirty [sample=sample:30 | real=yes | tier=4 | when=after the trial stage: thirty records across the six types (intent, problem, ideal, solution, implementation, metric), each rated blind by a rater that did not write it]

**Solution ids**:
- [specification-writing](#specification-writing) (Specification Writing)

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Parent metric ids, Run policy ids.
