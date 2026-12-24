# Specifications of library_adoption

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../SPECS.md#structure)

## Problems

### prob-copied-library-solutions

<!-- esoi-base: name=084c307a description=4e100d42 who_has_it=d6a84cfd significance=8a23c535 impediment=5fdbc87f constraints=970345c8 workarounds=b4c75eb4 solution_ids=98c14fb8 ideal_ids=b86f12a5 parent_problem_ids=b40de728 -->

**Name:** Borrowed solutions restated

**Description:** An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.

**Who has it:** Intent owners who build on a shared foundation, those who maintain the foundation, and readers who need to know what is an intent's own.

**Significance:** On one extreme, the intent's own contribution is buried among restatements, and improvements to the foundation do not reach the copies; on the other extreme, an intent avoids building on a foundation at all and solves again what was already solved.

**Impediment:** Whether two specifications describe the same solution is a judgement of meaning, and an intent's own need can resemble a shared solution at first.

**Constraints:** Specify each solution once, under the intent where it is defined. Make evident which solutions an intent adopts as they are, which it specializes, and which are its own. Keep what an intent adds to an adopted solution with that intent. Leave the judgement that two solutions are the same to the intent owner.

**Workarounds:** Copying the foundation's specifications and editing them, and keeping a note of where each one came from.

