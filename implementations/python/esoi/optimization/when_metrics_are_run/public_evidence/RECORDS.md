# Records of public_evidence

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../RECORDS.md#optimization)

## Solutions

### public-evidence

<!-- esoi-base: name=9a142ae4 description=4416de2a purpose=cdf66901 approach=aef25fad application_question=7ce18f54 out_of_scope=7bec5b92 measures_of_success=adbff35a milestones=cff74b00 knowledge=cd30c80d tags=5c7bc81a parameters=1e0b334b inputs=997df762 outputs=6ca311d2 effects=80cf87fd usage_notes=fb24101b problem_ids=39e7585b ideal_ids=a3c5646b metric_ids=06a0ddb1 interface_name=1a6bd499 implementations=c9c50b9d selected=a20f6f94 authoritative_metric_id=06a0ddb1 delegates_to=6a86dd61 change_driver=fdf9ba08 ideal_ids_limitations=e4c305d0 -->

> Chosen now: [Grades by visible weights](#public-evidencegraded) (it leads the metric, 11 of 11 cases).

**Name**: Public evidence

**Description**: Others have often already measured what one is about to pay to measure, and what they found is evidence when it is weighed for what it is. Each reported result about a candidate is graded on who measured it and how independently, how openly, on how much, how recently, and under which conditions that differ from one's own, with every weight visible and its reason stated. Agreement between independent sources raises a grade and contradiction lowers it, and evidence that comes only from whoever benefits never ranks above evidence that is independent. A candidate's grade says whether outside evidence settles the question, or which single measurement of one's own would. One's own results still decide; what others measured informs what to consider and what to measure.

**Purpose**: Leverage what others have measured before paying to measure it again.

**Approach**: Grade each reported result about a candidate by the independence, openness, scale, recency and comparability of its source, with visible weights, and measure oneself only what the graded evidence cannot settle.

**Application question**: What have others already measured about your candidates, and how far can it be trusted?

**Out of scope**: Finding what others have published; this solution weighs evidence that has been gathered, and seeks none. It's also not a replacement for one's own results: where the two disagree, the disagreement is reported and one's own measurement decides.

**Measures of success**: The share of conclusions drawn from graded outside evidence that one's own measurement then bears out.

**Milestones**:
1. Every prepared set of reported results is graded and ordered rightly, at no cost. [met]
2. For one real candidate, the conclusion of the graded evidence holds against one's own measurement.
3. Across 20 real candidates, graded conclusions hold more often than the best available baseline of trusting the most prominent reported figure, and fewer candidates need a measurement of one's own.
4. Human intent owners of 5 intents find that decisions which rested on graded evidence were borne out in use.

**Knowledge**:
- Evidence is graded on explicit criteria, so that the certainty it deserves is stated and never assumed. *(theory; GRADE: Guyatt et al., GRADE: An Emerging Consensus on Rating Quality of Evidence and Strength of Recommendations, 2008)* <!-- k-public-evidence-1 -->
- Studies funded by whoever benefits from the outcome report favorable results more often, so evidence from the party that benefits never ranks above independent evidence. *(evidence; Lundh et al., Industry Sponsorship and Research Outcome, Cochrane Database of Systematic Reviews, 2017)* <!-- k-public-evidence-2 -->
- Results on cases that have guided many choices overstate results on new cases, so a benchmark that everyone tops is weighed for what it can still separate. *(evidence; Recht, Roelofs, Schmidt and Shankar, Do ImageNet Classifiers Generalize to ImageNet?, 2019)* <!-- k-public-evidence-3 -->
- What already exists in the world, whether science, open-source code, public data or advice, is applied before it is rebuilt. *(assumption; Chosen by the author; principle 8 in the skill)* <!-- k-public-evidence-4 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: The reported results to grade, the date from which recency is judged (today by default), and the table of weights (the default table unless another is given).

**Inputs**: One entry for each reported result: the candidate, the dimension and measure, the value and unit, what it was compared with, its source and kind of source, whether it was run independently, whether the method was disclosed, the size of the sample, the standing of the benchmark, the dates published and verified, and known differences of conditions.

**Outputs**: For each candidate and dimension: a grade from A to D, the concerns raised, and the one measurement of one's own that would settle the question. Candidates can be ordered by dimension and compared with one's own results.

**Effects**: None: grading is computed in memory and calls no model. A malformed entry is refused, with every problem named.

**Usage notes**: `esoi evidence list`, `grade` and `rank` read the kept entries (`esoi/evidence.csv` by default); `evidence.estimates(rows)` grades from code. See docs/how-to/use-public-evidence.md.

**Problem ids**:
- [prob-metrics-run-at-the-wrong-time](../RECORDS.md#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)
- [prob-measurements-untrusted](../../RECORDS.md#prob-measurements-untrusted) (Results untrusted)

**Ideal ids**:
- [ideal-timely-affordable-evidence](../RECORDS.md#ideal-timely-affordable-evidence) (Worthwhile measurement)
  - **Limitations**: What a measurement of one's own would have cost is not weighed; the measurement sees only whether a graded conclusion held.
- [ideal-trustworthy-evidence](../../RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

**Metric ids**:
- [metric-public-evidence](#metric-public-evidence) (Evidence grading accuracy)

**Interface name**: grade_evidence;Estimate;Ranking;Agreement

**Implementations**:
- [graded](#public-evidencegraded) (Grades by visible weights)
- [model-summary](#public-evidencemodel-summary) (A model's reading of the sources)

**Selected**: [graded](#public-evidencegraded) (Grades by visible weights)

**Authoritative metric id**: [metric-public-evidence](#metric-public-evidence) (Evidence grading accuracy)

**Delegates to**:
- [leaderboard](../../leaderboard/RECORDS.md#leaderboard) (Cascading comparison)

**Change driver**: ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### public-evidence:graded

<!-- esoi-base: solution_id=19f78287 name=4fa84a44 description=85c4392c advantages=693ff41c disadvantages=eadc6b5a artifacts=52d34ac7 uses_solution_ids=6a86dd61 -->

**Solution id**: [public-evidence](#public-evidence) (Public evidence)

**Name**: Grades by visible weights

**Description**: Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, the standing of its benchmark, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called.

**Advantages**: Because every weight is visible and the same evidence always receives the same grade, a grade can be examined, disputed and improved. Because no model is called, grading costs nothing and can come before every costly measurement. Because a disagreement with one's own results is reported, outside evidence never silently overrides them.

**Disadvantages**: It grades only evidence already entered in its form, so gathering and entering what others published remains the costly part. Its weights are judgements made beforehand, and it cannot weigh a consideration its table has no place for.

**Artifacts**:
- [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py](evidence_grading.py)
- $ esoi evidence grade | grades the kept entries

**Uses solution ids**:
- [leaderboard](../../leaderboard/RECORDS.md#leaderboard) (Cascading comparison)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### public-evidence:model-summary

<!-- esoi-base: solution_id=19f78287 name=c2cdd711 description=7ded06cb advantages=845e4380 disadvantages=14d98538 -->

**Solution id**: [public-evidence](#public-evidence) (Public evidence)

**Name**: A model's reading of the sources

**Description**: A model reads what others have published about a candidate, in whatever form it was published, and states in words how far each claim can be trusted and what remains to be measured.

**Advantages**: Because a model reads prose, tables and figures as they were published, nothing has to be entered by hand, and it can weigh considerations no table anticipated.

**Disadvantages**: Each question costs a call, the same sources may be read differently on another day, and the reasons behind a conclusion cannot be examined weight by weight. A fluent summary can give a weak source more standing than it deserves.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-public-evidence

<!-- esoi-base: name=d050c35d purpose=17f9d4cf record=35ff20b7 limitations=c21df59f cascading_conditionals=b61f0199 expiration=808a1eba solution_ids=19f78287 command=9409680c parent_metric_ids=67538bb8 run_policy_ids=a8083038 cascading_conditionals_instruction=deb91980 cascading_conditionals_pass=9d3a3b40 cascading_conditionals_when=9c6af63f -->

**Name**: Evidence grading accuracy

**Purpose**: Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new.

**Record**: The share of graded conclusions that hold, over all conclusions evaluated: a conclusion holds when evidence graded as settling a question agrees with one's own later measurement, and evidence graded as not settling it is not relied on.

**Limitations**: It grades only evidence that someone has gathered, and cannot see what was never found. The weights are judgements, so another table would grade the same evidence differently. A conclusion can be verified only where one's own measurement is eventually made, which happens least where outside evidence was trusted most.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Prepared sets of reported results whose right grade and order are known by construction are graded at no cost.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and each time the implementation changes.
- one-candidate [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: For one real candidate, what others reported is graded, and the one measurement the grade names as settling the question is then made.
  - **Pass**: The graded conclusion holds against the measurement.
  - **When**: After the cases pass, when a decision about a real candidate is near.
- twenty-candidates [sample=sample:20 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Twenty real candidates across five or more diverse questions are graded and then measured in the same way, stopping at the first conclusion that does not hold.
  - **Pass**: All conclusions hold.
  - **When**: After one candidate passes, as one's own measurements are made for other reasons.
- owners [sample=sample:20 | real=yes | tier=final | by=human]
  - **Instruction**: Human intent owners of five or more intents indicate, for decisions on their intents that rested on graded evidence, whether what followed in use bore the grade out.
  - **When**: After twenty candidates pass.

**Expiration**: Results expire when the table of weights changes; a tier's result otherwise stands.

**Solution ids**:
- [public-evidence](#public-evidence) (Public evidence)

**Command**: esoi run public_evidence --impl graded

**Parent metric ids**:
- [metric-decisions-backed-by-current-results](../RECORDS.md#metric-decisions-backed-by-current-results) (Measurement worth)

**Run policy ids**:
- [when-metrics-are-run](../RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
