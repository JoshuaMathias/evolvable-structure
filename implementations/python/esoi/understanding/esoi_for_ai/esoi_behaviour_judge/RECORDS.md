# Records of esoi_behaviour_judge

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../../RECORDS.md#understanding)

## Problems

### prob-behaviour-verdicts-uncalibrated

<!-- esoi-base: name=029f4aa8 description=86b2427e who_has_it=8467a3a3 significance=e16e7409 impediment=8bf8a8f4 workarounds=14a97125 solution_ids=2048ae6f ideal_ids=4997ef1b parent_problem_ids=97efeebd -->

**Name**: Behaviour verdicts uncalibrated

**Description**: A model that grades whether a reply acts by the principles can disagree with the people whose intent the principles express, can favour its own phrasing when it wrote the reply, and can pass a reply that uses the right words while doing the opposite. How far it disagrees is seldom measured, so a score built on its verdicts looks like evidence but may measure the judge.

**Who has it**: Joshua and others who review the behaviour metric to steer, and the maintainers who choose instructions by that metric.

**Significance**: A miscalibrated judge makes the behaviour metric steer toward whatever the judge likes. A reviewer who finds its verdicts wrong stops trusting the metric and goes back to reading output, which is the problem of untrusted measurements again.

**Impediment**: The people whose verdicts would calibrate it are few and their time is the scarcest input; the labelled replies are written by the same author as the checks, so agreement can be circular; and a judge changes whenever the model behind it does.

**Workarounds**: Pattern checks alone, which agree with their author by construction; using the strongest available model as judge without measuring it; agreement statistics on small samples; hand review of every verdict.

**Solution ids**:
- [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI Behaviour Judge)

