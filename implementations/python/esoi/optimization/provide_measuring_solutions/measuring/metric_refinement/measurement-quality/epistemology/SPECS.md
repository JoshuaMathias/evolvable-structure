# Specifications of epistemology

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measurement Quality](../SPECS.md#measurement-quality)

## Solutions

### epistemology

<!-- esoi-base: name=2da4048f approach=deccac29 purpose=0f792713 description=f3df9efd out_of_scope=2be3a2b9 measures_of_success=d5808763 milestones=7c80f3bf limitations=42ee7073 knowledge=3eec2c54 parameters=eb35a54e inputs=bc4565cd outputs=4c6717ff effects=0bfe5513 usage_notes=296d14da application_question=1fee3b35 problem_ids=50edb31b ideal_ids=1c5e88da metric_ids=a9032c15 interface_name=307339a2 implementations=23f20f7f selected=4f5dd5d6 authoritative_metric_id=a9032c15 milestones_sentence=36543b11 -->

> Chosen now: [Value of Information from the Four Values](#epistemologyvalue-of-information) (it is the one selected).

**Name:** Settle what counts as evidence

**Approach:** Judge on all the evidence reasonably reachable, compare alternatives by number and say how sure the comparison is, hear the views that would disagree, and name the context a result holds in.

**Purpose:** Settle what counts as enough evidence, and what counts as the best alternative, for an intent's owner and for every solution that measures on the owner's behalf.

**Description:** Decides from the intent, asking a person only for stakes or an override, the evidence standard that every measure made for the owner follows. The standard answers five questions that each measure otherwise settles for itself: how much data is enough, which comparison of alternatives is made, how sure it must be (and so how fine a difference between results it can tell apart), whose views would judge differently, and which context (cases, raters, intent) a result is objective for. It applies the owner's four values: as much data as reasonably possible, quantitative comparison of alternatives (the second and third questions), alternative perspectives, and objectivity relative to context. The stakes (the cost of a wrong decision) come from the intent's ideals unless the owner gives them. The owner's own standard replaces the decided one. Each bias the owner named is paired with a way to offset it. Each part of the standard says which of the four values it serves.

**Out of scope:** What is true in an intent's own subject matter.

**Measures of success:** The standard it decides is the one the owner would have chosen, tested on the owner's past corrections of a selection, a rating or a weight (the metric epistemology). It also shows in the share of reachable cases and sources a decision used, in how often the owner agrees with a comparison at its stated sureness, in the share of named disagreeing views that a person agrees would judge differently, and in the share of results that record their context. No confidence level, error spent per look, number of looks, switching tier, finest difference or pass certainty is a number set by hand in code.

**Milestones:**
- owner-corrections-fixture
  - **Sentence:** The fixture of the owner's corrections of a selection, a rating or a weight holds 30 cases, so the 30-case tier of the metric epistemology can run on real corrections. Found so far: 8 rating rows, 41 specification-text corrections, 1 stated weight correction and no selection.
- standard-decided-for-one-intent
  - **Sentence:** The metric epistemology passes tier 3: for one real correction, the standard decided is the owner's choice.
- constants-become-outputs
  - **Sentence:** The metric epistemology passes tier 4 (30 corrections) while the 95 percent confidence level, the error spent per look, the number of looks and the switching tier of 4 come from this solution's outputs and no code holds them as constants.
- scale-evidence-recorded
  - **Sentence:** For one rating scale, the finest difference and the pass certainty this solution decides are set beside the scale's levels and pass bar, or the missing evidence is recorded as a gap in Weighing.
- matches-owner-on-thirty
  - **Sentence:** The metric epistemology passes tier 4 (30 corrections): every correction matches, and more of them than a fixed 95 percent level and switching tier of 4 would match.
- matches-owner-on-hundred
  - **Sentence:** The metric epistemology passes tier 5 (100 decisions across ESOI and two projects that apply it). Gap: no bar for tier 5 is decided by Weighing yet, so none is stated here.

**Limitations:** The standard is only as sound as the intent's ideals and the owner's Background (their own account of themselves, including biases). With no recorded stakes, stakes are estimated from the ideals and marked as estimated. If the Background names no bias, no bias is offset. Naming the views that would disagree needs judgement, so a person may correct it.

**Knowledge:**
- How much data is enough is decided by judging on every case and source reachable at reasonable cost and not on the ones at hand, so the standard sets how much data a decision needs and a result records how much it used. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives.")* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-1 -->
- Alternatives are compared by number, never by impression where a measurement is possible, and every comparison states how sure it is. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives." Also: "my experience with machine learning experiments, which taught me the value of statistical comparisons to make decisions.")* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-2 -->
- The perspectives that would judge differently are looked for and measured, through a blind second rater or a person's correction overriding an AI's, and never argued away. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "My three epistemological values require accounting for as much data as reasonably possible, using a quantitative approach to compare alternatives, and taking into account alternative perspectives." Also: "I found myself dissatisfied with bias in scientific research and existing methods for evaluating theories and paradigms.")* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-3 -->
- A result is objective for a stated context (its cases, its raters, its intent) and not for all contexts, so every result records what it was run on. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "These values ... define how I evaluate objective truth (I consider objectivity to be relative and contextual).")* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-4 -->
- Each bias the owner names is paired with the method that offsets it, so the owner's position informs the specification without exempting it from measurement. *(assumption; person:Joshua, dissertation proposal, researcher positionality (2026): "Experience enables effective qualitative coding through subjective understanding and comparison, but experience also introduces bias", offset by quantitative ranking across cases and by letting participants propose what is counted. Also the principles page epistemology.md, "Positionality in an intent's Background".)* [perspective: Joshua, as the intent owner and author of the dissertation proposal] [context: his dissertation proposal, researcher positionality, 2026] <!-- k-epistemology-5 -->
- Data is worth gathering only while what it could change in the decision is worth more than it costs, so how much data is enough follows from the cost of data set against the expected loss of deciding wrongly. *(theory; Howard, Information value theory, IEEE Transactions on Systems Science and Cybernetics 2(1), 1966)* [perspective: decision theory] [context: decisions under uncertainty with a measurable cost of data and of error] <!-- k-epistemology-6 -->
- A comparison that may be looked at whenever someone chooses keeps its stated error rate only when its confidence is valid at every look, so the level of a sequential comparison is fixed by the stakes and not by when it is read. *(theory; Howard, Ramdas, McAuliffe and Sekhon, Time-uniform, nonparametric, nonasymptotic confidence sequences, Annals of Statistics 49(2), 2021)* [perspective: sequential statistics] [context: repeated looks at accumulating results] <!-- k-epistemology-7 -->

