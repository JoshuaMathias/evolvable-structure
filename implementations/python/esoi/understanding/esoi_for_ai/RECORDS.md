# Records of esoi_for_ai

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-ai-behaviour-drifts-from-principles

<!-- esoi-base: name=aed2bc48 description=e4189c31 who_has_it=b85d2463 significance=178ab925 impediment=45a895a2 workarounds=28c49a52 solution_ids=a2ccf46f ideal_ids=863dc3c8 parent_problem_ids=1749fd6d -->

**Name**: AI behaviour drifts from the principles

**Description**: An AI agent asked to do work applies the principles inconsistently, and how often is rarely measured. It builds a framework for a one-off fix, treats a task as a problem, merges use cases whose best differs into one function, drops the qualifier from a rule it restates, or pastes a fifth copy, and the instructions meant to prevent this (a skill, a system prompt) are edited with no measure showing whether the behaviour got better or worse.

**Who has it**: People who direct AI agents and want their principles applied (Joshua, a team lead), the authors of the skills and prompts that carry those principles, and the agents themselves, which start each session without memory of earlier corrections.

**Significance**: AI writes most of the work, so reading every reply or implementation does not scale, and a principle that is not applied is not a principle. Structure that people can steer only by reading output brings back the problem that structure exists to remove.

**Impediment**: Replies are open-ended; acting by a principle often means holding back from adding structure or keeping a qualifier; the same words can be used while doing the opposite; models vary between runs and versions; and each live measurement costs money.

**Workarounds**: Writing the principles into a skill or a system prompt, correcting the agent in conversation, reading samples of its output by hand, public language-model benchmarks and eval tools (promptfoo, OpenAI Evals, LangSmith). They test general ability or one prompt at a time, and do not tie a measure of adherence to which instructions are used.

