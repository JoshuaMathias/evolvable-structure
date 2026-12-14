# Records of promote_the_winner

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Problems

### prob-winner-not-adopted

<!-- esoi-base: name=b7c26200 description=13abfb9c who_has_it=c8b51ded significance=583b4b5a impediment=f85c4cf7 constraints=37416d3f workarounds=0f20222e solution_ids=541c80e4 ideal_ids=5f333583 parent_problem_ids=aae851f8 -->

**Name**: Best implementation not in use

**Description**: An implementation that its solution's metric shows to be better than the selected one is not put into use.

**Who has it**: Those who depend on the solution, and the intent owners and contributors whose improvement goes unused.

**Significance**: On one extreme, the gain already paid for in building and measuring a better implementation goes unreceived, and measuring comes to seem pointless; on the other extreme, a change made without sound evidence, or without the approval it needed, breaks the trust of those who depend on the solution.

**Impediment**: Switching to a better implementation is a separate act from measuring it, it falls to whoever happens to notice, and a change to what others depend on calls for a certainty that the one who notices may not have.

**Constraints**: Put the implementation the metric shows to be best into use by default, without anyone attending to it. Act only on results that are current and comparable. Keep the evidence for each change with the change. Leave the change to a person where the intent owner requires approval, prepared so that approving is their only effort.

**Workarounds**: Periodic review of results, approval of each release, and thresholds a result must pass before a change is allowed.

