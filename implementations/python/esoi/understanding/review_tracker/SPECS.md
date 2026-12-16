# Specifications of review_tracker

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../SPECS.md#understanding)

## Problems

### prob-review-needs-implementations

<!-- esoi-base: name=94eb0e97 description=d33e2406 who_has_it=45e8d1e5 significance=0cb9c2c3 impediment=19469141 constraints=6a31aa1a workarounds=9aa58ff0 solution_ids=c6305e42 ideal_ids=a7913531 parent_problem_ids=38c8dced -->

**Name:** Review requires reading implementations

**Description:** An intent owner who wants to steer a system must read its implementations, because what is intended, how it is measured and the latest results aren't together where they can be reviewed.

**Who has it:** Intent owners, and those who wait on their review.

**Significance:** On one extreme, review consumes the attention it was meant to save, spent reading implementations to learn what a result beside its metric would have shown; on the other extreme, review doesn't happen, and the owner's judgement reaches no part of the structure.

**Impediment:** Specifications and results are produced in different places at different times, and a result means little apart from the ideal and metric it belongs to.

**Constraints:** Let an intent owner review any part of an intent with its latest result, without knowing how either is kept. Lose nothing the reviewer notes. Welcome review of implementations without requiring it.

**Workarounds:** Dashboards, status reports, meetings, and reviewing a sample of the work itself.

