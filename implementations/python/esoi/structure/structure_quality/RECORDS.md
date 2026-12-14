# Records of structure_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [A Project's Records and Code as One Structure](../RECORDS.md#structure)

## Problems

### prob-scope-and-modularity-drift

<!-- esoi-base: name=466e0057 description=b971be61 who_has_it=947e1bf3 significance=bb57be5a impediment=7e07adf6 workarounds=713dca4e solution_ids=528efada ideal_ids=432dc490 parent_problem_ids=e9c04d89 -->

**Name**: Scope and modularity drift

**Description**: Code and records that were divided well when written lose their shape as people and AI add to them: a package tree reached about a thousand files in one folder, a solution list of 74 records held 33 functions over 150 lines, a merge left a family of arms that define no method of their solution's interface, a library came to name its one consumer, and the same due-date arithmetic was written out in six places. Linters that count lines or files catch part of it; the damage that costs most (a library coupled to its consumer, copies that drift, a refactor that removes behavior production uses) is spread across files and is seen when someone reads the whole.

**Who has it**: Maintainers who inherit the tree, and AI agents whose context fills with parts that do more than one job or repeat each other.

**Significance**: A part with several jobs is changed for the wrong reason, a copy is fixed in one place and missed in five, and a library that knows its consumer cannot serve a second one.

**Impediment**: Each addition looks reasonable on its own, the faults sit between files where no single review looks, and shrinking files, the easy fix, trades one fault for another (a split into tiny files raises coupling and the cost of finding anything).

**Workarounds**: Line and file limits, cyclomatic complexity, import-layer tests (import-linter, ArchUnit), clone detectors, code review, and architecture decision records.

