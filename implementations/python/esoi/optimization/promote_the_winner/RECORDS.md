# Records of promote_the_winner

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Problems

### prob-winner-not-adopted

<!-- esoi-base: name=b649a25e description=5f710a7f who_has_it=31ad7cdf significance=c66e8f71 impediment=f3b8c668 workarounds=aba9720a solution_ids=541c80e4 ideal_ids=5f333583 parent_problem_ids=aae851f8 -->

**Name**: Winner not adopted

**Description**: A rival that clearly beats the selected implementation on the solution's own metric stays unadopted until someone notices and edits the selection, the metric's command and the record of why, by hand.

**Who has it**: Maintainers and AI agents, and the people who steer by metrics and want the best implementation used.

**Significance**: Measuring an alternative is pointless if adopting the winner is a chore, and the evidence for a switch is scattered or lost.

**Impediment**: A switch must not rest on a result without provenance, on different cases, or on code that has since changed. A person may want to approve some switches. A selection table that holds its own default would then disagree with the records.

**Workarounds**: Model registries and deployment gates promote a model past a metric threshold; ranking boards show who is ahead without switching anything.

**Solution ids**:
- [promote-the-winner](#promote-the-winner) (Promote the Winner)

**Ideal ids**:
- [ideal-metric-chosen-defaults](../../RECORDS.md#ideal-metric-chosen-defaults) (Metric-chosen defaults)
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Best available implementation)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Solutions

### promote-the-winner

<!-- esoi-base: name=2671abf2 description=e7d74b93 purpose=267eaf15 approach=d44106c3 out_of_scope=424607f6 measures_of_success=56d3e3cf milestones=7947dae3 knowledge=f3f2f15b parameters=21fdde49 inputs=fef1a73c outputs=54ca2d35 effects=ed56a606 usage_notes=ad41218e problem_ids=643faeaf ideal_ids=5f333583 metric_ids=c7c271f1 interface_name=00cb2f49 implementations=3a45a642 selected=cf30fb10 delegates_to=fa28d557 change_driver=fdf9ba08 -->

> Chosen now: [Promotion on the leaderboard's verdict](#promote-the-winnermargin-promotion) (it is the one selected). The metric's leader is `live_promote`.

**Name**: Promote the Winner

**Description**: Moves a project to its best implementation on evidence, with the proof attached, and stops short of the switch when a person must approve it.

**Purpose**: Switch the selection to the rival that clearly wins on the solution's own metric, with the evidence recorded, or propose it when a person must approve.

**Approach**: Switch the selection only on current, comparable, verified results beyond the noise, and otherwise propose the exact change.

**Out of scope**: Deciding what is best; promoting on stale or incomparable results.

**Measures of success**: A switch happens only on current, comparable, verified results beyond the noise and only where the solution allows it; otherwise the exact proposal is printed. Standing conditions: A clear winner becomes the selected implementation without hand editing, and every switch carries its evidence.

**Milestones**: 1. Promotion correctness: a winner is promoted only on current, comparable, verified results beyond the noise, and the exact proposal is printed otherwise. [met: 2026-10-26]

**Knowledge**:
- Model registry promotion gates. *(best guess; the solution's knowledge field of promote-the-winner, migrated 2026-11-08)* <!-- k-promote-the-winner-1 -->
- the leaderboard's same-cases comparison and noise margins. *(best guess; the solution's knowledge field of promote-the-winner, migrated 2026-11-08)* <!-- k-promote-the-winner-2 -->

**Parameters**: A solution id (optional) and a dry run.

**Inputs**: The results log, the records, and the `promotion` cell of each solution.

**Outputs**: Edits to selected, selected_by and the metric's command, or a printed proposal.

**Effects**: Rewrites the solution and metric rows and rebuilds the review tracker.

**Usage notes**: Put `automatic` in a solution's `promotion` cell where its policy lets the metric decide; leave it empty to review each proposal.

**Problem ids**:
- [prob-winner-not-adopted](#prob-winner-not-adopted) (Winner not adopted)

**Ideal ids**:
- [ideal-metric-chosen-defaults](../../RECORDS.md#ideal-metric-chosen-defaults) (Metric-chosen defaults)
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Best available implementation)

**Metric ids**:
- [metric-promotion-correctness](#metric-promotion-correctness) (Promotion correctness)

**Interface name**: WinnerPromoting

**Implementations**:
- [margin-promotion](#promote-the-winnermargin-promotion) (Promotion on the leaderboard's verdict)
- [person-edits-the-records](#promote-the-winnerperson-edits-the-records) (A person edits the records)

**Selected**: [margin-promotion](#promote-the-winnermargin-promotion) (Promotion on the leaderboard's verdict)

**Delegates to**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [review-tracker](../../understanding/review_tracker/RECORDS.md#review-tracker) (Review Tracker)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### promote-the-winner:margin-promotion

<!-- esoi-base: solution_id=541c80e4 name=359b2d1c description=ad6df75f advantages=8d0373b3 disadvantages=6de933e0 artifacts=7ac5ff11 uses_solution_ids=77f645af -->

**Solution id**: [promote-the-winner](#promote-the-winner) (Promote the Winner)

**Name**: Promotion on the leaderboard's verdict

**Description**: Where a rival beats the selected implementation on the same cases beyond the noise, the solution's selected cell and the metric's command are switched and the evidence is written beside them, when the solution's promotion cell says automatic; otherwise the same edits are printed as a proposal.

**Advantages**: Reuses the ranking the check already trusts; refuses unverified, incomparable and stale results; leaves the choice to a person where the policy asks. Selected because: the only one built; its cases pin the behaviour any rival must keep, and never promoting fails them

**Disadvantages**: Rests on the leaderboard's fixed margins; knows only the metric's own cases, not whether the rival is acceptable in other ways.

**Artifacts**:
- [implementations/python/esoi/optimization/promote_the_winner/interface.py::MarginPromotion](interface.py)

**Uses solution ids**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Implementation Leaderboard)
- [measurement-harness](../measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### promote-the-winner:person-edits-the-records

<!-- esoi-base: solution_id=541c80e4 name=440d988b description=fde7f91a advantages=508a8521 disadvantages=87c0d839 -->

**Solution id**: [promote-the-winner](#promote-the-winner) (Promote the Winner)

**Name**: A person edits the records

**Description**: A person reads the board, then edits the selected cell, the metric command and the reason by hand.

**Advantages**: A person sees every switch.

**Disadvantages**: A chore that is postponed, and the evidence for the switch is often not written down.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-promotion-correctness

<!-- esoi-base: name=0448b615 purpose=573af283 record=9c3817fb solution_ids=541c80e4 command=2c6beaf0 parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Promotion correctness

**Purpose**: Measures whether a clear winner is promoted only on current, comparable, verified results and only where the policy allows it.

**Record**: Cases passed out of cases run for each implementation on the same cases, one row per run in the results log pinned to the commit and the case hash.

**Solution ids**:
- [promote-the-winner](#promote-the-winner) (Promote the Winner)

**Command**: esoi run promote_the_winner --impl live_promote

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
