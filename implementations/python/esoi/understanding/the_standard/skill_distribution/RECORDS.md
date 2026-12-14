# Records of skill_distribution

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../../RECORDS.md#understanding)

## Problems

### prob-skill-cannot-be-reached-safely

<!-- esoi-base: name=8cae498c description=44c26a44 who_has_it=5b2e06f5 significance=86610a60 impediment=51d06522 workarounds=c966c031 solution_ids=d1dcadf0 ideal_ids=1ec47c26 parent_problem_ids=1749fd6d -->

**Name**: Skill cannot be reached safely

**Description**: A person who wants to use the author's skill cannot get it in a form that is both complete and safe to publish. The skill lives in a private folder next to material that is not public, so it cannot simply be shared; a copy made by hand starts to drift on the first edit; and a leaked name, path or internal process cannot be taken back once published.

**Who has it**: Anyone outside the author's organization who wants to give their own agent the skill, and the author, who wants to publish it without maintaining two versions.

**Significance**: Without a complete, current copy the skill is not used, or a stale partial one is used and teaches something the author no longer says. A leak costs trust and is permanent in a public history.

**Impediment**: The private folder mixes public and private material in the same files, the skill is refined often, an agent reads the files as plain text so any private fragment is read as instruction, and installing must work for people with no repository, no Python and no context.

**Workarounds**: Copying files by hand, publishing the whole private folder, and skill registries or plugin marketplaces that distribute a folder but do not decide what may be in it.

