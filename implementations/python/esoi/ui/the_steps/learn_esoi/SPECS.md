# Specifications of learn_esoi

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-newcomer-misapplies-esoi

<!-- esoi-base: name=2026e89f description=2612ac63 who_has_it=1b787f42 significance=8d1e9c1b impediment=64e4b9a6 constraints=8484e2ff workarounds=e7eea1b1 solution_ids=b9ca051b ideal_ids=9559d5f8 -->

**Name:** Parts of ESOI misapplied

**Description:** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.

**Who has it:** People and AIs about to apply a part of ESOI they have not yet learned.

**Significance:** A misplaced item is not caught by the structure check, which only sees links, so the error spreads to everything written under it.

**Impediment:** The types resemble each other in everyday words, and each is easy to read as one already known.

**Constraints:** Explain only the topic at hand, at the moment it is needed, and not to someone who already has it, without a person at hand each time.

**Workarounds:** Copying an existing intent's specifications, which transfers its wording and not the understanding.

**Solution ids:**
- [learn-esoi](#learn-esoi) (Learn ESOI)
- [judge-context-sufficiency](#judge-context-sufficiency) (Judge context sufficiency)

**Ideal ids:**
- [ideal-newcomer-applies-correctly](#ideal-newcomer-applies-correctly) (Correct first application)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Ideals

### ideal-newcomer-applies-correctly

<!-- esoi-base: name=0fb203c7 principle=6afeb456 state_description=b4939ace hints_of_measurement=210e4f14 problem_ids=488d36db solution_ids=b9ca051b -->

**Name:** Correct first application

**Principle:** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.

**State description:** A newcomer sits down with a small piece of their own work and writes it as an intent. Each item they write is the kind it is called: the problem names what is true today, the ideal names a state, the solution names a way. A reviewer reading it finds nothing to move from one type to another, and the newcomer starts their next intent without rereading the templates.

**Hints of measurement:** The share of first applications of a topic that a reviewer finds correct; the number of items moved from one type to another; the share of people interrupted who already had what the topic needs.

**Problem ids:**
- [prob-newcomer-misapplies-esoi](#prob-newcomer-misapplies-esoi) (Parts of ESOI misapplied)

**Solution ids:**
- [learn-esoi](#learn-esoi) (Learn ESOI)
- [judge-context-sufficiency](#judge-context-sufficiency) (Judge context sufficiency)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### learn-esoi

<!-- esoi-base: name=23a2c39b approach=49d1bf16 purpose=e967a867 description=adf38c6a out_of_scope=da56ad2b measures_of_success=1c9012f2 milestones=0118db74 limitations=b8d7f1b6 knowledge=792d24ec inputs=b907aa22 outputs=9a3f835e effects=7eddb207 usage_notes=cf872e1c problem_ids=488d36db ideal_ids=9559d5f8 metric_ids=27b03c7b implementations=8bebc5ca selected=9446f4cc parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=27b03c7b milestones_sentence=1e3368cc -->

> Chosen now: [The Topic's Part of ESOI's Text](#learn-esoiexplain-the-topic) (it is the one selected).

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

**Usage notes:** Run it only when the context-sufficiency judge says the person lacks what the topic needs, so a person who already has it is not interrupted. It can run again for any later topic, such as the type about to be written or a question asked from an information icon. What it answers each time: what needs to be learned in this moment?

**Problem ids:**
- [prob-newcomer-misapplies-esoi](#prob-newcomer-misapplies-esoi) (Parts of ESOI misapplied)

**Ideal ids:**
- [ideal-newcomer-applies-correctly](#ideal-newcomer-applies-correctly) (Correct first application)

**Metric ids:**
- [metric-learn-esoi](#metric-for-learn-esoi)

**Implementations:**
- [explain-the-topic](#learn-esoiexplain-the-topic) (The Topic's Part of ESOI's Text)
- [show-all-templates](#learn-esoishow-all-templates) (Every Template Up Front)

**Selected:** [explain-the-topic](#learn-esoiexplain-the-topic) (The Topic's Part of ESOI's Text)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-learn-esoi](#metric-for-learn-esoi)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Parameters, Application question, Specializes, Interface name, Governs metric ids.

### judge-context-sufficiency

<!-- esoi-base: name=2cb09dc8 approach=b90c2acd purpose=7a235795 description=11bab4b6 out_of_scope=475c10e9 measures_of_success=8726cb35 milestones=629884ab parameters=903ea500 inputs=8465384d outputs=ceefe8e5 effects=5664dc8c usage_notes=d28d8426 problem_ids=488d36db ideal_ids=9559d5f8 metric_ids=6bcad297 implementations=ce61683a authoritative_metric_id=6bcad297 milestones_sentence=52f2b238 -->

> Chosen now: [Remembered First Answer](#judge-context-sufficiencyask-then-remember) (it is the one selected).

**Name:** Judge context sufficiency

**Approach:** Ask the caller's judge, a model, whether the person lacks what the topic needs, and where there is none ask the person one question with exact commands; remember what they say they know.

**Purpose:** Say whether a person lacks what a topic needs, so ESOI explains only then.

**Description:** Learn ESOI should run only when the person lacks what the moment needs, and ESOI cannot tell that from words. The judge is a model the caller supplies (named by ESOI_JUDGE, refused if paid and not approved); without it the person is asked one question with the commands to be shown the explanation or to record that they know it, and a person who said they know a topic is not asked again.

**Out of scope:** Explaining the topic (Learn ESOI) and reading the person's words.

**Measures of success:** The share of explanations the person says they needed, and the share of skipped explanations after which what they write is right.

**Milestones:**
- ask-the-person
  - **Sentence:** Ask the person.
- judge-arm
  - **Sentence:** Judge arm.

**Parameters:** None.

**Inputs:**
- person
- topic

**Outputs:**
- lacks (whether the person lacks what the topic needs)
- asked (the one question, with its commands)

**Effects:** Writes the topics a person says they know into their interaction record.

**Usage notes:** A way to ask the person: do you already know what this topic is?

**Problem ids:**
- [prob-newcomer-misapplies-esoi](#prob-newcomer-misapplies-esoi) (Parts of ESOI misapplied)

**Ideal ids:**
- [ideal-newcomer-applies-correctly](#ideal-newcomer-applies-correctly) (Correct first application)

**Metric ids:**
- [metric-judge-context-sufficiency](#metric-for-judge-context-sufficiency)

**Implementations:**
- [ask-then-remember](#judge-context-sufficiencyask-then-remember) (Remembered First Answer)

**Authoritative metric id:** [metric-judge-context-sufficiency](#metric-for-judge-context-sufficiency)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### learn-esoi:explain-the-topic

<!-- esoi-base: name=4c7ad57c description=592d8f25 advantages=75e3f9f3 disadvantages=36a67751 artifacts=d6a483e1 solution_id=b98c2d17 uses_solution_ids=5048992d -->

**Name:** The Topic's Part of ESOI's Text

**Description:** The topic is matched to the passages of ESOI's explanation text and templates that bear on it, and those are condensed into a short explanation of what the topic is, what it is not and what it connects to. It is shown only when the context-sufficiency judge says the person lacks what the topic needs.

**Advantages:** Because only the topic at hand is explained, the person reads little and meets each boundary when it matters. Because it draws on existing text, nothing new has to be kept in step with the author's words.

**Disadvantages:** It is only as clear as the text it draws on, and a topic the judge wrongly takes as known is not explained.

**Artifacts:**
- Applied by hand or by an AI from the explanation text in docs/explanation/ and the templates, as the section of the skill's steps named Learn ESOI says

**Solution id:** [learn-esoi](#learn-esoi) (Learn ESOI)

**Uses solution ids:**
- [evolve-way-of-working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### judge-context-sufficiency:ask-then-remember

<!-- esoi-base: name=440ea664 description=1680b81c advantages=893305c3 disadvantages=9280d6ae artifacts=d7f43684 solution_id=4cdcafbd uses_solution_ids=b4c2e16c -->

**Name:** Remembered First Answer

**Description:** `esoi learn TOPIC --person KEY` asks the one question, `--known --apply` records the answer in the person's record, and ESOI_JUDGE (paid unless the caller approves it) replaces the question.

**Advantages:** It never explains to someone who has said they know, and needs no model to run.

**Disadvantages:** Without a judge it relies on the person's own account of what they know, which may be wrong.

**Artifacts:**
- [implementations/python/esoi/ui/the_steps/learn_esoi/learn.py](learn.py)

**Solution id:** [judge-context-sufficiency](#judge-context-sufficiency) (Judge context sufficiency)

**Uses solution ids:**
- [evolve-code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### learn-esoi:show-all-templates

<!-- esoi-base: name=db5456ee description=8171a3bb advantages=b4bb2830 disadvantages=b681c08b solution_id=b98c2d17 baseline=bf47169d -->

**Name:** Every Template Up Front

**Description:** Every specification template and principle is given to the person to read before they begin, whatever topic they are about to apply and whatever they already know.

**Advantages:** It needs no judgement of what a person lacks and no matching of topics.

**Disadvantages:** A person reads what they already know and still meets a topic they skim past, so a mistake shows only when it has spread.

**Solution id:** [learn-esoi](#learn-esoi) (Learn ESOI)

**Baseline:** 2026-12-18: the baseline of giving every template up front, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Learn ESOI

<!-- esoi-base: cascading_conditionals=5668b197 formula=f35fe777 solution_ids=b98c2d17 measuring_solution_ids=d1e246bc run_policy_ids=a8083038 cascading_conditionals_instruction=d40c6b8e cascading_conditionals_pass=662ce08c cascading_conditionals_when=d8753f90 parameters=d9d64852 -->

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

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: after the explanation the person applies the topic correctly to work of their own. Perspective: the person learning.
- **Measure application effort** ([measure-adoption-effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort))
  - **Question:** What would you try it on first, and what might you change about that later?
  - **Answer:** Followed intent: the topic explained, applied to work of their own. Later change: the same topic applied a second time. Baseline: reading the page of the topic without the explanation.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.

### Metric for Judge context sufficiency

<!-- esoi-base: purpose=72aa078a cascading_conditionals=4c72a453 formula=740fdc59 expiration=fd3abcb9 solution_ids=4cdcafbd measuring_solution_ids=f9028ead cascading_conditionals_instruction=e3d00057 parameters=7db2bb19 -->

**Metric id:** metric-judge-context-sufficiency · **Measures:** [judge-context-sufficiency](#judge-context-sufficiency)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of explanations after which what the person writes on the topic is right, over those the judge or the person said were needed.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would do what its purpose says.
- round-trip [sample=sample:1 | real=no | gate=all-pass | tier=3]
  - **Instruction:** One case is run from a dry run through its write and back, in a fresh project.
- thirty [sample=sample:30 | real=no | tier=4]
  - **Instruction:** Thirty cases are run the same way.

**Expiration:** Results expire when the command's behaviour changes; a tier's result otherwise stands.

**Solution ids:**
- [judge-context-sufficiency](#judge-context-sufficiency) (Judge context sufficiency)

**Measuring solution ids:**
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: after an explanation that was needed, what the person writes on the topic is right. Perspective: the person learning.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
