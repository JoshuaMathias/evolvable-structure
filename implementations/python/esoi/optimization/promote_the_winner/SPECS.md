# Specifications of promote_the_winner

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../SPECS.md#optimization)

## Problems

### prob-winner-not-adopted

<!-- esoi-base: name=b7c26200 description=13abfb9c who_has_it=c8b51ded significance=583b4b5a impediment=f85c4cf7 constraints=37416d3f workarounds=93249ed9 solution_ids=541c80e4 ideal_ids=5f333583 parent_problem_ids=aae851f8 -->

**Name:** Best implementation not in use

**Description:** An implementation that its solution's metric shows to be better than the selected one is not put into use.

**Who has it:** Those who depend on the solution, and the intent owners and contributors whose improvement goes unused.

**Significance:** On one extreme, the gain already paid for in building and measuring a better implementation goes unreceived, and measuring comes to seem pointless; on the other extreme, a change made without sound evidence, or without the approval it needed, breaks the trust of those who depend on the solution.

**Impediment:** Switching to a better implementation is a separate act from measuring it, it falls to whoever happens to notice, and a change to what others depend on calls for a certainty that the one who notices may not have.

**Constraints:** Put the implementation the metric shows to be best into use by default, without anyone attending to it. Act only on results that are current and comparable. Keep the evidence for each change with the change. Leave the change to a person where the intent owner requires approval, prepared so that approving is their only effort.

**Workarounds:** A person changing the selection after reviewing results, approval of each release, and thresholds a result must pass before a change is allowed.