**Solution ids:**
- [library-adoption](#library-adoption) (Adopt solutions defined elsewhere)

**Ideal ids:**
- [ideal-own-specs-only](#ideal-own-specs-only) (Clear provenance)
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Parent problem ids:**
- [prob-duplicate-solution](../../SPECS.md#prob-duplicate-solution) (Duplicate solution)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-own-specs-only

<!-- esoi-base: name=4de0046c principle=9c46b4c5 state_description=ed82a34b hints_of_measurement=107f8670 problem_ids=913c27cd solution_ids=98c14fb8 parent_ideal_ids=6170bc12 -->

**Name:** Clear provenance

**Principle:** An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.

**State description:** I open the notebook of a cook whose food I admire, expecting a hundred pages. There are twelve. Each dish begins with a short line: the bread is the baker's on the corner, the stock is my grandmother's, unchanged. Below that line is only what this cook does differently: a spice, a timing, a way of plating I have seen nowhere else. I can tell at a glance what is theirs. Months later the baker improves the bread, and the dish is better without a word in the notebook changing. I close it and realize I could cook from it tonight.

**Hints of measurement:** The share of an intent's specifications that restate a solution defined elsewhere declines toward none, every reference to a solution defined elsewhere resolves, and a reader names correctly, for each solution, whether it is adopted, specialized or the intent's own.

**Problem ids:**
- [prob-copied-library-solutions](#prob-copied-library-solutions) (Borrowed solutions restated)

**Solution ids:**
- [library-adoption](#library-adoption) (Adopt solutions defined elsewhere)

**Parent ideal ids:**
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

## Solutions

### library-adoption

<!-- esoi-base: name=681ae108 approach=16cb4933 purpose=867b48e6 description=c09a4d1d out_of_scope=c634f841 measures_of_success=5df8156d milestones=9c5546d5 knowledge=51de364b tags=6206ffff parameters=e3999653 inputs=cb0936c5 outputs=f871a42c effects=f0130fbd application_question=fe9eb228 problem_ids=0bc6552b ideal_ids=b86f12a5 metric_ids=aabbaefd interface_name=56dbb8dd implementations=d249c750 selected=d249c750 authoritative_metric_id=aabbaefd milestones_sentence=784ad0a0 -->

> Chosen now: [Reference Kept on the Specification](#library-adoptionreference-column) (it is the one selected).

**Name:** Adopt solutions defined elsewhere

**Approach:** Refer to each solution an intent builds on at the intent that defines it, distinguish what is adopted, specialized and the intent's own, and report every reference that fails to resolve and every adopted solution that is restated.

**Purpose:** Let an intent build on solutions defined elsewhere while specifying only what is its own.

**Description:** An intent rarely stands alone: much of what it needs is already defined under another intent, such as a shared library. A solution defined elsewhere is adopted by reference, so it keeps one definition, at its source, and every intent that builds on it benefits when it improves. Each solution of an intent is evidently one of three kinds: adopted as it is, specialized with what only this intent's situation requires, or the intent's own. A reader therefore sees at once what the intent contributes, and the intent's specification stays as small as its contribution.

**Out of scope:** The judgement that two solutions are the same; the intent owner makes it. It's also not the reuse of what is built or of its measured results, nor the verifying that what an intent built still works with a solution it depends on.

**Measures of success:** The share of an intent's solutions whose kind (adopted, specialized or its own) a reader names correctly, with no adopted solution restated.

**Milestones:**
- tier-adoption-clarity [metric=metric-adoption-clarity@tier-2]
  - **Sentence:** Tier 2 of Adoption clarity passes: in sample intents covering every kind of reference foreseen, every reference resolves or is reported, and every restated solution is reported.
- tier-passes-simulated [metric=metric-adoption-clarity@tier-3]
  - **Sentence:** Tier 3 passes: 1 simulated AI reader, given an intent that builds on a shared library, names the kind of each of its solutions correctly.
- tier-passes-simulated-2 [metric=metric-adoption-clarity@tier-4]
  - **Sentence:** Tier 4 passes: all of 30 simulated AI readers across 7 or more intents do the same.
- final-tier-real [metric=metric-adoption-clarity@tier-final]
  - **Sentence:** The final tier: in 3 real intents that build on a shared library, no adopted solution is restated after 30 changes to the library, and each improvement to the library reaches them with no change to their specifications.

**Knowledge:**
- A solution specified in two places must be changed in both, and the two come to disagree, so a solution defined elsewhere is referred to and not restated. *(theory; Don't Repeat Yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-library-adoption-1 -->
- A shared foundation serves many products only when each product states just its own variation on it. *(theory; Clements and Northrop, Software Product Lines: Practices and Patterns, 2001)* <!-- k-library-adoption-2 -->
- Applications of a structure specify only what is different for the particular application. *(assumption; Chosen by the author; principle 12 in the skill)* <!-- k-library-adoption-3 -->
- An intent applies a shared solution by calling it with its parameters and inputs, not by copying or restating what the solution does. *(lesson; person:the author, 2026-12-16 (said once))* <!-- k-library-adoption-4 -->

**Tags:** [{"tag": "adoption", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}, {"tag": "dependency", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** libraries (The libraries an intent adopts from), library_locations (Where each is found)

**Inputs:** adopting_solutions (The intent's solutions that adopt or specialize another's), library_specifications (The specifications of the library they refer to)

**Outputs:** unresolved_references (The references that do not resolve, including an adoption chain that cycles, has a missing link or runs past the depth bound), root_descriptions (For each adopted solution the description of the root row its chain ends at and its page at the source)

**Effects:** reads_library_only (None beyond reading the library's specifications)

**Application question:** What libraries does your intent build on, and where is each found?

**Problem ids:**
- [prob-copied-library-solutions](#prob-copied-library-solutions) (Borrowed solutions restated)
- [prob-duplicate-solution](../../SPECS.md#prob-duplicate-solution) (Duplicate solution)
- [prob-existing-solution-unused](../../SPECS.md#prob-existing-solution-unused) (Existing solution unused)

**Ideal ids:**
- [ideal-own-specs-only](#ideal-own-specs-only) (Clear provenance)
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-adoption-clarity](#metric-for-adopt-solutions-defined-elsewhere)

**Interface name:** LibraryAdopting

**Implementations:**
- [reference-column](#library-adoptionreference-column) (Reference Kept on the Specification)

**Selected:** [reference-column](#library-adoptionreference-column) (Reference Kept on the Specification)

**Authoritative metric id:** [metric-adoption-clarity](#metric-for-adopt-solutions-defined-elsewhere)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Usage notes, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### library-adoption:reference-column

<!-- esoi-base: name=ab791595 description=1cfeb578 advantages=c5104751 disadvantages=c7712b36 artifacts=23a86fd7 solution_id=98c14fb8 uses_solution_ids=91456e90 -->

**Name:** Reference Kept on the Specification

**Description:** Each solution an intent adopts or specializes names the solution it refers to and the library that defines it. The intent states once where each library is found. Adopted solutions are kept apart from the intent's own wherever its solutions are listed, each reference is resolved against the library's specifications, and an adopted solution that restates its source is reported. A library's solution may itself adopt from another library: the reference is followed hop by hop, each read in the configuration of the library it lives in, to the root row that owns the words, and every reader of an adopted solution's words takes them from that root. A chain that cycles, has a missing link or runs past a documented depth bound is reported with the chain named. Where specifications are displayed, an adopted solution links to its page at the source.

**Advantages:** Because a reference is one short value on a specification the intent already keeps, adopting costs almost nothing to write. Because the reference is resolved against the source, a solution that moved or vanished there is noticed here. Because adopted solutions are kept apart, everything that reads the intent sees only what is its own.

**Disadvantages:** The library's specifications must be reachable wherever references are verified, so an intent cannot be fully read without its sources, and a chain needs every library along it. It can report a restatement only where a reference was declared; a copy made without one is not seen. Each hop reads one more library, so a chain is bounded and a longer one is reported rather than followed.

**Artifacts:**
- [implementations/python/esoi/structure/library_adoption/interface.py::ReferenceColumn](interface.py) | the entry that lists the references that do not resolve
- The how-to page adopt-a-solution-from-a-library | the steps to adopt or specialize a solution
- The explanation page adopting-solutions-from-a-library | why a reference takes the place of a copy

**Solution id:** [library-adoption](#library-adoption) (Adopt solutions defined elsewhere)

**Uses solution ids:**
- [intent-registry](../intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [evolve-python-code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Adopt solutions defined elsewhere

<!-- esoi-base: purpose=e7f2f3a9 cascading_conditionals=a5cd9898 formula=6d3b68c5 expiration=67d1a85c solution_ids=98c14fb8 measuring_solution_ids=06a1716c parameters=56c4529f parent_metric_ids=3845908f cascading_conditionals_instruction=fc3cd2c9 cascading_conditionals_pass=784e8ef4 cascading_conditionals_when=abd0da4c -->

**Metric id:** metric-adoption-clarity · **Measures:** [library-adoption](#library-adoption)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Check answers against labels** ([labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** The share of an intent's solutions whose kind a reader names correctly and that are not restated, averaged over all intents evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let a reader of an intent know which solutions it adopts, which it specializes and which are its own, with each adopted solution defined only at its source, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost in which small sample intents, holding one solution of each kind and one of each kind of faulty reference, are resolved.
  - **Pass:** Every reference resolves or is reported, and every restated solution is reported.
  - **When:** After the idea tier passes.
- one-reader [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated AI reader is given one intent that builds on a shared library and names the kind of each of its solutions, with the implementation and with the best available baseline, the same intent with the library's solutions copied into it.
  - **Pass:** Every kind is named correctly, and no fewer than with the baseline.
  - **When:** After the cases tier passes.
- thirty-readers [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty diverse simulated AI readers across seven or more intents do the same, stopping at the first failure.
  - **Pass:** All name every kind correctly.
  - **When:** After one reader passes.
- three-intents [sample=sample:3 | real=yes | tier=final | by=human]
  - **Instruction:** Three real intents that build on a shared library are followed through thirty changes to the library, and their owners confirm that no adopted solution is restated and that each improvement arrived without a change to their specifications.
  - **When:** After thirty readers pass.

**Expiration:** Results expire when the way an intent refers to a solution defined elsewhere changes; a tier's result otherwise stands.

**Solution ids:**
- [library-adoption](#library-adoption) (Adopt solutions defined elsewhere)

**Measuring solution ids:**
- [labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Parameters:**

- **Check answers against labels** ([labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?
  - **Answer:** Each intent's solutions labelled by the intent owner as adopted, specialised or its own, with the names a reader may give for each, and any solution restated from a source marked; fixed before any reader answers, and no implementation learns from them. Ensures: Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source. Limits: Whether two solutions are truly the same is the intent owner's judgement, so a restatement in different words, made without a reference, is not seen. The sample intents cover the kinds of reference foreseen, not what real intents will invent. It does not see whether the library's solution suits the intent that adopts it.

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-ensure-structure-evolvability)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Run policy ids.
