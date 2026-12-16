# Specifications of weighing

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### weighing-metric-parts

<!-- esoi-base: name=8fa8fa5c description=63813705 purpose=b054be04 approach=2cef1d0d out_of_scope=0a4fab89 measures_of_success=016fa754 milestones=cbd775b5 limitations=7bdc81ce knowledge=f62280cf parameters=e73d9f91 inputs=290da76c outputs=53d2e3c3 effects=68f674b0 usage_notes=9eaad5f9 application_question=548a149b problem_ids=afa12281 ideal_ids=f7567552 metric_ids=442ecabc interface_name=8fa8fa5c implementations=70a5954a selected=3419d588 authoritative_metric_id=442ecabc delegates_to=554efb0d milestones_sentence=bc15729d -->

> Chosen now: [Owner comparisons turned into weights](#weighing-metric-partsstated-priorities) (it is the one selected).

**Name**: Weighing

**Description**: Fixes what each part of a solution's metric is worth against the others, so the one number the metric reports expresses what its intent owner values and not a figure chosen without reasons. The parts are accuracy, cost and time, or any parts the metric names. The weights come from the solution's own ideals and purpose, through what its owner states, what its ideals say each part serves, or what recorded results show about a real outcome, and each result says how it was decided.

**Purpose**: Decides how a solution's metric parts (accuracy, cost, time, or any named parts) are weighted into one score, from the solution's own ideals and purpose, and records why.

**Approach**: Take the owner's stated priorities, the ideals each part serves, or recorded results against a real outcome; derive weights that sum to 1 by a standard method; keep them with a source that says how they were decided; and refuse, naming the reason, when the evidence is too little to decide.

**Out of scope**: What each part measures and its budget per case, which Real measurement and the metric's owner set; and whether a score built from the weights picks the better implementation, which the solution's own metric shows.

**Measures of success**: How closely the weights reproduce the order in which the owner values the parts, on cases whose order the owner has stated, and whether the owner's own comparisons agree with each other.

**Milestones**:
- no-default-weights [met=2026-12-16]
  - **Sentence**: A metric table with no weights is refused with a message that names weighing-metric-parts, and balance.py holds no default weights.
- arms-compared-on-owner-cases
  - **Sentence**: The three implementations are measured on the owner's labelled comparisons, and the one with the highest result is selected by `esoi select`, not by hand.
- real-solution-weights
  - **Sentence**: For one real solution, weights decided by this solution are written into its metric table with their source, and its intent owner confirms they express what the solution is worth.

**Limitations**: The weights are only as good as the evidence given: an owner who states priorities carelessly, ideals that are few or uneven, or recorded results that follow another outcome give weights that look exact and are not; the source says which of these produced them.

**Knowledge**:
- The weights of a metric's parts express the measurement philosophy applied to the particular solution, and ESOI can provide a measurement solution for deciding them; no weights are assumed. *(lesson; person:the owner, 2026-12-16: "Metric balance weights are intended to represent the measurement philosophy applied to the particular solution, esoi can provide a measurement solution for deciding weights of a solution's metrics.")* [perspective: the owner, as ESOI's author] <!-- k-weighing-metric-parts-1 -->
- Weights can be derived from pairwise comparisons by the geometric mean of each row of the comparison matrix, and the comparisons' agreement with each other is measured by the geometric consistency index, with limits of 0.31 for three parts, 0.35 for four and 0.37 for more. *(theory; Crawford and Williams, A note on the analysis of subjective judgment matrices, Journal of Mathematical Psychology, 1985; Aguaron and Moreno-Jimenez, The geometric consistency index, European Journal of Operational Research, 2003)* <!-- k-weighing-metric-parts-2 -->
- When only a rank is stated, the average of all weight sets that keep that order is the rank-order centroid; and weights fitted to an outcome with no negative weight come from non-negative least squares. *(theory; Barron and Barrett, Decision quality using ranked attribute weights, Management Science, 1996; Lawson and Hanson, Solving Least Squares Problems, 1974)* <!-- k-weighing-metric-parts-3 -->

**Parameters**: The solution's parts and what the evidence for each implementation is: the owner's pairwise comparisons or rank of the parts; which of the solution's ideals each part serves; or recorded results with the real outcome observed for each.

**Inputs**: The named parts of a solution's metric and the evidence for them.

**Outputs**: The weights, summing to 1, with a source that says how they were decided; the consistency of the owner's comparisons, the ideals counted for each part, or the interval of each fitted weight; or the named reason no weights were decided.

**Effects**: Changes nothing: the caller writes the weights and their source into the metric's table.

**Usage notes**: `esoi.run('weighing-metric-parts', parts=[...], evidence={...}, using='stated-priorities')` returns the weights and their source; write both into the metric's `[balance.<component>]` table (`weights` and `source`). `balance.settings` refuses a table with no weights and names this solution.

**Application question**: What do the solution's ideals say the parts are worth relative to each other?

**Problem ids**:
- [prob-metric-measures-a-stand-in](../../SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-faithful-measurement](../../SPECS.md#ideal-faithful-measurement) (Faithful measurement)
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

**Metric ids**:
- [metric-weighing](#metric-weighing)

**Interface name**: Weighing

**Implementations**:
- [stated-priorities](#weighing-metric-partsstated-priorities) (Owner comparisons turned into weights)
- [ideal-derived](#weighing-metric-partsideal-derived) (Ideals served per part)
- [outcome-fitted](#weighing-metric-partsoutcome-fitted) (Weights fitted to a real outcome)

**Selected**: [stated-priorities](#weighing-metric-partsstated-priorities) (Owner comparisons turned into weights)

**Authoritative metric id**: [metric-weighing](#metric-weighing)

**Delegates to**:
- [measurement-harness](../SPECS.md#measurement-harness) (Real measurement)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Tags**: text` to fill one): Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Change driver.

### measure-weighing-fidelity

<!-- esoi-base: name=5a34a4ac description=e0d6e783 purpose=494a8af1 approach=256dd452 measures_of_success=1880d7ef milestones=627dbffa limitations=0d7be71e application_question=679ae84d milestones_sentence=761ec80a -->

> No implementation is selected yet.

**Name**: Weighing fidelity

**Description**: Carries out metric-weighing for weighing-metric-parts.

**Purpose**: Ensures the weights an implementation decides put the parts in the order the solution's owner values them, and that it decides none when its evidence decides nothing.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-weighing is recorded for every implementation of weighing-metric-parts.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-weighing is carried out and its result recorded.

**Limitations**: The cases are the order an owner states for imagined solutions, so a result shows an implementation recovers a stated order and not that an owner's stated order is right for their solution.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### weighing-metric-parts:stated-priorities

<!-- esoi-base: solution_id=c5671614 name=d4420f1e description=a88474c4 advantages=813b9bbe disadvantages=9a345a62 artifacts=b37dba00 -->

**Solution id**: [weighing-metric-parts](#weighing-metric-parts) (Weighing)

**Name**: Owner comparisons turned into weights

**Description**: The owner states how many times more one part is worth than another for each pair of parts, or ranks the parts. The weights are the geometric mean of each part's row of those comparisons, normalized to sum to 1 (a rank gives the rank-order centroid). The geometric consistency index says whether the comparisons agree with each other, and comparisons beyond the limit for that number of parts are refused with the pair that disagrees most.

**Advantages**: It states the owner's own philosophy directly and needs no recorded results; a contradiction in what the owner says is found and named before it becomes a weight.

**Disadvantages**: It is only as considered as what the owner states, and a rank alone says less than comparisons do.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::StatedPriorities](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/weighing/stated_priorities.py::weigh](stated_priorities.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### weighing-metric-parts:ideal-derived

<!-- esoi-base: solution_id=c5671614 name=19a9d9d9 description=528702c3 advantages=67013add disadvantages=cc5ccf42 artifacts=0242cd2e -->

**Solution id**: [weighing-metric-parts](#weighing-metric-parts) (Weighing)

**Name**: Ideals served per part

**Description**: Each part is linked to the ideals of the solution that it serves, taken from the ideals recorded for the solution. A part's weight is the number of ideals it serves over the total of those numbers, and the numbers are shown. A part that serves no ideal gets no weight.

**Advantages**: It follows from the solution's own recorded ideals, so the weights change when the ideals do, and it needs neither recorded results nor a fresh statement from the owner.

**Disadvantages**: It counts ideals as equally important, and parts serving the same number of ideals get the same weight.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::IdealDerived](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/weighing/ideal_derived.py::weigh](ideal_derived.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### weighing-metric-parts:outcome-fitted

<!-- esoi-base: solution_id=c5671614 name=9de6a18e description=a9e296ea advantages=82c38558 disadvantages=3542afa5 artifacts=2fb7b0ec -->

**Solution id**: [weighing-metric-parts](#weighing-metric-parts) (Weighing)

**Name**: Weights fitted to a real outcome

**Description**: Recorded results, each with the score of every part and the outcome observed for it in real use, are fitted by non-negative least squares, and the weights are the fitted values normalized to sum to 1. Each weight has a 95 percent interval from resampling the rows with a fixed seed. With no more rows than parts, or an outcome that moves with no part, it refuses with that reason.

**Advantages**: It lets what happened in real use decide, so weights express what people proved to value, with the uncertainty shown.

**Disadvantages**: It needs a real outcome recorded for many results, and the outcome may follow something other than what the owner values.

**Artifacts**:
- [implementations/python/esoi/optimization/measurement_harness/weighing/interface.py::OutcomeFitted](interface.py)
- [implementations/python/esoi/optimization/measurement_harness/weighing/outcome_fitted.py::weigh](outcome_fitted.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-weighing

<!-- esoi-base: record=e2ee0790 cascading_conditionals=44430ddd expiration=d10170d1 solution_ids=c5671614 measuring_solution_ids=22929036 command=6eac4df8 parent_metric_ids=c6bc4732 run_policy_ids=a8083038 cascading_conditionals_instruction=7135babd cascading_conditionals_pass=f076262a cascading_conditionals_when=b9b393e8 -->

**Record**: The share of stated owner comparisons of parts (this part is worth more than that one) that an implementation's weights reproduce, over cases whose order the owner has stated, where every case with evidence that decides nothing is passed only by refusing; and, for stated priorities, whether the owner's own comparisons agree with each other (the geometric consistency index within its limit for that number of parts).

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Cases made for the metric, each the order in which an owner values the parts with the evidence that order leaves in each form (comparisons, ideals served, recorded results against an outcome), are measured at no cost, with cases whose evidence decides nothing, which are passed only by refusing.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation or the cases change.

**Expiration**: Results expire when how weights are decided changes; a tier's result otherwise stands.

**Solution ids**:
- [weighing-metric-parts](#weighing-metric-parts) (Weighing)

**Measuring solution ids**:
- [measure-weighing-fidelity](#measure-weighing-fidelity) (Weighing fidelity)

**Command**: esoi run weigh_metric_parts --impl stated-priorities; esoi run weigh_metric_parts --impl ideal-derived; esoi run weigh_metric_parts --impl outcome-fitted

**Parent metric ids**:
- [metric-provenance-completeness](../SPECS.md#metric-provenance-completeness)

**Run policy ids**:
- [when-metrics-are-run](../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
