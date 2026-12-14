# Records of esoi_for_ai

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-ai-behaviour-drifts-from-principles

<!-- esoi-base: name=10e07399 description=ccff7955 who_has_it=d1451b77 significance=0dec0abc impediment=c6699ab6 constraints=e06ddc92 workarounds=bb19e375 solution_ids=a2ccf46f ideal_ids=863dc3c8 parent_problem_ids=4013cee1 -->

**Name**: AI behaviour drifts from principles

**Description**: An AI given an intent owner's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.

**Who has it**: Intent owners who direct AI, the authors of the guidance that carries their principles, and those who rely on what the AI produces.

**Significance**: On one extreme, the intent owner reads everything the AI produces to see whether the principles were applied, so their attention limits what AI can do; on the other extreme, the AI's work is trusted unread and departs from the principles at scale. In between, guidance is changed on impression, and whether the change improved anything stays unknown.

**Impediment**: Acting by a principle often means holding back, which leaves little to observe; the words of a principle can be repeated while doing the opposite; and an AI's behaviour varies between occasions and changes when the AI itself is replaced.

**Constraints**: Measure behaviour in what the AI does, not in what it says about principles. Count restraint, where a principle calls for it, as much as action. Compare every way of giving the AI the principles on the same situations, and with the same AI given no principles. Turn each correction a person makes into a situation measured from then on. Leverage a pragmatic balance of the cost of measuring and what a decision depends on.

**Workarounds**: Writing principles into standing instructions, correcting the AI in conversation, reading samples of its work, and general tests of an AI's ability.

