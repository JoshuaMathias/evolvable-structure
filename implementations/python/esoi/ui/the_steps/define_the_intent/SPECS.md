# Specifications of define_the_intent

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI User Interface](../../SPECS.md#ui)

## Problems

### prob-intent-unstated

<!-- esoi-base: name=db849973 description=d75c752f who_has_it=cd657e96 significance=de2ecd4f impediment=cc2375c8 constraints=a0d50655 workarounds=73e20b46 solution_ids=f55184a4 ideal_ids=2de8f34e -->

**Name:** Intent left unstated

**Description:** Work begins without a stated intent, so those carrying it out cannot tell which problems matter, what better would be, or when to stop.

**Who has it:** Owners starting work, and the AIs and people carrying it out.

**Significance:** Later specifications have no stated purpose to be judged against, so what is built tends to answer the loudest request and not the purpose.

**Impediment:** The purpose feels obvious to its owner, and the people it serves are rarely written down.

**Constraints:** The owner confirms it, since only the owner knows what the work is for; and it costs the owner little time and attention.

**Workarounds:** A one-line project name and a verbal brief.

**Solution ids:**
- [define-intent](#define-intent) (Define the intent)

**Ideal ids:**
- [ideal-stated-intent](#ideal-stated-intent) (Stated intent)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent problem ids, Parent ideal ids.

## Ideals

### ideal-stated-intent

<!-- esoi-base: name=ff4bbff0 principle=a39acbd7 state_description=1786e895 hints_of_measurement=7cb3608b problem_ids=f03524ae solution_ids=f55184a4 -->

**Name:** Stated intent

**Principle:** Work begins from a stated intent, so that every later choice is accountable to what the work is for.

**State description:** I open the work's first page and read its name, the world it is meant to bring about, whom it serves and the next date that matters. I would not change a word, and a person who has never met me could say what to do first. Anything proposed afterward is held against that page.

**Hints of measurement:** Whether the owner confirms the draft with at most wording changes; whether someone new can say what the work is for after reading it.

**Problem ids:**
- [prob-intent-unstated](#prob-intent-unstated) (Intent left unstated)

**Solution ids:**
- [define-intent](#define-intent) (Define the intent)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Solutions

### define-intent

<!-- esoi-base: name=3ebda020 approach=a23c0ebe purpose=75c41869 description=b39e72ca out_of_scope=bf310aa1 measures_of_success=4c127133 milestones=b5d018b8 limitations=8958c925 knowledge=5896dce3 parameters=57c0748c inputs=ebfdd014 outputs=bd44d81c effects=79c0eed9 usage_notes=520bfaec application_question=84738910 problem_ids=f03524ae ideal_ids=2de8f34e metric_ids=03022591 implementations=91132d71 selected=17a8786c parent_problem_ids=ec698463 parent_ideal_ids=c97a8476 authoritative_metric_id=03022591 milestones_sentence=9f396194 -->

> Chosen now: [Draft from the Owner's Words, with Questions](#define-intentdraft-and-ask) (it is the one selected).

**Name:** Define the intent

**Approach:** Draft the intent's name, its present-tense vision, who it serves and its next milestone from the owner's own words, and ask the owner to confirm each before anything below is written.

**Purpose:** Give the work one stated top intent so that everything below it can be judged by what it is for.

**Description:** An owner who is asked for a purpose from a blank page often has none ready, and an owner who is not asked has none stated. Drafting the intent's name, present-tense vision, who it serves and next milestone from the owner's own words gives the owner something to confirm or change, so the intent stays theirs and costs them little. Stating it first makes every later problem, ideal and solution accountable to what the work is for, and its timeframe decides how much structure pays for itself.

**Out of scope:** Anything written below the intent, and sizes, dates and budgets beyond its next milestone, which follow or have a default.

**Measures of success:** Whether the intent's name, vision, who it serves and timeframe each answer their field's question, and the share of drafts the owner confirms with at most a change of wording. The measure of a defined intent gives equal shares to how well its fields meet their definitions and to the share of drafts the owner confirms with at most a change of wording, because a well-formed draft the owner does not recognize is not the owner's intent.

**Milestones:**
- owner-confirms-one [metric=metric-define-intent@tier-3]
  - **Sentence:** One drafted intent is confirmed by its owner with at most wording changes.
- owners-confirm-thirty [metric=metric-define-intent@tier-4]
  - **Sentence:** Thirty drafted intents meet their definitions and their owners confirm them.

**Limitations:** An owner who has not yet decided what the work is for cannot confirm a draft, and a draft that is confirmed hastily is not proof that it is right.

**Knowledge:**
- Defining the intent is a step for the owner: an AI drafts it and asks, and does not settle it alone. *(assumption; The author's steps, in which the purpose step is marked human: a conscious intent has to be stated or confirmed.)* <!-- k-define-intent-1 -->
- Per intent the order is: define the intent (draft and ask), write the problems, write the ideals (draft and ask). *(assumption; Joshua Mathias, 2026-12-18, in chat, confirmed the list of solutions for applying ESOI.)* <!-- k-define-intent-2 -->
- Before creating a new intent, check whether this project is already in the local ESOI index. *(assumption; The author's steps (steps.md), step 1.)* <!-- k-define-intent-3 -->
- Ask at the level of the intent first: what belongs in the work and why, before parameters such as sizes, dates or budgets, which follow or have a default. Offer inventive restructurings as options, not only cuts. *(assumption; The author's steps (steps.md), preface.)* <!-- k-define-intent-4 -->
- For each kind of person (or system) the work is for: why they would use it, what makes them different, how serving them changes the way the work is done, and what may make it hard for them to use. *(assumption; The author's steps (steps.md), step 4.)* <!-- k-define-intent-5 -->
- Before writing any separate specification, list the problems, ideals, possible solutions and possible implementations together, plus a probably-won't-be-done list that keeps scoped-out ideas visible and movable. *(assumption; The author's steps (steps.md), step 3 (the brainstorm, held with the draft of the intent).)* <!-- k-define-intent-6 -->

**Parameters:** work_size (the size of the work, which sets how much each field says; a sentence each for a small change)

**Inputs:** owner_words (what the owner has said about the work, verbatim), esoi_index (the local ESOI index, searched before a new intent is created)

**Outputs:** intent (the intent's name and its present-tense vision statement), served (for each kind of person or system served: why they would use it, what makes them different, how serving them changes the work and what may make it hard for them), timeframe (the next milestone and its date), index_match (an intent in the index that already covers the work, if there is one)

**Effects:** Asks the owner to confirm the name, vision, who it serves and timeframe, shown together, at the level of the intent before any size, date or budget.

**Usage notes:** Draft first and ask second, and offer inventive restructurings of the work as options and not only cuts. Ask of the work each time: what is it for, and who is it for?

**Application question:** How big is what you're setting out to do?

**Problem ids:**
- [prob-intent-unstated](#prob-intent-unstated) (Intent left unstated)

**Ideal ids:**
- [ideal-stated-intent](#ideal-stated-intent) (Stated intent)

**Metric ids:**
- [metric-define-intent](#metric-for-define-the-intent)

**Implementations:**
- [draft-and-ask](#define-intentdraft-and-ask) (Draft from the Owner's Words, with Questions)
- [do-nothing](#define-intentdo-nothing) (Unstated Intent)

**Selected:** [draft-and-ask](#define-intentdraft-and-ask) (Draft from the Owner's Words, with Questions)

**Parent problem ids:**
- [prob-no-order-to-follow](../SPECS.md#prob-no-order-to-follow) (No order to follow)

**Parent ideal ids:**
- [ideal-followable-process](../SPECS.md#ideal-followable-process) (Evident next step)

**Authoritative metric id:** [metric-define-intent](#metric-for-define-the-intent)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Tags:** text` to fill one): Tags, Specializes, Interface name, Governs metric ids.

## Implementations

### define-intent:draft-and-ask

<!-- esoi-base: name=b24ae8c0 description=9e90a5f3 advantages=887fb6aa disadvantages=64d68538 artifacts=94b9388f solution_id=f55184a4 uses_solution_ids=5048992d -->

**Name:** Draft from the Owner's Words, with Questions

**Description:** Each field is drafted from the owner's words, together with everything else those words answer, and the index is checked for an existing intent. The owner sees all of it at once, with the words each part came from, and confirms or changes it in one reply. Saying what is on their mind and confirming have a required operator, the intent's owner (human); the drafting can be worked out by anyone. Without anyone to read their words, a person is asked one field at a time.

**Advantages:** Because a draft is there, the owner reacts to a draft and does not face a blank page. Because the owner confirms each field, the intent stays the owner's.

**Disadvantages:** The owner's answers decide the quality, and a draft can anchor an owner who would have said something better from a blank page.

**Artifacts [human]:**
- Applied from the section of the skill's steps named Define the intent
- `esoi answer` takes and shows it all at once

**Solution id:** [define-intent](#define-intent) (Define the intent)

**Uses solution ids:**
- [evolve-way-of-working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) (Evolve a way of working)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

## Baselines

### define-intent:do-nothing

<!-- esoi-base: name=3a5d01df description=d7c33971 advantages=d4ea7ead disadvantages=661045d9 solution_id=f55184a4 baseline=3d1fc46a -->

**Name:** Unstated Intent

**Description:** Begin work and let the intent emerge from what is built.

**Advantages:** It costs nothing before the first piece of work.

**Disadvantages:** Later specifications have nothing to be accountable to.

**Solution id:** [define-intent](#define-intent) (Define the intent)

**Baseline:** 2026-12-18: the baseline of no stated intent, kept to measure against.

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Define the intent

<!-- esoi-base: cascading_conditionals=7f6ef259 formula=321dba7e solution_ids=f55184a4 measuring_solution_ids=7a0f7973 run_policy_ids=a8083038 cascading_conditionals_instruction=4a9f78e8 cascading_conditionals_pass=fc8ffed5 cascading_conditionals_when=6d87945d parameters=ac7079be -->

**Metric id:** metric-define-intent · **Measures:** [define-intent](#define-intent)

**Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]

> **Measured by:**
>
> - **Rate a field against its definition** ([measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating)): Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
> - **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely it would produce an intent whose fields each meet their definition and which the owner would confirm.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** The specifications written pass the structure check and every field of the template is filled; this costs no model call.
  - **Pass:** The structure check reports no problem in the specifications written.
  - **When:** After the idea stage passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One intent is drafted from an owner's words and the owner is asked.
  - **Pass:** Every case passes.
  - **When:** After the form stage passes.
- thirty-intents [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty intents are drafted from owners' words, and each owner's confirmation is recorded.
  - **Pass:** Every case passes.
  - **When:** After the one-intent stage passes.

**Solution ids:**
- [define-intent](#define-intent) (Define the intent)

**Measuring solution ids:**
- [measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating) (Rate a field against its definition)
- [measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Rate a field against its definition** ([measure-field-rating](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating))
  - **Question:** How good does something written have to be before you'd leave it as it is?
  - **Answer:** Sufficient line: Sound on the scale specification-quality, for each field an intent has. Holder: ai or human.
- **Measure the share of tries that turned out right** ([measure-success-share](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the owner confirms the intent as what they meant. Perspective: the intent owner. Holder: human.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations, Expiration, Command, Parent metric ids.