**Solution ids**:
- [skill-distribution](#skill-distribution) (Skill Distribution)

**Ideal ids**:
- [ideal-installable-skill](#ideal-installable-skill) (Installable skill)

**Parent problem ids**:
- [prob-others-cannot-adopt](../RECORDS.md#prob-others-cannot-adopt) (Others cannot adopt)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-installable-skill

<!-- esoi-base: name=4b4215cf principle=28efa0cf state_description=7a389069 hints_of_measurement=430f3405 problem_ids=c6cfb0e8 solution_ids=d1dcadf0 parent_ideal_ids=82e33341 -->

**Name**: Installable skill

**Principle**: A stranger gets the author's current skill, complete and public-safe, in one step, while the author keeps one source of truth.

**State description**: Someone adds the skill to their agent with one command or one download, reads it with no other context, and later gets the author's refinements. The author edits one folder and the public copy follows, with nothing private in it.

**Hints of measurement**: The public copy equals what the source would generate, no check finds a private term or path in it, and installing it takes one command and no checkout.

**Problem ids**:
- [prob-skill-cannot-be-reached-safely](#prob-skill-cannot-be-reached-safely) (Skill cannot be reached safely)

**Solution ids**:
- [skill-distribution](#skill-distribution) (Skill Distribution)

**Parent ideal ids**:
- [ideal-adoptable-structure](../../../RECORDS.md#ideal-adoptable-structure) (Consistent structure)

## Solutions

### skill-distribution

<!-- esoi-base: name=560c6124 description=c4da744a purpose=dbc52ae7 approach=b65d0e1a out_of_scope=4f14892b measures_of_success=9e0e98b6 milestones=d93bc8a4 knowledge=edd5f77b parameters=f9267f44 inputs=8ec8dd5d outputs=808f6278 effects=612111f1 usage_notes=73f3f688 problem_ids=c6cfb0e8 ideal_ids=1ec47c26 metric_ids=5a3d4d4c interface_name=a7ec5b7c implementations=9ea22263 selected=e6254072 delegates_to=140bedbf change_driver=59e094f3 -->

> Chosen now: [Generated public copy](#skill-distributiongenerated-public-copy) (it is the one selected). The metric's leader is `live_skill`.

**Name**: Skill Distribution

**Description**: Lets an author keep a skill in a private place and publish a complete, clean public copy that cannot go stale or leak.

**Purpose**: Publish an author's skill from the private folder where it is maintained as a complete public folder that people install without anything else.

**Approach**: Generate the public copy from the source, check it against the source, and scan it for private terms, paths and addresses; let a program read the packaged copy through esoi.skill_text and esoi.skill_dir.

**Out of scope**: Deciding what the skill says, and hosting the published copy.

**Measures of success**: After any edit of the source, a check names exactly what is stale; a planted private term, path or email is always caught; a fresh install equals the published copy. Standing conditions: The public copy always equals what the source generates, nothing private is in it, and installing it is one step in each of three ways.

**Milestones**: 1. Skill copy agreement: each public copy equals what the source generates and every planted leak is caught, and all skill cases pass. [met: 2026-10-26]

**Knowledge**:
- The skill's own layout (one authoritative file and supporting notes). *(best guess; the solution's knowledge field of skill-distribution, migrated 2026-11-08)* <!-- k-skill-distribution-1 -->
- plugin and skill folder conventions of the agents that read them. *(best guess; the solution's knowledge field of skill-distribution, migrated 2026-11-08)* <!-- k-skill-distribution-2 -->
- derived-copy practice used for the intent template. *(best guess; the solution's knowledge field of skill-distribution, migrated 2026-11-08)* <!-- k-skill-distribution-3 -->

**Parameters**: The source folder, the include list, the substitutions, the list of private terms.

**Inputs**: The author's skill folder and a list of private terms that is never published.

**Outputs**: A public skill folder, a plugin manifest and marketplace file, and an installed copy.

**Effects**: Writes the public folders; fails the check on a stale copy or a leak; an install writes into a skills folder.

**Usage notes**: Run the sync after the source changes and commit the result; run the check in a place that can see the source and the private terms; people install with the plugin, a download or the command.

**Problem ids**:
- [prob-skill-cannot-be-reached-safely](#prob-skill-cannot-be-reached-safely) (Skill cannot be reached safely)

**Ideal ids**:
- [ideal-installable-skill](#ideal-installable-skill) (Installable skill)

**Metric ids**:
- [metric-skill-copy-agreement](#metric-skill-copy-agreement) (Skill copy agreement and leaks)

**Interface name**: SkillDistributing

**Implementations**:
- [generated-public-copy](#skill-distributiongenerated-public-copy) (Generated public copy)
- [hand-copied-folder](#skill-distributionhand-copied-folder) (Hand-copied folder)
- [publish-the-private-folder](#skill-distributionpublish-the-private-folder) (Publish the private folder)

**Selected**: [generated-public-copy](#skill-distributiongenerated-public-copy) (Generated public copy)

**Delegates to**:
- none

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids, Authoritative metric id.

## Implementations

### skill-distribution:generated-public-copy

<!-- esoi-base: solution_id=d1dcadf0 name=ec58db50 description=79e4be28 advantages=d9ef7795 disadvantages=82cbe5ef artifacts=4d612ccd -->

**Solution id**: [skill-distribution](#skill-distribution) (Skill Distribution)

**Name**: Generated public copy

**Description**: A command copies the listed files from the private folder, removes marked private passages, applies the few listed substitutions, and a second command checks freshness and leaks.

**Advantages**: One source of truth; drift and leaks are found by a check, not by memory. Selected because: the only implementation built; its cases pin the behaviour any rival must keep

**Disadvantages**: The source must mark its private passages, and the private term list lives outside the repository so only the author can run the full check.

**Artifacts**:
- [implementations/python/esoi/understanding/the_standard/skill_distribution/interface.py::GeneratedPublicCopy](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### skill-distribution:hand-copied-folder

<!-- esoi-base: solution_id=d1dcadf0 name=73496964 description=fd5cf5a4 advantages=0f55607f disadvantages=194efc33 -->

**Solution id**: [skill-distribution](#skill-distribution) (Skill Distribution)

**Name**: Hand-copied folder

**Description**: Someone copies the public files by hand and edits out what is private.

**Advantages**: No tooling.

**Disadvantages**: Drifts at the first edit and nothing catches a missed private fragment.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### skill-distribution:publish-the-private-folder

<!-- esoi-base: solution_id=d1dcadf0 name=44e5a8c0 description=7d1d451e advantages=e4a5bf55 disadvantages=34eb99e3 -->

**Solution id**: [skill-distribution](#skill-distribution) (Skill Distribution)

**Name**: Publish the private folder

**Description**: Publish the whole folder as it is.

**Advantages**: No copy to maintain.

**Disadvantages**: Publishes people, paths and internal process; not acceptable.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-skill-copy-agreement

<!-- esoi-base: name=c43e06a5 purpose=144b44cc record=398adf17 solution_ids=d1dcadf0 command=6e8856f8 parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Skill copy agreement and leaks

**Purpose**: Whether the public copy equals what the source generates, and how many private terms, paths or emails it holds.

**Record**: Per run of the skill check: whether each copy equals the generated one, and the count of leaks found, with the cases that plant each kind of leak.

**Solution ids**:
- [skill-distribution](#skill-distribution) (Skill Distribution)

**Command**: esoi run sync_the_skill --impl live_skill

**Parent metric ids**:
- [metric-adoption-effort](../../../RECORDS.md#metric-adoption-effort) (Application effort)

**Run policy ids**:
- [when-metrics-are-run](../../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.