**Ideal ids**:
- [ideal-calibrated-judging](#ideal-calibrated-judging) (Calibrated judging)

**Parent problem ids**:
- [prob-measurements-untrusted](../../../optimization/RECORDS.md#prob-measurements-untrusted) (Measurements untrusted)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-calibrated-judging

<!-- esoi-base: name=ab42397f principle=cd7258fb state_description=7ca06abc hints_of_measurement=94cd0abb problem_ids=d879589e solution_ids=2048ae6f parent_ideal_ids=bb0687e8 -->

**Name**: Calibrated judging

**Principle**: A judge's verdicts agree with the human verdicts they stand in for, and where they disagree is known.

**State description**: A reviewer opens the judge's verdicts beside their own on the same replies and finds few disagreements, each one named as a kind (too strict on restraint, too lenient on keywords). When the model behind the judge changes, the disagreement is measured again before the behaviour scores are trusted.

**Hints of measurement**: Agreement with human verdicts on held-out replies, with false passes and false fails counted apart, and the share of labels that are a person's own.

**Problem ids**:
- [prob-behaviour-verdicts-uncalibrated](#prob-behaviour-verdicts-uncalibrated) (Behaviour verdicts uncalibrated)

**Solution ids**:
- [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI Behaviour Judge)

**Parent ideal ids**:
- [ideal-trustworthy-evidence](../../../optimization/RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)

## Solutions

### esoi-behaviour-judge

<!-- esoi-base: name=cfacab38 description=145b0423 purpose=713d3550 approach=1d66b3fc out_of_scope=951e558e measures_of_success=23ec1ec1 milestones=546aab41 knowledge=8fce71fd parameters=61fca36d inputs=4e8d44ba outputs=fe157275 effects=4a34b533 usage_notes=93edc5d2 problem_ids=d879589e ideal_ids=4997ef1b metric_ids=93a4b7bb interface_name=7cea5237 implementations=08fb1ac6 selected=1536e069 delegates_to=a2ccf46f change_driver=59e094f3 -->

> Chosen now: [Model judge on the rubric](#esoi-behaviour-judgemodel-judge-on-the-rubric) (it is the one selected). The metric's leader is `regex_only`.

**Name**: ESOI Behaviour Judge

**Description**: Grades the replies a pattern match cannot grade and shows how far its grading agrees with people, so a lenient judge is caught.

**Purpose**: Grade whether one reply acts by the principles when a pattern match cannot tell, and show how far the grading agrees with people.

**Approach**: Grade each reply against a rubric and score the grader against labelled replies, counting false passes and false fails apart.

**Out of scope**: Grading general quality, and being the behaviour measure itself.

**Measures of success**: Agreement with human verdicts on held-out replies, with the two kinds of error visible, and a judge that passes everything is caught. Standing conditions: Every judge is scored by its agreement with labelled replies, with false passes and false fails counted apart; the labels move from the case author's to a person's; the judge is measured again when the model behind it changes.

**Milestones**: 1. Judge agreement: a person's label on a sample of recorded replies, and the judge's agreement with those labels recorded.

**Knowledge**:
- Practice for model judges (agreement with human labels, preference for its own phrasing, position and length bias). *(best guess; the solution's knowledge field of esoi-behaviour-judge, migrated 2026-11-08)* <!-- k-esoi-behaviour-judge-1 -->
- the author's verdicts as the authority on what counts as acting by the principles. *(best guess; the solution's knowledge field of esoi-behaviour-judge, migrated 2026-11-08)* <!-- k-esoi-behaviour-judge-2 -->
- the case rubric of expected behaviour and failure mode. *(best guess; the solution's knowledge field of esoi-behaviour-judge, migrated 2026-11-08)* <!-- k-esoi-behaviour-judge-3 -->

**Parameters**: The judge model, the rubric and the labelled replies.

**Inputs**: A behaviour case and one reply.

**Outputs**: A verdict (pass or fail) and a one-line reason.

**Effects**: A model call per reply, which costs money.

**Usage notes**: Kept apart from ESOI Applied to AI Behaviour because its best is agreement with a person's verdict, not acting by the principles (docs/explanation/esoi-for-ai.md). Fill human_verdict in the judge's cases.csv to move the labels from the case author's to a person's; a behaviour score graded by a judge no person has checked is reported as such.

**Problem ids**:
- [prob-behaviour-verdicts-uncalibrated](#prob-behaviour-verdicts-uncalibrated) (Behaviour verdicts uncalibrated)

**Ideal ids**:
- [ideal-calibrated-judging](#ideal-calibrated-judging) (Calibrated judging)

**Metric ids**:
- [metric-esoi-judge-agreement](#metric-esoi-judge-agreement) (Judge agreement)

**Interface name**: EsoiBehaviourJudging

**Implementations**:
- [model-judge-on-the-rubric](#esoi-behaviour-judgemodel-judge-on-the-rubric) (Model judge on the rubric)
- [regex-checks-only](#esoi-behaviour-judgeregex-checks-only) (Regex checks only)
- [human-review-of-every-reply](#esoi-behaviour-judgehuman-review-of-every-reply) (Human review of every reply)

**Selected**: [model-judge-on-the-rubric](#esoi-behaviour-judgemodel-judge-on-the-rubric) (Model judge on the rubric)

**Delegates to**:
- [esoi-for-ai](../RECORDS.md#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### esoi-behaviour-judge:model-judge-on-the-rubric

<!-- esoi-base: solution_id=2048ae6f name=9fb3e624 description=c1e4329d advantages=c09c2e7e disadvantages=63361db9 artifacts=2edd27ae -->

**Solution id**: [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI Behaviour Judge)

**Name**: Model judge on the rubric

**Description**: A model grades each reply against the case's expected behaviour and failure mode in words, never seeing the patterns or the recorded replies, with the patterns as a prefilter.

**Advantages**: Credits a reply that acts well in other words and catches vocabulary without behaviour. Selected because: a declared decision pending measurement: it is the only arm that can credit a reply that acts well in other words, and it is used only with its agreement shown.

**Disadvantages**: Costs a call per reply, may favour its own phrasing, and is only as good as its agreement with people.

**Artifacts**:
- [implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/interface.py::ModelJudgeOnTheRubric](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### esoi-behaviour-judge:regex-checks-only

<!-- esoi-base: solution_id=2048ae6f name=3ca9aba8 description=9af7f271 advantages=94ab1f1a disadvantages=b1e14651 artifacts=b96e400a -->

**Solution id**: [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI Behaviour Judge)

**Name**: Regex checks only

**Description**: Patterns that every reply must match and that none may match.

**Advantages**: Free, instant, deterministic and easy to review, and it makes the circularity of the labels visible.

**Disadvantages**: Passes keyword stuffing, fails a correct reply in other words, and agrees with its author's labels by construction, so its agreement shows that circularity rather than calibration.

**Artifacts**:
- [implementations/python/evaluation/components/judge_esoi_behaviour/impls/regex_only.py](../../../../evaluation/components/judge_esoi_behaviour/impls/regex_only.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### esoi-behaviour-judge:human-review-of-every-reply

<!-- esoi-base: solution_id=2048ae6f name=ea49dd7a description=a0b87d8c advantages=3c9f5aa9 disadvantages=11db053b -->

**Solution id**: [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI Behaviour Judge)

**Name**: Human review of every reply

**Description**: A person reads and marks every reply.

**Advantages**: The authority on what counts, so it needs no calibration.

**Disadvantages**: Does not scale and uses the scarcest time. It is the source of the labels that calibrate the other judges, not a replacement for them.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-esoi-judge-agreement

<!-- esoi-base: name=30a1012f purpose=599c9d17 record=e122a827 limitations=4391fbeb solution_ids=2048ae6f command=9dbe1011 parent_metric_ids=b07ac045 run_policy_ids=a8083038 -->

**Name**: Judge agreement

**Purpose**: Agreement of a judge's verdicts with labelled replies, with false passes and false fails counted apart and the share of labels that are a person's.

**Record**: Replies graded the same as their label out of replies graded for each judge on the same cases and sample, with false passes, false fails and the labels that are a person's; one row per run in the results log, pinned to the commit and the case hash.

**Limitations**: While every label is the case author's, agreement shows consistency with that author, not calibration against people.

**Solution ids**:
- [esoi-behaviour-judge](#esoi-behaviour-judge) (ESOI Behaviour Judge)

**Command**: esoi run judge_esoi_behaviour --impl model_judge

**Parent metric ids**:
- [metric-esoi-behaviour-adherence](../RECORDS.md#metric-esoi-behaviour-adherence) (Behaviour adherence)

**Run policy ids**:
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals.
