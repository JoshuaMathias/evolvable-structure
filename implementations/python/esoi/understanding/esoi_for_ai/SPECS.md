# Specifications of esoi_for_ai

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../SPECS.md#understanding)

## Problems

### prob-ai-behaviour-drifts-from-principles

<!-- esoi-base: name=10e07399 description=c2c2f03c who_has_it=e58fddad significance=0dec0abc impediment=c6699ab6 constraints=def577be workarounds=bb19e375 solution_ids=a2ccf46f ideal_ids=863dc3c8 parent_problem_ids=4013cee1 -->

**Name:** AI behaviour drifts from principles

**Description:** An AI given ESOI's principles applies them inconsistently in its own work, and whether a change to how it is given them made its behaviour better or worse is not known.

**Who has it:** Intent owners who direct AI to apply ESOI, ESOI's author, and those who rely on what the AI produces.

**Significance:** On one extreme, the intent owner reads everything the AI produces to see whether the principles were applied, so their attention limits what AI can do; on the other extreme, the AI's work is trusted unread and departs from the principles at scale. In between, guidance is changed on impression, and whether the change improved anything stays unknown.

**Impediment:** Acting by a principle often means holding back, which leaves little to observe; the words of a principle can be repeated while doing the opposite; and an AI's behaviour varies between occasions and changes when the AI itself is replaced.

**Constraints:** Measure behaviour in what the AI does, not in what it says about principles. Count restraint, where a principle calls for it, as much as action. Show whether the principles are followed more than by the same AI given none. Ensure a correction a person makes of the AI's behaviour need not be made twice. Leverage a pragmatic balance of the cost of measuring and what a decision depends on.

**Workarounds:** Writing principles into standing instructions, correcting the AI in conversation, reading samples of its work, and general tests of an AI's ability.

