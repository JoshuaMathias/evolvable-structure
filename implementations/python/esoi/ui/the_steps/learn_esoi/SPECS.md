# Specifications of learn_esoi

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-newcomer-misapplies-esoi

<!-- esoi-base: name=2026e89f description=2612ac63 who_has_it=1b787f42 significance=8d1e9c1b impediment=64e4b9a6 constraints=8484e2ff workarounds=e7eea1b1 solution_ids=b98c2d17 ideal_ids=9559d5f8 -->

**Name:** Parts of ESOI misapplied

**Description:** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.

**Who has it:** People and AIs about to apply a part of ESOI they have not yet learned.

**Significance:** A misplaced item is not caught by the structure check, which only sees links, so the error spreads to everything written under it.

**Impediment:** The types resemble each other in everyday words, and each is easy to read as one already known.

**Constraints:** Explain only the topic at hand, at the moment it is needed, and not to someone who already has it, without a person at hand each time.

**Workarounds:** Copying an existing intent's specifications, which transfers its wording and not the understanding.

**Solution ids:**
- [learn-esoi](#learn-esoi) (Learn ESOI)

**Ideal ids:**
- [ideal-newcomer-applies-correctly](#ideal-newcomer-applies-correctly) (Correct first application)

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids.

## Ideals

### ideal-newcomer-applies-correctly

<!-- esoi-base: name=0fb203c7 principle=6afeb456 state_description=b4939ace hints_of_measurement=210e4f14 problem_ids=488d36db solution_ids=b98c2d17 -->

**Name:** Correct first application

**Principle:** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.

**State description:** A newcomer sits down with a small piece of their own work and writes it as an intent. Each item they write is the kind it is called: the problem names what is true today, the ideal names a state, the solution names a way. A reviewer reading it finds nothing to move from one type to another, and the newcomer starts their next intent without rereading the templates.

**Hints of measurement:** The share of first applications of a topic that a reviewer finds correct; the number of items moved from one type to another; the share of people interrupted who already had what the topic needs.

**Problem ids:**
- [prob-newcomer-misapplies-esoi](#prob-newcomer-misapplies-esoi) (Parts of ESOI misapplied)

**Solution ids:**
- [learn-esoi](#learn-esoi) (Learn ESOI)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### learn-esoi

<!-- esoi-base: name=23a2c39b approach=49d1bf16 purpose=e967a867 description=adf38c6a out_of_scope=da56ad2b measures_of_success=1c9012f2 milestones=0118db74 limitations=b8d7f1b6 knowledge=792d24ec inputs=b907aa22 outputs=9a3f835e effects=7eddb207 usage_notes=507f5a36 application_question=f2b90435 problem_ids=488d36db ideal_ids=9559d5f8 metric_ids=27b03c7b implementations=8bebc5ca selected=9446f4cc parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=27b03c7b milestones_sentence=1e3368cc -->

> Chosen now: [Explain Just the Topic From ESOI's Text](#learn-esoiexplain-the-topic) (it is the one selected).

**Name:** Learn ESOI

**Approach:** Take what needs to be learned in this moment and explain just that topic in a short text drawn from ESOI's existing explanation text: what it is, what it is not and what it connects to. Run only when the context-sufficiency judge says the person lacks what the topic needs.

**Purpose:** Give whoever is about to apply a part of ESOI the understanding of just that part.

**Description:** Someone who meets a part of ESOI they have not yet learned mistakes it for one they know, so what they write looks complete and is not. Explaining just that part, at the moment it is needed, from the explanation text ESOI already has, corrects the mistake while it is cheap, and a person who already has what the topic needs is not interrupted. It runs only when the context-sufficiency judge says the person lacks what the topic needs, so its cost is paid where it prevents a mistake and nowhere else.

**Out of scope:** Applying ESOI to a particular intent, and judging whether the person lacks what the topic needs, which the context-sufficiency judge does.

**Measures of success:** The share of explanations after which what the person writes on that topic is correct, with the time and attention it took them. The measure gives equal shares to whether the application of the topic is correct, since that is the purpose, and to the time and attention it took, so a correct result bought with much help scores less.

**Milestones:**
- topic-correct-one [metric=metric-learn-esoi@tier-3]
  - **Sentence:** After one explanation, what the person writes on that topic is judged correct by a reviewer.
- topics-correct-thirty [metric=metric-learn-esoi@tier-4]
  - **Sentence:** Thirty simulated people, of differing background, apply their topics correctly with little help after an explanation.

**Limitations:** One explanation shows whether a topic is understood in the moment, not whether the person will keep applying it under pressure of time, and it is only as good as the explanation text it draws on.

**Knowledge:**
- ESOI is learned a topic at a time, at the moment it is needed, and only when the context-sufficiency judge says the person lacks what the topic needs; it is not done once before the first intent. Its one input, what needs to be learned in this moment (for example the specification type about to be written, the step the person is on or a question asked from an information icon), is supplied at run time, so it takes no parameter. Its output is a short explanation of just that topic, drawn from ESOI's existing explanation text. *(assumption; person:Joshua Mathias, 2026-12-18, in chat, corrected the earlier list (Learning ESOI is its own solution, with the metric that a person then applies ESOI correctly).)* <!-- k-learn-esoi-1 -->
- An intent brings insights on risks, uncertainties and opportunities: risks are addressed by the disadvantages of implementations and metrics, uncertainties by metrics, opportunities by solutions. Read what each type is, what it is not and what it connects to, so problems are not written as tasks and solutions are not written as code. *(assumption; The author's steps (steps.md), step 2.)* <!-- k-learn-esoi-2 -->

**Inputs:** topic (what needs to be learned in this moment, for example the specification type about to be written, the step the person is on, or a question asked from an information icon; it is supplied at run time)

**Outputs:** explanation (a short explanation of just that topic, drawn from ESOI's existing explanation text: what it is, what it is not and what it connects to)

**Effects:** None: it explains and changes no specification.

**Usage notes:** Run it only when the context-sufficiency judge says the person lacks what the topic needs, so a person who already has it is not interrupted. It can run again for any later topic, such as the type about to be written or a question asked from an information icon.

**Application question:** What needs to be learned in this moment?

**Problem ids:**
- [prob-newcomer-misapplies-esoi](#prob-newcomer-misapplies-esoi) (Parts of ESOI misapplied)

**Ideal ids:**
- [ideal-newcomer-applies-correctly](#ideal-newcomer-applies-correctly) (Correct first application)

**Metric ids:**
- [metric-learn-esoi](#metric-for-learn-esoi)

**Implementations:**
- [explain-the-topic](#learn-esoiexplain-the-topic) (Explain Just the Topic From ESOI's Text)
- [show-all-templates](#learn-esoishow-all-templates) (Show Every Template Up Front)

**Selected:** [explain-the-topic](#learn-esoiexplain-the-topic) (Explain Just the Topic From ESOI's Text)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-learn-esoi](#metric-for-learn-esoi)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Interface name, Governs metric ids.

## Implementations

### learn-esoi:explain-the-topic

<!-- esoi-base: name=52dbb207 description=592d8f25 advantages=75e3f9f3 disadvantages=36a67751 artifacts=d6a483e1 solution_id=b98c2d17 -->

**Name:** Explain Just the Topic From ESOI's Text

**Description:** The topic is matched to the passages of ESOI's explanation text and templates that bear on it, and those are condensed into a short explanation of what the topic is, what it is not and what it connects to. It is shown only when the context-sufficiency judge says the person lacks what the topic needs.

**Advantages:** Because only the topic at hand is explained, the person reads little and meets each boundary when it matters. Because it draws on existing text, nothing new has to be kept in step with the author's words.

**Disadvantages:** It is only as clear as the text it draws on, and a topic the judge wrongly takes as known is not explained.

**Artifacts:**
- Applied by hand or by an AI from the explanation text in docs/explanation/ and the templates, as the section of the skill's steps named Learn ESOI says

**Solution id:** [learn-esoi](#learn-esoi) (Learn ESOI)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### learn-esoi:show-all-templates

<!-- esoi-base: name=fcb51ed7 description=8171a3bb advantages=b4bb2830 disadvantages=b681c08b solution_id=b98c2d17 baseline=bf47169d -->

**Name:** Show Every Template Up Front

**Description:** Every specification template and principle is given to the person to read before they begin, whatever topic they are about to apply and whatever they already know.

**Advantages:** It needs no judgement of what a person lacks and no matching of topics.

**Disadvantages:** A person reads what they already know and still meets a topic they skim past, so a mistake shows only when it has spread.

**Solution id:** [learn-esoi](#learn-esoi) (Learn ESOI)

**Baseline:** 2026-12-18: the baseline of giving every template up front, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Learn ESOI

<!-- esoi-base: cascading_conditionals=5668b197 formula=f35fe777 solution_ids=b98c2d17 measuring_solution_ids=d1e246bc run_policy_ids=a8083038 cascading_conditionals_instruction=d40c6b8e cascading_conditionals_pass=662ce08c cascading_conditionals_when=d8753f90 -->

**Metric id:** metric-learn-esoi · **Measures:** [learn-esoi](#learn-esoi)

**Formula:** [(measure-success-share, 0.5), (measure-adoption-effort, 0.5)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
> - **Measure application effort** ([measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort)): Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely a person who read its explanation would then apply that topic correctly.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-topic [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One person is given the explanation of one topic and writes what applies it, which a reviewer judges.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-topics [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty simulated people, of differing background and topics, do the same and a reviewer judges each application.
  - **Pass:** Every case passes.
  - **When:** After the one-topic stage passes.

**Solution ids:**
- [learn-esoi](#learn-esoi) (Learn ESOI)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)
- [measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort) (Measure application effort)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