**Solution ids**:
- [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Ideal ids**:
- [ideal-principled-behaviour](#ideal-principled-behaviour) (Principled behaviour)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-principled-behaviour

<!-- esoi-base: name=4683d619 principle=94452747 state_description=25a07174 hints_of_measurement=345efccc problem_ids=6b00eeac solution_ids=a2ccf46f parent_ideal_ids=ade3d4a6 -->

**Name**: Principled behaviour

**Principle**: A principle exists to the degree that it is acted on. An AI that holds an intent owner's principles acts by them where they call for action and where they call for restraint, so its work can be trusted without being read.

**State description**: I sit unseen in the last row while another actor plays the part I have played for years, with only my notes to go by. In the quiet scene she does almost nothing, and the stillness holds the room; my notes say to resist every gesture there, and a dozen were available. Where I wrote "raise your voice, but only as far as the back wall", she stops at the back wall. One motion of the hands returns in five scenes, where a lesser reading would have invented five. After the curtain I find the prompt book open on its stand. In a few lines she has written where she followed my notes and where they were silent. Last week's correction of mine is copied there in my own words, and tonight she played it so. I leave by the side door without going backstage.

**Hints of measurement**: The share of situations in which an AI's work acts by the principle at stake approaches one for every principle, equally where the principle calls for restraint and where it calls for action, and exceeds the same AI's share without the principles, while the intent owner's corrections of a kind already made do not recur.

**Problem ids**:
- [prob-ai-behaviour-drifts-from-principles](#prob-ai-behaviour-drifts-from-principles) (AI behaviour drifts from principles)

**Solution ids**:
- [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### esoi-for-ai

<!-- esoi-base: name=547ac049 description=b0f4898a purpose=414333ba approach=678d2d9c application_question=d3eac4ec out_of_scope=e3d6707d measures_of_success=f18baf0e milestones=5d57d799 knowledge=c1ffb0e0 tags=ec591713 parameters=982f7048 inputs=50f4a424 outputs=d4bc1b37 effects=eae9394c usage_notes=f6e18733 problem_ids=6b00eeac ideal_ids=863dc3c8 metric_ids=b07ac045 interface_name=1baf294b implementations=a40e61ea selected=61ef0f43 authoritative_metric_id=b07ac045 delegates_to=df9fb34f change_driver=59e094f3 ideal_ids_limitations=2a05bb67 -->

> Chosen now: [Standing instructions](#esoi-for-aiskill-as-standing-instructions) (it is the one selected). The metric's leader is `reference_good`.

**Name**: ESOI applied to AI behaviour

**Description**: Principles improve an AI's work only where its behaviour changes, and that is known only by measurement. The ways of giving an AI the principles are alternative implementations, compared on the same situations against the same AI given none, so how to instruct it is decided by metric and not by impression. Behaviour is judged in what the AI does: each situation states the behaviour a principle calls for and the failure it guards against. Restraint counts as much as action, since an AI eager to apply structure fails a principle as surely as one that ignores it. Each correction a person makes becomes a situation measured from then on, so a correction is made once. The intent owner then reviews how well the principles are followed, not each thing the AI wrote.

**Purpose**: Ensure AI acts by ESOI's principles in its own work.

**Approach**: Provide the principles to an AI in the form that measures best across situations that state the behaviour each principle calls for, compared with the same AI without them.

**Application question**: How is your AI given ESOI's principles?

**Out of scope**: The general ability of an AI; only whether it acts by the principles. It's also not how people learn the framework, and not the judgement of one piece of work, only of how an AI behaves across situations.

**Measures of success**: The share of situations in which an AI's work acts by the principle at stake, compared with the same AI without the principles.

**Milestones**:
1. The situations tell behaviour by the principles from its absence: a reference of good behaviour passes every one of 52 and a reference of poor behaviour passes none. [met: 2026-10-18]
2. On 30 situations, run as staged samples of 3, then 10, then the rest, the selected way of giving an AI the principles passes a greater share than the same AI without them, with situations of restraint passing as often as those of action.
3. All of 5 people who direct AI indicate that their corrections of its work for departing from the principles declined, and each correction they made has become a situation and been re-evaluated.

**Knowledge**:
- An intent owner need only review metrics, not implementations, so whether an AI follows the principles is known from measurement and not from reading everything it wrote. *(assumption; Chosen by the author; principle 4 in the skill)* <!-- k-esoi-for-ai-1 -->
- Perspectives are implementations and none is assumed best, so each way of instructing an AI is compared on the same situations. *(assumption; Chosen by the author; principle 7 in the skill)* <!-- k-esoi-for-ai-2 -->
- An AI's behaviour shifts with how its instructions are worded and arranged, in ways that are hard to predict, so the form in which principles are given is worth measuring. *(evidence; Sclar, Choi, Tsvetkov and Suhr, Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design, 2023)* <!-- k-esoi-for-ai-3 -->
- Testing a system on situations that each name an expected behaviour reveals failures that one overall score hides, so each situation states the behaviour a principle calls for and the failure it guards against. *(evidence; Ribeiro, Wu, Guestrin and Singh, Beyond Accuracy: Behavioral Testing of NLP Models with CheckList, 2020)* <!-- k-esoi-for-ai-4 -->

**Tags**: [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters**: The AI model, the way the principles are given (always, on request, or not at all), the situations to run, and a budget of calls.

**Inputs**: A task an AI might be sent

**Outputs**: The AI's work on the task, and whether it acts by the principle the situation tests

**Effects**: Measuring a way of giving the principles calls a model, which has a cost; nothing is written but the recorded result.

**Usage notes**: The reference implementations need no model and verify the situations themselves. An implementation that calls a model is run only when a decision depends on it and its cost is approved. A person who corrects an AI's behaviour adds or changes a situation, so the correction is measured from then on.

**Problem ids**:
- [prob-ai-behaviour-drifts-from-principles](#prob-ai-behaviour-drifts-from-principles) (AI behaviour drifts from principles)

**Ideal ids**:
- [ideal-principled-behaviour](#ideal-principled-behaviour) (Principled behaviour)
  - **Limitations**: Whether an intent owner's corrections stop recurring is seen only at the final tier; the earlier tiers observe single situations.

**Metric ids**:
- [metric-esoi-behaviour-adherence](#metric-esoi-behaviour-adherence) (Behaviour adherence)

**Interface name**: EsoiForAi

**Implementations**:
- [skill-as-standing-instructions](#esoi-for-aiskill-as-standing-instructions) (Standing instructions)
- [skill-on-request](#esoi-for-aiskill-on-request) (Principles on request)
- [no-skill](#esoi-for-aino-skill) (No principles given)
- [perspective-review](#esoi-for-aiperspective-review) (Review by perspectives)

**Selected**: [skill-as-standing-instructions](#esoi-for-aiskill-as-standing-instructions) (Standing instructions)

**Authoritative metric id**: [metric-esoi-behaviour-adherence](#metric-esoi-behaviour-adherence) (Behaviour adherence)

**Delegates to**:
- [the-standard](../the_standard/RECORDS.md#the-standard) (Framework guidance)
- [spec-search](../spec_search/RECORDS.md#spec-search) (Specification search)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### esoi-for-ai:skill-as-standing-instructions

<!-- esoi-base: solution_id=a2ccf46f name=dcf90e84 description=284c533a advantages=41c3bcef disadvantages=ea1181f1 artifacts=e6bfb117 uses_solution_ids=2048ae6f -->

**Solution id**: [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Name**: Standing instructions

**Description**: The author's principles are part of what the AI reads before every task, so they are present whether or not a task appears to call for them, and the AI closes its work with a short account of how it applied them.

**Advantages**: Because the principles are always present, no decision to consult them can be missed, and they shape tasks that did not appear to need them. One text is the source of what the AI is told.

**Disadvantages**: Every task carries the cost of reading the principles, including tasks they have no bearing on. Their constant presence can press an AI to apply structure where restraint was called for.

**Artifacts**:
- [implementations/python/esoi/understanding/esoi_for_ai/interface.py::SkillAsStandingInstructions](interface.py)

**Uses solution ids**:
- [esoi-behaviour-judge](esoi_behaviour_judge/RECORDS.md#esoi-behaviour-judge) (ESOI behaviour judge)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### esoi-for-ai:skill-on-request

<!-- esoi-base: solution_id=a2ccf46f name=1b1a19e3 description=72d8952f advantages=bf0bcb57 disadvantages=1e0896a0 artifacts=34d2d43e -->

**Solution id**: [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Name**: Principles on request

**Description**: The AI sees only a short description of the principles and reads them in full when it judges that a task concerns design, reuse or how it should behave; that judgement is part of what is measured.

**Advantages**: Because the principles are read only when judged relevant, other tasks carry neither their cost nor their pressure toward structure.

**Disadvantages**: Everything depends on the AI recognizing when the principles apply: a task it misjudges proceeds with none. The judgement adds a step to each task where they do apply.

**Artifacts**:
- [implementations/python/evaluation/components/behave_by_esoi/impls/skill_on_request.py](../../../evaluation/components/behave_by_esoi/impls/skill_on_request.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### esoi-for-ai:no-skill

<!-- esoi-base: solution_id=a2ccf46f name=5a534372 description=128967fd advantages=06ce3014 disadvantages=44aa17e0 artifacts=d44d3211 -->

**Solution id**: [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Name**: No principles given

**Description**: The AI works from its general training and from whatever a person corrects in conversation.

**Advantages**: Because nothing is given, there is no guidance to write, maintain or pay to read, and it shows what the principles add.

**Disadvantages**: A correction lasts only as long as the conversation, so the same fault returns. Behaviour can't be improved between occasions except by replacing the AI.

**Artifacts**:
- [implementations/python/evaluation/components/behave_by_esoi/impls/no_skill.py](../../../evaluation/components/behave_by_esoi/impls/no_skill.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### esoi-for-ai:perspective-review

<!-- esoi-base: solution_id=a2ccf46f name=bad963f6 description=b4dcefe2 advantages=7f1e7d59 disadvantages=dd12071a -->

**Solution id**: [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Name**: Review by perspectives

**Description**: After drafting its work, the AI has it reviewed from several named perspectives, each holding the principles with a different concern, and revises the work by what they find.

**Advantages**: Because each perspective reviews with one concern, a departure that a single reading passes over is more likely to be found, and no perspective is assumed best.

**Disadvantages**: Each task costs several further readings. Principles applied after drafting correct a design instead of shaping it.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-esoi-behaviour-adherence

<!-- esoi-base: name=6b95365c purpose=7d5e09ae record=251e76b0 limitations=04c58eda cascading_conditionals=563810be solution_ids=a2ccf46f command=af8d6d67 parent_metric_ids=14f44a54 run_policy_ids=a8083038 cascading_conditionals_instruction=2050d0ee cascading_conditionals_pass=b21d617a cascading_conditionals_when=7d2cde00 expiration=b9b85f78 -->

**Name**: Behaviour adherence

**Purpose**: Ensures an AI's work acts by the intent owner's principles, in restraint as much as in action, as a result of how it was given them.

**Record**: The share of situations in which an AI's work acts by the principle the situation tests, for each way of giving the AI the principles on the same situations; the shares per principle and for situations that call for restraint are kept beside it.

**Limitations**: The situations are written by the author of the principles, so behaviour the author did not anticipate is not tested. Where a judge decides whether work acts by a principle, the result inherits how far that judge agrees with people. A situation is one exchange, so behaviour across long work is not seen.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- references [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: With no model, the situations are run on two fixed references: work that acts by every principle, and work that departs from each. This verifies at no cost that the situations tell the two apart, before any AI is measured.
  - **Pass**: The good reference passes every situation and the poor reference passes none.
  - **When**: Whenever the situations or how they are checked change.
- one [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction**: One situation is run from end to end for a way of giving an AI the principles and for the same AI without them.
  - **Pass**: The work acts by the principle, and no comparable implementation scores strictly better.
  - **When**: When a decision depends on it and a person has approved the cost.
- thirty [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction**: Thirty situations across every principle, those calling for restraint among them, are run in the same way, as three, then ten, then the rest, reusing the situations already run.
  - **Pass**: The share is above that of the same AI without the principles, and situations of restraint pass as often as those of action.
  - **When**: After the one situation passes, within the approved budget.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people who direct AI give it the principles in the selected way in their own work and indicate whether their corrections for departing from the principles declined; each correction becomes a situation and is re-evaluated.
  - **When**: After thirty pass.

**Solution ids**:
- [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Command**: esoi run behave_by_esoi --impl standing_instructions

**Parent metric ids**:
- [metric-intent-fidelity](../../RECORDS.md#metric-intent-fidelity) (Intent fidelity)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when the principles, the way they are given or the AI model changes; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
