# Judge ESOI behaviour

**Purpose:** Judge whether AI work acts by ESOI's principles as ESOI's author would.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Pragmatic Understanding](../../README.md) > [Apply ESOI in AI behaviour](../README.md) > Judge ESOI behaviour

Part of [Apply ESOI in AI behaviour](../README.md)

## [Judge ESOI behaviour](README.md) ([`esoi-behaviour-judge`](SPECS.md#esoi-behaviour-judge))

**Approach:** Judge each piece of work against the behaviour a principle calls for and the failure it guards against, and measure the judge by its agreement with the author's own verdicts.

**Application question:** What work of your AI would you praise, and what would you send back?

**Out of scope:** The quality of work in general; only whether it acts by the principle at stake.

**Inherited:** limitations from measure-by-perspective

- **Problems:**
  - **[Uncalibrated judgement](SPECS.md#prob-behaviour-verdicts-uncalibrated):** A judgement that stands in for the author's own, on whether work acts by ESOI's principles, may disagree with the author in ways that are not known.
- **Ideals:**
  - **[Calibrated judgement](SPECS.md#ideal-calibrated-judging):** A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.
- **Uses:** [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Apply ESOI in AI behaviour](../README.md), [Communicate intent](../../../README.md)
- **Entry call:** `esoi.run("esoi-behaviour-judge", '.')`
- **Selected implementation:** **[AI Judge by Stated Criteria](SPECS.md#esoi-behaviour-judgemodel-judge-on-the-rubric):** An AI reads each piece of work against the situation's criteria in words, the behaviour called for and the failure guarded against, without seeing any pattern or example answer, and gives a verdict with a reason. Fixed patterns run first and settle only the work that plainly fails.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-judge-esoi-behaviour):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: examples of work with a known verdict, some that should pass and some that should fail. Pass rule: an example passes when the judge gives the known verdict; the counts passed that should fail and failed that should pass are kept beside the value, and a thirty-example tier needs 0.9 of them. Ensures: Ensures a judge's verdicts on an AI's work agree with those ESOI's author would give. Limits: Agreement is only as good as the source of the known verdicts: where they come from whoever wrote a judge's criteria, it shows consistency with that writer, not calibration against the author. The examples are few and were written for the purpose, so agreement on work as it arises may differ.
    - **[Check answers against labels](../../../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The examples and their known verdicts, each marked as the author's own or as written by whoever wrote the judge's criteria; the share that are the author's own is kept beside the result.
- Implemented by: [`implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/behaviour_judge.py`](behaviour_judge.py), [`implementations/python/esoi/understanding/esoi_for_ai/esoi_behaviour_judge/interface.py`](interface.py), [`implementations/python/esoi/understanding/esoi_for_ai/behaviour.py`](../behaviour.py), [`implementations/python/esoi/understanding/esoi_for_ai/command_provider.py`](../command_provider.py), [`implementations/python/esoi/understanding/esoi_for_ai/interface.py`](../interface.py), [`implementations/python/evaluation/components/judge_esoi_behaviour/__init__.py`](../../../../evaluation/components/judge_esoi_behaviour/__init__.py), [`implementations/python/evaluation/components/judge_esoi_behaviour/broken/__init__.py`](../../../../evaluation/components/judge_esoi_behaviour/broken/__init__.py), [`implementations/python/evaluation/components/judge_esoi_behaviour/broken/always_pass.py`](../../../../evaluation/components/judge_esoi_behaviour/broken/always_pass.py) and 30 more

### Top implementations of Judge ESOI behaviour

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `regex_only` | 100% (104 of 104 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-judge-esoi-behaviour)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[AI Judge by Stated Criteria](SPECS.md#esoi-behaviour-judgemodel-judge-on-the-rubric)** | `esoi-behaviour-judge:model-judge-on-the-rubric` | An AI reads each piece of work against the situation's criteria in words, the behaviour called for and the failure guarded against, without seeing any pattern or example answer, and gives a verdict with a reason. Fixed patterns run first and settle only the work that plainly fails. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Fixed Patterns Only](SPECS.md#esoi-behaviour-judgeregex-checks-only)** | `esoi-behaviour-judge:regex-checks-only` | Each situation lists phrases that work acting by the principle has to contain and phrases it must not, and a piece of work passes when both lists are satisfied. | [`regex_only.py`](../../../../evaluation/components/judge_esoi_behaviour/impls/regex_only.py) |  | none |
| **[Author Review of All Work](SPECS.md#esoi-behaviour-judgehuman-review-of-every-reply)** | `esoi-behaviour-judge:human-review-of-every-reply` | ESOI's author reads each piece of work and gives the verdict. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-judge-esoi-behaviour):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `regex_only`, 104 of 104 cases)

## Problems

- **[Uncalibrated judgement](SPECS.md#prob-behaviour-verdicts-uncalibrated):** A judgement that stands in for the author's own, on whether work acts by ESOI's principles, may disagree with the author in ways that are not known.

## Ideals

- **[Calibrated judgement](SPECS.md#ideal-calibrated-judging):** A judgement that stands in for a person's is worth as much as its agreement with that person. Where the two disagree, knowing how they disagree is what allows the rest to be trusted.

## Where to go next

- Up: [implementations/python/esoi/understanding/esoi_for_ai](../README.md)
- Intent: [Pragmatic Understanding](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