**Solution ids:**
- [review-tracker](#review-tracker) (Review tracker)

**Ideal ids:**
- [ideal-review-by-metric](../../SPECS.md#ideal-review-by-metric) (Optimized human value)

**Parent problem ids:**
- [prob-progress-waits-on-people](../../SPECS.md#prob-progress-waits-on-people) (Progress waits on people)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### review-tracker

<!-- esoi-base: name=821f9455 approach=eebb3ed1 purpose=8d65c1c5 description=60f83785 out_of_scope=8ea333e8 measures_of_success=cfb5870e milestones=0d9b149d knowledge=3bb3daae parameters=9c311e53 inputs=be092d96 outputs=2fc74cab effects=b7c9d98b usage_notes=05cb41dd application_question=8d3a2a5f problem_ids=1e2748a9 ideal_ids=a7913531 metric_ids=e224f0fc interface_name=5ee84c19 implementations=ba094735 selected=4e9f6192 authoritative_metric_id=e224f0fc delegates_to=9ef33d0f change_driver=59e094f3 ideal_ids_limitations=2a93fe08 milestones_sentence=7837a11e -->

> Chosen now: [Spreadsheet of the whole network](#review-trackertracker-and-sheet) (it is the one selected and it leads the metric, 10 of 10 cases).

**Name:** Review tracker

**Approach:** Bring each specification of an intent before its owner beside its latest result, where they already review, and keep what they note with the specification it concerns.

**Purpose:** Bring the whole of an intent and its latest results before its owner for review.

**Description:** An intent owner's most practical value may be at any part of a structure, and they find where more readily when every part is seen with its latest result. The whole network of an intent (its problems, ideals, solutions, implementations and metrics) comes before its owner where they already review, each part beside its latest result and whether that result passed. What the owner notes in response is kept with the part it concerns, however often what they see is refreshed. Nothing but the review itself is held there, so it can't become a second source of truth.

**Out of scope:** Judging whether a result passes; this solution shows that judgement and keeps the reviewer's response to it. It's also not where a specification is written or corrected.

**Measures of success:** The share of review decisions an intent owner can make from what is shown, with every note they make kept, for the attention spent.

**Milestones:**
- tier-review-coverage [metric=metric-review-coverage@tier-2 | met=2026-10-26]
  - **Sentence:** Tier 2 of Review coverage passes: in every case checked, each specification is shown with its latest result, and every note a reviewer makes is found again after what is shown is refreshed.
- tier-passes-simulated [metric=metric-review-coverage@tier-4]
  - **Sentence:** Tier 4 passes: for all of 5 simulated AI intent owners, every review decision on a representative intent is made from what is shown, with less attention than from the best available baseline.
- final-tier-intent [metric=metric-review-coverage@tier-final]
  - **Sentence:** The final tier: all of 3 intent owners make 30 review decisions between them from what is shown without opening an implementation, and any decision that needed more has improved the implementation and been re-evaluated on the same person if available.

**Knowledge:**
- A reviewer needs the whole before its parts, so the entire network of an intent is shown at once and details on demand. *(perspective; Overview first, zoom and filter, then details on demand: Shneiderman, The Eyes Have It, 1996)* <!-- k-review-tracker-1 -->
- Matching by a lasting identifier lets what is shown be generated again without losing what a person added to it, so a reviewer's notes are kept by the specification they concern. *(best guess; Chosen in this library's design; not drawn from a published source)* <!-- k-review-tracker-2 -->
- People review most readily in a medium they already use and can sort and annotate, so the review is brought to such a medium, not the reviewer to a new one. *(assumption; Chosen by the author, from reviewing with a team; not drawn from a published source)* <!-- k-review-tracker-3 -->

**Parameters:** Which kinds of specification are shown.

**Inputs:** The specifications of an intent, and its recorded results.

**Outputs:** Each specification beside its latest result and whether that result passed, with the reviewer's notes.

**Effects:** Keeps the reviewer's notes; changes no specification.

**Usage notes:** Use when an intent owner reviews an intent or its results.

**Application question:** What intent do you want to review, and what kinds of its specifications do you want to see?

**Problem ids:**
- [prob-review-needs-implementations](#prob-review-needs-implementations) (Review requires reading implementations)

**Ideal ids:**
- [ideal-review-by-metric](../../SPECS.md#ideal-review-by-metric) (Optimized human value)
  - **Limitations:** Whether the owner's contributions shift toward the parts of a structure where they yield the most value is outside the measurement, which sees only whether review decisions can be made from what is shown and whether notes are kept.

**Metric ids:**
- [metric-review-coverage](#metric-for-review-tracker)

**Interface name:** ReviewTracking

**Implementations:**
- [tracker-and-sheet](#review-trackertracker-and-sheet) (Spreadsheet of the whole network)
- [pull-request-review](#review-trackerpull-request-review) (Review where changes are proposed)

**Selected:** [tracker-and-sheet](#review-trackertracker-and-sheet) (Spreadsheet of the whole network)

**Authoritative metric id:** [metric-review-coverage](#metric-for-review-tracker)

**Delegates to:**
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Intent registry)
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Cascading comparison)

**Change driver:** alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### review-tracker:tracker-and-sheet

<!-- esoi-base: name=4b3fb7fb description=2c2f110f advantages=213e6d62 disadvantages=9970910c artifacts=61edb613 solution_id=c6305e42 -->

**Name:** Spreadsheet of the whole network

**Description:** The whole network of an intent is generated as five tables (problems, ideals, solutions, implementations and metrics), one row for each specification with its latest result and whether it passed, and mirrored to a spreadsheet where the reviewer reads, sorts and writes in columns of their own. Rows are matched by the id of the specification, so the reviewer's columns are kept each time the tables are generated, and are stored beside the specifications; every other column is generated again.

**Advantages:** Because it is a spreadsheet, the reviewer sorts and annotates with skills they already have, and sees the whole network at once. Because only the reviewer's own columns are kept, the review can't alter a specification by accident.

**Disadvantages:** Whatever a reviewer changes outside their own columns is overwritten when the tables are next generated, so a correction to a specification must be made elsewhere. It depends on one spreadsheet service and the access it requires.

**Artifacts:**
- [implementations/python/esoi/understanding/review_tracker/interface.py::TrackerAndSheet](interface.py)
- $ esoi tracker build | generates the review tables
- $ esoi sheet-sync | mirrors the tables to the spreadsheet and brings the reviewer's columns back
- $ esoi run review_tracker --impl live_tracker | measures this implementation on its solution's metric

**Solution id:** [review-tracker](#review-tracker) (Review tracker)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### review-tracker:pull-request-review

<!-- esoi-base: name=23be93c7 description=e54a9577 advantages=608aa7ec disadvantages=ac83394f solution_id=c6305e42 baseline=d824a183 -->

**Name:** Review where changes are proposed

**Description:** Each change proposed to a system is shown with a generated summary of the specifications and results it changes, and the reviewer responds there.

**Advantages:** There's no separate view to keep, and review happens at the moment of change, where a team already reviews work.

**Disadvantages:** The reviewer sees only what changed and never the whole network at once, so what has gone unreviewed stays unseen. It requires the reviewer to hold an account where the code is kept.

**Solution id:** [review-tracker](#review-tracker) (Review tracker)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Review tracker

<!-- esoi-base: purpose=86132f8a cascading_conditionals=18d09a4d expiration=c1cd49b7 solution_ids=c6305e42 measuring_solution_ids=554efb0d parameters=483080d6 command=c86e0960 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=52be0e83 cascading_conditionals_rating=44136fa3 cascading_conditionals_pass=3d0ec76a cascading_conditionals_when=828adb61 -->

**Metric id:** metric-review-coverage · **Measures:** [review-tracker](#review-tracker)

> **Formula:** The share of review decisions made from what is shown alone, with the note on each kept, over all decisions evaluated.

**Formula:**

> **Measured by:**
>
> - **Real measurement** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of review decisions made from what is shown alone, with the note on each kept, over all decisions evaluated. Where no one reviews (tier 2), a decision is a case: a specification found beside its latest result, or a note found again after what is shown is refreshed.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let an intent owner make their review decisions from what is shown, every specification beside its latest result, with every note they make kept, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost over an intent constructed for the check: every specification is looked for beside its latest result, a reviewer's notes are written, what is shown is generated again, and the notes are looked for.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and when how specifications and results are shown changes.
- one-review [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated AI intent owner makes the review decisions of one representative intent from what is shown alone, and names each decision for which it was not enough.
  - **Pass:** Every decision is made from what is shown alone.
  - **When:** After the offline tier passes.
- five-reviews [sample=sample:5 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Five simulated AI intent owners of differing intents do the same, and the attention each spends is compared with reviewing from the best available baseline.
  - **Pass:** All five decide from what is shown alone, with less attention than their baseline.
  - **When:** After one review passes.
- three-owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Three intent owners make thirty review decisions on their own intents between them from what is shown, and indicate each decision that required opening an implementation; each such decision improves the implementation and is re-evaluated with the same person where available.
  - **When:** After five reviews pass.

**Expiration:** Results expire when how specifications and results are shown changes; a tier's result otherwise stands.

**Solution ids:**
- [review-tracker](#review-tracker) (Review tracker)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Real measurement)

**Parameters:**

- **Real measurement** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: review decisions, each made by a simulated or real intent owner from what is shown alone; where no one reviews (the offline tier) a decision is a case: a specification found beside its latest result, or a note found again after what is shown is refreshed. Pass rule: a decision passes when it is made from what is shown alone with the note on each kept; the value is the share of decisions that pass, over all decisions evaluated. Ensures: Ensures an intent owner can make their review decisions from what is shown, every specification beside its latest result, and that every note they make is kept. Limits: It sees whether a decision could be made and a note was kept, not whether the decision was a good one, nor whether the owner's contributions move toward the parts of the structure where they yield the most value. Attention is counted as what is read before the first relevant specification is reached, which is coarser than the effort a reader feels.

**Command:** esoi run review_tracker --impl live_tracker

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-for-pragmatic-optimization)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
