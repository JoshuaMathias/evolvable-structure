# Records of template_sync

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [A Project's Records and Code as One Structure](../../RECORDS.md#structure)

## Problems

### prob-template-copies-drift

<!-- esoi-base: name=882b9874 description=ce92083e who_has_it=f544440c significance=d04ab206 impediment=c86096e4 workarounds=eed3d51f solution_ids=289155a5 ideal_ids=04ee9e23 parent_problem_ids=ddb44d9a -->

**Name**: Template copies drift

**Description**: The intent template is being refined in the skill, and every registry and checker that copied its fields falls out of date.

**Who has it**: Joshua as the template's author, and every AI filling records.

**Significance**: Records then follow an old idea of intent, and the author's refinements reach the work late or not at all.

**Impediment**: The template is prose written for people, and changing a field means changing every record that uses it.

**Workarounds**: Copy and paste, schema documents, form builders.

**Solution ids**:
- [template-sync](#template-sync) (Template Sync)

**Ideal ids**:
- [ideal-living-template](#ideal-living-template) (Living template)

**Parent problem ids**:
- [prob-structure-rules-decay](../../structure_check/RECORDS.md#prob-structure-rules-decay) (Structure rules decay)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-records-lag-template-renames

<!-- esoi-base: name=b95bf739 description=9eeba197 who_has_it=3332aa44 significance=6c6a538d impediment=fac6b07d constraints=e3703d5e workarounds=4ca1eccd solution_ids=289155a5 ideal_ids=04ee9e23 parent_problem_ids=ddb44d9a -->

**Name**: Records lag a template rename

**Description**: When the template renames or adds a field, the record files that already exist keep the old column names, so each repository fixes its headers by hand and its checks fail until it does.

**Who has it**: Every repository that keeps records, and the AI or person who maintains them.

**Significance**: The same rename is repeated in every repository, a hand edit can lose or shift a cell, and records that follow an old column name are read as unfilled.

**Impediment**: The template change is made by its author in the skill, far from the records it affects, and the rename is only mechanical when someone writes it down.

**Constraints**: Cell values are kept as they are, a new optional column starts empty, the columns follow the template's order, and a second run makes no change.

**Workarounds**: A find-and-replace in each repository, or a one-off script per change.

**Solution ids**:
- [template-sync](#template-sync) (Template Sync)

**Ideal ids**:
- [ideal-living-template](#ideal-living-template) (Living template)

**Parent problem ids**:
- [prob-structure-rules-decay](../../structure_check/RECORDS.md#prob-structure-rules-decay) (Structure rules decay)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-living-template

<!-- esoi-base: name=03094228 principle=29e58c56 state_description=01c0702d hints_of_measurement=21f444a4 problem_ids=f96a4606 solution_ids=289155a5 parent_ideal_ids=7e43951a -->

**Name**: Living template

**Principle**: When the template's author refines it, every record and every tool that reads records follows.

**State description**: Joshua refines a field in the skill, the registry learns of it on the next check, and the missing entries are named.

**Hints of measurement**: The registry's fields always match the skill's template, and every record fills every required field.

**Problem ids**:
- [prob-template-copies-drift](#prob-template-copies-drift) (Template copies drift)
- [prob-records-lag-template-renames](#prob-records-lag-template-renames) (Records lag a template rename)

**Solution ids**:
- [template-sync](#template-sync) (Template Sync)

**Parent ideal ids**:
- [ideal-self-evolving-structure](../../structure_check/RECORDS.md#ideal-self-evolving-structure) (Self-evolving structure)

## Solutions

### template-sync

<!-- esoi-base: name=29775e1a description=ae424543 purpose=a117cf76 approach=73d7bd73 out_of_scope=4c31e9ee measures_of_success=c8e4c923 milestones=830f50e0 knowledge=5f1ebf07 parameters=be149766 inputs=537fa541 outputs=d57fca4a effects=e3d6fa5e usage_notes=14bba2f0 problem_ids=f96a4606 ideal_ids=04ee9e23 metric_ids=287cc078 interface_name=2780d2ff implementations=b23311d4 selected=6d1f6316 delegates_to=140bedbf change_driver=f0371d4d -->

> Chosen now: [Template parser](#template-synctemplate-parser) (it is the one selected). The metric's leader is `live_parser`.

**Name**: Template Sync

**Description**: Makes the author's own template wording the only definition of a record's fields, so the registry cannot drift from it or grow fields of its own.

**Purpose**: Derive the registry's fields from the intent template in the skill so the author's wording stays the single definition.

**Approach**: Read the fields from the template itself and report each field a record leaves unfilled after the template changes.

**Out of scope**: Interpreting or extending the template.

**Measures of success**: A template refinement shows up as named missing fields on the next check, with no hand edit of any schema. Standing conditions: The registry's fields equal the template's fields after every refinement.

**Milestones**:
1. Template agreement: the registry's fields equal the template's fields and no required field is left empty after a refinement, and all template cases pass. [met: 2026-10-26]
2. Renames and added fields reach existing records by one command: a repository's records follow a template rename or addition with every cell kept, new optional columns empty and the template's column order, and a second run changes nothing (`esoi fields rename`, map in `data/column_renames.csv`). [met: 2026-12-07]

**Knowledge**: knowledge.csv: k-template-sync-1;k-template-sync-2;knowledge.csv: k-template-sync-3

**Parameters**: Path to the skill.

**Inputs**: The skill's intent template.

**Outputs**: A committed field list per type.

**Effects**: Fails the check when the committed field list is stale.

**Usage notes**: Run after Joshua edits the template; public CI, which cannot read the skill, checks records against the committed list.

**Problem ids**:
- [prob-template-copies-drift](#prob-template-copies-drift) (Template copies drift)
- [prob-records-lag-template-renames](#prob-records-lag-template-renames) (Records lag a template rename)

**Ideal ids**:
- [ideal-living-template](#ideal-living-template) (Living template)

**Metric ids**:
- [metric-template-agreement](#metric-template-agreement) (Template agreement)

**Interface name**: TemplateSyncing

**Implementations**:
- [template-parser](#template-synctemplate-parser) (Template parser)
- [hand-kept-field-list](#template-synchand-kept-field-list) (Hand-kept field list)

**Selected**: [template-parser](#template-synctemplate-parser) (Template parser)

**Delegates to**:
- none

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### template-sync:template-parser

<!-- esoi-base: solution_id=289155a5 name=ae2b902f description=b8cd92c3 advantages=33ae3d60 disadvantages=f3e11b2f artifacts=51c224a3 -->

**Solution id**: [template-sync](#template-sync) (Template Sync)

**Name**: Template parser

**Description**: A script reads the intent template's sections and fields from `SKILL.md` and writes the committed field list.

**Advantages**: The author's words are the only definition, and a refinement needs no schema edit. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: Depends on the template keeping a parseable shape; wording changes can rename fields.

**Artifacts**:
- [implementations/python/esoi/structure/intent_registry/template_sync/interface.py::TemplateParser](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### template-sync:hand-kept-field-list

<!-- esoi-base: solution_id=289155a5 name=b419e339 description=ca110c79 advantages=6edfe775 disadvantages=d126286a -->

**Solution id**: [template-sync](#template-sync) (Template Sync)

**Name**: Hand-kept field list

**Description**: Someone copies the template's fields into a schema when the template changes.

**Advantages**: No parser to maintain.

**Disadvantages**: Drifts exactly as the problem describes.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-template-agreement

<!-- esoi-base: name=18f4a37e purpose=f3d4c8c4 record=18cf633f solution_ids=289155a5 command=39f3e0d9 parent_metric_ids=cdbe161c run_policy_ids=a8083038 -->

**Name**: Template agreement

**Purpose**: Whether the registry's fields equal the skill template's fields, and the count of required fields left empty after a refinement.

**Record**: Whether the committed field list equals the parsed template, and the number of required fields left empty after a refinement, per run of the template check.

**Solution ids**:
- [template-sync](#template-sync) (Template Sync)

**Command**: esoi run sync_the_template --impl live_parser

**Parent metric ids**:
- [metric-check-dependability](../../structure_check/RECORDS.md#metric-check-dependability) (Check dependability)
- [metric-review-coverage](../../../understanding/review_tracker/RECORDS.md#metric-review-coverage) (Review coverage)

**Run policy ids**:
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
