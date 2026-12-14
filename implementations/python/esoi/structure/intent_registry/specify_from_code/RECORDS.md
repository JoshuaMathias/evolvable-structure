# Records of specify_from_code

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../../RECORDS.md#structure)

## Problems

### prob-records-copy-the-code

<!-- esoi-base: name=e00a82c0 description=3818dc3c who_has_it=69d081c6 significance=de06e1f5 impediment=564e422a constraints=386aa2be workarounds=ee6d7044 solution_ids=65af4ab9 ideal_ids=6170bc12 parent_problem_ids=887459ad -->

**Name**: Specification restates what is built

**Description**: A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.

**Who has it**: Those who add or change an implementation, and those who trust the specification to describe what is built.

**Significance**: On one extreme, every change is made twice, and the upkeep is skipped under pressure; on the other extreme, a specification that disagrees with what is built is believed, which misleads more than a missing one.

**Impediment**: Most of a specification is meaning only its intent owner can give, so it cannot simply be generated from what is built, and what can be derived sits in the same place as what cannot.

**Constraints**: State each fact once, where it is first true. Derive into the specification only what is already stated by what is built. Preserve every word a person or their delegate wrote. Make no further change when applied again.

**Workarounds**: Writing both by hand, a comparison that reports where they differ, and generated documentation kept apart from the specification.