**Solution ids:**
- [promote-the-winner](#promote-the-winner) (Promote the best implementation)

**Ideal ids:**
- [ideal-metric-chosen-defaults](../SPECS.md#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-review-by-metric](../../SPECS.md#ideal-review-by-metric) (Optimized human value)
- [ideal-best-available-implementation](../SPECS.md#ideal-best-available-implementation) (Realized improvement)

**Parent problem ids:**
- [prob-best-alternative-unknown](../../SPECS.md#prob-best-alternative-unknown) (Best alternative unknown)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Solutions

### promote-the-winner

<!-- esoi-base: name=fd3cdfa6 approach=9c8bb915 purpose=ae927d59 description=3a007725 out_of_scope=3ee3664b measures_of_success=1fe872b7 milestones=65435a63 knowledge=3c1b7d97 tags=51a91ab8 parameters=df4a5391 inputs=59062a1c outputs=317157c6 effects=ed4bc88f usage_notes=189e339b application_question=1042af26 problem_ids=643faeaf ideal_ids=5f333583 metric_ids=c7c271f1 interface_name=00cb2f49 implementations=cf30fb10 selected=cf30fb10 authoritative_metric_id=c7c271f1 ideal_ids_limitations=c5cc3798 milestones_sentence=c0d58283 -->

> Chosen now: [Promotion Written into the Specification](#promote-the-winnermargin-promotion) (it is the one selected and it leads the metric, 17 of 17 cases).

**Name:** Promote the best implementation

**Approach:** Select whichever implementation the solution's metric determines best, on current and comparable evidence kept with the change, and prepare the change for a person wherever approval is required.

**Purpose:** Make the best implementation of each solution its selection, for all who depend on it.

**Description:** A better implementation has value only once it is in use, and it comes into use reliably only when no one has to attend to it. Whichever implementation a solution's metric determines best becomes the one selected, so all who depend on the solution benefit by default. A change is made only on evidence that is current and comparable, and that evidence is kept with the change, so anyone can later see why the selection is what it is. Where the intent owner requires approval, the same change is prepared in full and left for a person to apply, so approving takes a moment. The intent owner's attention moves from choosing implementations to the metric that chooses.

**Out of scope:** Determining which implementation is best; this solution acts on a determination and makes none. It's also not the delivery of the selected implementation to each place the solution is used, only the change of which one is selected, which those places follow by default.

**Measures of success:** The share of occasions, each a moment when a determination could change a solution's selection, on which the selection ends as it should: changed, prepared for a person, or left as it was.

**Milestones:**
- case-made-metric [met=2026-10-26]
  - **Sentence:** Every case made for the metric, each an occasion with a known right outcome, ends as it should at no cost.
- real-solution-implementation
  - **Sentence:** In one real solution, an implementation its metric determines better becomes the selected one without a person editing anything, with its evidence kept.
- across-real-occasions
  - **Sentence:** Across 30 real occasions in 5 diverse solutions, every selection ends as it should, a greater share than with the best available baseline of a person reviewing results.
- human-intent-owners
  - **Sentence:** Human intent owners of 5 intents indicate that each of 30 changes made or prepared for their solutions was the change they wanted.

**Knowledge:**
- People keep what they already have even when a better option is known, so the change to a better implementation is made without waiting on anyone's initiative. *(evidence; Samuelson and Zeckhauser, Status Quo Bias in Decision Making, 1988)* <!-- k-promote-the-winner-1 -->
- Automation that acts without showing its reasons is either trusted too much or left unused, so every change keeps its evidence and a person can require approval. *(evidence; Parasuraman and Riley, Humans and Automation: Use, Misuse, Disuse, Abuse, 1997)* <!-- k-promote-the-winner-2 -->
- Structure enables the automatic use of the best implementation for a solution, so the intent owner need only review metrics. *(assumption; Chosen by the author; principle 4 in the skill)* <!-- k-promote-the-winner-3 -->

**Tags:** [{"tag": "selection", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** solution (A solution, or all solutions when none is named), apply_mode (Whether to apply the change or only show it), promotion_setting (Each solution's `promotion` setting: empty or `automatic` lets the metric promote alone (the default), `proposal` leaves the change for a person to apply)

**Inputs:** determination (The determination made for each solution), kept_results (The kept results behind it), specification (The solution's specification)

**Outputs:** promotion_outcome (For each solution: the change made, the change prepared for a person, or the reason nothing changes)

**Effects:** changes_selection (Where permitted, changes which implementation the solution selects and the stated reason for the selection, so that what is measured from then on is the implementation now selected)

**Usage notes:** `esoi select --promote` promotes each winner by itself, since selection follows the metric. A solution opts out by setting `promotion` to `proposal`: `--promote` then only shows the change, and `--apply` applies it.

**Application question:** When your metric finds a better implementation, should it be put into use automatically or wait for your approval?

**Problem ids:**
- [prob-winner-not-adopted](#prob-winner-not-adopted) (Best implementation not in use)

**Ideal ids:**
- [ideal-metric-chosen-defaults](../SPECS.md#ideal-metric-chosen-defaults) (Humble selection)
- [ideal-review-by-metric](../../SPECS.md#ideal-review-by-metric) (Optimized human value)
  - **Limitations:** Where an intent owner's contribution has the most value is outside the measurement, which observes only whether selections follow the metric.
- [ideal-best-available-implementation](../SPECS.md#ideal-best-available-implementation) (Realized improvement)

**Metric ids:**
- [metric-promotion-correctness](#metric-for-promote-the-best-implementation)

**Interface name:** WinnerPromoting

**Implementations:**
- [margin-promotion](#promote-the-winnermargin-promotion) (Promotion Written into the Specification)

**Selected:** [margin-promotion](#promote-the-winnermargin-promotion) (Promotion Written into the Specification)

**Authoritative metric id:** [metric-promotion-correctness](#metric-for-promote-the-best-implementation)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### promote-the-winner:margin-promotion

<!-- esoi-base: name=3a0d0ce3 description=4289b997 advantages=759892bc disadvantages=4ec8d60e artifacts=0f7a1080 solution_id=541c80e4 uses_solution_ids=7c8f8546 -->

**Name:** Promotion Written into the Specification

**Description:** The determination made for each solution is read, and where another implementation is determined better than the selected one, on the same cases and with current results, the solution's selection, its stated reason and the command that runs its metric are changed together in the specification, with the evidence kept beside them. Each solution states whether its metric may decide alone; where it may not, the identical change is shown for a person to apply with one command. Results that are outdated, unverified or on unlike cases are refused.

**Advantages:** Because it acts on the same determination that everyone reads, every change it makes agrees with the comparison. Because the change and its evidence are written together into the specification, the reason for every selection can be reviewed later, and reversed.

**Disadvantages:** It knows only what the metric weighs, so an implementation unacceptable for a reason outside the metric is promoted all the same. It changes the specification where it is kept, so a system that reads its selection elsewhere must still take up the change. A change left for a person waits for as long as no one looks.

**Artifacts:**
- [implementations/python/esoi/optimization/promote_the_winner/interface.py::MarginPromotion](interface.py)
- $ esoi select --promote | shows or applies the change for each solution
- $ esoi run promote_the_winner --impl live_promote | measures this implementation on its solution's metric

**Solution id:** [promote-the-winner](#promote-the-winner) (Promote the best implementation)

**Uses solution ids:**
- [leaderboard](../leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [measurement-harness](../measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [intent-registry](../../structure/intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [implementation-selection](../../runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Promote the best implementation

<!-- esoi-base: purpose=b3152198 cascading_conditionals=aeb07f84 expiration=4a09166a solution_ids=541c80e4 measuring_solution_ids=554efb0d parameters=d6f63288 command=2c6beaf0 parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=71186292 cascading_conditionals_pass=c26efde6 cascading_conditionals_when=6b6f39ab -->

**Metric id:** metric-promotion-correctness · **Measures:** [promote-the-winner](#promote-the-winner)

> **Formula:** The share of occasions on which the selection ends as it should, over all occasions evaluated: an occasion is a moment when a determination could change a solution's selection, and the selection en...

**Formula:**

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of occasions on which the selection ends as it should, over all occasions evaluated: an occasion is a moment when a determination could change a solution's selection, and the selection ends as it should when it is changed to the implementation determined best where the evidence is current and comparable and the change is permitted, prepared for a person where approval is required, and left as it was otherwise.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Cases made for the metric, each an occasion with a known right outcome, are decided at no cost: a better implementation on current and comparable evidence, evidence that is outdated, unverified or on unlike cases, and solutions that do and do not permit an automatic change.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and each time the implementation changes.
- one-solution [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** In one real solution whose metric determines an implementation better than the one selected, the implementation is left to act on its own, and what it selects, prepares or refuses is observed.
  - **Pass:** The selection changes as it should, and its evidence is kept.
  - **When:** After the cases pass, when such an occasion arises.
- thirty-occasions [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty real occasions across five or more diverse solutions are observed in the same way, and the same occasions are followed under the best available baseline, a person reviewing results; stopping at the first selection of the implementation that does not end as it should.
  - **Pass:** All end as they should, and the value is above the baseline's.
  - **When:** After one solution passes, as occasions arise in real use. No separate run is needed.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Human intent owners of five or more intents review thirty changes made and prepared for their own solutions, and indicate for each whether it was the change they wanted; each contrary answer is traced to its cause and corrected.
  - **When:** After thirty occasions pass.

**Expiration:** Results expire when how a selection is changed, or what evidence a change requires, changes; a tier's result otherwise stands.

**Solution ids:**
- [promote-the-winner](#promote-the-winner) (Promote the best implementation)

**Measuring solution ids:**
- [measurement-harness](../measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: occasions when a determination could change a solution's selection: evidence current and comparable, evidence that is not, a change permitted, and approval required. Pass rule: an occasion passes when the selection ends as it should: changed to the implementation determined best where evidence is current and comparable and the change is permitted, prepared for a person where approval is required, and left as it was otherwise. Ensures: Ensures each solution's selection is the implementation its metric determines best, so those who depend on it benefit by default, and that no selection changes on evidence that does not warrant it. Limits: It sees whether a change followed the evidence, not whether the evidence deserved to be followed: a metric that misrepresents the intent owner is promoted just as soundly. A case made for the metric has a right outcome by construction. How long a change left for a person waits is not seen.

**Command:** esoi run promote_the_winner --impl live_promote

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../SPECS.md#metric-for-optimize-intent)

**Run policy ids:**
- [when-metrics-are-run](../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