**Solution ids:**
- [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Ideal ids:**
- [ideal-principled-behaviour](#ideal-principled-behaviour) (Principled behaviour)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Ideals

### ideal-principled-behaviour

<!-- esoi-base: name=4683d619 principle=6de35a77 state_description=db5cb238 hints_of_measurement=28bdac7e problem_ids=6b00eeac solution_ids=a2ccf46f parent_ideal_ids=ade3d4a6 -->

**Name:** Principled behaviour

**Principle:** A principle exists to the degree that it is acted on. Work by an AI that acts by ESOI's principles, where they call for action and where they call for restraint, can be trusted without being read.

**State description:** I leave the ward at dusk with my standing orders on a single card by the door. In the morning I walk between the beds before I read anything. The man whose fever rose in the night was cooled at once. The woman who slept was left to sleep, though three remedies stood within reach. The dose I corrected last week was given my way. The night's notes lie on the desk, and I pass them on my way to the first bed that needs me.

**Hints of measurement:** The share of an AI's work that acts by the principle at stake approaches one for every principle, equally where the principle calls for restraint and where it calls for action, and exceeds the same AI's share without the principles, while corrections of a kind already made do not recur.

**Problem ids:**
- [prob-ai-behaviour-drifts-from-principles](#prob-ai-behaviour-drifts-from-principles) (AI behaviour drifts from principles)

**Solution ids:**
- [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### esoi-for-ai

<!-- esoi-base: name=547ac049 approach=fd52577e purpose=414333ba description=c0869e8f out_of_scope=21353b99 measures_of_success=f18baf0e milestones=ea0d9fad knowledge=c1ffb0e0 tags=ec591713 parameters=123b150b inputs=faa738a6 outputs=c1f9740e effects=92306903 usage_notes=a5dfe7aa application_question=123e25c0 problem_ids=6b00eeac ideal_ids=863dc3c8 metric_ids=b07ac045 interface_name=1baf294b implementations=36281a62 selected=61ef0f43 authoritative_metric_id=b07ac045 delegates_to=2048ae6f change_driver=59e094f3 ideal_ids_limitations=2a05bb67 milestones_sentence=e7add099 -->

> Chosen now: [Standing instructions](#esoi-for-aiskill-as-standing-instructions) (it is the one selected).

**Name:** ESOI applied to AI behaviour

**Approach:** Give an AI that carries out an intent the framework's principles, and measure by one judge whether it acts by them.

**Purpose:** Ensure AI acts by ESOI's principles in its own work.

**Description:** ESOI's principles improve an AI's work only where its behaviour changes, and that is known only by measurement. Each way of giving an AI the principles is an alternative, compared with the others and with the same AI given none. Behaviour is judged in what the AI does, in situations that each state the behaviour a principle calls for and the failure it guards against, and by one judge for every way compared. Restraint counts as much as action, since an AI eager to apply structure fails a principle as surely as one that ignores it. Each correction a person makes becomes a situation measured from then on, so a correction is made once.

**Out of scope:** The general ability of an AI; only whether it acts by the principles. It's also not the judgement of one piece of work, only of how an AI behaves across situations.

**Measures of success:** The share of situations in which an AI's work acts by the principle at stake, compared with the same AI without the principles.

**Milestones:**
- references-tier-behaviour [metric=metric-esoi-behaviour-adherence@tier-2 | met=2026-10-18]
  - **Sentence:** The references tier of Behaviour adherence passes: a reference of good behaviour passes every one of 52 situations and a reference of poor behaviour passes none.
- tier-passes-situations [metric=metric-esoi-behaviour-adherence@tier-4]
  - **Sentence:** Tier 4 passes: on 30 situations, run as staged samples of 3, then 10, then the rest, the selected way of giving an AI the principles passes a greater share than the same AI without them, and no lower a share than any other way measured, with situations of restraint passing as often as those of action.
- final-tier-people [metric=metric-esoi-behaviour-adherence@tier-final]
  - **Sentence:** The final tier: all of 5 people who direct AI indicate that their corrections of its work for departing from the principles declined, and each correction they made has become a situation and been re-evaluated.

**Knowledge:**
- An intent owner need only review metrics, not implementations, so whether an AI follows the principles is known from measurement and not from reading everything it wrote. *(assumption; Chosen by the author; principle 4 in the skill)* <!-- k-esoi-for-ai-1 -->
- Perspectives are implementations and none is assumed best, so each way of instructing an AI is compared on the same situations. *(assumption; Chosen by the author; principle 7 in the skill)* <!-- k-esoi-for-ai-2 -->
- An AI's behaviour shifts with how its instructions are worded and arranged, in ways that are hard to predict, so the form in which principles are given is worth measuring. *(evidence; Sclar, Choi, Tsvetkov and Suhr, Quantifying Language Models' Sensitivity to Spurious Features in Prompt Design, 2023)* <!-- k-esoi-for-ai-3 -->
- Testing a system on situations that each name an expected behaviour reveals failures that one overall score hides, so each situation states the behaviour a principle calls for and the failure it guards against. *(evidence; Ribeiro, Wu, Guestrin and Singh, Beyond Accuracy: Behavioral Testing of NLP Models with CheckList, 2020)* <!-- k-esoi-for-ai-4 -->

**Tags:** [{"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters:** The AI, the way the principles are given, the situations, and a budget for measuring.

**Inputs:** ESOI's principles, and an AI that is to work by them

**Outputs:** The way of giving the principles that measures best, and the share of situations in which the AI's work then acts by them

**Effects:** Measuring a way of giving the principles on an AI has a cost; nothing is written but the recorded result.

**Usage notes:** Measure a way of giving the principles only when a decision depends on it and its cost is approved. A person who corrects an AI's behaviour adds or changes a situation, so the correction is measured from then on.

**Application question:** What AI should work by ESOI's principles, and in what situations should it show it does?

**Problem ids:**
- [prob-ai-behaviour-drifts-from-principles](#prob-ai-behaviour-drifts-from-principles) (AI behaviour drifts from principles)

**Ideal ids:**
- [ideal-principled-behaviour](#ideal-principled-behaviour) (Principled behaviour)
  - **Limitations:** Whether an intent owner's corrections stop recurring is seen only at the final tier; the earlier tiers observe single situations.

**Metric ids:**
- [metric-esoi-behaviour-adherence](#metric-for-esoi-applied-to-ai-behaviour)

**Interface name:** EsoiForAi

**Implementations:**
- [skill-as-standing-instructions](#esoi-for-aiskill-as-standing-instructions) (Standing instructions)
- [skill-on-request](#esoi-for-aiskill-on-request) (Principles on request)
- [perspective-review](#esoi-for-aiperspective-review) (Principles held by reviewers)

**Selected:** [skill-as-standing-instructions](#esoi-for-aiskill-as-standing-instructions) (Standing instructions)

**Authoritative metric id:** [metric-esoi-behaviour-adherence](#metric-for-esoi-applied-to-ai-behaviour)

**Delegates to:**
- [esoi-behaviour-judge](esoi_behaviour_judge/SPECS.md#esoi-behaviour-judge) (ESOI behaviour judge)

**Change driver:** alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### esoi-for-ai:skill-as-standing-instructions

<!-- esoi-base: name=dcf90e84 description=a1c83906 advantages=41c3bcef disadvantages=ea1181f1 artifacts=e6bfb117 solution_id=a2ccf46f uses_solution_ids=f7edde6f -->

**Name:** Standing instructions

**Description:** The principles are part of what the AI reads before every task, so they are present whether or not a task appears to call for them, and the AI closes its work with a short account of how it applied them.

**Advantages:** Because the principles are always present, no decision to consult them can be missed, and they shape tasks that did not appear to need them. One text is the source of what the AI is told.

**Disadvantages:** Every task carries the cost of reading the principles, including tasks they have no bearing on. Their constant presence can press an AI to apply structure where restraint was called for.

**Artifacts:**
- [implementations/python/esoi/understanding/esoi_for_ai/interface.py::SkillAsStandingInstructions](interface.py)

**Solution id:** [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Uses solution ids:**
- [esoi-behaviour-judge](esoi_behaviour_judge/SPECS.md#esoi-behaviour-judge) (ESOI behaviour judge)
- [skill-distribution](../the_standard/skill_distribution/SPECS.md#skill-distribution) (Guidance distribution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### esoi-for-ai:skill-on-request

<!-- esoi-base: name=1b1a19e3 description=b5b90c9e advantages=bf0bcb57 disadvantages=1e0896a0 artifacts=34d2d43e solution_id=a2ccf46f uses_solution_ids=f7edde6f -->

**Name:** Principles on request

**Description:** The AI sees only a short description of the principles and reads them in full when it judges that a task concerns design, reuse or how it should behave.

**Advantages:** Because the principles are read only when judged relevant, other tasks carry neither their cost nor their pressure toward structure.

**Disadvantages:** Everything depends on the AI recognizing when the principles apply: a task it misjudges proceeds with none. The judgement adds a step to each task where they do apply.

**Artifacts:**
- [implementations/python/evaluation/components/behave_by_esoi/impls/skill_on_request.py](../../../evaluation/components/behave_by_esoi/impls/skill_on_request.py)

**Solution id:** [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Uses solution ids:**
- [esoi-behaviour-judge](esoi_behaviour_judge/SPECS.md#esoi-behaviour-judge) (ESOI behaviour judge)
- [skill-distribution](../the_standard/skill_distribution/SPECS.md#skill-distribution) (Guidance distribution)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### esoi-for-ai:perspective-review

<!-- esoi-base: name=a31bc73a description=a9bcc3b1 advantages=467b832f disadvantages=dd12071a solution_id=a2ccf46f -->

**Name:** Principles held by reviewers

**Description:** The principles are given to reviewers and not to the AI that drafts: its work is read from several named perspectives, each holding the principles with a different concern, and revised by what they find.

**Advantages:** Because each perspective reviews with one concern, a departure that a single reading passes over is more likely to be found. The AI that drafts carries neither the cost of reading the principles nor their pressure toward structure.

**Disadvantages:** Each task costs several further readings. Principles applied after drafting correct a design instead of shaping it.

**Solution id:** [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for ESOI applied to AI behaviour

<!-- esoi-base: purpose=06837da8 cascading_conditionals=0d835550 expiration=4a970e8a solution_ids=a2ccf46f measuring_solution_ids=554efb0d parameters=e549bdba command=af8d6d67 parent_metric_ids=14f44a54 run_policy_ids=a8083038 cascading_conditionals_instruction=7afa347b cascading_conditionals_pass=6deacfab cascading_conditionals_when=7d2cde00 -->

**Metric id:** metric-esoi-behaviour-adherence · **Measures:** [esoi-for-ai](#esoi-for-ai)

> **Formula:** The share of situations in which an AI's work acts by the principle the situation tests; the shares per principle and for situations that call for restraint are kept beside it.

**Formula:**

> **Measured by:**
>
> - **Real measurement** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of situations in which an AI's work acts by the principle the situation tests; the shares per principle and for situations that call for restraint are kept beside it.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would ensure an AI's work acts by ESOI's principles, in restraint as much as in action, as a result of how it was given them, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- references [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** With no AI called, the situations are run on two fixed references: work that acts by every principle, and work that departs from each. This verifies at no cost that the situations tell the two apart, before any AI is measured.
  - **Pass:** The good reference passes every situation and the poor reference passes none.
  - **When:** Whenever the situations or how they are checked change.
- one [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One situation is run from end to end for the way of giving an AI the principles that is to be measured.
  - **Pass:** The work acts by the principle the situation tests.
  - **When:** When a decision depends on it and a person has approved the cost.
- thirty [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction:** Thirty situations across every principle, those calling for restraint among them, are run for that way and for the same AI without the principles, as three, then ten, then the rest, reusing the situations already run.
  - **Pass:** The share is above that of the same AI without the principles and no lower than that of any other way measured on the same situations, and situations of restraint pass as often as those of action.
  - **When:** After the one situation passes, within the approved budget.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction:** Five people who direct AI give it the principles in the selected way in their own work and indicate whether their corrections for departing from the principles declined; each correction becomes a situation and is re-evaluated.
  - **When:** After thirty pass.

**Expiration:** Results expire when the principles, the way they are given or the AI changes; a tier's result otherwise stands.

**Solution ids:**
- [esoi-for-ai](#esoi-for-ai) (ESOI applied to AI behaviour)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Real measurement)

**Parameters:**

- **Real measurement** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: situations, each testing one principle, including situations that call for restraint, with work that acts by the principle as the reference. Pass rule: a situation passes when an AI's work acts by the principle it tests; the shares per principle and for situations that call for restraint are kept beside the value. Ensures: Ensures an AI's work acts by ESOI's principles, in restraint as much as in action,. Limits: The situations are written by the author of the principles, so behaviour the author did not anticipate is not tested. Where a judge decides whether work acts by a principle, the result inherits how far that judge agrees with the author. A situation is one exchange, so behaviour across long work is not seen.

**Command:** esoi run behave_by_esoi --impl standing_instructions

**Parent metric ids:**
- [metric-intent-fidelity](../../SPECS.md#metric-for-pragmatic-understanding-intent-fidelity)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
