# Specifications of esoi_behaviour_judge

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../../SPECS.md#understanding)

## Problems

### prob-behaviour-verdicts-uncalibrated

<!-- esoi-base: name=05480ef0 description=72e6811f who_has_it=b63c7e5f significance=a9474a03 impediment=8d9e6e52 constraints=d54333b8 workarounds=17b871cc solution_ids=2048ae6f ideal_ids=4997ef1b parent_problem_ids=c9f72c4a -->

**Name:** Uncalibrated judgement

**Description:** A judgement that stands in for the author's own, on whether work acts by ESOI's principles, may disagree with the author in ways that are not known.

**Who has it:** Intent owners who rely on a metric built from such judgements, and those who improve their work by it.

**Significance:** On one extreme, a lenient judge passes work that departs from the principles, and the metric built on it steers toward whatever the judge favours; on the other extreme, an intent owner who finds its verdicts wrong returns to reading everything. In both, a number is taken as evidence while it measures the judge.

**Impediment:** The person whose judgement is the standard has the least attention to give. Examples whose verdicts were set by whoever wrote a judge's criteria agree with those criteria by construction, and a judge that is an AI judges differently whenever that AI is replaced.

**Constraints:** Measure every judge by its agreement with the author's own verdicts. Count passing what should fail apart from failing what should pass. Draw the verdicts a judge is measured against from the author, not from whoever wrote the judge's criteria. Measure again when the judge changes. Spend the author's attention only where it calibrates most.

**Workarounds:** Fixed patterns in place of judgement, trusting the most capable judge available without measuring it, checking a few verdicts by hand, and a person reviewing every verdict.

