# Specifications of specify_from_code

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../../SPECS.md#structure)

## Problems

### prob-specs-copy-the-code

<!-- esoi-base: name=e00a82c0 description=3818dc3c who_has_it=69d081c6 significance=de06e1f5 impediment=564e422a constraints=e18af17c workarounds=14cf0269 solution_ids=65af4ab9 ideal_ids=1ebe22d6 parent_problem_ids=887459ad -->

**Name:** Specification restates what is built

**Description:** A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.

**Who has it:** Those who add or change an implementation, and those who trust the specification to describe what is built.

**Significance:** On one extreme, every change is made twice, and the upkeep is skipped under pressure; on the other extreme, a specification that disagrees with what is built is believed, which misleads more than a missing one.

**Impediment:** Most of a specification is meaning only its intent owner can give, so it cannot simply be generated from what is built, and what can be derived sits in the same place as what cannot.

**Constraints:** State each fact once, where it is first true. Derive into the specification only what is already stated by what is built. Preserve every word a person or their delegate wrote.

**Workarounds:** Writing both by hand, a comparison that reports where they differ for a person to resolve, and generated documentation kept apart from the specification.

**Solution ids:**
- [specify-from-code](#specify-from-code) (Derive facts from what is built)

**Ideal ids:**
- [ideal-single-statement](#ideal-single-statement) (Consistent facts)

**Parent problem ids:**
- [prob-structure-costs-more-than-it-returns](../../structure_budget/SPECS.md#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-single-statement

<!-- esoi-base: name=e40d8ccb principle=c687daf4 state_description=5330105b hints_of_measurement=f261e966 problem_ids=ac6f39ab solution_ids=65af4ab9 parent_ideal_ids=6170bc12 -->

**Name:** Consistent facts

**Principle:** A fact has one place where it is first true, and every other statement of it is either derived from that place or a chance to disagree with it. Attention spent restating what is already stated is taken from what only a person can say.

**State description:** I am the registrar of a small town. When a child is born, the midwife writes the name once, in her own book at the bedside. By the time I open my ledger the next morning the name is already there, under the right family, spelled as she spelled it, and I have copied nothing. The lines beneath it are empty and waiting for what only I can add: the blessing the parents asked me to record. I write that, and nothing else. Years later someone asks whether my ledger and the midwife's book agree, and I notice the question has never come up.

**Hints of measurement:** The share of facts that are written by hand in more than one place declines toward none, and so do disagreements between a specification and what it describes, while the share of a writer's effort that goes to what only they can say rises.

**Problem ids:**
- [prob-specs-copy-the-code](#prob-specs-copy-the-code) (Specification restates what is built)

**Solution ids:**
- [specify-from-code](#specify-from-code) (Derive facts from what is built)

**Parent ideal ids:**
- [ideal-declared-once](../../../SPECS.md#ideal-declared-once) (Leveraged structure)

## Solutions

### specify-from-code

<!-- esoi-base: name=51d73482 approach=1b03bc89 purpose=0f3f68eb description=0c3824fb out_of_scope=26c0704b measures_of_success=d1072819 milestones=78bfe03f knowledge=abab9b78 parameters=dc535070 inputs=ccbae17e outputs=669d2602 effects=8f3d29bc usage_notes=02db12f0 application_question=4cf832af problem_ids=ac6f39ab ideal_ids=1ebe22d6 metric_ids=c6ddc9be interface_name=edfe7fa0 implementations=a9bdd71a selected=a9bdd71a authoritative_metric_id=c6ddc9be milestones_sentence=036c60cf -->

> Chosen now: [Declarations Derived into Specifications](#specify-from-codedeclarations-and-sync) (it is the one selected and it leads the metric, 14 of 14 cases).

**Name:** Derive facts from what is built

**Approach:** Derive into each specification the facts that what is built already states of itself, and leave every written word untouched.

**Purpose:** Spare those who specify an intent from restating what is already stated by what is built.

**Description:** Some of what a specification says is already stated by what is built: that a solution exists, which implementations it has and where each one is. Those facts are stated once, where they are first true, and derived into the specification from there, so the two cannot disagree and a new implementation is specified by the act of declaring it. Everything else in a specification is meaning that only the intent owner or their delegate can give, and it is left exactly as they wrote it. The effort of specification is thereby spent only where it carries intent.

**Out of scope:** The meaning of a specification: its problems, ideals, purposes and metrics are written, never derived. It's also not running or changing what it reads.

**Measures of success:** The share of facts stated by what is built that are present and true in its specification without anyone restating them, with no written word changed.

**Milestones:**
- tier-declaration-agreement [metric=metric-declaration-sync@tier-2 | met=2026-10-26]
  - **Sentence:** Tier 2 of Declaration agreement passes: every way foreseen in which what is built states a fact is read rightly, what is missing is written with only what is stated, a second pass writes nothing, and no written word is changed.
- tier-passes-intent [metric=metric-declaration-sync@tier-3]
  - **Sentence:** Tier 3 passes: in 1 intent under active change, the next implementation added is present and true in its specification, with less effort than keeping the same facts by hand.
- tier-passes-same [metric=metric-declaration-sync@tier-4]
  - **Sentence:** Tier 4 passes: the same holds for all of 30 changes across 3 or more diverse intents.
- final-tier-humans [metric=metric-declaration-sync@tier-final]
  - **Sentence:** The final tier: all of 5 humans who add implementations to intents of their own indicate that they no longer restate what is built, and any restating still required has been addressed and re-evaluated on the same person if available.

**Knowledge:**
- Every piece of knowledge has one authoritative statement, and whatever repeats it is derived from that statement. *(theory; Don't Repeat Yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-specify-from-code-1 -->
- A description kept in the same source as what it describes stays in step with it, where a description kept apart does not. *(perspective; Knuth, Literate Programming, 1984)* <!-- k-specify-from-code-2 -->
- Where a scalable source of truth could be used, it is used, so that the same thing is not kept in two places. *(assumption; Chosen by the author; principles 9 and 11 in the skill)* <!-- k-specify-from-code-3 -->

**Parameters:** specification_location (Where the intent's specifications are written)

**Inputs:** built_work (What is built), specifications (The intent's specifications)

**Outputs:** unspecified_facts (The facts stated by what is built and not yet specified), written_specifications (The specifications written from them)

**Effects:** writes_missing (Writes specifications that were missing), keeps_existing_text (Never changes a field that has text)

**Usage notes:** Derive after each change to what is built, and write by hand only what cannot be derived.

**Application question:** Where are your intent's specifications written, and what have you built that they should describe?

**Problem ids:**
- [prob-specs-copy-the-code](#prob-specs-copy-the-code) (Specification restates what is built)

**Ideal ids:**
- [ideal-single-statement](#ideal-single-statement) (Consistent facts)

**Metric ids:**
- [metric-declaration-sync](#metric-for-derive-facts-from-what-is-built)

**Interface name:** SpecifyingFromCode

**Implementations:**
- [declarations-and-sync](#specify-from-codedeclarations-and-sync) (Declarations Derived into Specifications)

**Selected:** [declarations-and-sync](#specify-from-codedeclarations-and-sync) (Declarations Derived into Specifications)

**Authoritative metric id:** [metric-declaration-sync](#metric-for-derive-facts-from-what-is-built)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### specify-from-code:declarations-and-sync

<!-- esoi-base: name=6f1ea2ca description=007ef460 advantages=3dbcad72 disadvantages=991d2bec artifacts=255ee563 solution_id=65af4ab9 uses_solution_ids=06474cab -->

**Name:** Declarations Derived into Specifications

**Description:** What is built declares, in the place where it is defined, which solution it belongs to and which implementation it is. The declarations are read as text, without running what is built; whatever is declared and not yet specified is reported, and one command writes the missing specifications with only what the declarations state. A new solution can be begun with its declarations already in place: one command writes its specification, the skeleton of its code and a place for its evaluation. A function or class that is no solution needs nothing written at all: the first sentence of its docstring is its one-line specification, the rest is read from the code, and a list names the few parts where more is worth most.

**Advantages:** Because a declaration sits where the implementation is defined, adding an implementation and specifying it are one act, and an unspecified implementation cannot go unnoticed. Because declarations are read as text, nothing is run in order to learn what exists.

**Disadvantages:** It reads one programming language, and only the declarations it knows by name, so what is built otherwise is specified by hand. What is built must carry the library's declarations.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/specify_from_code/interface.py::DeclarationsAndSync](interface.py) | the entry that reports what is declared and not yet specified
- $ esoi specs sync | writes the specifications that declarations lack
- $ esoi new solution | begins a solution with its specification, code and evaluation together
- The how-to page declare-a-solutions-interface | how what is built declares itself
- $ esoi run specify_from_code --impl live_declarations | measures this implementation on its solution's metric
- [implementations/python/esoi/structure/intent_registry/specify_from_code/parts.py](parts.py) | the specification of every function and class
- $ esoi parts [FILE|SOLUTION|NAME] | what each part is for, and where more work is worth most

**Solution id:** [specify-from-code](#specify-from-code) (Derive facts from what is built)

**Uses solution ids:**
- [evolve-python-code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Derive facts from what is built

<!-- esoi-base: purpose=6fbd8250 cascading_conditionals=01faa2d0 formula=0099c5fa expiration=18a4e226 solution_ids=65af4ab9 measuring_solution_ids=554efb0d parameters=0713ebbc command=433227f9 parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=4ad3b2e7 cascading_conditionals_pass=3ecdf54c cascading_conditionals_when=ff887d70 -->

**Metric id:** metric-declaration-sync · **Measures:** [specify-from-code](#specify-from-code)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of facts stated by what is built that are present and true in its specification, over all intents evaluated; a fact a person had to write, or a written word that was changed, counts as a failure.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would keep what is built and its specification from ever disagreeing on a fact that what is built already states, with no written word lost, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost in which sample sources stating solutions and implementations in each foreseen way are read, the missing specifications are written from them, and the writing is run a second time over text a person wrote.
  - **Pass:** Every fact is read rightly, only what is stated is written, the second pass writes nothing, and written text is untouched.
  - **When:** After the idea tier passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction:** One intent under active change is followed through its next change that adds an implementation, with the implementation and with the best available baseline, the same facts kept by hand.
  - **Pass:** The specification agrees with what is built, with less effort than the baseline.
  - **When:** After the cases tier passes.
- thirty-changes [sample=sample:30 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction:** Thirty changes that add or move implementations, across three or more diverse intents, are followed in the same way, stopping at the first failure.
  - **Pass:** All agree, each with less effort than the baseline.
  - **When:** After one intent passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction:** Five people who add implementations to intents of their own indicate whether they still restate what is built; any restating still required is addressed and re-evaluated with the same person where available.
  - **When:** After thirty changes pass.

**Expiration:** Results expire when the way what is built declares itself changes; a tier's result otherwise stands.

**Solution ids:**
- [specify-from-code](#specify-from-code) (Derive facts from what is built)

**Measuring solution ids:**
- [measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: facts stated by what is built, each with the specification before and after the facts are carried over. Pass rule: a fact passes when it is present and true in the specification without a person writing it; a fact a person had to write, or a written word that was changed, fails. Ensures: Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed. Limits: It sees only what is declared in a way it can read, so a fact stated otherwise is not seen. It cannot tell whether a declaration is itself true of what is built. The meaning a person must still write is outside it.

**Command:** esoi run specify_from_code --impl live_declarations

**Parent metric ids:**
- [metric-evolvability](../../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
