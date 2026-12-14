# Records of the_standard

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-others-cannot-adopt

<!-- esoi-base: name=11ea53e3 description=1e058182 who_has_it=13901c3f significance=6a808025 impediment=121e89d8 workarounds=0ec9d6f0 solution_ids=f368998a ideal_ids=82e33341 -->

**Name**: Others cannot adopt

**Description**: There is no worked, checked example of evolvable structure in code, so each team that wants it designs its own from prose.

**Who has it**: Other developers and teams, open-source users of this library, AI agents asked to apply ESOI elsewhere.

**Significance**: The approach only produces progress at scale if it is easy to copy.

**Impediment**: A standard has to be general enough for other repositories and concrete enough to follow without its author.

**Workarounds**: Articles, framework conventions, project templates (cookiecutter).

**Solution ids**:
- [apply-esoi](../../RECORDS.md#apply-esoi) (Apply ESOI to a Project)
- [the-standard](#the-standard) (The Standard)

**Ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Adoptable structure)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent problem ids, Parent ideal ids.

## Ideals

### ideal-adoptable-structure

<!-- esoi-base: name=9f30cf83 principle=57787987 state_description=cd0a1cff hints_of_measurement=0f507df3 problem_ids=1749fd6d solution_ids=48fbb72c -->

**Name**: Adoptable structure

**Principle**: Another team can apply the same structure to its own code by following one standard and reusing this library's tools.

**State description**: A developer reads the standard, adds records and an evaluation folder, runs the same checks, and has measured selection in their own repository.

**Hints of measurement**: A new solution or a new repository reaches a passing check by following the standard alone.

**Problem ids**:
- [prob-others-cannot-adopt](#prob-others-cannot-adopt) (Others cannot adopt)

**Solution ids**:
- [apply-esoi](../../RECORDS.md#apply-esoi) (Apply ESOI to a Project)
- [esoi-understanding](../../RECORDS.md#esoi-understanding) (Understanding)
- [the-standard](#the-standard) (The Standard)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### the-standard

<!-- esoi-base: name=9a59391a description=6fc73146 purpose=87557c38 approach=eb347198 out_of_scope=0058185d measures_of_success=7cdc9c46 milestones=10e2ad33 knowledge=a25d201d parameters=903ea500 inputs=3c725ce3 outputs=8dd5e7b8 effects=903ea500 usage_notes=9d4e1115 problem_ids=2c7664b9 ideal_ids=82e33341 metric_ids=efa33cda interface_name=07c8ba83 implementations=b5d7a2d4 selected=7d8cc6d5 authoritative_metric_id=954550da delegates_to=b3b286ae change_driver=59e094f3 -->

> Chosen now: [Standard document](#the-standardstandard-document) (it is the one selected).

**Name**: The Standard

**Description**: Gives a newcomer explanation, fill-in templates and one document that shows end to end how a solution is shaped and how to adopt that shape in another repository, so a person or an agent can apply ESOI by hand before any tool is installed. Its metric is the one where the best is a newcomer reaching a passing application by reading alone.

**Purpose**: Teach anyone, person or AI, how a solution is shaped and how a project adopts it, with explanation and fill-in templates that need no code.

**Approach**: Lay out the shape of a solution and the steps to adopt it in documents that can be followed alone: explain each idea in plain words and provide templates that can be filled in without code.

**Out of scope**: What the automated checks already enforce; making an agent act by the principles.

**Measures of success**: Someone following it alone reaches a passing check. Standing conditions: One document gives the shape of a solution end to end and the steps to adopt it elsewhere; A newcomer can write an overall network and a first solution from the templates alone.

**Milestones**:
1. Adoption effort: one recorded newcomer trial of following only the standard in a fresh repository.
2. Newcomer effort: one recorded run of a newcomer following the guides in a fresh repository.

**Knowledge**:
- The adopting repositories as worked examples. *(best guess; the solution's knowledge field of the-standard, migrated 2026-11-08)* <!-- k-the-standard-1 -->
- the evolvable-structure skill: its definitions, principles and intent template, quoted. *(best guess; the solution's knowledge field of the-standard, migrated 2026-11-08)* <!-- k-the-standard-2 -->

**Parameters**: None.

**Inputs**: The registry's rules and examples; the skill's SKILL.md.

**Outputs**: The standard document, explanations, guides and generated templates.

**Effects**: None.

**Usage notes**: Read the explanation first, then copy a template; update the standard in the same change as any rule.

**Problem ids**:
- [prob-others-cannot-adopt](#prob-others-cannot-adopt) (Others cannot adopt)
- [prob-structure-rules-decay](../../structure/structure_check/RECORDS.md#prob-structure-rules-decay) (Structure rules decay)

**Ideal ids**:
- [ideal-adoptable-structure](#ideal-adoptable-structure) (Adoptable structure)

**Metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)
- [metric-docs-and-templates](#metric-docs-and-templates) (Newcomer effort)

**Interface name**: TheStandard

**Implementations**:
- [standard-document](#the-standardstandard-document) (Standard document)
- [worked-example-repository](#the-standardworked-example-repository) (Worked example repository)
- [documentation-folder](#the-standarddocumentation-folder) (Documentation folder)
- [guided-questionnaire](#the-standardguided-questionnaire) (Guided questionnaire)

**Selected**: [standard-document](#the-standardstandard-document) (Standard document)

**Authoritative metric id**: [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

**Delegates to**:
- [structure-check](../../structure/structure_check/RECORDS.md#structure-check) (Structure Check)
- [esoi-for-ai](../esoi_for_ai/RECORDS.md#esoi-for-ai) (ESOI Applied to AI Behaviour)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### the-standard:standard-document

<!-- esoi-base: solution_id=bab5b2e1 name=699a11c2 description=93da08e2 advantages=718de9da disadvantages=8c14eea9 artifacts=e5184733 uses_solution_ids=1a47eac7 -->

**Solution id**: [the-standard](#the-standard) (The Standard)

**Name**: Standard document

**Description**: `docs/explanation/intent-types.md` gives the shape of a solution and the other four record types, and `docs/how-to/apply-with-tools.md` the steps to adopt them; `esoi rules` lists what is checked.

**Advantages**: Two short documents to read first. Selected because: it is the only arm built.

**Disadvantages**: Prose can drift from the rules unless updated with them.

**Artifacts**:
- [implementations/python/esoi/understanding/the_standard/interface.py::StandardDocument](interface.py)

**Uses solution ids**:
- [the-steps](the_steps/RECORDS.md#the-steps) (The ESOI Steps)
- [skill-distribution](skill_distribution/RECORDS.md#skill-distribution) (Skill Distribution)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### the-standard:worked-example-repository

<!-- esoi-base: solution_id=bab5b2e1 name=d248c6ac description=43ebcfa6 advantages=635feb21 disadvantages=8106f2b4 -->

**Solution id**: [the-standard](#the-standard) (The Standard)

**Name**: Worked example repository

**Description**: A small repository that applies the standard end to end, read and copied instead of a document.

**Advantages**: Concrete: every rule is seen applied, and it can be cloned to start.

**Disadvantages**: Readers copy the example's specifics along with the shape, and it has to be kept passing as the standard changes.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### the-standard:documentation-folder

<!-- esoi-base: solution_id=bab5b2e1 name=84ea7b96 description=e4dfa14a advantages=77bc2d12 disadvantages=cd149c68 artifacts=466ffad8 -->

**Solution id**: [the-standard](#the-standard) (The Standard)

**Name**: Documentation folder

**Description**: Hand-written explanation and guides beside templates generated from the skill.

**Advantages**: Needs no code and stays in step with the skill. Selected because: it is the only arm built.

**Disadvantages**: Prose can drift unless regenerated and reviewed.

**Artifacts**:
- [implementations/python/esoi/understanding/the_standard/interface.py::DocumentationFolder](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### the-standard:guided-questionnaire

<!-- esoi-base: solution_id=bab5b2e1 name=2b97ceb1 description=0f5ec986 advantages=cc6002a3 disadvantages=82a14fb1 -->

**Solution id**: [the-standard](#the-standard) (The Standard)

**Name**: Guided questionnaire

**Description**: Asks the template's questions one at a time and writes the records from the answers.

**Advantages**: Nothing to read first, and every required field is asked for.

**Disadvantages**: Needs a tool before anything else, and the answers lose the context a person gets from reading why each field exists.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-docs-and-templates

<!-- esoi-base: name=3e647df8 purpose=e9a46989 record=f9b7deca solution_ids=bab5b2e1 command=140bedbf parent_metric_ids=954550da -->

**Name**: Newcomer effort

**Purpose**: Measures how many steps and files a newcomer needs to reach a passing check from the documentation alone.

**Record**: Not recorded by a run yet; noted per trial by hand.

**Solution ids**:
- [the-standard](#the-standard) (The Standard)

**Command**: none

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals, Run policy ids.
