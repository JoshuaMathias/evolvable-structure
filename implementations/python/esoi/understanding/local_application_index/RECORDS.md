# Records of local_application_index

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-applied-structure-is-rediscovered

<!-- esoi-base: name=f9456d9e description=f72a4b8e who_has_it=f1f6c1f7 significance=3aceebed impediment=58fdf6d6 workarounds=89b6e61c solution_ids=d1112797 ideal_ids=62a48992 parent_problem_ids=5ad31ec5 -->

**Name**: Applied structure is rediscovered

**Description**: Where ESOI is already applied, how those projects relate and where to look in each is rediscovered in every session.

**Who has it**: People and AI agents who apply ESOI to more than one project on the same machine or board.

**Significance**: Time goes to finding structure that already exists, and a new session may build again what a neighbouring project already solved.

**Impediment**: Projects live in different places, use different layouts and change, so any list written once into the guidance goes stale and names projects the reader does not work on.

**Workarounds**: Routing rows written into a skill's index for known projects, a project's own CLAUDE.md, and memory of past sessions.

**Solution ids**:
- [local-application-index](#local-application-index) (Local ESOI Index)

**Ideal ids**:
- [ideal-found-structure](#ideal-found-structure) (Found structure)

**Parent problem ids**:
- [prob-intent-specs-not-found-for-new-input](../spec_search/RECORDS.md#prob-intent-specs-not-found-for-new-input) (Specifications not found for new input)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-found-structure

<!-- esoi-base: name=c50a0b52 principle=eef53670 state_description=8b204950 hints_of_measurement=f825e803 problem_ids=7b095c78 solution_ids=d1112797 parent_ideal_ids=ade3d4a6 -->

**Name**: Found structure

**Principle**: Structure that already exists is found and reused instead of rediscovered.

**State description**: Starting work in any project, you are told which projects ESOI is applied to here, how they relate and which file to read first, and the guidance itself names none of them.

**Hints of measurement**: A question about where to look in a project is answered from the person's own index, including projects added after the guidance was written.

**Problem ids**:
- [prob-applied-structure-is-rediscovered](#prob-applied-structure-is-rediscovered) (Applied structure is rediscovered)
- [prob-duplicate-solution](../../RECORDS.md#prob-duplicate-solution) (Duplicate solution)

**Solution ids**:
- [local-application-index](#local-application-index) (Local ESOI Index)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

## Solutions

### local-application-index

<!-- esoi-base: name=d77bf0b5 description=c1936f96 purpose=0e4e78a4 approach=e3544838 out_of_scope=acb01b0d measures_of_success=4af12153 milestones=7711c5d3 knowledge=1177c959 parameters=fa534181 inputs=e188c3bd outputs=ba63bc98 effects=e7fd6b77 usage_notes=936851e7 problem_ids=38477a62 ideal_ids=62a48992 metric_ids=ba94b040 interface_name=4a2b9a1b implementations=8e7c8d5d selected=e902e47e delegates_to=d96dea04 change_driver=59e094f3 -->

> Chosen now: [Index folder in the user's home](#local-application-indexlive_index) (it leads the metric, 10 of 10 cases).

**Name**: Local ESOI Index

**Description**: Answers where to look for a project from the person's own index, so it works for projects no guidance ever named.

**Purpose**: Find which projects ESOI is applied to, how they relate and where to look first in each.

**Approach**: Look the project up in the person's own index of pointers and relations, and answer none for a path outside every project.

**Out of scope**: Anything about a project beyond a pointer and its relations; which records inside a project bear on a request.

**Measures of success**: The lookup cases pass for projects the guidance never named, and a lookup that routes from frozen rows or from a project's records alone fails them. Standing conditions: A question about where to look is answered for any listed project, including one added later, and for a path outside every project the answer is none.

**Milestones**: 1. Local index lookup: the live lookup passes every lookup case, including projects the guidance never named and paths outside every project. [met: 2026-10-26]

**Knowledge**:
- How the folder for a tool's user settings works in other tools. *(best guess; the solution's knowledge field of local-application-index, migrated 2026-11-08)* <!-- k-local-application-index-1 -->
- the principle of finding and reusing structure instead of rebuilding it. *(best guess; the solution's knowledge field of local-application-index, migrated 2026-11-08)* <!-- k-local-application-index-2 -->

**Parameters**: Where the index folder is (an environment variable, else a folder in the user's home).

**Inputs**: A path, a project id or a request to list.

**Outputs**: The project containing the path with its first file to read and its specifications, the ids related in a given way, or the listed ids.

**Effects**: Writes only the index folder; makes no network call.

**Usage notes**: The skill's index says to read the person's local index first; the commands `esoi projects init`, `add`, `check`, `index` and `where` keep it.

**Problem ids**:
- [prob-applied-structure-is-rediscovered](#prob-applied-structure-is-rediscovered) (Applied structure is rediscovered)

**Ideal ids**:
- [ideal-found-structure](#ideal-found-structure) (Found structure)

**Metric ids**:
- [metric-local-index-lookup](#metric-local-index-lookup) (Local index lookup cases)

**Interface name**: LocalApplicationIndexing

**Implementations**:
- [live_index](#local-application-indexlive_index) (Index folder in the user's home)
- [skill_rows](#local-application-indexskill_rows) (Routing rows in the skill's index)
- [records_only](#local-application-indexrecords_only) (Each project's own records only)

**Selected**: [live_index](#local-application-indexlive_index) (Index folder in the user's home)

**Delegates to**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Spec Search)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### local-application-index:live_index

<!-- esoi-base: solution_id=d1112797 name=9e3f43bd description=bdba4e98 advantages=2ed73ef0 disadvantages=9cb45a5b artifacts=7738f708 -->

**Solution id**: [local-application-index](#local-application-index) (Local ESOI Index)

**Name**: Index folder in the user's home

**Description**: A folder named by an environment variable, else a hidden folder in the home directory, holding one row per project and an index page generated from the rows between markers.

**Advantages**: Found by name like the settings folder of other tools, works offline, keeps the person's own routing outside the generated part, and lists projects that live online. Selected because: it scores highest on the lookup cases, where both other arms miss projects the guidance never named.

**Disadvantages**: One more place to keep current; only as complete as the person makes it.

**Artifacts**:
- [implementations/python/esoi/understanding/local_application_index/interface.py::LiveIndex](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### local-application-index:skill_rows

<!-- esoi-base: solution_id=d1112797 name=a38490e2 description=bc4538da advantages=f2f7ac65 disadvantages=23b8db1b artifacts=02cf5712 -->

**Solution id**: [local-application-index](#local-application-index) (Local ESOI Index)

**Name**: Routing rows in the skill's index

**Description**: Rows written into the skill's own index that say, for named projects, where to start and what they use.

**Advantages**: Needs no setup for the author's own projects.

**Disadvantages**: Names projects the public reader does not work on, goes stale when a project moves, and cannot know a project added later.

**Artifacts**:
- [implementations/python/evaluation/components/index_projects/impls/skill_rows.py](../../../evaluation/components/index_projects/impls/skill_rows.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### local-application-index:records_only

<!-- esoi-base: solution_id=d1112797 name=ba42e1c3 description=6d84a687 advantages=7fe05864 disadvantages=c4a1097f artifacts=87487c40 -->

**Solution id**: [local-application-index](#local-application-index) (Local ESOI Index)

**Name**: Each project's own records only

**Description**: From a path, climb to the nearest configuration and read that project's own records.

**Advantages**: No extra structure to keep.

**Disadvantages**: Knows no other project, no file to read first and no relation between projects, and cannot list.

**Artifacts**:
- [implementations/python/evaluation/components/index_projects/impls/records_only.py](../../../evaluation/components/index_projects/impls/records_only.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-local-index-lookup

<!-- esoi-base: name=4b76f46e purpose=22e0bab1 record=9c3817fb solution_ids=d1112797 command=3e7b87de parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Local index lookup cases

**Purpose**: Measures whether a lookup finds the project, its first file and its relations for a world of projects the guidance never named.

**Record**: Cases passed out of cases run for each implementation on the same cases, one row per run in the results log pinned to the commit and the case hash.

**Solution ids**:
- [local-application-index](#local-application-index) (Local ESOI Index)

**Command**: esoi run index_projects --impl live_index; esoi run index_projects --impl skill_rows; esoi run index_projects --impl records_only

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
