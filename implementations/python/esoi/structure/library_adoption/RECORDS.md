# Records of library_adoption

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../RECORDS.md#structure)

## Problems

### prob-copied-library-solutions

<!-- esoi-base: name=084c307a description=4e100d42 who_has_it=d6a84cfd significance=8a23c535 impediment=8a878e5e constraints=e6a6a49d workarounds=b4c75eb4 solution_ids=98c14fb8 ideal_ids=c2f2c99a parent_problem_ids=b40de728 -->

**Name**: Borrowed solutions restated

**Description**: An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.

**Who has it**: Intent owners who build on a shared foundation, those who maintain the foundation, and readers who need to know what is an intent's own.

**Significance**: On one extreme, the intent's own contribution is buried among restatements, and improvements to the foundation do not reach the copies; on the other extreme, an intent avoids building on a foundation at all and solves again what was already solved.

**Impediment**: Whether two specifications describe the same solution is a judgement of meaning, an intent's own need can resemble a shared solution at first, and a solution that proves general belongs back in the foundation.

**Constraints**: Specify each solution once, under the intent where it is defined. Make evident which solutions an intent adopts as they are, which it specializes, and which are its own. Keep what an intent adds to an adopted solution with that intent. Leave the judgement that two solutions are the same to a person.

**Workarounds**: Copying the foundation's specifications and editing them, and keeping a note of where each one came from.

