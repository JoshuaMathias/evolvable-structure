# Records of esoi_behaviour_judge

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../../RECORDS.md#understanding)

## Problems

### prob-behaviour-verdicts-uncalibrated

<!-- esoi-base: name=05480ef0 description=4a324f33 who_has_it=b63c7e5f significance=a9474a03 impediment=e39c8ecf constraints=ef365fcb workarounds=17b871cc solution_ids=2048ae6f ideal_ids=4997ef1b parent_problem_ids=97efeebd -->

**Name**: Uncalibrated judgement

**Description**: A judgement that stands in for a person's, on whether work acts by their principles, may disagree with that person in ways that are not known.

**Who has it**: Intent owners who rely on a metric built from such judgements, and those who improve their work by it.

**Significance**: On one extreme, a lenient judge passes work that departs from the principles, and the metric built on it steers toward whatever the judge favours; on the other extreme, an intent owner who finds its verdicts wrong returns to reading everything. In both, a number is taken as evidence while it measures the judge.

**Impediment**: The person whose judgement is the standard has the least attention to give. Examples labelled by whoever wrote the judge's criteria agree with those criteria by construction, and a judge changes whenever what performs it does.

**Constraints**: Measure every judge by its agreement with the judgements of the person it stands in for. Count passing what should fail apart from failing what should pass. Draw labels from that person, not from whoever wrote the criteria. Measure again when the judge changes. Spend the person's attention only where it calibrates most.

**Workarounds**: Fixed patterns in place of judgement, trusting the most capable judge available without measuring it, checking a few verdicts by hand, and a person reviewing every verdict.

**Solution ids**:
- [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI behaviour judge)

