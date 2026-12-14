# Records of leaderboard

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../RECORDS.md#optimization)

## Solutions

### leaderboard

<!-- esoi-base: name=742d2e72 description=4fcacace purpose=2c36fc25 approach=d22bbec6 application_question=09f1f063 out_of_scope=e3796d6a measures_of_success=3a9749dc milestones=d86a2128 knowledge=8cea2c38 tags=883c14b3 parameters=27087f8f inputs=7f857fb3 outputs=f3883738 effects=844bf4ec usage_notes=1099d32a problem_ids=49eb0632 ideal_ids=61759337 metric_ids=f4d3bc0e interface_name=4a6d15e1 implementations=4c974a72 selected=7a8c09b9 authoritative_metric_id=f4d3bc0e delegates_to=cbb371be change_driver=fdf9ba08 ideal_ids_limitations=8dca809f milestones_sentence=3047b95a -->

> Chosen now: [Highest result, with exact tests of its lead](#leaderboardmargin-leaderboard) (it is the one selected and it leads the metric, 57 of 57 cases).

**Name**: Cascading comparison

**Description**: No one knows beforehand which implementation is best, so the implementations of each solution are compared on its one authoritative metric, and the comparison determines the best. The metric is run as cascading tiers, from an idea rated before anything is built to the most objective measure available, so many alternatives are explored at little cost and only those that pass a tier are measured at the next. The implementation with the highest result at the latest tier run is determined best, except that the implementation in use is kept, unless archived, where it scored higher at an earlier tier and has not yet been measured at that latest tier, until it is measured there too. Those who call a solution may state the tier that is sufficient for switching to the best implementation, with a default that the solution or its metric may give; results at a higher tier on the same versions of those implementations still supersede. Each determination states how certain it is: only results produced under the same conditions are compared, repeated measurements of one implementation count as one result, and an intent owner may require a greater lead before an implementation that many depend on is replaced.

**Purpose**: Determine the best implementation of each solution by its metric.

**Approach**: Compare the implementations of each solution on its authoritative metric through tiers of rising cost and fidelity, determine as best the one with the highest result at the latest tier run, keep the one in use where it led earlier until it too is measured at that tier, and state how certain the lead is.

**Application question**: How will your metric determine which implementation is best?

**Out of scope**: The results themselves; this solution compares the results it is given and produces none. It's also not a judgement beyond the metric: what the metric does not weigh, the comparison does not see, and a determination puts nothing into use.

**Measures of success**: The share of determinations that match the choice of an intent owner with full knowledge of the same results.

**Milestones**:
- case-made-metric [met=2026-10-26]
  - **Sentence**: Every case made for the metric, each a comparison whose right determination is known by construction, is determined rightly at no cost.
- real-solution-two
  - **Sentence**: For one real solution with two or more implementations, the determination and its stated certainty match the choice, and the confidence in it, of its intent owner shown the same results.
- across-comparisons-diverse
  - **Sentence**: Across 30 comparisons in 5 diverse real solutions, every determination matches, a greater share than for the best available baseline way of choosing, and each mismatch found on the way has improved the comparison or the metric it exposed.
- human-intent-owners
  - **Sentence**: Human intent owners of 5 intents would have chosen the same in 30 determinations made for their own solutions.

**Knowledge**:
- A small sample says little, and an interval around a rate shows how little, so every result is shown with the range it could truly lie in. *(theory; Wilson, Probable Inference, the Law of Succession, and Statistical Inference, 1927)* <!-- k-leaderboard-1 -->
- When two implementations are measured on the same cases, only the cases on which they differ say which is better. *(theory; McNemar, Note on the Sampling Error of the Difference Between Correlated Proportions or Percentages, 1947)* <!-- k-leaderboard-2 -->
- Comparing many alternatives produces a significant lead by chance unless the comparison accounts for how many were looked at. *(theory; Holm, A Simple Sequentially Rejective Multiple Test Procedure, 1979)* <!-- k-leaderboard-3 -->
- Those who depend on a solution use the implementation with the highest result on the latest tier ever run, except that the implementation in use is kept, unless archived, until it too is measured on that tier where it scored higher on an earlier one; a caller may state an earlier tier as sufficient for switching. *(assumption; The author, 2026-12-14: "The point of this sentence was to keep the incumbent (unless archived) until it's been tested too on the same"; the note on evaluation in the skill)* <!-- k-leaderboard-4 -->
- A rating is a measurement only when the meaning of every rating value is specified, and the first tier represents the preference of the intent owner. *(assumption; Chosen by the author; principles 4 and 10 in the skill)* <!-- k-leaderboard-5 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: For a project or one solution: how certain a lead must be before the selected implementation is replaced, and a tier the best must have reached. A tier of a metric may state the lead it requires. For a caller of a solution: the tier that is sufficient for switching to the best implementation.

**Inputs**: The kept results of each implementation, the tiers of the solution's metric, and the intent owner's ratings of ideas.

**Outputs**: For each solution: the implementation determined best, how certain its lead is, where each implementation stands at each tier, and the next tier worth running.

**Effects**: Reads results and changes no selection. An intent owner's rating of an idea is kept with the results, and a table of the evidence is written into a page when asked.

**Usage notes**: `esoi leaderboard` shows the determination for each solution; `esoi cascade SOLUTION` shows its metric's tiers and the next one worth running; `esoi check` reports a selected implementation that is not the one determined best.

**Problem ids**:
- [prob-any-lead-replaces-the-selected-arm](../RECORDS.md#prob-any-lead-replaces-the-selected-arm) (Selection follows any lead)
- [prob-best-alternative-unknown](../../RECORDS.md#prob-best-alternative-unknown) (Best alternative unknown)
- [prob-measurements-untrusted](../RECORDS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-one-run-decides-a-ranking](../RECORDS.md#prob-one-run-decides-a-ranking) (One measurement decides)
- [prob-simulated-arm-false-loss](../RECORDS.md#prob-simulated-arm-false-loss) (Simulation compared as real)

**Ideal ids**:
- [ideal-metric-chosen-defaults](../RECORDS.md#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-trustworthy-evidence](../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-best-available-implementation](../RECORDS.md#ideal-best-available-implementation) (Realized improvement)
  - **Limitations**: Whether the implementation determined best comes into use is outside the measurement, which ends at the determination.

**Metric ids**:
- [metric-ranking-correctness](#metric-ranking-correctness) (Determination accuracy)

**Interface name**: Leaderboarding

**Implementations**:
- [margin-leaderboard](#leaderboardmargin-leaderboard) (Highest result, with exact tests of its lead)
- [posterior-ranking](#leaderboardposterior-ranking) (Lead stated as a probability)

**Selected**: [margin-leaderboard](#leaderboardmargin-leaderboard) (Highest result, with exact tests of its lead)

**Authoritative metric id**: [metric-ranking-correctness](#metric-ranking-correctness) (Determination accuracy)

**Delegates to**:
- [measurement-harness](../measurement_harness/RECORDS.md#measurement-harness) (Real measurement)
- [promote-the-winner](../promote_the_winner/RECORDS.md#promote-the-winner) (Automatic promotion)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### leaderboard:margin-leaderboard

<!-- esoi-base: solution_id=6a86dd61 name=9943a19a description=b742e923 advantages=6cc05b1a disadvantages=835e929b artifacts=f157b307 uses_solution_ids=841740c4 -->

**Solution id**: [leaderboard](#leaderboard) (Cascading comparison)

**Name**: Highest result, with exact tests of its lead

**Description**: The implementation with the highest result at the latest tier run is determined best; the implementation in use, unless archived, is kept where it scored higher at an earlier tier and is not yet measured at that latest tier, until it is measured there, and any other implementation that leads only at an earlier tier is named as the next worth measuring. A caller, or the metric by default, may state the tier that is sufficient for switching. The certainty of a lead is stated through exact statistical tests on the cases two implementations share: a paired test where the outcome of each case is kept, a test on totals where it is not, and a labelled best guess where no test is possible. Repeated measurements of one implementation on the same cases are pooled, results on unlike cases are never compared, and a metric may require a significant lead, on all of its cases or on a named part of them, before the selected implementation is replaced. Ideas are compared before they are built, through the intent owner's ratings on a scale whose every value is defined.

**Advantages**: Because the highest result is used whether or not its lead is certain, a solution always runs the best it has, and no arbitrary margin delays an improvement. Because each test is exact and small enough to verify by hand, a stated certainty can be trusted at the small samples that early tiers afford. Because certainty is stated and not imposed, each solution decides how much it requires.

**Disadvantages**: A test of whether a lead is significant says less than how likely each implementation is to be best, so close alternatives remain a best guess until more cases are measured. Its tests need cases that pass or fail, or paired scores, and say nothing for a result kept as a single figure. An implementation measured on other cases stays uncompared.

**Artifacts**:
- [implementations/python/esoi/optimization/leaderboard/interface.py::MarginLeaderboard](interface.py)
- $ esoi leaderboard | shows the determination for each solution
- $ esoi cascade | shows a metric's tiers and the next one worth running
- $ esoi run rank_implementations --impl live_leaderboard | measures this implementation on its solution's metric

**Uses solution ids**:
- [intent-registry](../../structure/intent_registry/RECORDS.md#intent-registry) (Intent registry)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### leaderboard:posterior-ranking

<!-- esoi-base: solution_id=6a86dd61 name=4c23b147 description=33c13480 advantages=32a6d47b disadvantages=d2e398ed -->

**Solution id**: [leaderboard](#leaderboard) (Cascading comparison)

**Name**: Lead stated as a probability

**Description**: The implementation with the highest result at the latest tier run is determined best, and the one in use is kept as the solution's approach says; what differs is how the certainty of a lead is stated. From the outcome of each case, the probability that each implementation is truly the best of those compared is estimated and updated as each tier adds cases, so what early tiers showed carries into later ones, and how much the probabilities could still change says what further measurement is worth.

**Advantages**: Because it states how likely each implementation is to be best, it informs a choice at the small samples where a test of significance says only not yet. Because the probabilities show what further measurement could change, it also says when measuring more is worthwhile.

**Disadvantages**: It needs a prior belief about each implementation, which must be justified and can decide the outcome when cases are few. A probability asks more of a reader than a verdict does. It costs more to compute, and to verify by hand.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-ranking-correctness

<!-- esoi-base: name=757f036a purpose=6f6b5607 record=4360e368 limitations=0de59d59 cascading_conditionals=06b783e7 expiration=bd451f12 solution_ids=6a86dd61 command=7cf24453 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=61ecfce1 cascading_conditionals_pass=9f960f8a cascading_conditionals_when=f21dc04b -->

**Name**: Determination accuracy

**Purpose**: Ensures the implementation determined best is the one the intent owner would choose with full knowledge of the same results.

**Record**: The share of comparisons in which the implementation determined best is the one an intent owner who knows how each result was produced would choose, and the certainty stated for its lead agrees with how sure that owner is, over all comparisons evaluated.

**Limitations**: The intent owner's choice is itself a judgement, and a mismatch may reveal a metric that lacks a factor more than a fault in the comparison. A case made for the metric has a right answer by construction, which a real comparison lacks. Alternatives that were never measured are not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Cases made for the metric, each a set of results whose right determination is known by construction, are compared at no cost, including ties, results on unlike cases, repeated measurements, simulated results and required leads.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-solution [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: The kept results of one real solution with two or more implementations are compared, and its intent owner, shown the same results and how each was produced, says which implementation they would choose and how sure they are.
  - **Pass**: The determination matches the intent owner's choice, and its stated certainty agrees with how sure they are.
  - **When**: After the cases pass.
- thirty-comparisons [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty comparisons across five or more diverse real solutions are judged in the same way, an AI acting as intent owner from each intent's specification where no person is available, and the same comparisons are decided by the best available baseline way of choosing; stopping at the first mismatch of the implementation.
  - **Pass**: All match, and the value is above the baseline's.
  - **When**: After one solution passes.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents are shown thirty determinations made for their own solutions and say whether they would have chosen the same; each mismatch is traced to the comparison or to the metric, and improves the one at fault.
  - **When**: After thirty comparisons pass.

**Expiration**: Results expire when how implementations are compared changes; a tier's result otherwise stands.

**Solution ids**:
- [leaderboard](#leaderboard) (Cascading comparison)

**Command**: esoi run rank_implementations --impl live_leaderboard

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../RECORDS.md#metric-intent-owner-value-efficiency) (Intent owner value efficiency)

**Run policy ids**:
- [when-metrics-are-run](../when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