**Parameters:** stakes (How costly a wrong decision is, given by a person only when the intent's ideals do not already show it. Optional), override (A standard the owner states for this decision, which replaces the decided one. Optional)

**Inputs:** intent (Its vision, ideals and the owner's Background (the owner's own account of themselves), including the owner's named biases), decision (What is being decided, such as a selection, a rating or a weight)

**Outputs:** data_bound (How much data is enough, set by the cost of data against the cost of a wrong decision), comparison (Which comparison of alternatives is made, one that stays valid however often results are examined), confidence (How sure the comparison must be, set by the stakes (95 percent when the stakes are neutral)), error_spent_per_look (The share of the permitted error a comparison may spend each time results are examined (a look), falling with each later look), switching_tier (The first level of evidence (a tier of the metric's cascade) at which a lead is enough to switch the selected alternative), finest_difference (The smallest difference between results the evidence can tell apart, which limits how many levels a rating scale can hold), pass_certainty (How certain a result must be before it counts as passing), perspectives (The views that would disagree, each ideal's stakeholders plus one that would disagree), context (The cases, raters and intent a result is objective for), share_reasons (For each share of weight, the stated meaning of its node (its place in the hierarchy) and why that meaning is worth as much as its sibling), bias_offsets (Each bias the owner named, with the way that offsets it)

**Effects:** returns_standard_only (It returns the standard and writes nothing, and the caller keeps the standard with the result that used it)

**Usage notes:** Called by Measurement philosophy (the solution that sets how measures are made), and through it by Weighing (the solution that sets how much each measure counts), with the intent and the decision. A person calls it directly only to give Stakes or an Override. A decision with no recorded stakes gets stakes estimated from the priority of the ideals it serves and the solution's place in the intent hierarchy, marked as estimated until a person gives them.

**Application question:** Is there a cost to a wrong decision here that the intent's ideals do not already show?

**Problem ids:**
- [prob-evidence-standard-decided-by-no-one](../SPECS.md#prob-evidence-standard-decided-by-no-one) (Evidence standard left unsettled)
- [prob-data-coverage-unchecked](../SPECS.md#prob-data-coverage-unchecked) (Data coverage unchecked)
- [prob-perspectives-unrecorded](../SPECS.md#prob-perspectives-unrecorded) (Perspectives unrecorded)

**Ideal ids:**
- [ideal-whole-evidence](../SPECS.md#ideal-whole-evidence) (Whole evidence in context)
- [ideal-timely-affordable-evidence](../../../../../when_metrics_are_run/SPECS.md#ideal-timely-affordable-evidence) (Worthwhile measurement)

**Metric ids:**
- [metric-epistemology](#metric-for-settle-what-counts-as-evidence)

**Interface name:** Epistemology

**Implementations:**
- [value-of-information](#epistemologyvalue-of-information) (Value of Information from the Four Values)
- [model-drafted-standard](#epistemologymodel-drafted-standard) (Model-Drafted Standard, Owner Reviewed)
- [house-standard](#epistemologyhouse-standard) (One House Standard)

**Selected:** [value-of-information](#epistemologyvalue-of-information) (Value of Information from the Four Values)

**Authoritative metric id:** [metric-epistemology](#metric-for-settle-what-counts-as-evidence)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### epistemology:value-of-information

<!-- esoi-base: name=9ded6e9b description=a2ce03d7 advantages=31ab7e56 disadvantages=a651f522 solution_id=0d2d5972 uses_solution_ids=29492f16 -->

**Name:** Value of Information from the Four Values

**Description:** Decides the evidence standard by rule from the intent. Data is enough when collecting more would cost more than the loss expected from deciding wrongly. That loss comes from the stakes: derived from the priority of the ideals the decision serves and from how far up the intent hierarchy the solution sits, marked as estimated until a person gives them, and replaced by an override. The comparison is a paired sequential test that stays valid however often it is looked at, at a confidence set by the stakes. The perspectives are those of each ideal's stakeholders plus one that would disagree, drafted by a model for a person to correct. The context is the cases and raters recorded with the result.

**Advantages:** Nobody answers epistemological questions: the owner gives at most stakes or an override. The 95 percent level, the number of looks and the switching tier stop being constants in code and become decided outputs, each naming its value, so a person can audit them.

**Disadvantages:** It needs a cost of being wrong, which most intents never recorded, so the cost is estimated from the ideals until a person overrides it. Drafting the perspectives needs judgement that a model may get wrong.

**Solution id:** [epistemology](#epistemology) (Settle what counts as evidence)

**Uses solution ids:**
- [evolve-philosophy](../../../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy) (Evolve a philosophy)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### epistemology:model-drafted-standard

<!-- esoi-base: name=12afffbf description=b0dfaea1 advantages=b8a7125f disadvantages=f40f4c3a solution_id=0d2d5972 -->

**Name:** Model-Drafted Standard, Owner Reviewed

**Description:** A model reads the intent (its vision, ideals and the owner's Background) and writes each part of the evidence standard as prose with numbers: how much data is enough, the comparison and how sure it must be, the perspectives that would disagree and the context a result holds in. The owner reviews it and keeps or changes it. No rule derives any part, so each decision is the model's reading of the intent at the time it is asked.

**Advantages:** It handles any intent at once, including one with no recorded stakes, because the model reads whatever the owner wrote and explains each choice in prose.

**Disadvantages:** It is not repeatable: the same intent gives different numbers on different days, so downstream metrics shift for no reason anyone chose, and the owner must review every standard.

**Solution id:** [epistemology](#epistemology) (Settle what counts as evidence)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### epistemology:house-standard

<!-- esoi-base: name=91a01dfa description=1cba1e80 advantages=936e02dd disadvantages=ddc530ca solution_id=0d2d5972 -->

**Name:** One House Standard

**Description:** One evidence standard written once and applied to every decision of every intent, whatever the stakes: a fixed amount of data, one comparison at one confidence, a fixed set of perspectives and a fixed record of context.

**Advantages:** It is fully repeatable: the same decision always gets the same standard, and a person has one standard to read and audit.

**Disadvantages:** It ignores stakes: a wrong switch in a payments path costs more than one in a wording experiment, yet both are held to the same bar, and its fixed numbers are chosen without a reason.

**Solution id:** [epistemology](#epistemology) (Settle what counts as evidence)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Settle what counts as evidence

<!-- esoi-base: purpose=474e2c49 cascading_conditionals=4bb71f71 formula=702936b7 expiration=3d5c1cf3 solution_ids=0d2d5972 measuring_solution_ids=cd4c6f6b parameters=99022363 parent_metric_ids=2d3a7ac8 run_policy_ids=a8083038 cascading_conditionals_instruction=2d5e7af3 cascading_conditionals_pass=bb6fa1be cascading_conditionals_when=9b49a3cb -->

**Metric id:** metric-epistemology · **Measures:** [epistemology](#epistemology)

**Formula:** [(measurement-harness.Passed share, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../../../../measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Check answers against labels** ([labelled-answer-check](../../../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** The formula uses the Passed share output of measurement-harness, from 0 to 1 with 1 higher: the share of decisions where the implementation's answer is the owner's choice.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Cases made for the metric, each an intent with a decision whose right standard is known by construction, are run at no cost. There are three kinds: a repeat of the same case, a case with an owner's override, and a case whose evidence decides nothing.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and each time the implementation or the cases change.
- one-correction [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real correction by the owner of a selection, a rating or a weight is replayed: the standard the implementation decides for that case is compared with what the owner chose.
  - **Pass:** The decided standard is the owner's choice.
  - **When:** After the form tier passes.
- thirty-corrections [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty real corrections by the owner are replayed the same way, and the run stops at the first mismatch.
  - **Pass:** Every correction matches.
  - **When:** After one correction matches, and only once the labelled fixture holds thirty real corrections of the owner (the milestone owner-corrections-fixture, which collects them).
- hundred-decisions [sample=sample:100 | real=yes | tier=5]
  - **Instruction:** One hundred decisions across the intents of ESOI and two projects that apply it are each judged by their intent owner, a person, as the standard they would have chosen. The hundred include at least one for each kind of decision (a selection, a rating, a weight) and each level of stakes (low, medium, high), and more for the common ones.
  - **Pass:** Gap: no bar for this tier is decided by Weighing yet, so none is stated; the share of matching decisions is recorded.
  - **When:** After thirty corrections match.
- three-hundred-decisions [sample=sample:300 | real=yes | tier=6]
  - **Instruction:** Three hundred decisions are judged the same way, drawn so that each kind of decision occurs as often as in real use.
  - **Pass:** Gap: no bar for this tier is decided by Weighing yet, so none is stated; the share of matching decisions is recorded.
  - **When:** After one hundred decisions pass.
- thousand-decisions [sample=sample:1000 | real=yes | tier=7]
  - **Instruction:** One thousand decisions are judged the same way.
  - **Pass:** Gap: no bar for this tier is decided by Weighing yet, so none is stated; the share of matching decisions is recorded.
  - **When:** Only when the owner directs a thousand-decision run, after three hundred decisions pass.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Human intent owners of five or more intents are shown the standard decided for thirty of their own decisions and say whether each is the one they would have chosen. Each mismatch is traced to the implementation or to the metric and improves the one at fault. This tier ends the cascade, and a person decides it.
  - **When:** After the hundred decisions pass.

**Expiration:** Results expire when the evidence-standard rule the implementation applies, its inputs or the cases change, and not otherwise.

**Solution ids:**
- [epistemology](#epistemology) (Settle what counts as evidence)

**Measuring solution ids:**
- [measurement-harness](../../../../../measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [labelled-answer-check](../../../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../../../../measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: decisions whose right standard is known: first cases made for the metric (an intent whose right standard is known by construction), then the owner's recorded corrections of a selection, a rating or a weight, then decisions judged by their intent owners. Each case holds the intent, the decision and the standard the owner chose. Pass rule: a case passes when the standard the implementation decides is the one the owner chose. Two standards are the same when they bound the data, compare and set confidence, pick perspectives and set context the same way. A repeat of the case must also decide the same standard. Ensures: Ensures the evidence standard the implementation decides is the one the intent's owner would have chosen for the same decision, and that it is the same each time. Limits: The owner's recorded corrections are too few to run the thirty-correction tier (see the milestone owner-corrections-fixture). A case made for the metric has a right answer by construction, which a real decision lacks. A correction records what the owner chose and not the standard that produced the choice.
- **Check answers against labels** ([labelled-answer-check](../../../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?
  - **Answer:** The labelled cases are the owner's corrections of a selection, a rating or a weight, each labelled with the standard the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's choice and any standard the owner states would have done as well. No implementation learns from the cases, so there are no splits.

**Parent metric ids:**
- [metric-owner-representation](../../SPECS.md#metric-for-refine-metrics-toward-owner-value)

**Run policy ids:**
- [when-metrics-are-run](../../../../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command.