**Solution ids**:
- [structure-quality](#structure-quality) (Structure Quality)

**Ideal ids**:
- [ideal-well-divided-work](#ideal-well-divided-work) (Well-divided work)

**Parent problem ids**:
- [prob-purposeless-oversized-code](../RECORDS.md#prob-purposeless-oversized-code) (Purposeless, oversized code)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-well-divided-work

<!-- esoi-base: name=a70d0ea9 principle=d2b9a35a state_description=6d0c9ce2 hints_of_measurement=437949df problem_ids=ea1250b0 solution_ids=528efada parent_ideal_ids=e5d2f499 -->

**Name**: Well-divided work

**Principle**: Each solution has one job, each part is small enough to read whole, and parts connect only through what they declare.

**State description**: A newcomer or an AI agent can say what each solution is for, change one without reading its neighbors, and a refactor keeps the behavior production uses.

**Hints of measurement**: One balanced number across scope, size, coupling, reuse, flow fidelity, public surface and preserved behavior, with the worst offenders of each dimension named.

**Problem ids**:
- [prob-scope-and-modularity-drift](#prob-scope-and-modularity-drift) (Scope and modularity drift)

**Solution ids**:
- [structure-quality](#structure-quality) (Structure Quality)

**Parent ideal ids**:
- [ideal-purposeful-code](../RECORDS.md#ideal-purposeful-code) (Purposeful code)

## Solutions

### structure-quality

<!-- esoi-base: name=260db6b8 description=4a676fae purpose=b669ac9a approach=ea283a34 out_of_scope=f0409344 measures_of_success=8bb07328 milestones=1334d762 knowledge=43ec9aba parameters=446651df inputs=1c2583bf outputs=c2119b91 effects=19e1488a usage_notes=040bd983 problem_ids=ea1250b0 ideal_ids=432dc490 metric_ids=624bf955 interface_name=4cd5d9c6 implementations=6213ef4d selected=60fb4dd1 parent_problem_ids=e9c04d89 parent_ideal_ids=e5d2f499 authoritative_metric_id=624bf955 delegates_to=bcfb36e4 -->

> Chosen now: [Balanced static scorer](#structure-qualitybalanced_static) (it leads the metric, 49 of 49 cases).

**Name**: Structure Quality

**Description**: Scores how well a project's code and records divide the work, so scoping and modularity are judged by a number and its worst offenders instead of by whoever reads the whole tree: one job per solution, parts small and simple enough to read, connections only through declared entry points or the project's shared kernel, no copied code, a public surface that is used, and behavior held by a contract that runs every arm.

**Purpose**: Measure how well a project divides its work into solutions and parts, as one balanced number with the worst offenders named, before and after code exists.

**Approach**: Read the code and records without running them, score seven dimensions (scope, size, coupling, reuse, flow fidelity, public surface, behavior preserved) against budgets fixed beforehand, graded by how far a part goes over its budget where size is concerned, with the project's shared kernel told apart from another solution's internals, weight them into one number no single dimension can win, and mine the git history for files that change together across solutions as a second, more faithful stage of the same number.

**Out of scope**: Running the structural rules on each change; deciding whether a rule earns its place; the correctness of what any one part produces; deciding that a solution's purpose is worth having.

**Measures of success**: The balanced number agrees with labelled structural incidents: a clean exemplar is sound, each incident flags the dimension it damages, and the project cut into tiny files scores below the balanced real structure that a size-only scorer prefers. Standing conditions: weights and budgets are fixed before any alternative is scored; a dimension that cannot be measured is reported as not measured, never as perfect; findings inform and never fail a check.

**Milestones**:
1. Stage one scores every dimension offline on small cases and on whole repositories. [met: 2026-11-05]
2. Stage two reads co-change from git history. [met: 2026-11-05]
3. The expert review of scoping is specified and costed, not run. [met: 2026-11-05]
4. A consumer states its own budgets and cases on top of this metric and keeps no copy of the scorer.

**Knowledge**:
- Ousterhout on deep modules and pass-through methods. *(best guess; the solution's knowledge field of structure-quality, migrated 2026-11-08)* <!-- k-structure-quality-1 -->
- Parnas on information hiding. *(best guess; the solution's knowledge field of structure-quality, migrated 2026-11-08)* <!-- k-structure-quality-2 -->
- Martin's instability metric and the stable dependencies, acyclic dependencies, common reuse and interface segregation principles (the shared kernel and the fat interface). *(best guess; the solution's knowledge field of structure-quality, migrated 2026-11-08)* <!-- k-structure-quality-3 -->
- McCabe's cyclomatic complexity. *(best guess; the solution's knowledge field of structure-quality, migrated 2026-11-08)* <!-- k-structure-quality-4 -->
- PEP 8 on a package's __init__ as its interface. *(best guess; the solution's knowledge field of structure-quality, migrated 2026-11-08)* <!-- k-structure-quality-5 -->
- clone detection by token windows. *(best guess; the solution's knowledge field of structure-quality, migrated 2026-11-08)* <!-- k-structure-quality-6 -->
- logical coupling from co-change in version history (Gall, Zimmermann). *(best guess; the solution's knowledge field of structure-quality, migrated 2026-11-08)* <!-- k-structure-quality-7 -->
- esoi's own S48, S49 and coherence evidence. *(best guess; the solution's knowledge field of structure-quality, migrated 2026-11-08)* <!-- k-structure-quality-8 -->

**Parameters**: The project path, the stage (1 static, 2 adds history), and the budgets a consumer may tighten (function and module lines, complexity per function, files per folder, solutions per intent, depth, Protocols per unit, the clone window, the importers and instability of a shared kernel, the consumers a library must not name).

**Inputs**: The project's Python files, its records beside the code, its test files, the coherence gate's report where records exist, and at stage two its git history.

**Outputs**: One balanced number from 0 to 1, each dimension's score, the dimensions flagged and each one's worst offenders

**Effects**: None: it reads and reports. Structure Check's advisory rules print its findings.

**Usage notes**: Run `esoi structure-quality [--stage 1|2] [path]`. Weights are fixed in `balance.py`; a consumer tightens budgets and adds cases, never a copy of the scorer (`[builds_on]`). A single-factor score such as file size alone is the bound the balanced number must beat, since shrinking files wins it.

**Problem ids**:
- [prob-scope-and-modularity-drift](#prob-scope-and-modularity-drift) (Scope and modularity drift)

**Ideal ids**:
- [ideal-well-divided-work](#ideal-well-divided-work) (Well-divided work)

**Metric ids**:
- [metric-structure-quality-agreement](#metric-structure-quality-agreement) (Structure quality agreement)

**Interface name**: StructureQualityAssessing

**Implementations**:
- [balanced_static](#structure-qualitybalanced_static) (Balanced static scorer)
- [file_size_only](#structure-qualityfile_size_only) (File size only)
- [expert_review](#structure-qualityexpert_review) (Expert scoping review)

**Selected**: [balanced_static](#structure-qualitybalanced_static) (Balanced static scorer)

**Parent problem ids**:
- [prob-purposeless-oversized-code](../RECORDS.md#prob-purposeless-oversized-code) (Purposeless, oversized code)

**Parent ideal ids**:
- [ideal-purposeful-code](../RECORDS.md#ideal-purposeful-code) (Purposeful code)

**Authoritative metric id**: [metric-structure-quality-agreement](#metric-structure-quality-agreement) (Structure quality agreement)

**Delegates to**:
- [structure-check](../structure_check/RECORDS.md#structure-check) (Structure Check)
- [structure-budget](../structure_budget/RECORDS.md#structure-budget) (Structure Budget)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Governs metric ids, Change driver.

## Implementations

### structure-quality:balanced_static

<!-- esoi-base: solution_id=528efada name=862626cd description=10984ec6 advantages=997244bb disadvantages=57855cb9 artifacts=14cb5bdc -->

**Solution id**: [structure-quality](#structure-quality) (Structure Quality)

**Name**: Balanced static scorer

**Description**: Scores how well a project divides its work into solutions and parts as one balanced number: seven dimensions read from the code and records without a model, each a share inside a budget (graded by how far over it a part goes for size, with imports of the project's shared kernel told apart from reach-ins), folded by a geometric mean within a dimension and a fixed weighted mean across them; stage two adds co-change mined from git history to the coupling dimension.

**Advantages**: Free and takes seconds on a large repository; names the worst offenders of each dimension; no single dimension can win; reads any Python project, using records and tests where they exist.

**Disadvantages**: Judges structure by what code shows, so a well-named split that is wrong for the domain scores the same as a right one; budgets are defaults a project tunes.

**Artifacts**:
- [implementations/python/esoi/structure/structure_quality/interface.py::BalancedStatic](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### structure-quality:file_size_only

<!-- esoi-base: solution_id=528efada name=18588b4d description=5b1fca68 advantages=bc4b04f8 disadvantages=f64dfdc2 artifacts=2a6de99c -->

**Solution id**: [structure-quality](#structure-quality) (Structure Quality)

**Name**: File size only

**Description**: Scores how well a project divides its work into solutions and parts as one number from the size dimension alone: functions, modules, folders and depth inside their budgets, with nothing about coupling, copies, scope or behavior.

**Advantages**: The simplest scorer and the one most linters already offer; a bound that shows what the balanced number adds.

**Disadvantages**: Shrinking files and functions wins it, so it prefers the project cut into tiny files and cannot see an arm off its interface, a library that names its consumer, copied arithmetic or a missing contract.

**Artifacts**:
- [implementations/python/esoi/structure/structure_quality/interface.py::FileSizeOnly](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### structure-quality:expert_review

<!-- esoi-base: solution_id=528efada name=fb372b33 description=cd4360f7 advantages=73c62dfe disadvantages=a8620f67 artifacts=65c954e2 -->

**Solution id**: [structure-quality](#structure-quality) (Structure Quality)

**Name**: Expert scoping review

**Description**: Scores how well a project divides its work into solutions and parts as one number from an expert model's judgement: it reads an outline of the project (units, files, sizes, imports) and scores each dimension with offenders in the same report shape; it needs a provider, costs a call per project and is run only with Joshua's approval.

**Advantages**: Can judge what static code cannot: whether the split fits the domain, and whether two solutions are really one job.

**Disadvantages**: Costs money, varies between runs and models, and an expert that reads only an outline can be wrong about what the code does.

**Artifacts**:
- [implementations/python/esoi/structure/structure_quality/interface.py::ExpertScopingReview](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-structure-quality-agreement

<!-- esoi-base: name=49270f42 purpose=19e80b1e record=dff15e9e limitations=7af71266 cascading_conditionals=7c331d76 solution_ids=528efada command=d2d52acc parent_metric_ids=2714b0ba run_policy_ids=a8083038 cascading_conditionals_when=074abc21 -->

**Name**: Structure quality agreement

**Purpose**: Whether the scorer agrees with labelled structural incidents and clean exemplars, and cannot be won by cutting files small: each case is a small project of a generic incident shape, and a comparison case needs the balanced real structure to score above the same project cut into tiny files.

**Record**: Cases passed out of cases run for each arm on the same cases, balanced with cost and time (`[balance.score_structure_quality]`: accuracy 0.7, cost 0.15, time 0.15, fixed before any arm was scored), one row per run in the results log pinned to the commit and the case hash. The number a scorer reports for a project has seven dimension weights fixed in balance.py: scope 0.20, coupling 0.20, size 0.15, reuse 0.15, behavior 0.15, flow 0.10, surface 0.05. Case sources, mixed in proportion: clean exemplars, incident shapes (a folder grown to a thousand files, a record list with very long functions, a merge that stripped interfaces, a library that names its consumer, one calculation copied six times, a cycle, no contract test, an unused surface), history (co-change with and without an import, and this library's own restructure from its git history), the foundation question (a shared kernel against a widely imported module that reaches into a solution), and the Goodhart moves (the project cut into tiny files, arms that stub a fat interface, a fat interface callers barely use, a reach-in behind a star re-export, a unit re-exporting its inside, one solution split into a chain of pass-throughs, a unit's own code moved into a foundation module).

**Limitations**: The cases are fixtures of shapes foreseen, so they show the scorer sees each shape and not how often real code has it; the weights come from which failures cost most, not from fitted data; calls per request, the run-time symptom of duplicated work, needs traces and is a case source for a consumer, not read here; a static score cannot see behavior that was deleted, only running the contract tests can. The expert stage is specified at about 6000 tokens in and 600 out per project reviewed and has not been run.

**Cascading conditionals**:
- idea [kind=idea | scale=construct: how many variants of a labelled incident shape or clean exemplar a proposed scorer would judge right, being won by cutting files small counting as judging wrong; object: the cases of one kind of this metric (incident shapes and exemplars), for one proposed scorer, before it is built; domain: the scorer's description and the shape's labelled variants, and not a built scorer's results; levels because: five levels separate what changes which proposal is worth building: none, some, about half, most and every variant, and a finer split is a precision a reading of a proposal does not support; direction: higher is better; 0 means it would judge no variant right, being won by cutting files small counting as judging wrong; 1 means it would pass on some variants, more than none and up to about a third; 2 means it would pass on about half of the variants, from about a third to about two thirds; 3 means it would pass on most variants, more than about two thirds but not all; 4 means it would pass on every variant; questions: case kinds; weights because: each kind of case weighs by its share of the cases, as the metric's own runs count them, and the levels already describe how many of a kind's cases pass, so one question per kind asks what the levels define; pass: 3; floor: 1 ]
- static [sample=full | real=no | gate=competitive]
  - **When**: the cases are small projects built in the evaluation folder
- history [sample=full | real=no | gate=competitive]
  - **When**: a repository has history to read
- expert [sample=full | real=yes]
  - **When**: Joshua approved the spend, in stages of 3, 10 and 30 reviews

**Solution ids**:
- [structure-quality](#structure-quality) (Structure Quality)

**Command**: esoi run score_structure_quality --impl balanced_static; esoi run score_structure_quality --impl file_size_only; esoi run score_structure_quality --impl expert_review

**Parent metric ids**:
- [metric-structure-cost-against-catches](../structure_budget/RECORDS.md#metric-structure-cost-against-catches) (Structure cost against catches)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Measures metric ids**: text` to fill one): Measures metric ids.

### metric-structure-quality-agreement-fit

<!-- esoi-base: name=7739503f purpose=2481c01e record=d2932c71 limitations=4cc998de cascading_conditionals=2f544929 solution_ids=528efada parent_metric_ids=d7e91467 measures_metric_ids=624bf955 cascading_conditionals_when=ba47fc56 -->

**Name**: Whether metric-structure-quality-agreement fits its solution

**Purpose**: The intent owner's judgement of whether metric-structure-quality-agreement measures what its solution needs; its solution calls a model, so the skill's principle 4 checks its metric.

**Record**: The intent owner's tier 1 rating of the metric on the metric-fit scale: one defined level and a reason per validity question (coverage, resistance to gaming, representative cases), the score computed from them (esoi.record_tier_one with role=owner; the AI acting as owner, a person able to override).

**Limitations**: One person's judgement at one time; it does not test the metric on cases.

**Cascading conditionals**: idea [kind=idea | scale=metric-fit | tier=1]

**Solution ids**:
- [structure-quality](#structure-quality) (Structure Quality)

**Parent metric ids**:
- [metric-specification-quality](../../understanding/specification_writing/RECORDS.md#metric-specification-quality) (Specification quality)

**Measures metric ids**:
- [metric-structure-quality-agreement](#metric-structure-quality-agreement) (Structure quality agreement)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