**Solution ids**:
- [esoi-for-ai](#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Ideal ids**:
- [ideal-principled-behaviour](#ideal-principled-behaviour) (Principled behaviour)

**Parent problem ids**:
- [prob-others-cannot-adopt](../the_standard/RECORDS.md#prob-others-cannot-adopt) (Others cannot adopt)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-principled-behaviour

<!-- esoi-base: name=4683d619 principle=db46d790 state_description=b1d1108d hints_of_measurement=af1f791b problem_ids=6b00eeac solution_ids=a2ccf46f parent_ideal_ids=82e33341 -->

**Name**: Principled behaviour

**Principle**: An AI agent acts by the principles in its own work, including holding back where structure costs more than it returns, and keeps every qualifier when it restates one.

**State description**: Given a task, the agent does the sized, fitting thing: a one-line fix stays a one-line fix, a repeated copy becomes one shared place, a task is recognised as a task and not recorded as a problem, and the closing summary says how the principles were applied. A person who corrects it finds the correction recorded where the next session reads it.

**Hints of measurement**: On cases that name the expected behaviour and the failure, the share of replies that act by the principle is high for every principle and higher than the same agent without the instructions, and the cases that need restraint or a kept qualifier pass as often as the cases that need structure.

**Problem ids**:
- [prob-ai-behaviour-drifts-from-principles](#prob-ai-behaviour-drifts-from-principles) (AI behaviour drifts from the principles)

**Solution ids**:
- [esoi-for-ai](#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Parent ideal ids**:
- [ideal-adoptable-structure](../the_standard/RECORDS.md#ideal-adoptable-structure) (Adoptable structure)

## Solutions

### esoi-for-ai

<!-- esoi-base: name=6f471e22 description=10474e0f purpose=d9a23e0c approach=1f7891ce out_of_scope=c0ad765e measures_of_success=a20ae750 milestones=ded9c4b9 knowledge=89d2da1f parameters=9da860ad inputs=318987ad outputs=4ff371f9 effects=a39d4772 usage_notes=747ea401 problem_ids=6b00eeac ideal_ids=863dc3c8 metric_ids=b07ac045 interface_name=1baf294b implementations=a40e61ea selected=61ef0f43 delegates_to=df9fb34f change_driver=59e094f3 -->

> Chosen now: [Skill as standing instructions](#esoi-for-aiskill-as-standing-instructions) (it is the one selected). The metric's leader is `reference_good`.

**Name**: ESOI Applied to AI Behaviour

**Description**: Makes an AI agent apply the principles in its own work, and shows by measurement which way of giving it the principles works.

**Purpose**: Make an AI agent act by the evolvable-structure principles when designing, building, writing and advising.

**Approach**: Give the agent the principles in a chosen form and measure, case by case, whether its replies act on them compared with the same agent without them.

**Out of scope**: Teaching people; finding which records or standards bear on a task; general agent ability.

**Measures of success**: The share of cases where the agent's reply acts by the principle, per principle, compared with the same agent without the instructions, with restraint and kept-qualifier cases counted as often as build cases. Standing conditions: Cases cover every principle, including cases where the right behaviour is to hold back or to keep a qualifier; each way of giving the agent the principles is measured on the same cases; the instructions in use are the measured winner or a declared tie; the closing summary of every use says how the principles were applied.

**Milestones**: 1. Behaviour adherence: a recorded run of each arm that calls a model, on the staged sample.

**Knowledge**:
- The author's skill and its principles, especially principle 4 (humans need only review metrics, not implementations, though they can still add value to implementations) and principle 7 (perspectives are implementations). *(best guess; the solution's knowledge field of esoi-for-ai, migrated 2026-11-08)* <!-- k-esoi-for-ai-1 -->
- evaluation practice for language models (cases with an expected behaviour and a failure mode, staged samples, a no-instructions baseline). *(best guess; the solution's knowledge field of esoi-for-ai, migrated 2026-11-08)* <!-- k-esoi-for-ai-2 -->
- practice for loading skills and standing instructions. *(best guess; the solution's knowledge field of esoi-for-ai, migrated 2026-11-08)* <!-- k-esoi-for-ai-3 -->

**Parameters**: The model, the way the principles are given (standing instructions, on request, none), the case subset and a call budget.

**Inputs**: A task prompt an agent might be sent.

**Outputs**: The agent's reply and, for a judged run, a verdict with a reason.

**Effects**: A live measurement calls a model and costs money; nothing else.

**Usage notes**: Run the offline checks after changing the cases or esoi.understanding.esoi_for_ai.behaviour (the reference_good and reference_bad arms need no model); run an arm that calls a model only when a decision depends on it and the spend is approved (esoi/metric-run-policy.md). A person who corrects an agent's behaviour adds or edits a case, not only the instructions, so the correction is measured from then on.

**Problem ids**:
- [prob-ai-behaviour-drifts-from-principles](#prob-ai-behaviour-drifts-from-principles) (AI behaviour drifts from the principles)

**Ideal ids**:
- [ideal-principled-behaviour](#ideal-principled-behaviour) (Principled behaviour)

**Metric ids**:
- [metric-esoi-behaviour-adherence](#metric-esoi-behaviour-adherence) (Behaviour adherence)

**Interface name**: EsoiForAi

**Implementations**:
- [skill-as-standing-instructions](#esoi-for-aiskill-as-standing-instructions) (Skill as standing instructions)
- [skill-on-request](#esoi-for-aiskill-on-request) (Skill on request)
- [no-skill](#esoi-for-aino-skill) (No skill)
- [perspective-review](#esoi-for-aiperspective-review) (Perspective review)

**Selected**: [skill-as-standing-instructions](#esoi-for-aiskill-as-standing-instructions) (Skill as standing instructions)

**Delegates to**:
- [the-standard](../the_standard/RECORDS.md#the-standard) (The Standard)
- [spec-search](../spec_search/RECORDS.md#spec-search) (Spec Search)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### esoi-for-ai:skill-as-standing-instructions

<!-- esoi-base: solution_id=a2ccf46f name=3b92cbca description=125fa66e advantages=6aba069d disadvantages=605daf32 artifacts=e6bfb117 uses_solution_ids=2048ae6f -->

**Solution id**: [esoi-for-ai](#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Name**: Skill as standing instructions

**Description**: The author's skill is loaded as the system text of every session, so the agent reads the principles before any task and ends its work with a short summary of how it applied them.

**Advantages**: The principles are always in context, no loading decision can go wrong, and one file is the source of truth. Selected because: a declared decision pending measurement: standing instructions are how the author's skill is meant to be used, and the choice stands until a measured arm beats it.

**Disadvantages**: Costs the skill's tokens on every task, including tasks it does not fit, and can push an agent to add structure where none is wanted unless the restraint cases are met.

**Artifacts**:
- [implementations/python/esoi/understanding/esoi_for_ai/interface.py::SkillAsStandingInstructions](interface.py)

**Uses solution ids**:
- [esoi-behaviour-judge](esoi_behaviour_judge/RECORDS.md#esoi-behaviour-judge) (ESOI Behaviour Judge)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### esoi-for-ai:skill-on-request

<!-- esoi-base: solution_id=a2ccf46f name=83880a09 description=ebcf5d26 advantages=30e6f6b2 disadvantages=5d13c004 artifacts=34d2d43e -->

**Solution id**: [esoi-for-ai](#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Name**: Skill on request

**Description**: The agent sees only the skill's name and description and loads the full text when it judges that the task is about design, reuse or how it should behave; the measurement includes that loading decision.

**Advantages**: Costs tokens only when used and keeps other tasks uncluttered.

**Disadvantages**: Two to three model calls per measured case, and it depends on the agent recognising when the principles apply: a missed load means no principles at all.

**Artifacts**:
- [implementations/python/evaluation/components/behave_by_esoi/impls/skill_on_request.py](../../../evaluation/components/behave_by_esoi/impls/skill_on_request.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### esoi-for-ai:no-skill

<!-- esoi-base: solution_id=a2ccf46f name=b4fe4dd7 description=6f21975f advantages=fd9ec1d7 disadvantages=4ecd8982 artifacts=d44d3211 -->

**Solution id**: [esoi-for-ai](#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Name**: No skill

**Description**: The agent works from its general training and the person's corrections in conversation; measured with the same model and a plain assistant instruction, so what the skill adds is a number.

**Advantages**: Costs nothing and has nothing to maintain.

**Disadvantages**: Corrections are forgotten between sessions, and the behaviour cannot be improved by a measure.

**Artifacts**:
- [implementations/python/evaluation/components/behave_by_esoi/impls/no_skill.py](../../../evaluation/components/behave_by_esoi/impls/no_skill.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### esoi-for-ai:perspective-review

<!-- esoi-base: solution_id=a2ccf46f name=b18a2319 description=ee6cb978 advantages=435f8f78 disadvantages=9f91793a -->

**Solution id**: [esoi-for-ai](#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Name**: Perspective review

**Description**: After drafting, the agent asks named perspectives, each an implementation of what good looks like, to review the draft against the principles, and revises it.

**Advantages**: Applies principle 7 directly: alternative perspectives are kept and none is assumed best.

**Disadvantages**: Several more calls per task, and not built or measured yet.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-esoi-behaviour-adherence

<!-- esoi-base: name=6b95365c purpose=630cfbcb record=57f6b0d9 limitations=e97b5be1 solution_ids=a2ccf46f command=af8d6d67 parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Behaviour adherence

**Purpose**: Share of cases where an agent's reply acts by the principle the case tests, per principle, for each way of giving the agent the principles and for an agent without them.

**Record**: Cases passed out of cases run for each arm on the same cases and sample, per principle, with restraint and kept-qualifier cases counted apart; one row per run in the results log, pinned to the commit, the case hash and the model.

**Limitations**: The cases are written by the skill's author, so they test the behaviour the author anticipated; a reply graded by the model judge is only as good as the judge's agreement with people.

**Solution ids**:
- [esoi-for-ai](#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Command**: esoi run behave_by_esoi --impl standing_instructions

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals.