**Solution ids**:
- [specify-from-code](#specify-from-code) (Specification from code)

**Ideal ids**:
- [ideal-declared-once](../../../RECORDS.md#ideal-declared-once) (Leveraged structure)

**Parent problem ids**:
- [prob-structure-costs-more-than-it-returns](../../structure_budget/RECORDS.md#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### specify-from-code

<!-- esoi-base: name=d8d0d010 description=0c3824fb purpose=0f3f68eb approach=2dc3d6d9 application_question=46a8ced9 out_of_scope=26c0704b measures_of_success=d1072819 milestones=477a4f65 knowledge=abab9b78 parameters=a11e54f9 inputs=f57229b8 outputs=e152260c effects=dc4599cf usage_notes=34af6b64 problem_ids=abcc3ec4 ideal_ids=6170bc12 metric_ids=c6ddc9be interface_name=edfe7fa0 implementations=f2315201 selected=a9bdd71a authoritative_metric_id=c6ddc9be delegates_to=140bedbf change_driver=f0371d4d ideal_ids_limitations=8cdf5041 -->

> Chosen now: [Declarations derived into specifications](#specify-from-codedeclarations-and-sync) (it is the one selected). The metric's leader is `live_declarations`.

**Name**: Specification from code

**Description**: Some of what a specification says is already stated by what is built: that a solution exists, which implementations it has and where each one is. Those facts are stated once, where they are first true, and derived into the specification from there, so the two cannot disagree and a new implementation is specified by the act of declaring it. Everything else in a specification is meaning that only the intent owner or their delegate can give, and it is left exactly as they wrote it. The effort of specification is thereby spent only where it carries intent.

**Purpose**: Spare those who specify an intent from restating what is already stated by what is built.

**Approach**: Read what the built implementations declare about themselves and write into their specifications only what is missing and already known, leaving every written word untouched.

**Application question**: Which facts in your specifications are already stated by what you have built?

**Out of scope**: The meaning of a specification: its problems, ideals, purposes and metrics are written, never derived. It's also not running or changing what it reads.

**Measures of success**: The share of facts stated by what is built that are present and true in its specification without anyone restating them, with no written word changed.

**Milestones**:
1. Every kind of declaration foreseen reaches the specifications of a sample intent complete in what is declared and empty in what only a person knows, a second pass changes nothing, and no written word is changed. [met: 2026-10-26]
2. In 3 diverse intents under active change, every implementation added over 30 changes is present and true in its specification, with less effort than keeping the same facts by hand.
3. All of 5 humans who add implementations to intents of their own indicate that they no longer restate what is built, and any restating still required has been addressed and re-evaluated on the same person if available.

**Knowledge**:
- Every piece of knowledge has one authoritative statement, and whatever repeats it is derived from that statement. *(theory; Don't Repeat Yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-specify-from-code-1 -->
- A description kept in the same source as what it describes stays in step with it, where a description kept apart does not. *(perspective; Knuth, Literate Programming, 1984)* <!-- k-specify-from-code-2 -->
- Where a scalable source of truth could be used, it is used, so that the same thing is not kept in two places. *(assumption; Chosen by the author; principles 9 and 11 in the skill)* <!-- k-specify-from-code-3 -->

**Parameters**: The intent folder to write into; the id of a new solution.

**Inputs**: The source of what is built, and the intent's specifications.

**Outputs**: What is declared and not yet specified, the specifications written, and for a new solution its specification, a skeleton of its code and a place for its evaluation.

**Effects**: Writes specifications that were missing and, for a new solution, a module and an evaluation folder; never changes a field that has text.

**Usage notes**: Run `esoi records sync` after declaring an implementation and `esoi new solution <id>` to begin a solution, then write what only you can.

**Problem ids**:
- [prob-records-copy-the-code](#prob-records-copy-the-code) (Specification restates what is built)

**Ideal ids**:
- [ideal-declared-once](../../../RECORDS.md#ideal-declared-once) (Leveraged structure)
  - **Limitations**: Whether existing solutions are built upon in place of new ones is outside the measurement, which observes facts stated twice within one intent.

**Metric ids**:
- [metric-declaration-sync](#metric-declaration-sync) (Declaration sync)

**Interface name**: SpecifyingFromCode

**Implementations**:
- [declarations-and-sync](#specify-from-codedeclarations-and-sync) (Declarations derived into specifications)
- [hand-kept-records](#specify-from-codehand-kept-records) (Specifications kept by hand)

**Selected**: [declarations-and-sync](#specify-from-codedeclarations-and-sync) (Declarations derived into specifications)

**Authoritative metric id**: [metric-declaration-sync](#metric-declaration-sync) (Declaration sync)

**Delegates to**:
- none

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### specify-from-code:declarations-and-sync

<!-- esoi-base: solution_id=65af4ab9 name=d70efc57 description=95647a43 advantages=3dbcad72 disadvantages=fc22fa34 artifacts=232eb41f -->

**Solution id**: [specify-from-code](#specify-from-code) (Specification from code)

**Name**: Declarations derived into specifications

**Description**: What is built declares, in the place where it is defined, which solution it belongs to and which implementation it is. The declarations are read as text, without running what is built; whatever is declared and not yet specified is reported, and one command writes the missing specifications with only what the declarations state. A new solution begins the same way: one command writes its specification, the skeleton of its code with the declarations in place, and a place for its evaluation.

**Advantages**: Because a declaration sits where the implementation is defined, adding an implementation and specifying it are one act, and an unspecified implementation cannot go unnoticed. Because declarations are read as text, nothing is run in order to learn what exists.

**Disadvantages**: It reads one programming language, and only the declarations it knows by name, so what is built otherwise is specified by hand. What is built must carry the library's declarations. Only facts are derived; the meaning still waits for a person.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/specify_from_code/interface.py::DeclarationsAndSync](interface.py) | the entry that reports what is declared and not yet specified
- $ esoi records sync | writes the specifications that declarations lack
- $ esoi new solution | begins a solution with its specification, code and evaluation together
- The how-to page declare-a-solutions-interface | how what is built declares itself

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### specify-from-code:hand-kept-records

<!-- esoi-base: solution_id=65af4ab9 name=3c6db321 description=9fa936fa advantages=9d569e57 disadvantages=5d15ea40 -->

**Solution id**: [specify-from-code](#specify-from-code) (Specification from code)

**Name**: Specifications kept by hand

**Description**: Whoever adds or changes an implementation also writes the same facts into its specification, and a comparison of the two, where one exists, reports the difference for a person to resolve.

**Advantages**: Because nothing is declared in what is built, it applies to anything, built in any language or not software at all. What is built carries no trace of the framework.

**Disadvantages**: Each fact is stated twice and kept in step by diligence, so the two drift when attention is elsewhere. A difference is found only after it exists, and resolving it costs a person's time each time.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-declaration-sync

<!-- esoi-base: name=40294349 purpose=2c5958e7 record=20828efa limitations=d5e07e13 cascading_conditionals=01faa2d0 expiration=18a4e226 solution_ids=65af4ab9 command=433227f9 parent_metric_ids=c7c271f1 run_policy_ids=a8083038 cascading_conditionals_instruction=7e8b67c7 cascading_conditionals_pass=22786ff9 cascading_conditionals_when=ff887d70 -->

**Name**: Declaration sync

**Purpose**: Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed.

**Record**: The share of facts declared by what is built that are present and true in its specification without having been restated, over all intents evaluated; a written word that was changed counts as a failure.

**Limitations**: It sees only what is declared in a way it can read, so a fact stated otherwise is not seen. It cannot tell whether a declaration is itself true of what is built. The meaning a person must still write is outside it.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that sample sources declaring solutions and implementations in each foreseen way are read rightly, that missing specifications are written with only what is declared, that a second pass writes nothing, and that written text is left untouched.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction**: One intent under active change is followed through its next change that adds an implementation, with the implementation and with the same facts kept by hand.
  - **Pass**: The specification agrees with what is built, with less effort than by hand.
  - **When**: After the cases tier passes.
- thirty-changes [sample=sample:30 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction**: Thirty changes that add or move implementations, across three or more diverse intents, are followed in the same way, stopping at the first failure.
  - **Pass**: All agree, each with less effort than by hand.
  - **When**: After one intent passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people who add implementations to intents of their own indicate whether they still restate what is built; any restating still required is addressed and re-evaluated with the same person where available.
  - **When**: After thirty changes pass.

**Expiration**: Results expire when the way what is built declares itself changes; a tier's result otherwise stands.

**Solution ids**:
- [specify-from-code](#specify-from-code) (Specification from code)

**Command**: esoi run specify_from_code --impl live_declarations

**Parent metric ids**:
- [metric-promotion-correctness](../../../optimization/promote_the_winner/RECORDS.md#metric-promotion-correctness) (Promotion soundness)

**Run policy ids**:
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
