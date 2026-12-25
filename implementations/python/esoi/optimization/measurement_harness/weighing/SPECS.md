# Specifications of weighing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Optimization](../../SPECS.md#optimization)

## Solutions

### weighing-metric-parts

<!-- esoi-base: name=50d3a2c0 approach=598c85cc purpose=930f803a description=6d08f091 out_of_scope=de15c7b7 measures_of_success=197caf5a milestones=0f1c610d limitations=30757c62 knowledge=630939c2 parameters=049926ac inputs=75b6f973 outputs=98eea5cc effects=e3f5e815 usage_notes=e8779cd4 application_question=3dc3c70c problem_ids=62237ad3 ideal_ids=b291b8f0 metric_ids=442ecabc interface_name=8fa8fa5c implementations=7a497214 selected=3419d588 authoritative_metric_id=442ecabc milestones_sentence=184eef03 selected_by=286fecbf -->

> Chosen now: [Stated Pairwise Priorities](#weighing-metric-partsstated-priorities) (it is the one selected and the metric determines it best, 9 of 9 cases).

**Name:** Weigh metric parts

**Approach:** Decide each value from the evidence its metric names (the solution's priorities, the owner's pairwise comparisons or recorded outcomes) and from the evidence standard, and keep no weight, step or bar without a recorded reason.

**Purpose:** Give every value between 0 and 1 in a metric a meaning and a source.

**Description:** Decides the values that a metric or rating scale otherwise sets by hand. For a rating scale: how many levels, the step between them and the likelihood each level stands for. For the outputs a metric combines: a weight from -1 to 1 on a tree of named nodes, each group stating what it represents, and a cost counting against the metric. For a result: the pass bar, where it passes. For each output: how it is brought to 0 to 1 with 1 higher (its direction, bounds and budget). Weights come from the solution's priorities, or from the owner's pairwise comparisons or from recorded outcomes, whichever the metric that measures this solution prefers. With no reason to rate one option above another, options get equal shares, split again equally inside each share. Level meanings and the pass bar follow from what the evidence standard supports (how much data is enough, how sure a comparison must be). Normalization follows from the bounds each output names. It is not bound by the few fixed values a scale shows people, which exist so that ratings read alike across scales. The reason for each value is recorded once, in the project's weights record, and no metric or scale restates it. When its evidence decides nothing, it decides nothing and says why. Where the evidence for a value does not exist yet, the value stays a recorded gap.

**Out of scope:** Whether a metric built from these values picks the better implementation.

**Measures of success:** The weights reproduce what the owner values the parts at, tested on the owner's past corrections of a weight (metric-weighing, from the thirty-corrections tier). Every weight, level step and pass bar of every scale and metric has a source in the weights record and none is written elsewhere as a bare number. An owner's own pairwise comparisons agree with each other. It refuses when its evidence decides nothing.

**Milestones:**
- no-default-weights [met=2026-12-16]
  - **Sentence:** A metric table with no weights is refused with a message that names weighing-metric-parts, and balance.py holds no default weights.
- owner-weight-corrections
  - **Sentence:** The labelled fixture holds every weight the owner corrected, each as a case: the parts, what was decided, what the owner chose and why. So far there is one stated correction (2026-12-16), which gives a principle and no figure, so no case with a figure. Thirty cases are needed to run the thirty-corrections tier of metric-weighing.
- area-weights-justified
  - **Sentence:** The area weights of the specification-quality scale stay 0.5 precision, 0.25 efficiency and 0.25 clarity, with this source: ESOI aims at pragmatic understanding, and for that precision matters most, so precision is set against efficiency and clarity together (0.5 each). Efficiency and clarity split their half equally because nothing favours either (nested indifference). The nodes mean: Precision, what the specification states; the group of Efficiency and Clarity, revising what precision states so it reaches the reader (the owner's word "revising", to confirm); Efficiency and Clarity inside that group. An AI first decided these weights and the owner agreed. Gap: metric-weighing at the hundred-decisions tier should test whether specifications that fail on precision cause more downstream failures than ones that fail on efficiency or clarity. That evidence is not yet recorded. Every other rating scale takes its area weights from the same treatment.
- pass-bar-justified
  - **Sentence:** The pass bar of 0.75 (Sound) on the specification-quality scale and on every other rating scale is replaced by what this solution decides from the evidence standard's certainty to pass, which may differ. Today it is the owner's intuition. The evidence that would decide it is how often results passed at each bar are later confirmed by the owner or by observed outcomes. That evidence is not yet recorded.
- level-steps-justified
  - **Sentence:** The five levels in steps of 0.25 on the specification-quality scale and on every other rating scale are replaced by what this solution decides from the finest difference between results that the evidence standard supports, which may differ. Today they are the owner's intuition. The evidence that would decide them is agreement between raters on the same real items for each number of levels. That evidence is not yet recorded.
- priorities-to-weights-built
  - **Sentence:** Priorities to weights reads the priorities of Measurement philosophy and returns weights with their reason. One metric with several parts carries weights that came from it, not from a number chosen by hand.
- arms-compared-on-owner-cases
  - **Sentence:** The three implementations (priorities to weights, stated pairwise priorities and outcome-fitted) are measured on the owner's labelled comparisons with metric-weighing, and `esoi select` picks the one with the highest result, not a person.
- one-weights-record
  - **Sentence:** Weighing writes one weights record for the project. It holds every weight, level meaning, pass bar and normalization with its reason, and no metric or scale restates one.
- no-bare-numbers
  - **Sentence:** No rating scale, metric or specification writes a weight, a step count or a bar as a bare number without a recorded source from this solution, and a check lists every one that does.
- real-solution-weights
  - **Sentence:** For one real solution, weights decided by this solution are written into its weights record with their reason, and its intent owner confirms they express what the solution is worth.

**Limitations:** The values are only as good as the evidence given: priorities decided from thin ideals, careless comparisons by an owner, or recorded results that follow another outcome give weights that look exact and are not. A level step or a bar can be no finer or surer than the evidence standard supports, so without that evidence the value stays a recorded gap.

**Knowledge:**
- The weights of a metric's parts express the measurement philosophy applied to the particular solution, and ESOI can provide a measurement solution for deciding them; no weights are assumed. *(lesson; person:the owner, 2026-12-16: "Metric balance weights are intended to represent the measurement philosophy applied to the particular solution, esoi can provide a measurement solution for deciding weights of a solution's metrics.")* [perspective: the owner, as ESOI's author] <!-- k-weighing-metric-parts-1 -->
- Weights can be derived from pairwise comparisons by the geometric mean of each row of the comparison matrix, and the comparisons' agreement with each other is measured by the geometric consistency index, with limits of 0.31 for three parts, 0.35 for four and 0.37 for more. *(theory; Crawford and Williams, A note on the analysis of subjective judgment matrices, Journal of Mathematical Psychology, 1985; Aguaron and Moreno-Jimenez, The geometric consistency index, European Journal of Operational Research, 2003)* <!-- k-weighing-metric-parts-2 -->
- When only a rank is stated, the average of all weight sets that keep that order is the rank-order centroid; and weights fitted to an outcome with no negative weight come from non-negative least squares. *(theory; Barron and Barrett, Decision quality using ranked attribute weights, Management Science, 1996; Lawson and Hanson, Solving Least Squares Problems, 1974)* <!-- k-weighing-metric-parts-3 -->
- A metric's Formula is a weighted sum of the outputs of the solutions it uses, always from 0 to 1 with 1 higher, and a weight with a minus sign marks a negative impact, so the weights of a metric are signed and its positive weights sum to 1. *(assumption; person:Joshua, SKILL.md, the metric's Formula field: "Format for a weighted sum ... with '-' directly in front of weight if it's intended to have negative impact.")* [perspective: Joshua, as ESOI's author] <!-- k-weighing-metric-parts-4 -->
- ESOI provides a weighing measuring solution which standardizes what values within 0 and 1 represent, which the ratings and the formula of a metric are expected to follow, so each weight is kept with its reason in one place. *(assumption; person:Joshua, SKILL.md, the metric's Formula field, note: "ESOI provides a weighing measuring solution which standardizes what values within 0 and 1 represent, which ratings and the formula are expected to follow.")* [perspective: Joshua, as ESOI's author] <!-- k-weighing-metric-parts-5 -->
- Every value between 0 and 1 in a rating or a metric needs a stated meaning: a level states a degree of likelihood a rater can check, and a weight, a step count and a pass bar are decisions with reasons and not bare numbers. *(assumption; person:Joshua, SKILL.md, tier 1: "the meaning of every rating value must be specified".)* [perspective: Joshua, as ESOI's author] <!-- k-weighing-metric-parts-6 -->
- The pass bar of 0.75 and the five levels in steps of 0.25 of the specification-quality scale came from the owner's intuition and are awaiting a justification decided by Weighing, so the justified values may differ and then replace these; an AI first decided the area weights of 0.5, 0.25 and 0.25 and the owner agreed. *(assumption; person:the owner, 2026-12-16 (relayed): the bar and steps came from the owner's intuition and need a justification from Weighing, decided by Epistemology, which does not have to match them; the area weights were first decided by an AI and the owner agreed.)* [perspective: the owner's intuition] <!-- k-weighing-metric-parts-7 -->
- Rating values should be the same across scales and easy to understand, which is why a few fixed values are shown, while Weighing itself is not limited by usability and may decide in more detail than those fixed values. *(assumption; person:the owner, 2026-12-16 (relayed): rating values are ideally the same across scales and easy to understand; that usability need explains the few fixed values; Weighing may go into more detail.)* [perspective: the owner, as ESOI's author] <!-- k-weighing-metric-parts-8 -->
- The owner prioritizes accuracy when writing, which fits precision standing as a group of its own against efficiency and clarity; this is the owner's perspective and not evidence that precision failures cause more downstream failures. *(perspective; person:the owner, 2026-12-16 (relayed): the owner prioritizes accuracy when writing; for pragmatism precision matters most.)* [perspective: owner] <!-- k-weighing-metric-parts-9 -->
- Every grouping in a weighting states what the group represents: for specification quality, Precision is what the specification states and the group of Efficiency and Clarity is revising what precision states so it reaches the reader; the word revising is the owner's and is flagged for the owner to confirm. *(perspective; person:the owner, 2026-12-16 (relayed): any grouping must be explicit about what the group represents; Precision is what the specification states; Efficiency and Clarity together are revising what precision states so it reaches the reader.)* [perspective: owner] <!-- k-weighing-metric-parts-10 -->
- The weighing decisions D1 to D7 (what a weight and a rating are, how parts with no known difference share weight, how groups and a stated 'matters more' are weighed, how an owner's perspective and a default are treated) are outputs of Apply philosophy on claude-sonnet-5-5 under the author's framework (with Joshua's own interpretation of the structure assumption, 2026-12-16), recorded in derived_judgements.json with the assumptions each applies. They are recomputed when the framework changes; no judgement is written here by hand. *(assumption; derived by Apply philosophy from the author's framework (standards/interpret_philosophy/author_framework.json), recorded 2026-12-17 in derived_judgements.json)* [perspective: pragmatism, with the author's assumptions] <!-- k-weighing-metric-parts-11 -->
- Convention, not derived from the philosophy's assumptions: an explicit structure with two parts gives 0.5 and 0.5, because grouping cannot say that one of two parts matters more. Critical thinking's 0.75 and 0.25 is therefore a stated convention until the owner writes a structure for it. *(assumption; Joshua, conversation with Claude Code, 2026-12-17 (D4: "I decide things through explicit structure, shouldn't each half split always be explicit"); a convention to state, not a derivation)* [perspective: pragmatism, with the author's assumptions] <!-- k-weighing-metric-parts-18 -->
- Convention, not derived from the philosophy's assumptions: five rating levels and the 0.75 pass bar come from usability and the meaning of each level ("Sound": what remains is unlikely to affect readers). That the levels are equally spaced does follow from D2: with nothing known about the gaps between levels, they are equal. *(assumption; stated as a downstream assumption by Apply philosophy's first judgements, esoi_feedback.txt, 2026-12-17; a convention to state, not a derivation)* [perspective: pragmatism, with the author's assumptions] <!-- k-weighing-metric-parts-19 -->
- Convention, not derived from the philosophy's assumptions: case counts per tier and the statistical test for switching come from sampling statistics. *(assumption; stated as a downstream assumption by Apply philosophy's first judgements, esoi_feedback.txt, 2026-12-17; a convention to state, not a derivation)* [perspective: pragmatism, with the author's assumptions] <!-- k-weighing-metric-parts-20 -->

**Parameters:** method (How the weights are decided: from the solution's priorities, from the owner's pairwise comparisons, or from recorded outcomes. The metric that measures this solution chooses one), values (Which values are decided: the level meanings of a scale, the weights of parts, the pass bar, or the normalization of an output; all four by default)

**Inputs:** solution (The solution the metric measures), outputs_used (The names of the outputs the metric combines), scale (The rating scale whose level meanings and pass bar are decided, if any), areas (The names of the areas of that scale, if any), priorities (Taken from Measurement philosophy, not asked), evidence (For stated pairwise priorities, the owner's comparisons of the parts in pairs; for the outcome-fitted weights, recorded results with the real outcome observed for each. Not asked when the weights come from priorities)

**Outputs:** level_meanings (For a rating scale, the number of levels, the step between them and the likelihood each level stands for, so that the scale takes its level meanings from here), weights (A tree of named nodes, each with a stated meaning and a weight from -1 to 1; the positive weights among siblings sum to 1, and a group with no stated meaning is invalid), pass_bar (The value from 0 to 1 at which a result passes, with the certainty it stands for), normalization (How an output is brought to 0 to 1 with 1 higher: its direction and the bounds or range it is divided by), reason (How each value was decided and when, kept once in the project's weights record (for stated pairwise priorities the consistency of the owner's comparisons, for the outcome-fitted weights the 95 percent interval of each)), refusal (The named reason that no value was decided, when the evidence decides nothing)

**Effects:** writes_weights_record (Writes the weights record), refuses_without_evidence (Refuses, naming the reason, when its evidence decides nothing)

**Usage notes:** Rating scales and metrics call it for their level meanings, weights, pass bar and normalization instead of writing a number. The framework-judged arm decides from the interpretive framework the call carries, through Apply philosophy; derived_judgements.json records the weighing decisions D1 to D7 as its outputs under the author's framework. Use it when a metric writes a level, a weight, a pass bar or a normalization without a recorded reason.

**Application question:** What tells you how much each thing should count?

**Problem ids:**
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)
- [prob-priorities-invented-per-metric](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#prob-priorities-invented-per-metric) (Measure priorities invented)
- [prob-level-meaning-misfits](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#prob-level-meaning-misfits) (Level meaning misfits)

**Ideal ids:**
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
- [ideal-role-reflected](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#ideal-role-reflected) (Role reflected)
- [ideal-checkable-levels](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/SPECS.md#ideal-checkable-levels) (Checkable levels)

**Metric ids:**
- [metric-weighing](#metric-for-weigh-metric-parts)

**Interface name:** Weighing

**Implementations:**
- [priorities-to-weights](#weighing-metric-partspriorities-to-weights) (Priorities to Weights)
- [stated-priorities](#weighing-metric-partsstated-priorities) (Stated Pairwise Priorities)
- [outcome-fitted](#weighing-metric-partsoutcome-fitted) (Outcome-Fitted Weights)
- [framework-judged](#weighing-metric-partsframework-judged) (Weights Judged by the Framework)

**Selected:** [stated-priorities](#weighing-metric-partsstated-priorities) (Stated Pairwise Priorities)

**Authoritative metric id:** [metric-weighing](#metric-for-weigh-metric-parts)

**Selected by:** promoted 2026-12-25 by esoi select --promote on the solution's metric cascade: stated-priorities is chosen over priorities-to-weights by the latest stage run; at their latest shared stage (cases_sha 6bcd6820) stated-priorities 9/9 run 2026-12-23 at 64f22ee1; priorities-to-weights 8/9 run 2026-12-23 at 64f22ee1; rule: two-sided paired test: best guess, not yet significant: stated-priorities leads priorities-to-weights (stated-priorities 1 (95% 0.70 to 1.00) against priorities-to-weights 0.889 (95% 0.57 to 0.98), difference +0.111; two-sided exact McNemar test, Holm-adjusted p=1, 1 of 9 cases disagree); more cases would settle it

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### weighing-metric-parts:stated-priorities

<!-- esoi-base: name=a276754d description=169e8c99 advantages=3b73cf24 disadvantages=ec745561 artifacts=b37dba00 solution_id=c5671614 -->

**Name:** Stated Pairwise Priorities

**Description:** The owner states how many times more one part is worth than another for each pair of parts, or ranks the parts. The weights are the geometric mean of each part's row of those comparisons, normalized to sum to 1 (a rank gives the rank-order centroid). The geometric consistency index measures whether the comparisons agree with each other. Comparisons beyond its limit (0.31 for three parts, 0.35 for four and 0.37 for more) are refused, naming the pair that disagrees most. The owner's statement replaces any priorities taken from elsewhere. The level meanings, the pass bar and the normalization are then decided from these weights.

**Advantages:** A contradiction in the owner's comparisons is caught before it becomes a weight. No recorded results are needed, because the weights come from the owner's statement alone.

**Disadvantages:** A person must answer, and the weights are only as considered as the owner's comparisons (a rank alone says less than pairs do).

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::StatedPriorities](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/weighing/stated_priorities.py::weigh](stated_priorities.py)

**Solution id:** [weighing-metric-parts](#weighing-metric-parts) (Weigh metric parts)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### weighing-metric-parts:outcome-fitted

<!-- esoi-base: name=7057b6fb description=f007591c advantages=44ec22a3 disadvantages=338187e8 artifacts=2fb7b0ec solution_id=c5671614 -->

**Name:** Outcome-Fitted Weights

**Description:** Recorded results, each with the score of every part and the outcome observed for it in real use (a value from 0 to 1), are fitted by non-negative least squares, and the weights are the fitted values normalized to sum to 1. Each weight has a 95 percent interval from resampling the rows with a fixed seed. With no more rows than parts, or an outcome that moves with no part, it refuses with that reason. The level meanings, the pass bar and the normalization are decided from the fitted weights as for every implementation.

**Advantages:** It lets what happened in real use decide, so the weights follow the outcome people actually produced and each carries its interval.

**Disadvantages:** It needs a real outcome recorded for many results (more rows than parts, and enough for a stable interval), and the outcome may follow something other than what the owner values.

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::OutcomeFitted](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/weighing/outcome_fitted.py::weigh](outcome_fitted.py)

**Solution id:** [weighing-metric-parts](#weighing-metric-parts) (Weigh metric parts)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### weighing-metric-parts:priorities-to-weights

<!-- esoi-base: name=411c879a description=c557c005 advantages=9095da9d disadvantages=90000b92 artifacts=3a42daca solution_id=c5671614 uses_solution_ids=922010b7 -->

**Name:** Priorities to Weights

**Description:** Turns the priorities of the solution into weights in proportion to their strength, the positive weights summing to 1 and a cost taking a negative weight, and writes each weight's reason, which is its priority's own, once in the weights record. It takes the level meanings and the pass bar from what the evidence standard supports (the finest difference between results and the certainty a result needs to pass) and normalizes each output by the bounds that output names. Nothing is asked of the owner.

**Advantages:** It needs no person and gives the same answer for the same priorities, so every metric's weights are decided the same way, and each carries the reason of its priority.

**Disadvantages:** Its weights are no more accurate than the priorities it reads, and weights in proportion to priorities cannot express a measure that is worth more than its share of the ideals.

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::PrioritiesToWeights](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/weighing/priorities_to_weights.py](priorities_to_weights.py)

**Solution id:** [weighing-metric-parts](#weighing-metric-parts) (Weigh metric parts)

**Uses solution ids:**
- [measurement-philosophy](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy/SPECS.md#measurement-philosophy) (Set measure priorities from ideals)
- [evolve-python-code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### weighing-metric-parts:framework-judged

<!-- esoi-base: name=202e2c99 description=6ee04d62 advantages=5aecb105 disadvantages=6c9d2fda artifacts=bc51d330 solution_id=c5671614 uses_solution_ids=9cf2d412 -->

**Name:** Weights Judged by the Framework

**Description:** The parts, and what is known about each with its basis (evidence, the intent owner's own priority, or anyone else's perspective), go to Apply philosophy as a decision about structure only: which parts stand as their own node, which are grouped, and which differences count as known under the framework of the call. The model writes no weight. Code then shares weight equally among the siblings at each node (D2 and D3), so a part known to matter more is a node beside the group of the rest (0.5, 0.25, 0.25 for three parts) and parts with no known difference get equal shares. The root judgements the structure follows (D2 to D5) are the recorded ones under the author's framework and are recomputed on the stronger model, kept under the new fingerprint, under any other. The assumptions that decided are recorded beside the weights.

**Advantages:** The numbers are never invented: the same structure always gives the same weights, and a person who changes what counts as knowing (a different assumption) changes the structure and so the shares, with the deciding assumptions named.

**Disadvantages:** A model judges the structure, so a borderline claim can be read either way; the author's framework as written does not count an untested owner's claim as knowing, which a person's assumption can change. It needs a model command and a call per new decision.

**Artifacts:**
- [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::FrameworkJudged](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/weighing/framework_judged.py](framework_judged.py)
- [implementations/python/esoi/optimization/measurement_harness/weighing/derived_judgements.json](derived_judgements.json)

**Solution id:** [weighing-metric-parts](#weighing-metric-parts) (Weigh metric parts)

**Uses solution ids:**
- [apply-philosophy](../../../standards/apply_philosophy/SPECS.md#apply-philosophy) (Apply philosophy)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Weigh metric parts

<!-- esoi-base: purpose=ab3d3501 cascading_conditionals=4bb71f71 formula=702936b7 expiration=58ce3a39 solution_ids=c5671614 measuring_solution_ids=cd4c6f6b parameters=7949f760 command=c497803d parent_metric_ids=f738990d run_policy_ids=a8083038 cascading_conditionals_instruction=3da8e7b8 cascading_conditionals_pass=836c2752 cascading_conditionals_when=dc578192 -->

**Metric id:** metric-weighing · **Measures:** [weighing-metric-parts](#weighing-metric-parts)

**Formula:** [(measurement-harness.Passed share, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Check answers against labels** ([labelled-answer-check](../labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** The formula uses the Passed share output of measurement-harness (Real measurement), from 0 to 1 with 1 higher: the share of decisions where the implementation's answer is the owner's choice.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Cases made for the metric, each a metric with parts and the evidence for their worth whose right weights is known by construction, are run at no cost: a repeat of the same case, a case with an owner's override, and a case whose evidence decides nothing.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and each time the implementation or the cases change.
- one-correction [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One real correction by the owner of a weight is replayed: the weights the implementation decides for that case is compared with what the owner chose.
  - **Pass:** The weights the implementation decides are the owner's choice.
  - **When:** After the form tier passes.
- thirty-corrections [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty real corrections by the owner are replayed the same way, and the run stops at the first mismatch.
  - **Pass:** Every correction matches, and more of them than equal weights for every part would match.
  - **When:** After one correction matches, and only once the labelled fixture holds thirty real corrections of the owner.
- hundred-decisions [sample=sample:100 | real=yes | tier=5]
  - **Instruction:** One hundred decisions across the intents of ESOI and two projects that apply it are each judged by their intent owner, a person, as the weights they would have chosen. The hundred include at least one for each kind of decision (a selection, a rating, a weight) and each level of stakes (low, medium, high), and more for the common ones.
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
  - **Instruction:** Human intent owners of five or more intents are shown the weights decided for thirty of their own decisions and say whether each is the one they would have chosen. Each mismatch is traced to the implementation or to the metric and improves the one at fault.
  - **When:** After the hundred decisions pass.

**Expiration:** Results expire when the weighing rule, the evidence it reads for each part, or the cases change, and not otherwise.

**Solution ids:**
- [weighing-metric-parts](#weighing-metric-parts) (Weigh metric parts)

**Measuring solution ids:**
- [measurement-harness](../SPECS.md#measurement-harness) (Measure implementations on real cases)
- [labelled-answer-check](../labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../SPECS.md#measurement-harness))
  - **Question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?
  - **Answer:** Cases: comparisons of parts that the owner has stated for imagined solutions (this part is worth more than that one) and cases whose evidence decides nothing, as cases made for the metric; then the owner's recorded corrections of a weight; then decisions judged by intent owners. Each case holds the parts, the evidence for them and the order the owner chose. Pass rule: a comparison passes when the implementation's weights reproduce it, a case whose evidence decides nothing passes only by a refusal that names why, and for stated pairwise priorities the geometric consistency index is within its limit for that number of parts. Ensures: the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing. Limits: The cases made for the metric are the order an owner states for imagined solutions, so a result shows that an implementation recovers a stated order and not that an owner's stated order is right for their solution. The owner's recorded corrections of a weight are too few to run the thirty-case tier (fewer than thirty are recorded so far). The built implementations run through `esoi run weigh_metric_parts`, and priorities to weights joins them when it is built.
- **Check answers against labels** ([labelled-answer-check](../labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** What would you accept as a right answer in each of your cases?
  - **Answer:** The labelled cases are the owner's corrections of a weight, each labelled with the order and worth the owner chose, fixed before any implementation is scored. The answers accepted for a case are the owner's weights within the range the owner states, and a refusal where the owner states that the evidence decides nothing. No implementation learns from the cases, so there are no splits.

**Command:** esoi run weigh_metric_parts --impl stated-priorities; esoi run weigh_metric_parts --impl outcome-fitted

**Parent metric ids:**
- [metric-measurement-philosophy](../../provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measurement_philosophy/SPECS.md#metric-for-set-measure-priorities-from-ideals)
- [metric-provenance-completeness](../SPECS.md#metric-for-measure-implementations-on-real-cases)

**Run policy ids:**
- [when-metrics-are-run](../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