**Solution ids**:
- [promote-the-winner](#promote-the-winner) (Automatic promotion)

**Ideal ids**:
- [ideal-metric-chosen-defaults](../RECORDS.md#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Realized improvement)

**Parent problem ids**:
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### promote-the-winner

<!-- esoi-base: name=372f3c68 description=3a007725 purpose=41c758ee approach=9c8bb915 application_question=a44e3701 out_of_scope=c6fa1dee measures_of_success=7e14927e milestones=46ac0d52 knowledge=3c1b7d97 tags=51a91ab8 parameters=ee916ef7 inputs=4ef7c784 outputs=3dabbee7 effects=7fcde744 usage_notes=e9864157 problem_ids=643faeaf ideal_ids=5f333583 metric_ids=c7c271f1 interface_name=00cb2f49 implementations=3a45a642 selected=cf30fb10 authoritative_metric_id=c7c271f1 delegates_to=fa28d557 change_driver=fdf9ba08 ideal_ids_limitations=c5cc3798 -->

> Chosen now: [Promotion written into the specification](#promote-the-winnermargin-promotion) (it is the one selected). The metric's leader is `live_promote`.

**Name**: Automatic promotion

**Description**: A better implementation has value only once it is in use, and it comes into use reliably only when no one has to attend to it. Whichever implementation a solution's metric determines best becomes the one selected, so all who depend on the solution benefit by default. A change is made only on evidence that is current and comparable, and that evidence is kept with the change, so anyone can later see why the selection is what it is. Where the intent owner requires approval, the same change is prepared in full and left for a person to apply, so approving takes a moment. The intent owner's attention moves from choosing implementations to the metric that chooses.

**Purpose**: Put the best implementation of each solution into use for all who depend on it.

**Approach**: Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required.

**Application question**: When your metric determines a better implementation, what puts it into use?

**Out of scope**: Determining which implementation is best; this solution acts on a determination and makes none. It's also not the delivery of the selected implementation to each place the solution is used, only the change of which one is selected.

**Measures of success**: The share of occasions on which a solution's selection ends as its metric and its intent owner's requirements say it should.

**Milestones**:
1. Every prepared occasion with a known right outcome ends as it should, at no cost. [met: 2026-10-26]
2. In one real solution, an implementation its metric determines better becomes the selected one without a person editing anything, and every dependent uses it.
3. Across 30 real occasions in 5 diverse solutions, the selection ends as it should more often, and sooner, than with the best available baseline of a person reviewing results.
4. Human intent owners of 5 intents indicate that every change made or prepared for their solutions was the change they wanted.

**Knowledge**:
- People keep what they already have even when a better option is known, so the change to a better implementation is made without waiting on anyone's initiative. *(evidence; Samuelson and Zeckhauser, Status Quo Bias in Decision Making, 1988)* <!-- k-promote-the-winner-1 -->
- Automation that acts without showing its reasons is either trusted too much or left unused, so every change keeps its evidence and a person can require approval. *(evidence; Parasuraman and Riley, Humans and Automation: Use, Misuse, Disuse, Abuse, 1997)* <!-- k-promote-the-winner-2 -->
- Structure enables the automatic use of the best implementation for a solution, so the intent owner need only review metrics. *(assumption; Chosen by the author; principle 4 in the skill)* <!-- k-promote-the-winner-3 -->

**Tags**: [{"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: A solution, or all solutions when none is named; whether to apply the change or only show it; and each solution's `promotion` setting, `automatic` or empty for a person to apply.

**Inputs**: The determination made for each solution, the kept results behind it, and the solution's specification.

**Outputs**: For each solution: the change made, the change prepared for a person, or the reason nothing changes.

**Effects**: Where permitted, changes which implementation the solution selects, the command of its metric and the stated reason for the selection, and rebuilds the review tracker.

**Usage notes**: `esoi select --promote` shows what would change, and `--apply` applies it. Set a solution's `promotion` to `automatic` where its metric may decide alone.

**Problem ids**:
- [prob-winner-not-adopted](#prob-winner-not-adopted) (Best implementation not in use)

**Ideal ids**:
- [ideal-metric-chosen-defaults](../RECORDS.md#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-review-by-metric](../../RECORDS.md#ideal-review-by-metric) (Optimized human value)
  - **Limitations**: Where an intent owner's contribution has the most value is outside the measurement, which observes only whether selections follow the metric.
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Realized improvement)

**Metric ids**:
- [metric-promotion-correctness](#metric-promotion-correctness) (Promotion soundness)

**Interface name**: WinnerPromoting

**Implementations**:
- [margin-promotion](#promote-the-winnermargin-promotion) (Promotion written into the specification)
- [person-edits-the-records](#promote-the-winnerperson-edits-the-records) (A person changes the selection)

**Selected**: [margin-promotion](#promote-the-winnermargin-promotion) (Promotion written into the specification)

**Authoritative metric id**: [metric-promotion-correctness](#metric-promotion-correctness) (Promotion soundness)

**Delegates to**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [review-tracker](../../understanding/review_tracker/RECORDS.md#review-tracker) (Review tracker)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### promote-the-winner:margin-promotion

<!-- esoi-base: solution_id=541c80e4 name=e3b814ed description=0ead2811 advantages=d1baaecc disadvantages=4ec8d60e artifacts=9684f410 uses_solution_ids=7c8f8546 -->

**Solution id**: [promote-the-winner](#promote-the-winner) (Automatic promotion)

**Name**: Promotion written into the specification

**Description**: The determination made for each solution is read, and where another implementation is determined better than the selected one, on the same cases and with current results, the solution's selection, the command of its metric and the stated reason are changed together in the specification, with the evidence kept beside them. Each solution states whether its metric may decide alone; where it may not, the identical change is shown for a person to apply with one command. Results that are outdated, unverified or on unlike cases are refused.

**Advantages**: Because it acts on the same determination every other part of the framework reads, the selection never disagrees with the comparison. Because the change and its evidence are written together into the specification, the reason for every selection can be reviewed later, and reversed. Because each solution chooses between an automatic and a prepared change, it serves both a new solution and one whose dependents require caution.

**Disadvantages**: It knows only what the metric weighs, so an implementation unacceptable for a reason outside the metric is promoted all the same. It changes the specification where it is kept, so a system that reads its selection elsewhere must still take up the change. A change left for a person waits for as long as no one looks.

**Artifacts**:
- [implementations/python/esoi/optimization/promote_the_winner/interface.py::MarginPromotion](interface.py)
- $ esoi select --promote | shows or applies the change for each solution

**Uses solution ids**:
- [leaderboard](../leaderboard/RECORDS.md#leaderboard) (Cascading comparison)
- [measurement-harness](../measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)
- [implementation-selection](../../runtime/implementation_selection/RECORDS.md#implementation-selection) (Contextual selection)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### promote-the-winner:person-edits-the-records

<!-- esoi-base: solution_id=541c80e4 name=c83eaf45 description=9fb3f7ab advantages=2c7564c0 disadvantages=f5aa63e9 -->

**Solution id**: [promote-the-winner](#promote-the-winner) (Automatic promotion)

**Name**: A person changes the selection

**Description**: A person reads the results of each solution when they choose to, decides whether another implementation should be selected, and changes the selection and its stated reason by hand.

**Advantages**: Because a person makes every change, what no metric weighs is taken into account, and nothing changes without someone answerable for it.

**Disadvantages**: A change happens only when someone looks, so a better implementation can wait unused indefinitely. The evidence for a change is kept only if the person writes it down. It holds the intent owner's attention on implementations, when it is worth the most at the metric.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-promotion-correctness

<!-- esoi-base: name=f747e31b purpose=87bdb98e record=475183b1 limitations=c1125f31 cascading_conditionals=aeb07f84 expiration=4a09166a solution_ids=541c80e4 command=2c6beaf0 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=12ae766d cascading_conditionals_pass=52ef7dd3 cascading_conditionals_when=6b6f39ab -->

**Name**: Promotion soundness

**Purpose**: Ensures all who depend on a solution use the implementation its metric determines best, and that no selection changes on evidence that does not warrant it.

**Record**: The share of occasions on which the selection ends as it should, over all occasions evaluated: changed to the implementation determined best where the evidence is current and comparable and the change is permitted, prepared for a person where approval is required, and left as it was otherwise.

**Limitations**: It sees whether a change followed the evidence, not whether the evidence deserved to be followed: a metric that misrepresents the intent owner is promoted just as soundly. A prepared occasion has a right outcome by construction. How long a change left for a person waits is not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Prepared occasions with a known right outcome are decided at no cost: a better implementation on current and comparable evidence, evidence that is outdated, unverified or on unlike cases, and solutions that do and do not permit an automatic change.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-solution [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: In one real solution whose metric determines an implementation better than the one selected, the change is carried through to those who depend on the solution.
  - **Pass**: The selection changes as it should, its evidence is kept, and every dependent uses the new implementation without changing.
  - **When**: After the cases pass, when such an occasion arises.
- thirty-occasions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty real occasions across five or more diverse solutions are observed in the same way, stopping at the first selection that does not end as it should.
  - **Pass**: All end as they should.
  - **When**: After one solution passes, as occasions arise in real use. No separate run is needed.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents review the changes made and prepared for their own solutions, and indicate for each whether it was the change they wanted; each contrary answer is traced to its cause and corrected.
  - **When**: After thirty occasions pass.

**Expiration**: Results expire when how a selection is changed, or what evidence a change requires, changes; a tier's result otherwise stands.

**Solution ids**:
- [promote-the-winner](#promote-the-winner) (Automatic promotion)

**Command**: esoi run promote_the_winner --impl live_promote

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../RECORDS.md#metric-intent-owner-value-efficiency) (Intent owner value efficiency)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
