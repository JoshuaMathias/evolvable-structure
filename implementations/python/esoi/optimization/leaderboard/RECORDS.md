# Records of leaderboard

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Solutions

### leaderboard

<!-- esoi-base: name=96c067ca description=e901333c purpose=e847c465 approach=9771a120 out_of_scope=00543c49 measures_of_success=27283e7f milestones=dfa3efcc knowledge=5aab996e parameters=510c285e inputs=81e5d423 outputs=d85f2f3c effects=903ea500 usage_notes=832ef4a6 problem_ids=49eb0632 ideal_ids=61759337 metric_ids=f4d3bc0e interface_name=4a6d15e1 implementations=4c974a72 selected=7a8c09b9 delegates_to=cbb371be change_driver=fdf9ba08 -->

> Chosen now: [Margin leaderboard](#leaderboardmargin-leaderboard) (it is the one selected). The metric's leader is `live_leaderboard`.

**Name**: Implementation Leaderboard

**Description**: Turns recorded results into an honest verdict on which implementation is best, and says so plainly when the result is a tie or the evidence is not comparable.

**Purpose**: Decide from recorded results which implementation is best, or whether they tie.

**Approach**: Compare the recorded scores of the implementations on the same cases and call a winner only when the gap is beyond the noise.

**Out of scope**: Running; switching the selection.

**Measures of success**: Its verdicts match known rankings on pinned cases and never call a tie a win. Standing conditions: A win is called only outside the noise margin; ties, losses and unmeasured arms are labelled as such; comparison-only arms are never rivals.

**Milestones**: 1. Ranking correctness: the verdict matches the known right verdict on every pinned result set, ties and different case sets included. [met: 2026-10-26]

**Knowledge**:
- Statistical noise in small judged samples. *(best guess; the solution's knowledge field of leaderboard, migrated 2026-11-08)* <!-- k-leaderboard-1 -->
- cost and token accounting. *(best guess; the solution's knowledge field of leaderboard, migrated 2026-11-08)* <!-- k-leaderboard-2 -->
- Pareto comparison of quality and cost. *(best guess; the solution's knowledge field of leaderboard, migrated 2026-11-08)* <!-- k-leaderboard-3 -->
- A cascading conditional's own text (instruction, rating, pass, when) does not fit the one-cell bracket form (prose can hold `` > ``, `` | `` or ``]``), so it is stored beside it, one JSON cell per field from stage name to text, the same shape as any other edge field. *(best guess; the author's build, 2026-12-13 (cascade_stages.TEXT_FIELDS, edges.py))* <!-- k-leaderboard-4 -->

**Parameters**: Noise margin and spend tolerance per component.

**Inputs**: The results log.

**Outputs**: A verdict per solution and a ranked board.

**Effects**: None.

**Usage notes**: The check requires the selected implementation to be the winner or a declared tie with a reason.

**Problem ids**:
- [prob-any-lead-replaces-the-selected-arm](../RECORDS.md#prob-any-lead-replaces-the-selected-arm) (Any lead replaces the selected arm)
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-measurements-untrusted](../RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)
- [prob-one-run-decides-a-ranking](../RECORDS.md#prob-one-run-decides-a-ranking) (One run decides a ranking)
- [prob-simulated-arm-false-loss](../RECORDS.md#prob-simulated-arm-false-loss) (Simulated arm shows a false loss)

**Ideal ids**:
- [ideal-metric-chosen-defaults](../../RECORDS.md#ideal-metric-chosen-defaults) (Metric-chosen defaults)
- [ideal-trustworthy-evidence](../../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Best available implementation)

**Metric ids**:
- [metric-ranking-correctness](#metric-ranking-correctness) (Ranking correctness)

**Interface name**: Leaderboarding

**Implementations**:
- [margin-leaderboard](#leaderboardmargin-leaderboard) (Margin leaderboard)
- [posterior-ranking](#leaderboardposterior-ranking) (Probability each arm is best)

**Selected**: [margin-leaderboard](#leaderboardmargin-leaderboard) (Margin leaderboard)

**Delegates to**:
- [measurement-harness](../measurement_harness/RECORDS.md#measurement-harness) (Measurement Harness)
- [promote-the-winner](../promote_the_winner/RECORDS.md#promote-the-winner) (Promote the Winner)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### leaderboard:margin-leaderboard

<!-- esoi-base: solution_id=6a86dd61 name=64ce9cbd description=e82b1925 advantages=06be1a48 disadvantages=de69e281 artifacts=30df9a69 -->

**Solution id**: [leaderboard](#leaderboard) (Implementation Leaderboard)

**Name**: Margin leaderboard

**Description**: Compares the result of each implementation on the same case hash (the pool of its repeated runs of the same code on those cases, else its latest run), calls a win only beyond a pass-rate margin or spend tolerance, and labels ties, losses, unmeasured and comparison-only arms.

**Advantages**: Honest about noise; one ranking reused by the check. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: Fixed margins are a rough stand-in for proper confidence intervals.

**Artifacts**:
- [implementations/python/esoi/optimization/leaderboard/interface.py::MarginLeaderboard](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### leaderboard:posterior-ranking

<!-- esoi-base: solution_id=6a86dd61 name=d96d2457 description=f747462b advantages=8486c3d1 disadvantages=bebdad99 -->

**Solution id**: [leaderboard](#leaderboard) (Implementation Leaderboard)

**Name**: Probability each arm is best

**Description**: Ranks the arms by the probability, given their per-case results, that each is the best, instead of calling a winner past a margin.

**Advantages**: Says how likely each arm is to be best, and is informative at small samples.

**Disadvantages**: Needs a prior that has to be justified, and a probability is harder to read than a verdict.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-ranking-correctness

<!-- esoi-base: name=cf8460da purpose=09f8955e record=70dd2096 solution_ids=6a86dd61 command=7cf24453 parent_metric_ids=f5678275 run_policy_ids=a8083038 -->

**Name**: Ranking correctness

**Purpose**: Share of pinned result sets where the leaderboard's verdict matches the known right verdict, including ties and different case sets.

**Record**: The share of pinned result sets where the leaderboard's verdict matches the known right verdict, per run of the ranking cases.

**Solution ids**:
- [leaderboard](#leaderboard) (Implementation Leaderboard)

**Command**: esoi run rank_implementations --impl live_leaderboard

**Parent metric ids**:
- [metric-provenance-completeness](../measurement_harness/RECORDS.md#metric-provenance-completeness) (Provenance completeness)
- [metric-check-dependability](../../structure/structure_check/RECORDS.md#metric-check-dependability) (Check dependability)
- [metric-review-coverage](../../understanding/review_tracker/RECORDS.md#metric-review-coverage) (Review coverage)
- [metric-promotion-correctness](../promote_the_winner/RECORDS.md#metric-promotion-correctness) (Promotion correctness)
- [metric-public-evidence](../when_metrics_are_run/public_evidence/RECORDS.md#metric-public-evidence) (Public evidence graded)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
