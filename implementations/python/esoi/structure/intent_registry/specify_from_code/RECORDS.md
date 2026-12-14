# Records of specify_from_code

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [A Project's Records and Code as One Structure](../../RECORDS.md#structure)

## Problems

### prob-records-copy-the-code

<!-- esoi-base: name=6a310116 description=0edfcd9b who_has_it=c5678596 significance=4fc36f46 impediment=902a634c workarounds=60d9799f solution_ids=65af4ab9 ideal_ids=6170bc12 parent_problem_ids=887459ad -->

**Name**: Records copy the code

**Description**: The records repeat what the code already says: which alternatives of a solution exist, the file each lives in, and an interface's signature. Each repeated fact is kept in step by hand, or by a check that only reports the drift, so adding an alternative means editing the code and several records, and the two drift apart.

**Who has it**: Developers and AI agents who add or change an alternative, and the reviewers who trust the records to describe the code.

**Significance**: A second copy held in step by a check is upkeep, not structure. It is skipped under deadline, and a record that disagrees with the code misleads more than a missing one.

**Impediment**: Most of a record is intent only a person can write (the problem, the ideal, the metric), so the records cannot simply be generated from the code. Only what the code already states may be derived, and a person's text has to survive every sync.

**Workarounds**: Documentation generators and schema tools derive pages from code; plugin registries and dependency-injection decorators declare alternatives in code; they do not keep intent records (problems, ideals, metrics) in step with what they derive.

**Solution ids**:
- [specify-from-code](#specify-from-code) (Specify from the Code)

**Ideal ids**:
- [ideal-declared-once](../../../RECORDS.md#ideal-declared-once) (Declared once)

**Parent problem ids**:
- [prob-structure-costs-more-than-it-returns](../../structure_budget/RECORDS.md#prob-structure-costs-more-than-it-returns) (Structure costs more than it returns)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Solutions

### specify-from-code

<!-- esoi-base: name=cfc68d64 description=49a2cc79 purpose=c70542b8 approach=a66484e1 out_of_scope=38327d8f measures_of_success=0fc3273d milestones=9172b261 knowledge=067cd842 parameters=a11e54f9 inputs=958b4e60 outputs=a291f2d4 effects=342a3043 usage_notes=061a6a89 problem_ids=abcc3ec4 ideal_ids=6170bc12 metric_ids=c6ddc9be interface_name=edfe7fa0 implementations=f2315201 selected=a9bdd71a delegates_to=140bedbf change_driver=f0371d4d -->

> Chosen now: [Declarations read from the code, rows synced](#specify-from-codedeclarations-and-sync) (it is the one selected). The metric's leader is `live_declarations`.

**Name**: Specify from the Code

**Description**: Spares people retyping what the code already declares, while leaving to them the text only a person can write.

**Purpose**: Keep the records of a solution and its alternatives in step with the code that declares them, and create a new solution in one command.

**Approach**: Read the declarations in the code and write only the missing rows with what the code knows, leaving a person's text untouched.

**Out of scope**: Writing the intent itself, and importing the code it reads.

**Measures of success**: A declared solution or alternative that the records lack is reported, the rows written are complete in what the code knows and empty in what only a person knows, and a second sync writes nothing. Standing conditions: What the code declares is in the records without retyping; the missing rows are written with only what the code knows; a new solution is one command; no cell a person wrote is overwritten.

**Milestones**: 1. Declaration sync: every declared solution or alternative missing from the records is reported, a second sync writes nothing, and a person's text survives. [met: 2026-10-26]

**Knowledge**:
- Decorator registries and plugin systems. *(best guess; the solution's knowledge field of specify-from-code, migrated 2026-11-08)* <!-- k-specify-from-code-1 -->
- schema derivation from code. *(best guess; the solution's knowledge field of specify-from-code, migrated 2026-11-08)* <!-- k-specify-from-code-2 -->
- the author's earlier pipeline decorators, which declare a stage once. *(best guess; the solution's knowledge field of specify-from-code, migrated 2026-11-08)* <!-- k-specify-from-code-3 -->

**Parameters**: The intent folder to write into; the id of a new solution.

**Inputs**: The source files of the measured code and the intent records.

**Outputs**: Findings (rule S30), the rows written, and for a new solution the records, a code skeleton and an evaluation folder.

**Effects**: Writes record rows and, for a new solution, a module and an evaluation folder; never overwrites a cell that has text.

**Usage notes**: Run `esoi records sync` after declaring an alternative and `esoi new solution <id>` to start one, then write the text only you can.

**Problem ids**:
- [prob-records-copy-the-code](#prob-records-copy-the-code) (Records copy the code)

**Ideal ids**:
- [ideal-declared-once](../../../RECORDS.md#ideal-declared-once) (Declared once)

**Metric ids**:
- [metric-declaration-sync](#metric-declaration-sync) (Declaration sync)

**Interface name**: SpecifyingFromCode

**Implementations**:
- [declarations-and-sync](#specify-from-codedeclarations-and-sync) (Declarations read from the code, rows synced)
- [hand-kept-records](#specify-from-codehand-kept-records) (Records kept by hand)

**Selected**: [declarations-and-sync](#specify-from-codedeclarations-and-sync) (Declarations read from the code, rows synced)

**Delegates to**:
- none

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### specify-from-code:declarations-and-sync

<!-- esoi-base: solution_id=65af4ab9 name=44951638 description=8775d3f1 advantages=6f27c01c disadvantages=25e6d565 artifacts=5c68a0e1 -->

**Solution id**: [specify-from-code](#specify-from-code) (Specify from the Code)

**Name**: Declarations read from the code, rows synced

**Description**: The code declares a solution and its alternatives with decorators. The declarations are read without importing the code, what the records lack is reported (rule S30), and the missing rows are written with only what the code knows. One command writes the records, a code skeleton and an evaluation folder together for a new solution.

**Advantages**: One place to declare; the records cannot silently lack an alternative; the measured code is never imported to read it. Selected because: the only one built; its cases pin the behaviour any rival must keep, and the hand-kept baseline fails them

**Disadvantages**: Python only, and the scan reads the decorators by name, so an unusual alias of them is missed; the text only a person can write is still theirs to write.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/specify_from_code/interface.py::DeclarationsAndSync](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### specify-from-code:hand-kept-records

<!-- esoi-base: solution_id=65af4ab9 name=5a2593fe description=f4b6d44a advantages=2887c2df disadvantages=777b6125 -->

**Solution id**: [specify-from-code](#specify-from-code) (Specify from the Code)

**Name**: Records kept by hand

**Description**: A person adds the alternative to the code and writes its records separately; a check, if there is one, only reports the drift.

**Advantages**: No dependency on declarations; works in any language.

**Disadvantages**: A second copy held in step by upkeep, skipped under deadline, and the drift is found late.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-declaration-sync

<!-- esoi-base: name=40294349 purpose=6131070c record=9c3817fb solution_ids=65af4ab9 command=433227f9 parent_metric_ids=c7c271f1 run_policy_ids=a8083038 -->

**Name**: Declaration sync

**Purpose**: Measures whether what the code declares reaches the records, and whether a person's text survives.

**Record**: Cases passed out of cases run for each implementation on the same cases, one row per run in the results log pinned to the commit and the case hash.

**Solution ids**:
- [specify-from-code](#specify-from-code) (Specify from the Code)

**Command**: esoi run specify_from_code --impl live_declarations

**Parent metric ids**:
- [metric-promotion-correctness](../../../optimization/promote_the_winner/RECORDS.md#metric-promotion-correctness) (Promotion correctness)

**Run policy ids**:
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
