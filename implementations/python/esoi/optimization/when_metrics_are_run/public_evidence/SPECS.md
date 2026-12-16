# Specifications of public_evidence

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's optimization tools](../../SPECS.md#optimization)

## Solutions

### public-evidence

<!-- esoi-base: name=9a142ae4 approach=63adc676 purpose=bd82f7b1 description=36e61c53 out_of_scope=bee21e82 measures_of_success=23df0232 milestones=409847af limitations=86e2227f knowledge=36db4faf parameters=773a978b inputs=6d3fdedd outputs=a509f771 effects=f96b4283 usage_notes=4a2a31fa application_question=1bbd65cc problem_ids=39e7585b ideal_ids=a3c5646b metric_ids=06a0ddb1 interface_name=1a6bd499 implementations=575a51ef selected=a20f6f94 authoritative_metric_id=06a0ddb1 delegates_to=6a86dd61 change_driver=fdf9ba08 ideal_ids_limitations=e4c305d0 milestones_sentence=506b47f8 -->

> Chosen now: [Grades by visible weights](#public-evidencegraded) (it is the one selected and the metric determines it best, 11 of 11 cases).

**Name:** Public evidence

**Approach:** Grade each reported result about an alternative by how far its source can be trusted and how nearly its conditions match ours, state the reason for each grade, and measure only what the graded evidence cannot settle.

**Purpose:** Save teams choosing between alternatives the cost of measuring what others have already measured.

**Description:** Others have often already measured what is about to be paid for, and their findings are evidence once weighed for what they are. Each reported result about an alternative gets a grade for how far its source can be trusted and how nearly its conditions match ours, with the reason stated. Agreement between independent sources raises a grade and contradiction lowers it. Evidence that comes only from whoever benefits never ranks above independent evidence. A grade says whether outside evidence settles the question, or which single measurement of our own would. What others measured guides what to consider and what to measure.

**Out of scope:** Finding what others have published: this solution weighs evidence already gathered and seeks none. Where outside evidence and our own measurement disagree, the disagreement is reported and our own measurement decides.

**Measures of success:** The share of conclusions drawn from graded outside evidence that our own measurement then bears out, compared with the share for trusting the most prominent reported figure.

**Milestones:**
- case-made-metric [met=2026-10-31]
  - **Sentence:** Every case made for the metric, each a set of reported results whose right grade and order are known, is graded and ordered rightly at no cost.
- real-alternative-conclusion
  - **Sentence:** For one real alternative, the conclusion of the graded evidence holds against our own measurement.
- across-real-alternatives
  - **Sentence:** Across 30 real alternatives of five or more diverse solutions, every graded conclusion holds, a greater share than for the best available baseline of trusting the most prominent reported figure.
- human-intent-owners
  - **Sentence:** Human intent owners of 5 intents find that 30 decisions which rested on graded evidence were borne out in use.
- gap-1-weights-from-agreement [met=2026-12-16]
  - **Sentence:** Source weights come only from recorded agreement: a kind of source weighs the lower end of the 95 percent interval of how often it agreed with our own results (0 when none is recorded), and two results of ours count as the same when the 95 percent interval of the difference of their pass rates holds zero. No weight, tolerance or margin is set by hand.

**Limitations:** Outside results lag new releases and test other work than ours. Sources may favour their own work or report selectively. Where few of our own comparisons exist, the agreement counts behind a source's weight are thin.

**Knowledge:**
- Evidence is graded on explicit criteria, so that the certainty it deserves is stated and never assumed. *(theory; GRADE: Guyatt et al., GRADE: An Emerging Consensus on Rating Quality of Evidence and Strength of Recommendations, 2008)* <!-- k-public-evidence-1 -->
- Studies funded by whoever benefits from the outcome report favorable results more often, so evidence from the party that benefits never ranks above independent evidence. *(evidence; Lundh et al., Industry Sponsorship and Research Outcome, Cochrane Database of Systematic Reviews, 2017)* <!-- k-public-evidence-2 -->
- Results on cases that have guided many choices overstate results on new cases, so a benchmark that everyone tops is weighed for what it can still separate. *(evidence; Recht, Roelofs, Schmidt and Shankar, Do ImageNet Classifiers Generalize to ImageNet?, 2019)* <!-- k-public-evidence-3 -->
- What already exists in the world, whether science, open-source code, public data or advice, is applied before it is rebuilt. *(assumption; Chosen by the author; principle 8 in the skill)* <!-- k-public-evidence-4 -->
- The solutions that are ways of measuring (a case-set score, a scripted check, a second reading and the like) are named by metrics in measuring_solution_ids, each metric giving its own parameters; they are not themselves things measured, and the ones that hold only for AI systems belong to the library of AI solutions. *(lesson; person:the owner, 2026-12-16: "These sound like about what AHOHS needs to measure as opposed to foundational solutions that metrics might use for measurement")* [perspective: the owner, as ESOI's author] <!-- k-public-evidence-5 -->

**Parameters:**
- Judging date: The date from which the age of reported results is judged (today when none is given).
- Outside sources: The outside sources that measure the same work.
- Comparison cases: The cases of ours on which the outside sources can be compared.
- Source record: For each kind of source, how many of the compared pairs of alternatives it ordered the way our own results did, and where they were counted. A kind with no record weighs nothing.

**Inputs:** Reported results to grade. Each gives the alternative, what was measured, the value, its source, how and when it was produced, and known differences from our conditions.

**Outputs:**
- Grade: For each alternative and what was measured, a letter from A (best) to D. Weaker kinds of source cap the letter, and agreement or contradiction between sources moves it.
- Concerns: The concerns raised for that grade.
- Settling measurement: The one measurement of our own that would settle the question.
- Admitted results: The results counted when pooling, as a list: the same kind of work with the same scoring, a test kept out of what the candidate was built or tuned on, and a source other than the candidate's maker.
- Source weight: For each admitted source, a number from 0 to 1 that is the lower end of the 95 percent interval of the share of candidate pairs it ordered as our own cases did (0 until such pairs exist). Its results count as that fraction of our own case set.

**Effects:** Refuses a malformed entry, with every problem named. Otherwise none.

**Usage notes:** Commands `esoi evidence list`, `grade` and `rank` read the kept entries (`esoi/evidence.csv` by default); see docs/how-to/use-public-evidence.md. The pooled implementation reports each candidate's pooled result with its interval and each source's weight. It also proposes an order for running candidates our cases have not yet measured: highest share of admitted items passed first, candidates with no outside result last.

**Application question:** Which outside results report on your alternatives?

**Problem ids:**
- [prob-metrics-run-at-the-wrong-time](../SPECS.md#prob-metrics-run-at-the-wrong-time) (Measurement at the wrong time)
- [prob-measurements-untrusted](../../SPECS.md#prob-measurements-untrusted) (Results untrusted)

**Ideal ids:**
- [ideal-timely-affordable-evidence](../SPECS.md#ideal-timely-affordable-evidence) (Worthwhile measurement)
  - **Limitations:** What a measurement of one's own would have cost is not weighed; the measurement sees only whether a graded conclusion held.
- [ideal-trustworthy-evidence](../../SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

**Metric ids:**
- [metric-public-evidence](#metric-for-public-evidence)

**Interface name:** grade_evidence;Estimate;Ranking;Agreement

**Implementations:**
- [graded](#public-evidencegraded) (Grades by visible weights)
- [model-summary](#public-evidencemodel-summary) (A model's reading of the sources)
- [pooled](#public-evidencepooled) (Outside results pooled by past agreement)

**Selected:** [graded](#public-evidencegraded) (Grades by visible weights)

**Authoritative metric id:** [metric-public-evidence](#metric-for-public-evidence)

**Delegates to:**
- [leaderboard](../../leaderboard/SPECS.md#leaderboard) (Cascading comparison)

**Change driver:** ML task accuracy

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### public-evidence:graded

<!-- esoi-base: name=4fa84a44 description=6f152838 advantages=ab491af1 disadvantages=eadc6b5a artifacts=52d34ac7 solution_id=19f78287 uses_solution_ids=6a86dd61 -->

**Name:** Grades by visible weights

**Description:** Each reported result is scored on its source, its independence, whether its method was disclosed, its sample, whether its benchmark can still separate alternatives, its age and its known differences of conditions, by a table in which every weight is visible with its reason. Results are grouped by what they measure and against what, a grade from A to D is capped by the kind of sources behind it, and agreement or contradiction between sources moves it. Each grade names the concerns raised and the one measurement of one's own that would settle the question. No model is called.

**Advantages:** Because every weight is visible and the same evidence always receives the same grade, a grade can be examined, disputed and improved. Because no model is called, grading costs nothing and can come before every costly measurement.

**Disadvantages:** It grades only evidence already entered in its form, so gathering and entering what others published remains the costly part. Its weights are judgements made beforehand, and it cannot weigh a consideration its table has no place for.

**Artifacts:**
- [implementations/python/esoi/optimization/when_metrics_are_run/public_evidence/evidence_grading.py](evidence_grading.py)
- $ esoi evidence grade | grades the kept entries

**Solution id:** [public-evidence](#public-evidence) (Public evidence)

**Uses solution ids:**
- [leaderboard](../../leaderboard/SPECS.md#leaderboard) (Cascading comparison)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### public-evidence:model-summary

<!-- esoi-base: name=c2cdd711 description=e14a94f4 advantages=845e4380 disadvantages=14d98538 solution_id=19f78287 -->

**Name:** A model's reading of the sources

**Description:** A model reads what others have published about an alternative, in whatever form it was published, and states in words how far each claim can be trusted and what remains to be measured.

**Advantages:** Because a model reads prose, tables and figures as they were published, nothing has to be entered by hand, and it can weigh considerations no table anticipated.

**Disadvantages:** Each question costs a call, the same sources may be read differently on another day, and the reasons behind a conclusion cannot be examined weight by weight. A fluent summary can give a weak source more standing than it deserves.

**Solution id:** [public-evidence](#public-evidence) (Public evidence)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

### public-evidence:pooled

<!-- esoi-base: name=f1732e23 description=09d0b6e8 advantages=fab7f00e disadvantages=b1c71c09 solution_id=19f78287 -->

**Name:** Outside results pooled by past agreement

**Description:** Not yet built. Admits only comparable, independent results: the same kind of work with the same scoring, a test stated as kept out of what the candidate was built or tuned on, and a source other than the candidate's maker. Weights each admitted source by how often it ranked pairs of candidates in the same order as our own cases did (the lower end of the 95 percent interval of that share, zero until there are such pairs), and counts its results as that fraction of our own case set.

**Advantages:** A source counts only as far as it has agreed with our own measurements, so an unreliable source cannot move a selection, and a candidate our cases have not run can be placed in the order to run.

**Disadvantages:** Outside results lag new releases and test other work than ours; a new candidate with only its maker's results has no weight until our cases run it.

**Solution id:** [public-evidence](#public-evidence) (Public evidence)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Public evidence

<!-- esoi-base: purpose=04097fe6 cascading_conditionals=cd963457 expiration=2581c5fc solution_ids=19f78287 measuring_solution_ids=554efb0d parameters=98f37bb1 command=9409680c parent_metric_ids=31632b05 run_policy_ids=a8083038 cascading_conditionals_instruction=57ad1afb cascading_conditionals_pass=7045eb32 cascading_conditionals_when=fdf4674b -->

**Metric id:** metric-public-evidence · **Measures:** [public-evidence](#public-evidence)

> **Formula:** The share of graded conclusions that hold, over all conclusions evaluated: a conclusion that outside evidence settles a question holds when one's own later measurement agrees with that evidence, an...

**Formula:**

> **Measured by:**
>
> - **Real measurement** ([measurement-harness](../../measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of graded conclusions that hold, over all conclusions evaluated: a conclusion that outside evidence settles a question holds when one's own later measurement agrees with that evidence, and a conclusion that it does not holds when one's own measurement differs from what that evidence reported.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Cases made for the metric, each a set of reported results whose right grade and order are known by construction, are graded at no cost.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and each time the implementation changes.
- one-alternative [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** For one real alternative, what others reported is graded, and one's own measurement of the same question is then made: the one the grade names, where it says the evidence does not settle the question.
  - **Pass:** The graded conclusion holds against the measurement.
  - **When:** After the cases pass, when a decision about a real alternative is near.
- thirty-alternatives [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty real alternatives across five or more diverse solutions are graded and then measured in the same way, and the best available baseline, trusting the most prominent reported figure, is held against the same measurements; stopping at the first conclusion of the implementation that does not hold.
  - **Pass:** All conclusions hold, and the value is above the baseline's.
  - **When:** After one alternative passes, as one's own measurements are made for other reasons.
- owners [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Human intent owners of five or more intents indicate, for thirty decisions on their intents that rested on graded evidence, whether what followed in use bore the grade out.
  - **When:** After thirty alternatives pass.

**Expiration:** Results expire when the way of grading changes; a tier's result otherwise stands.

**Solution ids:**
- [public-evidence](#public-evidence) (Public evidence)

**Measuring solution ids:**
- [measurement-harness](../../measurement_harness/SPECS.md#measurement-harness) (Real measurement)

**Parameters:**

- **Real measurement** ([measurement-harness](../../measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: alternatives with outside evidence on a question, graded as settling it or not, each with one's own later measurement. Pass rule: a conclusion holds when evidence that settles a question agrees with one's own later measurement, or evidence that does not settle it differs from what it reported; the value is the share that hold. Ensures: Ensures what others measured is trusted as far as it deserves, so that a measurement of one's own is made only where it would teach something new. Limits: It grades only evidence that someone has gathered, and cannot see what was never found. Evidence rightly judged unsettled can still prove right in what it reported, and that counts against the grading though the caution was sound. A conclusion can be verified only where one's own measurement is eventually made, which happens least where outside evidence was trusted most.

**Command:** esoi run public_evidence --impl graded

**Parent metric ids:**
- [metric-intent-owner-value-efficiency](../../../SPECS.md#metric-for-pragmatic-optimization)

**Run policy ids:**
- [when-metrics-are-run](../SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