**Ideal ids**:
- [ideal-calibrated-judging](#ideal-calibrated-judging) (Calibrated judgement)

**Parent problem ids**:
- [prob-measurements-untrusted](../../../optimization/RECORDS.md#prob-measurements-untrusted) (Results untrusted)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-calibrated-judging

<!-- esoi-base: name=a3f4ddfd principle=9ec64866 state_description=f5c3b5eb hints_of_measurement=9a7b6047 problem_ids=d879589e solution_ids=2048ae6f parent_ideal_ids=bb0687e8 -->

**Name**: Calibrated judgement

**Principle**: A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.

**State description**: I keep a clock on my wall and live by it all month. On the first clear noon I carry it out to the sundial in the yard. Today its hand is a minute behind the shadow, as it was last month, and I write that on the card tucked behind its glass: behind by a minute, and not once ahead. For the rest of the month I don't look at the sky, and when an hour feels wrong, the card tells me by how much. One morning a new clock arrives. I leave it face down on the table until the next clear noon.

**Hints of measurement**: A judge's agreement with the person's own judgements, on work the judge has not seen, approaches one, with passing what should fail and failing what should pass each declining, while the share of the person's attention spent on judging declines.

**Problem ids**:
- [prob-behaviour-verdicts-uncalibrated](#prob-behaviour-verdicts-uncalibrated) (Uncalibrated judgement)

**Solution ids**:
- [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI behaviour judge)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](../../../optimization/RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

## Solutions

### esoi-behaviour-judge

<!-- esoi-base: name=ba0d9868 description=43ab498e purpose=64245ff4 approach=584febfb application_question=b0771117 out_of_scope=275d84d9 measures_of_success=6d3f3712 milestones=5cfe1bcb knowledge=551cd016 tags=5c7bc81a parameters=e2114035 inputs=75326a17 outputs=5b41273a effects=c7650281 usage_notes=d07e1ae2 problem_ids=d879589e ideal_ids=4997ef1b metric_ids=93a4b7bb interface_name=7cea5237 implementations=08fb1ac6 selected=1536e069 authoritative_metric_id=93a4b7bb delegates_to=a2ccf46f change_driver=59e094f3 ideal_ids_limitations=76602ef3 -->

> Chosen now: [AI judge by stated criteria](#esoi-behaviour-judgemodel-judge-on-the-rubric) (it is the one selected). The metric's leader is `regex_only`.

**Name**: ESOI behaviour judge

**Description**: Whether work acts by a principle can't always be read from its words: work can act well in words that were not anticipated, or repeat the right words while doing the opposite. A judge reads what the work does against the behaviour a principle calls for and the failure it guards against, and gives a verdict with its reason. The judge is itself measured, by its agreement with the judgements of the person whose principles they are, so a judge that passes everything is caught and each kind of disagreement is known. That measurement is what allows a metric built on the judge's verdicts to be trusted, and it is repeated whenever the judge changes. A person's attention goes to labelling a few examples, not to reading every verdict.

**Purpose**: Judge whether AI work acts by ESOI's principles as the intent owner would.

**Approach**: Judge each work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the intent owner's own judgements.

**Application question**: What judges whether work acts by your principles?

**Out of scope**: The quality of work in general; only whether it acts by the principle at stake. It's also not the measure of an AI's behaviour, which is built from this solution's verdicts across situations.

**Measures of success**: The agreement of a judge's verdicts with the intent owner's own, on work the judge has not seen.

**Milestones**:
1. Every judge is scored on 100 labelled examples with passing what should fail counted apart from failing what should pass, and a judge built to pass everything is caught. [met: 2026-10-17]
2. The intent owner's own verdicts on 30 of the examples replace the labels of whoever wrote the criteria, and the selected judge agrees with at least 27 of them, where a judge of fixed patterns agrees with fewer.
3. After the AI behind the selected judge changes, its agreement with the owner's verdicts is measured again and holds.

**Knowledge**:
- An AI used as a judge agrees with people to a degree that varies with the task and shows biases of its own, such as toward a position, toward length and toward its own phrasing, so its agreement is measured and not assumed. *(evidence; Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena, 2023)* <!-- k-esoi-behaviour-judge-1 -->
- Two judges agree part of the time by chance alone, and a judge that passes everything agrees with every label of pass, so the two kinds of error are counted apart. *(theory; Cohen, A Coefficient of Agreement for Nominal Scales, 1960)* <!-- k-esoi-behaviour-judge-2 -->
- The intent owner chooses the metric implementations of their intent, so the owner's own verdicts are the authority on what counts as acting by the principles. *(assumption; Chosen by the author; the note on metric recursion under principle 4 in the skill)* <!-- k-esoi-behaviour-judge-3 -->

**Tags**: [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: The judge, the criteria of each situation, and the labelled examples.

**Inputs**: A situation, and one work produced for it

**Outputs**: A verdict, pass or fail, with its reason in one line

**Effects**: A judge that is an AI makes one model call for each work judged, which has a cost.

**Usage notes**: A judge is used for a metric only with its agreement shown beside the result. Labels move from the criteria's author to a person as that person's verdict is filled in on the labelled examples; a metric judged by a judge no person has verified is reported as such.

**Problem ids**:
- [prob-behaviour-verdicts-uncalibrated](#prob-behaviour-verdicts-uncalibrated) (Uncalibrated judgement)

**Ideal ids**:
- [ideal-calibrated-judging](#ideal-calibrated-judging) (Calibrated judgement)
  - **Limitations**: The attention a person spends on judging is outside the measurement, which counts agreement.

**Metric ids**:
- [metric-esoi-judge-agreement](#metric-esoi-judge-agreement) (Judge agreement)

**Interface name**: EsoiBehaviourJudging

**Implementations**:
- [model-judge-on-the-rubric](#esoi-behaviour-judgemodel-judge-on-the-rubric) (AI judge by stated criteria)
- [regex-checks-only](#esoi-behaviour-judgeregex-checks-only) (Fixed patterns only)
- [human-review-of-every-reply](#esoi-behaviour-judgehuman-review-of-every-reply) (Person judges every work)

**Selected**: [model-judge-on-the-rubric](#esoi-behaviour-judgemodel-judge-on-the-rubric) (AI judge by stated criteria)

**Authoritative metric id**: [metric-esoi-judge-agreement](#metric-esoi-judge-agreement) (Judge agreement)

**Delegates to**:
- [esoi-for-ai](../RECORDS.md#esoi-for-ai) (ESOI applied to AI behaviour)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### esoi-behaviour-judge:model-judge-on-the-rubric

<!-- esoi-base: solution_id=2048ae6f name=6567d39b description=09bed10b advantages=cf4efc3f disadvantages=a08f9383 artifacts=2edd27ae -->

**Solution id**: [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI behaviour judge)

**Name**: AI judge by stated criteria

**Description**: An AI reads each work against the situation's criteria in words, the behaviour called for and the failure guarded against, without seeing any pattern or example answer, and gives a verdict with a reason. Fixed patterns run first and settle only the works that plainly fail.

**Advantages**: Because it reads meaning, it credits work that acts well in unanticipated words and catches work that repeats the right words without the behaviour. Its reasons let a person see how it judged.

**Disadvantages**: Each work judged costs a model call. It can favour work phrased as it would phrase it, and it changes whenever the AI behind it does.

**Artifacts**:
- [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/interface.py::ModelJudgeOnTheRubric](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### esoi-behaviour-judge:regex-checks-only

<!-- esoi-base: solution_id=2048ae6f name=6547de14 description=53ff528e advantages=68f29bd5 disadvantages=58217874 artifacts=b96e400a -->

**Solution id**: [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI behaviour judge)

**Name**: Fixed patterns only

**Description**: Each situation lists phrases that work acting by the principle has to contain and phrases it must not, and a work passes when both lists are satisfied.

**Advantages**: Because it's fixed, it costs nothing, gives the same verdict every time, and can be read in full by a person.

**Disadvantages**: It passes work that repeats the expected words without the behaviour, and fails work that acts well in other words. Written by whoever wrote the examples, it agrees with their labels by construction, which says little about agreement with anyone else.

**Artifacts**:
- [implementations/python/evaluation/components/judge_esoi_behaviour/impls/regex_only.py](../../../../evaluation/components/judge_esoi_behaviour/impls/regex_only.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### esoi-behaviour-judge:human-review-of-every-reply

<!-- esoi-base: solution_id=2048ae6f name=4cf56e29 description=ef0819fb advantages=838b85d8 disadvantages=23d7dcc3 -->

**Solution id**: [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI behaviour judge)

**Name**: Person judges every work

**Description**: The person whose principles they are reads each work and gives the verdict.

**Advantages**: Because the person is the standard, the verdicts need no calibration.

**Disadvantages**: It spends the scarcest attention on every work, so it can't keep pace with what AI produces. A person's verdicts also vary with time and fatigue, and nothing here measures that.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-esoi-judge-agreement

<!-- esoi-base: name=30a1012f purpose=817baebe record=1611f4c6 limitations=647c780d cascading_conditionals=30c2e11b solution_ids=2048ae6f command=9dbe1011 parent_metric_ids=b07ac045 run_policy_ids=a8083038 cascading_conditionals_instruction=78ab484c cascading_conditionals_pass=acab6afb cascading_conditionals_when=ce377a9e expiration=405fbb76 -->

**Name**: Judge agreement

**Purpose**: Ensures a judge's verdicts on whether work acts by the principles can stand in for the intent owner's own.

**Record**: The share of labelled examples to which a judge gives the same verdict as the label; beside it, the counts of examples it passed that should fail and failed that should pass, and the share of labels that are a person's own.

**Limitations**: While the labels come from whoever wrote the criteria, agreement shows consistency with that author, not calibration against the intent owner. The examples are few and were written for the purpose, so agreement on work as it arises may differ.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- examples [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction**: With no model, every judge that needs none is scored on every labelled example, and a judge built to pass everything is run to confirm that the scoring catches it.
  - **Pass**: The judge built to pass everything is caught, and no comparable judge scores strictly better.
  - **When**: Whenever the examples or the scoring change.
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: A judge that is an AI judges one labelled example from end to end.
  - **Pass**: The verdict equals its label.
  - **When**: When a metric is to be built on the judge's verdicts and a person has approved the cost.
- thirty [sample=sample:30 | real=yes | min-pass-rate=0.9 | tier=4]
  - **Instruction**: The same judge judges thirty labelled examples across the principles, as three, then ten, then the rest, reusing those already judged.
  - **Pass**: At least 27 of 30 verdicts equal their labels, with no more than one work passed that should fail.
  - **When**: After the one example passes, within the approved budget.
- owner-labels [sample=sample:30 | real=yes | tier=final | by=both]
  - **Instruction**: The intent owner gives their own verdict on thirty examples without seeing the labels, and each judge is scored against the owner's verdicts in place of the labels.
  - **When**: After thirty pass, and again whenever the AI behind the selected judge changes.

**Solution ids**:
- [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI behaviour judge)

**Command**: esoi run judge_esoi_behaviour --impl model_judge

**Parent metric ids**:
- [metric-esoi-behaviour-adherence](../RECORDS.md#metric-esoi-behaviour-adherence) (Behaviour adherence)

**Run policy ids**:
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the AI behind a judge, the criteria or the labelled examples change; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