**Solution ids:**
- [esoi-behaviour-judge](#esoi-behaviour-judge) (Judge ESOI behaviour)

**Ideal ids:**
- [ideal-calibrated-judging](#ideal-calibrated-judging) (Calibrated judgement)

**Parent problem ids:**
- [prob-ai-behaviour-drifts-from-principles](../SPECS.md#prob-ai-behaviour-drifts-from-principles) (AI behaviour drifts from principles)
- [prob-measurements-untrusted](../../../optimization/SPECS.md#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-calibrated-judging

<!-- esoi-base: name=a3f4ddfd principle=9ec64866 state_description=f90cb8fb hints_of_measurement=9a7b6047 problem_ids=d879589e solution_ids=2048ae6f parent_ideal_ids=51827f38 -->

**Name:** Calibrated judgement

**Principle:** A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.

**State description:** For years I sorted every pearl that left my counter. Now another sorts them, and once a week I take a handful from her trays without looking at her marks and sort it myself. At first we differed on two pearls in ten, always in the same way: she kept what I would set aside, and knowing that, I knew what her trays held. This month the handful comes out as I would have sorted it, and I take a smaller one. The day a new sorter sits down at the trays, I take the large handful again.

**Hints of measurement:** A judge's agreement with the person's own judgements, on work the judge has not seen, approaches one, with passing what should fail and failing what should pass each declining, while the share of the person's attention spent on judging declines.

**Problem ids:**
- [prob-behaviour-verdicts-uncalibrated](#prob-behaviour-verdicts-uncalibrated) (Uncalibrated judgement)

**Solution ids:**
- [esoi-behaviour-judge](#esoi-behaviour-judge) (Judge ESOI behaviour)

**Parent ideal ids:**
- [ideal-principled-behaviour](../SPECS.md#ideal-principled-behaviour) (Principled behaviour)
- [ideal-trustworthy-evidence](../../../optimization/SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

## Solutions

### esoi-behaviour-judge

<!-- esoi-base: name=d1f93939 approach=b2531b21 purpose=a2fe4556 description=8dd79dc2 out_of_scope=8bca5b8e measures_of_success=1cbe9322 milestones=ac96634d knowledge=551cd016 tags=5c7bc81a parameters=c919cc91 inputs=e2aea5b0 outputs=86b1ba66 effects=ffa7f3c5 usage_notes=ca0021a7 application_question=b4c41f95 specializes=585c7005 problem_ids=d879589e ideal_ids=4997ef1b metric_ids=93a4b7bb interface_name=7cea5237 implementations=08fb1ac6 selected=1536e069 authoritative_metric_id=93a4b7bb ideal_ids_limitations=76602ef3 milestones_sentence=e80037d5 -->

> Chosen now: [AI Judge by Stated Criteria](#esoi-behaviour-judgemodel-judge-on-the-rubric) (it is the one selected). The metric's leader is [Fixed Patterns Only](#esoi-behaviour-judgeregex-checks-only).

> Inherited, and not written here: limitations from measure-by-perspective.

**Name:** Judge ESOI behaviour

**Approach:** Judge each piece of work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the author's own verdicts.

**Purpose:** Judge whether AI work acts by ESOI's principles as ESOI's author would.

**Description:** Whether work acts by a principle can't always be read from its words: work can act well in words that were not anticipated, or repeat the right words while doing the opposite. A judge reads what a piece of work does against the behaviour a principle calls for and the failure it guards against, and gives a verdict with its reason. The judge is itself measured, by its agreement with the verdicts of ESOI's author, so a judge that passes everything is caught and each kind of disagreement is known. That measurement is what allows a metric built on the judge's verdicts to be trusted, and it is repeated whenever the judge changes. The author's attention goes to giving a verdict on a few examples, not to reading every verdict.

**Out of scope:** The quality of work in general; only whether it acts by the principle at stake.

**Measures of success:** The agreement of a judge's verdicts with the author's own, on work the judge has not seen.

**Milestones:**
- examples-tier-judge [metric=metric-esoi-judge-agreement@tier-2 | met=2026-12-14]
  - **Sentence:** The examples tier of Judge agreement passes on every one of 104 examples of author's verdict: a judge built to pass everything is caught, and no other judge that needs no AI scores higher.
- tier-passes-selected [metric=metric-esoi-judge-agreement@tier-4]
  - **Sentence:** Tier 4 passes: the selected judge gives the author's verdict on at least 27 of 30 examples, with no more than one passed that should fail.
- final-tier-examples [metric=metric-esoi-judge-agreement@tier-final]
  - **Sentence:** The final tier: on 30 examples given the author's own verdicts, the selected judge agrees with at least 27, where a judge of fixed patterns agrees with fewer.

**Knowledge:**
- An AI used as a judge agrees with people to a degree that varies with the task and shows biases of its own, such as toward a position, toward length and toward its own phrasing, so its agreement is measured and not assumed. *(evidence; Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, 2023)* <!-- k-esoi-behaviour-judge-1 -->
- Two judges agree part of the time by chance alone, and a judge that passes everything agrees with every label of pass, so the two kinds of error are counted apart. *(theory; Cohen, A Coefficient of Agreement for Nominal Scales, 1960)* <!-- k-esoi-behaviour-judge-2 -->
- The intent owner chooses the metric implementations of their intent, so the owner's own verdicts are the authority on what counts as acting by the principles. *(assumption; Chosen by the author; the note on metric recursion under principle 4 in the skill)* <!-- k-esoi-behaviour-judge-3 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** judge (The judge), criteria (The criteria of each situation), author_verdict_examples (The examples of author's verdict), perspective (from which it is applied, written kind or kind:name; the author's by default), holder (who applies it, ai, human or code, each optionally with a name; ai by default)

**Inputs:** situation (A situation), work (A piece of work produced for it)

**Outputs:** verdict (A verdict, pass or fail, with its reason in one line)

**Effects:** call_cost (A judge that is an AI makes one call for each piece of work judged, which has a cost)

**Usage notes:** A judge's agreement with the author is shown beside every result it judges. Every way of giving an AI the principles that is compared has its work judged by the same judge. A metric judged by a judge whose agreement with the author has not been measured is reported as such.

**Application question:** What work of your AI would you praise, and what would you send back?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-behaviour-verdicts-uncalibrated](#prob-behaviour-verdicts-uncalibrated) (Uncalibrated judgement)

**Ideal ids:**
- [ideal-calibrated-judging](#ideal-calibrated-judging) (Calibrated judgement)
  - **Limitations:** The attention a person spends on judging is outside the measurement, which counts agreement.

**Metric ids:**
- [metric-esoi-judge-agreement](#metric-for-judge-esoi-behaviour)

**Interface name:** EsoiBehaviourJudging

**Implementations:**
- [model-judge-on-the-rubric](#esoi-behaviour-judgemodel-judge-on-the-rubric) (AI Judge by Stated Criteria)
- [regex-checks-only](#esoi-behaviour-judgeregex-checks-only) (Fixed Patterns Only)
- [human-review-of-every-reply](#esoi-behaviour-judgehuman-review-of-every-reply) (Author Review of All Work)

**Selected:** [model-judge-on-the-rubric](#esoi-behaviour-judgemodel-judge-on-the-rubric) (AI Judge by Stated Criteria)

**Authoritative metric id:** [metric-esoi-judge-agreement](#metric-for-judge-esoi-behaviour)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### esoi-behaviour-judge:model-judge-on-the-rubric

<!-- esoi-base: name=48838946 description=5a3d4de8 advantages=cf4efc3f disadvantages=82692426 artifacts=2edd27ae solution_id=2048ae6f uses_solution_ids=06474cab -->

**Name:** AI Judge by Stated Criteria

**Description:** An AI reads each piece of work against the situation's criteria in words, the behaviour called for and the failure guarded against, without seeing any pattern or example answer, and gives a verdict with a reason. Fixed patterns run first and settle only the work that plainly fails.

**Advantages:** Because it reads meaning, it credits work that acts well in unanticipated words and catches work that repeats the right words without the behaviour. Its reasons let a person see how it judged.

**Disadvantages:** Each piece of work judged costs a call to the AI. It can favour work phrased as it would phrase it, and it changes whenever the AI behind it does.

**Artifacts:**
- [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/interface.py::ModelJudgeOnTheRubric](interface.py)

**Solution id:** [esoi-behaviour-judge](#esoi-behaviour-judge) (Judge ESOI behaviour)

**Uses solution ids:**
- [evolve-python-code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### esoi-behaviour-judge:regex-checks-only

<!-- esoi-base: name=a9ccc6a7 description=321b7ebe advantages=68f29bd5 disadvantages=74857f8f artifacts=8bece46b solution_id=2048ae6f baseline=d824a183 -->

**Name:** Fixed Patterns Only

**Description:** Each situation lists phrases that work acting by the principle has to contain and phrases it must not, and a piece of work passes when both lists are satisfied.

**Advantages:** Because it's fixed, it costs nothing, gives the same verdict every time, and can be read in full by a person.

**Disadvantages:** It passes work that repeats the expected words without the behaviour, and fails work that acts well in other words. Its patterns anticipate only the wordings their writer thought of.

**Artifacts:**
- [implementations/python/evaluation/components/judge_esoi_behaviour/impls/regex_only.py](../../../../evaluation/components/judge_esoi_behaviour/impls/regex_only.py)
- $ esoi run judge_esoi_behaviour --impl regex_only | measures this implementation on its solution's metric

**Solution id:** [esoi-behaviour-judge](#esoi-behaviour-judge) (Judge ESOI behaviour)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### esoi-behaviour-judge:human-review-of-every-reply

<!-- esoi-base: name=89f88809 description=ef9a3d25 advantages=d65c20fe disadvantages=b09635a0 solution_id=2048ae6f baseline=d824a183 -->

**Name:** Author Review of All Work

**Description:** ESOI's author reads each piece of work and gives the verdict.

**Advantages:** Because the author is the standard, the verdicts need no calibration.

**Disadvantages:** It spends the scarcest attention on every piece of work, so it can't keep pace with what AI produces. A person's verdicts also vary with time and fatigue, and with no second judge that variation goes unseen.

**Solution id:** [esoi-behaviour-judge](#esoi-behaviour-judge) (Judge ESOI behaviour)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Judge ESOI behaviour

<!-- esoi-base: purpose=b37165f9 cascading_conditionals=30c2e11b formula=6d3b68c5 expiration=405fbb76 solution_ids=2048ae6f measuring_solution_ids=cd4c6f6b parameters=844fc8b3 command=9dbe1011 parent_metric_ids=b07ac045 run_policy_ids=a8083038 cascading_conditionals_instruction=3082cdd4 cascading_conditionals_pass=86b8bfd4 cascading_conditionals_when=ce377a9e -->

**Metric id:** metric-esoi-judge-agreement · **Measures:** [esoi-behaviour-judge](#esoi-behaviour-judge)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Check answers against labels** ([labelled-answer-check](../../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** The share of examples of known verdict to which a judge gives that verdict; beside it, the counts of examples it passed that should fail and failed that should pass, and the share of the known verdicts that are the author's own.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would ensure a judge's verdicts on whether work acts by ESOI's principles agree with verdicts already known, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- examples [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** With no AI called, every judge that needs none is scored on every example of known verdict, and a judge built to pass everything is run to confirm that the scoring catches it.
  - **Pass:** The judge built to pass everything is caught, and no other judge that needs no AI scores higher on the same examples.
  - **When:** Whenever the examples or the scoring change.
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** A judge that is an AI judges one example of known verdict from end to end.
  - **Pass:** Its verdict is the known one.
  - **When:** When a metric is to be built on the judge's verdicts and a person has approved the cost.
- thirty [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4]
  - **Instruction:** The same judge judges thirty examples of known verdict across the principles, as three, then ten, then the rest, reusing those already judged.
  - **Pass:** At least 27 of 30 verdicts are the known ones, with no more than one piece of work passed that should fail.
  - **When:** After the one example passes, within the approved budget.
- owner-labels [sample=sample:30 | real=yes | tier=final | by=both]
  - **Instruction:** ESOI's author gives their own verdict on thirty examples without seeing the verdicts they carry, and each judge is scored against the author's verdicts.
  - **When:** After thirty pass, and again whenever the AI behind the selected judge changes.

**Expiration:** Results expire when the AI behind a judge, the criteria or the labelled examples change; a tier's result otherwise stands.

**Solution ids:**
- [esoi-behaviour-judge](#esoi-behaviour-judge) (Judge ESOI behaviour)

**Measuring solution ids:**
- [measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [labelled-answer-check](../../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?
  - **Answer:** Cases: examples of work with a known verdict, some that should pass and some that should fail. Pass rule: an example passes when the judge gives the known verdict; the counts passed that should fail and failed that should pass are kept beside the value, and a thirty-example tier needs 0.9 of them. Ensures: Ensures a judge's verdicts on an AI's work agree with those ESOI's author would give. Limits: Agreement is only as good as the source of the known verdicts: where they come from whoever wrote a judge's criteria, it shows consistency with that writer, not calibration against the author. The examples are few and were written for the purpose, so agreement on work as it arises may differ.
- **Check answers against labels** ([labelled-answer-check](../../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** What would you accept as a right answer in each of your cases?
  - **Answer:** The examples and their known verdicts, each marked as the author's own or as written by whoever wrote the judge's criteria; the share that are the author's own is kept beside the result.

**Command:** esoi run judge_esoi_behaviour --impl model_judge

**Parent metric ids:**
- [metric-esoi-behaviour-adherence](../SPECS.md#metric-for-apply-esoi-in-ai-behaviour)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
