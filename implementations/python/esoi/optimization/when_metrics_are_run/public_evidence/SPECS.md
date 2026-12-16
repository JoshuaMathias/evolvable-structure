# Specifications of public_evidence

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### public-evidence

<!-- esoi-base: name=9a142ae4 description=573bb449 purpose=cdf66901 approach=a9afe31d out_of_scope=7bec5b92 measures_of_success=adbff35a milestones=48b0d9db limitations=57952b30 knowledge=36db4faf tags=5c7bc81a parameters=6afd23a8 inputs=a0dd1375 outputs=919b67de effects=f96b4283 usage_notes=fb24101b application_question=d578108a problem_ids=39e7585b ideal_ids=a3c5646b metric_ids=06a0ddb1 interface_name=1a6bd499 implementations=575a51ef selected=a20f6f94 authoritative_metric_id=06a0ddb1 delegates_to=6a86dd61 change_driver=fdf9ba08 ideal_ids_limitations=e4c305d0 milestones_sentence=9800fa27 -->

> Chosen now: [Grades by visible weights](#public-evidencegraded) (it is the one selected and the metric determines it best, 11 of 11 cases).

**Name**: Public evidence

**Description**: Others have often already measured what one is about to pay to measure, and what they found is evidence when it is weighed for what it is. Each reported result about an alternative is graded on how far its source can be trusted and how nearly its conditions match one's own, with the reason for each grade stated. Agreement between independent sources raises a grade and contradiction lowers it, and evidence that comes only from whoever benefits never ranks above evidence that is independent. A grade says whether outside evidence settles the question, or which single measurement of one's own would. One's own results still decide; what others measured informs what to consider and what to measure.

**Purpose**: Leverage what others have measured before paying to measure it again.

**Approach**: Grade each reported result about an alternative by how far its source can be trusted and how nearly its conditions match one's own, state the reason for each grade, and measure oneself only what the graded evidence cannot settle.

**Out of scope**: Finding what others have published; this solution weighs evidence that has been gathered, and seeks none. It's also not a replacement for one's own results: where the two disagree, the disagreement is reported and one's own measurement decides.

**Measures of success**: The share of conclusions drawn from graded outside evidence that one's own measurement then bears out.

**Milestones**:
- case-made-metric [met=2026-10-31]
  - **Sentence**: Every case made for the metric, each a set of reported results whose right grade and order are known, is graded and ordered rightly at no cost.
- real-alternative-conclusion
  - **Sentence**: For one real alternative, the conclusion of the graded evidence holds against one's own measurement.
- across-real-alternatives
  - **Sentence**: Across 30 real alternatives of five or more diverse solutions, every graded conclusion holds, a greater share than for the best available baseline of trusting the most prominent reported figure.
- human-intent-owners
  - **Sentence**: Human intent owners of 5 intents find that 30 decisions which rested on graded evidence were borne out in use.
- gap-1-weights-from-agreement
  - **Sentence**: 1. evidence_ranking's default tolerance of 0.02 (agrees_with_results) and grading_table's source weights (Params.kind: independent_benchmark 4, maintainer_reported 2) are set by hand; a source's weight is the lower end of the 95 percent interval of its agreement with our cases.

**Limitations**: Outside results lag new releases and test other work than ours.

**Knowledge**:
- Evidence is graded on explicit criteria, so that the certainty it deserves is stated and never assumed. *(theory; GRADE: Guyatt et al., GRADE: An Emerging Consensus on Rating Quality of Evidence and Strength of Recommendations, 2008)* <!-- k-public-evidence-1 -->
- Studies funded by whoever benefits from the outcome report favorable results more often, so evidence from the party that benefits never ranks above independent evidence. *(evidence; Lundh et al., Industry Sponsorship and Research Outcome, Cochrane Database of Systematic Reviews, 2017)* <!-- k-public-evidence-2 -->
- Results on cases that have guided many choices overstate results on new cases, so a benchmark that everyone tops is weighed for what it can still separate. *(evidence; Recht, Roelofs, Schmidt and Shankar, Do ImageNet Classifiers Generalize to ImageNet?, 2019)* <!-- k-public-evidence-3 -->
- What already exists in the world, whether science, open-source code, public data or advice, is applied before it is rebuilt. *(assumption; Chosen by the author; principle 8 in the skill)* <!-- k-public-evidence-4 -->
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-public-evidence-5 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: The date from which the age of reported results is judged (today when none is given), and the outside sources that measure the same work and the cases of ours on which they can be compared.

**Inputs**: The reported results to grade: for each, the alternative and what was measured, the value, its source, how and when it was produced, and known differences from one's own conditions.

**Outputs**: For each alternative and what was measured: a grade, the concerns raised, and the one measurement of one's own that would settle the question.

**Effects**: Refuses a malformed entry, with every problem named. Otherwise none.

**Usage notes**: `esoi evidence list`, `grade` and `rank` read the kept entries (`esoi/evidence.csv` by default); `evidence.estimates(rows)` grades from code. See docs/how-to/use-public-evidence.md.

**Application question**: What results have others reported about your alternatives, from what date should they count as recent, and on which of your own cases can they be compared?

**Problem ids**:
- [prob-metrics-run-at-the-wrong-time](../SPECS.md#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

**Ideal ids**:
- [ideal-timely-affordable-evidence](../SPECS.md#ideal-timely-affordable-evidence) (Worthwhile measurement)
  - **Limitations**: What a measurement of one's own would have cost is not weighed; the measurement sees only whether a graded conclusion held.
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

**Metric ids**:
- [metric-public-evidence](#metric-public-evidence)

**Interface name**: grade_evidence;Estimate;Ranking;Agreement

**Implementations**:
- [graded](#public-evidencegraded) (Grades by visible weights)
- [model-summary](#public-evidencemodel-summary) (A model's reading of the sources)
- [pooled](#public-evidencepooled) (Outside results pooled by past agreement)

**Selected**: [graded](#public-evidencegraded) (Grades by visible weights)

**Authoritative metric id**: [metric-public-evidence](#metric-public-evidence)

**Delegates to**:
- [leaderboard](../../leaderboard/SPECS.md#leaderboard) (Cascading comparison)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Parent problem ids**: text` to fill one): Parent problem ids, Parent ideal ids, Governs metric ids.

### measure-public-evidence

<!-- esoi-base: name=d050c35d description=5f314bdd purpose=17f9d4cf approach=256dd452 measures_of_success=f9d1214c milestones=627dbffa limitations=8f0f0b4c application_question=679ae84d milestones_sentence=b301dec9 -->

> No implementation is selected yet.

**Name**: Evidence grading accuracy

**Description**: Carries out metric-public-evidence for public-evidence.

**Purpose**: Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new.

**Approach**: See the metric's record and cascading conditionals.

**Measures of success**: metric-public-evidence is recorded for every implementation of public-evidence.

**Milestones**:
- carries-out-metric
  - **Sentence**: metric-public-evidence is carried out and its result recorded.

**Limitations**: It grades only evidence that someone has gathered, and cannot see what was never found. Evidence rightly judged unsettled can still prove right in what it reported, and that counts against the grading though the caution was sound. A conclusion can be verified only where one's own measurement is eventually made, which happens least where outside evidence was trusted most.

**Application question**: What do you measure, and what counts as success?

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Out of scope**: text` to fill one): Out of scope, Knowledge, Tags, Parameters, Inputs, Outputs, Effects, Usage notes, Problem ids, Ideal ids, Metric ids, Interface name, Implementations, Selected, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id, Delegates to, Change driver.

## Implementations

### public-evidence:graded

<!-- esoi-base: solution_id=19f78287 name=4fa84a44 description=6f152838 advantages=ab491af1 disadvantages=eadc6b5a artifacts=52d34ac7 uses_solution_ids=6a86dd61 -->

**Solution id**: [public-evidence](#public-evidence) (Public evidence)

**Name**: Grades by visible weights

**Description**: Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called.

**Advantages**: Because every weight is visible and the same evidence always receives the same grade, a grade can be examined, disputed and improved. Because no model is called, grading costs nothing and can come before every costly measurement.

**Disadvantages**: It grades only evidence already entered in its form, so gathering and entering what others published remains the costly part. Its weights are judgements made beforehand, and it cannot weigh a consideration its table has no place for.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py](evidence_grading.py)
- $ esoi evidence grade | grades the kept entries

**Uses solution ids**:
- [leaderboard](../../leaderboard/SPECS.md#leaderboard) (Cascading comparison)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### public-evidence:model-summary

<!-- esoi-base: solution_id=19f78287 name=c2cdd711 description=e14a94f4 advantages=845e4380 disadvantages=14d98538 -->

**Solution id**: [public-evidence](#public-evidence) (Public evidence)

**Name**: A model's reading of the sources

**Description**: A model reads what others have published about an alternative, in whatever form it was published, and states in words how far each claim can be trusted and what remains to be measured.

**Advantages**: Because a model reads prose, tables and figures as they were published, nothing has to be entered by hand, and it can weigh considerations no table anticipated.

**Disadvantages**: Each question costs a call, the same sources may be read differently on another day, and the reasons behind a conclusion cannot be examined weight by weight. A fluent summary can give a weak source more standing than it deserves.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### public-evidence:pooled

<!-- esoi-base: solution_id=19f78287 name=f1732e23 description=2e44fc0b advantages=fab7f00e disadvantages=b1c71c09 -->

**Solution id**: [public-evidence](#public-evidence) (Public evidence)

**Name**: Outside results pooled by past agreement

**Description**: Not yet built. An outside result is admitted only when it measures the same kind of work with the same scoring, the test is stated as kept out of what the candidate was built or tuned on, and the candidate's maker did not publish it. Each admitted source is weighted by the lower end of the 95 percent interval of the share of candidate pairs, measured by the source and by us, that it ranked the same way as our cases (zero until there are such pairs), and its results are added at that weight, rescaled to the size of our case set. The output is each candidate's pooled result with its interval, a source's weight, and the order in which to run candidates our cases have not yet measured (highest share of admitted items passed first, candidates with no outside result after them in the order proposed).

**Advantages**: A source counts only as far as it has agreed with our own measurements, so an unreliable source cannot move a selection, and a candidate our cases have not run can be placed in the order to run.

**Disadvantages**: Outside results lag new releases and test other work than ours; a new candidate with only its maker's results has no weight until our cases run it.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-public-evidence

<!-- esoi-base: record=04097fe6 cascading_conditionals=cd963457 expiration=2581c5fc solution_ids=19f78287 measuring_solution_ids=db87798e command=9409680c parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=57ad1afb cascading_conditionals_pass=7045eb32 cascading_conditionals_when=fdf4674b -->

**Record**: The share of graded conclusions that hold, over all conclusions evaluated: a conclusion that outside evidence settles a question holds when one's own later measurement agrees with that evidence, and a conclusion that it does not holds when one's own measurement differs from what that evidence reported.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Every answer is Sound or Full.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Cases made for the metric, each a set of reported results whose right grade and order are known by construction, are graded at no cost.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-alternative [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: For one real alternative, what others reported is graded, and one's own measurement of the same question is then made: the one the grade names, where it says the evidence does not settle the question.
  - **Pass**: The graded conclusion holds against the measurement.
  - **When**: After the cases pass, when a decision about a real alternative is near.
- thirty-alternatives [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty real alternatives across five or more diverse solutions are graded and then measured in the same way, and the best available baseline, trusting the most prominent reported figure, is held against the same measurements; stopping at the first conclusion of the implementation that does not hold.
  - **Pass**: All conclusions hold, and the value is above the baseline's.
  - **When**: After one alternative passes, as one's own measurements are made for other reasons.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents indicate, for thirty decisions on their intents that rested on graded evidence, whether what followed in use bore the grade out.
  - **When**: After thirty alternatives pass.

**Expiration**: Results expire when the way of grading changes; a tier's result otherwise stands.

**Solution ids**:
- [public-evidence](#public-evidence) (Public evidence)

**Measuring solution ids**:
- [measure-public-evidence](#measure-public-evidence) (Evidence grading accuracy)

**Command**: esoi run public_evidence --impl graded

**Parent metric ids**:
- [metric-intent-owner-value-efficiency](../../../SPECS.md#metric-intent-owner-value-efficiency)

**Run policy ids**:
- [when-metrics-are-run](../SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