**Solution ids**:
- [library-adoption](#library-adoption) (Library adoption)

**Ideal ids**:
- [ideal-own-records-only](#ideal-own-records-only) (Clear provenance)
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Leveraged structure)

**Parent problem ids**:
- [prob-duplicate-solution](../../RECORDS.md#prob-duplicate-solution) (Duplicate solution)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-own-records-only

<!-- esoi-base: name=4de0046c principle=9c46b4c5 state_description=ed82a34b hints_of_measurement=107f8670 problem_ids=913c27cd solution_ids=98c14fb8 parent_ideal_ids=6170bc12 -->

**Name**: Clear provenance

**Principle**: An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.

**State description**: I open the notebook of a cook whose food I admire, expecting a hundred pages. There are twelve. Each dish begins with a short line: the bread is the baker's on the corner, the stock is my grandmother's, unchanged. Below that line is only what this cook does differently: a spice, a timing, a way of plating I have seen nowhere else. I can tell at a glance what is theirs. Months later the baker improves the bread, and the dish is better without a word in the notebook changing. I close it and realize I could cook from it tonight.

**Hints of measurement**: The share of an intent's specifications that restate a solution defined elsewhere declines toward none, every reference to a solution defined elsewhere resolves, and a reader names correctly, for each solution, whether it is adopted, specialized or the intent's own.

**Problem ids**:
- [prob-copied-library-solutions](#prob-copied-library-solutions) (Borrowed solutions restated)

**Solution ids**:
- [library-adoption](#library-adoption) (Library adoption)

**Parent ideal ids**:
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Leveraged structure)

## Solutions

### library-adoption

<!-- esoi-base: name=e7cb4e1b description=d9323536 purpose=867b48e6 approach=6854924a application_question=780da87f out_of_scope=8e327f99 measures_of_success=5df8156d milestones=7580daa2 knowledge=fac47b82 tags=6206ffff parameters=40d47df6 inputs=619acb0d outputs=b3192bca effects=872c6502 usage_notes=df2ecbdf problem_ids=0bc6552b ideal_ids=c2f2c99a metric_ids=aabbaefd interface_name=56dbb8dd implementations=04295720 selected=d249c750 parent_problem_ids=b40de728 parent_ideal_ids=6170bc12 authoritative_metric_id=aabbaefd delegates_to=2e4ba5fb change_driver=5e2cbcb1 -->

> Chosen now: [Adopted by reference](#library-adoptionreference-column) (it is the one selected).

**Name**: Library adoption

**Description**: An intent rarely stands alone: much of what it needs is already defined under another intent, such as a shared library. A solution defined elsewhere is adopted by reference, so it keeps one definition, at its source, and every intent that builds on it benefits when it improves. Each solution of an intent is evidently one of three kinds: adopted as it is, specialized with what only this intent's situation requires, or the intent's own. A reader therefore sees at once what the intent contributes, and the intent's specification stays as small as its contribution. When one of an intent's own solutions proves general, it moves to the shared foundation and is adopted back.

**Purpose**: Let an intent build on solutions defined elsewhere while specifying only what is its own.

**Approach**: Refer to a solution at the intent that defines it, distinguish what is adopted, specialized and the intent's own, and report every reference that fails to resolve and every adopted solution that is restated.

**Application question**: Which of your solutions are already defined under another intent?

**Out of scope**: The judgement that two solutions are the same; a person makes it. It's also not the reuse of measured results or of what is built, only of what is specified.

**Measures of success**: The share of an intent's solutions whose kind (adopted, specialized or its own) a reader names correctly, with no adopted solution restated.

**Milestones**:
1. In sample intents covering every kind of reference foreseen, every reference resolves or is reported with its next action, and every restated solution is reported.
2. All of 7 simulated AI readers, given an intent that builds on a shared library, name the kind of each of its solutions correctly, where readers of the same intent with the library's solutions copied do not.
3. In 3 real intents that build on a shared library, no adopted solution is restated after 30 changes to the library, and each improvement to the library reaches them with no change to their specifications.

**Knowledge**:
- A copy of what is defined elsewhere is kept in step by hand and drifts from its source, where a reference stays current with it. *(perspective; Winters, Manshreck and Wright, Software Engineering at Google, 2020 (the chapter on dependency management))* <!-- k-library-adoption-1 -->
- A shared foundation serves many products only when each product states just its own variation on it. *(theory; Clements and Northrop, Software Product Lines: Practices and Patterns, 2001)* <!-- k-library-adoption-2 -->
- Applications of a structure specify only what is different for the particular application. *(assumption; Chosen by the author; principle 12 in the skill)* <!-- k-library-adoption-3 -->

**Tags**: [{"tag": "adoption", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "dependency", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters**: The libraries an intent adopts from, and where each is found.

**Inputs**: The intent's solutions that adopt or specialize another's, and the specifications of the library they refer to.

**Outputs**: The references that do not resolve, and for each adopted solution its description and page at the source.

**Effects**: None beyond reading the library's specifications.

**Usage notes**: `esoi.run("library-adoption", ".")` lists the references that do not resolve; the steps are in docs/how-to/adopt-a-solution-from-a-library.md.

**Problem ids**:
- [prob-copied-library-solutions](#prob-copied-library-solutions) (Borrowed solutions restated)
- [prob-duplicate-solution](../../RECORDS.md#prob-duplicate-solution) (Duplicate solution)
- [prob-existing-solution-unused](../../RECORDS.md#prob-existing-solution-unused) (Existing solution unused)

**Ideal ids**:
- [ideal-own-records-only](#ideal-own-records-only) (Clear provenance)
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Leveraged structure)

**Metric ids**:
- [metric-adoption-clarity](#metric-adoption-clarity) (Adoption clarity)

**Interface name**: LibraryAdopting

**Implementations**:
- [reference-column](#library-adoptionreference-column) (Adopted by reference)
- [copied-records](#library-adoptioncopied-records) (Copied specifications)

**Selected**: [reference-column](#library-adoptionreference-column) (Adopted by reference)

**Parent problem ids**:
- [prob-duplicate-solution](../../RECORDS.md#prob-duplicate-solution) (Duplicate solution)

**Parent ideal ids**:
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Leveraged structure)

**Authoritative metric id**: [metric-adoption-clarity](#metric-adoption-clarity) (Adoption clarity)

**Delegates to**:
- [intent-registry](../intent_registry/RECORDS.md#intent-registry) (Intent registry)
- [structure-check](../structure_check/RECORDS.md#structure-check) (Structure check)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable specifications)
- [consumer-check](../../runtime/consumer_check/RECORDS.md#consumer-check) (Dependent verification)

**Change driver**: the way people write their records

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Governs metric ids.

## Implementations

### library-adoption:reference-column

<!-- esoi-base: solution_id=98c14fb8 name=033d2677 description=336a6052 advantages=c5104751 disadvantages=1bb0f1f3 artifacts=23a86fd7 uses_solution_ids=841740c4 -->

**Solution id**: [library-adoption](#library-adoption) (Library adoption)

**Name**: Adopted by reference

**Description**: Each solution an intent adopts or specializes names the solution it refers to and the library that defines it, in the same form used for any dependency across projects. The intent states once where each library is found. Adopted solutions are kept apart from the intent's own wherever its solutions are listed, each reference is resolved against the library's specifications, and an adopted solution that restates its source is reported. Where specifications are displayed, an adopted solution links to its page at the source.

**Advantages**: Because a reference is one short value on a specification the intent already keeps, adopting costs almost nothing to write. Because the reference is resolved against the source, a solution that moved or vanished there is noticed here. Because adopted solutions are kept apart, everything that reads the intent sees only what is its own.

**Disadvantages**: The library's specifications must be reachable wherever references are verified, so an intent cannot be fully read without its sources. It can report a restatement only where a reference was declared; a copy made without one is not seen.

**Artifacts**:
- [implementations/python/esoi/structure/library_adoption/interface.py::ReferenceColumn](interface.py) | the entry that lists the references that do not resolve
- The how-to page adopt-a-solution-from-a-library | the steps to adopt or specialize a solution
- The explanation page adopting-solutions-from-a-library | why a reference takes the place of a copy

**Uses solution ids**:
- [intent-registry](../intent_registry/RECORDS.md#intent-registry) (Intent registry)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### library-adoption:copied-records

<!-- esoi-base: solution_id=98c14fb8 name=4d53e7ee description=81230c3b advantages=e0030e6b disadvantages=46e87fe6 -->

**Solution id**: [library-adoption](#library-adoption) (Library adoption)

**Name**: Copied specifications

**Description**: The intent copies the specifications of the solutions it needs from the library into its own, edits them to fit, and notes where each one came from.

**Advantages**: Because everything is copied, the intent reads whole without access to any library, and a copy can be changed freely without waiting on its source.

**Disadvantages**: Each copy is a second definition that drifts from its source, so improvements to the library do not arrive and the two come to disagree. The intent's own contribution is buried among what it borrowed.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-adoption-clarity

<!-- esoi-base: name=cdeae860 purpose=60bfc45d record=e7f2f3a9 limitations=ff725eb0 cascading_conditionals=a5cd9898 expiration=67d1a85c solution_ids=98c14fb8 parent_metric_ids=6d4135ee cascading_conditionals_instruction=023fdde8 cascading_conditionals_pass=07381e0c cascading_conditionals_when=abd0da4c -->

**Name**: Adoption clarity

**Purpose**: Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source.

**Record**: The share of an intent's solutions whose kind a reader names correctly and that are not restated, averaged over all intents evaluated.

**Limitations**: Whether two solutions are truly the same is a person's judgement, so a restatement in different words, made without a reference, is not seen. The sample intents cover the kinds of reference foreseen, not what real intents will invent. It does not see whether the library's solution suits the intent that adopts it.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that, in small sample intents holding one solution of each kind and one of each kind of faulty reference, every reference resolves or is reported, and every restated solution is reported.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.
- one-reader [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated AI reader is given one intent that builds on a shared library and names the kind of each solution, with the implementation and with the library's solutions copied.
  - **Pass**: Every kind is named correctly, where with copies it is not.
  - **When**: After the cases tier passes.
- thirty-readers [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Thirty diverse simulated AI readers across seven or more intents do the same, stopping at the first failure, so the first seven passing is reached on the way.
  - **Pass**: All name every kind correctly.
  - **When**: After one reader passes.
- three-intents [sample=sample:3 | real=yes | tier=final | by=human]
  - **Instruction**: Three real intents that build on a shared library are followed through thirty changes to the library, and their owners confirm that no adopted solution is restated and that each improvement arrived without a change to their specifications.
  - **When**: After thirty readers pass.

**Expiration**: Results expire when the way an intent refers to a solution defined elsewhere changes; a tier's result otherwise stands.

**Solution ids**:
- [library-adoption](#library-adoption) (Library adoption)

**Parent metric ids**:
- [metric-navigable-records](../intent_registry/RECORDS.md#metric-navigable-records) (Specification navigability)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
