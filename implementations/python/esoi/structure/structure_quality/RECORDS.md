# Records of structure_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../RECORDS.md#structure)

## Problems

### prob-scope-and-modularity-drift

<!-- esoi-base: name=466e0057 description=57cba614 who_has_it=cda5a901 significance=ca7d81b2 impediment=84fda02c constraints=9417c7b3 workarounds=0dd7cfd5 solution_ids=528efada ideal_ids=432dc490 parent_problem_ids=0b42a250 -->

**Name**: Scope and modularity drift

**Description**: A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.

**Who has it**: Those who inherit a structure and must change it, human and AI, and the intent owner who relies on it staying changeable.

**Significance**: On one extreme, a part with several purposes is changed for the wrong reason, a repeated part is mended in one place and missed in others, and a part that knows who uses it cannot serve anyone else; on the other extreme, only the visible symptom is treated, such as dividing everything into smaller pieces, which trades one fault for another.

**Impediment**: Each addition is reasonable on its own, and the faults lie between parts, where a review of a single change does not look.

**Constraints**: Judge the division of a structure as a whole, by one balanced measure that no single quality can win. Name where the division is worst, so the next improvement is clear. Judge before and after a change to the division, and before anything is built. Keep what the structure did for those who depend on it.

**Workarounds**: Limits on size, review by someone who knows the whole, periodic restructuring, and written accounts of why the division is as it is.

**Solution ids**:
- [structure-quality](#structure-quality) (Structure quality)

**Ideal ids**:
- [ideal-well-divided-work](#ideal-well-divided-work) (Well-divided work)

**Parent problem ids**:
- [prob-work-does-not-last](../../RECORDS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-well-divided-work

<!-- esoi-base: name=a70d0ea9 principle=c545fd18 state_description=32d17ba1 hints_of_measurement=368d774a problem_ids=ea1250b0 solution_ids=528efada parent_ideal_ids=357834a0 -->

**Name**: Well-divided work

**Principle**: A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.

**State description**: I walk the length of a long train standing in a station. Each carriage has one use, painted on its side, and I can see the whole of any carriage from its doorway. Between them is the same coupling every time: one hook, one hose, one cable. A porter uncouples the dining car, rolls it to a siding and brings in another from a different maker, and it locks on with the same sound. No passenger in the next carriage looks up. I realize that nobody has ever had to understand the whole train to change one carriage, and that I could add one myself.

**Hints of measurement**: One balanced measure across the qualities of a division (one purpose for each part, parts understood whole, connection only through what is declared, no repetition, behavior kept) holds or rises through every change to the division, while the resources needed to change one part without understanding its neighbors decline.

**Problem ids**:
- [prob-scope-and-modularity-drift](#prob-scope-and-modularity-drift) (Scope and modularity drift)

**Solution ids**:
- [structure-quality](#structure-quality) (Structure quality)

**Parent ideal ids**:
- [ideal-lasting-progress](../../RECORDS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### structure-quality

<!-- esoi-base: name=8591c752 description=9af8f767 purpose=9f5d6ccb approach=704befee application_question=b27ffb6f out_of_scope=af7d8653 measures_of_success=78967d9b milestones=8a22ea7d knowledge=6803be25 tags=f1cb5154 parameters=6870fb3f inputs=26f9cbe9 outputs=b65f9b33 effects=4c76cd79 usage_notes=a8f9b2aa problem_ids=ea1250b0 ideal_ids=432dc490 metric_ids=624bf955 interface_name=4cd5d9c6 implementations=6213ef4d selected=60fb4dd1 parent_problem_ids=0b42a250 parent_ideal_ids=357834a0 authoritative_metric_id=624bf955 delegates_to=bcfb36e4 -->

> Chosen now: [Balanced static scorer](#structure-qualitybalanced_static) (it leads the metric, 49 of 49 cases).

**Name**: Structure quality

**Description**: How well a structure divides its work decides how easily it can change, and that quality is rarely seen, since it lies between parts where no single change shows it. The division of a structure is measured as one balanced number across the qualities that make it changeable: each solution has one purpose, each part can be understood whole, parts connect only through what they declare, nothing is repeated, what is offered to others is used, and what the structure did is kept. No single quality can win the number, so improving one at the expense of another, such as cutting everything small, is seen for what it is. With the number come the places where the division is worst, so the next improvement is clear without instruction. A change to the division is then an alternative structure like any other, compared before and after and kept only if the number holds or rises.

**Purpose**: Show those who shape a structure how well it divides its work, and where to improve it next.

**Approach**: Measure the division of a structure as one balanced number across the qualities that keep it changeable, with weights fixed beforehand, and name the worst places of each quality.

**Application question**: How will you know whether a change to how your work is divided made it better?

**Out of scope**: Whether any one part does its work correctly, and whether a solution's purpose is worth having. It's also not a gate: what it finds informs, and never blocks a change.

**Measures of success**: The agreement of the measure with what is known of a structure's quality: a sound structure scores as sound, each known fault lowers the quality it damages, and a change that only moves a fault elsewhere does not raise the number.

**Milestones**:
1. On sample structures covering every known kind of fault, and every known way of gaming a single quality, the measure judges more of them rightly than the best available measure of a single quality. [met: 2026-11-07]
2. For each of 30 real restructurings across 3 diverse intents, whose outcome their owners have since judged better or worse, the measure before and after agrees with the owner.
3. All of 7 humans who restructure an intent with the measure indicate that the worst places it named were where they would have improved next, and any disagreement has been addressed and re-evaluated on the same person if available.

**Knowledge**:
- A part is easiest to change when it hides much behind a small interface, and a part that only passes work on adds an interface and hides little. *(perspective; Deep modules: Ousterhout, A Philosophy of Software Design, 2018)* <!-- k-structure-quality-1 -->
- A division is judged by what each part hides from the others, since that decides what can change independently. *(theory; Parnas, On the Criteria To Be Used in Decomposing Systems into Modules, 1972)* <!-- k-structure-quality-2 -->
- What many parts depend on should itself depend on little, and parts should not depend on each other in a cycle. *(theory; Stable and acyclic dependencies: Martin, Agile Software Development: Principles, Patterns, and Practices, 2002)* <!-- k-structure-quality-3 -->
- The number of independent paths through a part estimates how hard it is to understand and verify. *(theory; McCabe, A Complexity Measure, 1976)* <!-- k-structure-quality-4 -->
- Parts that repeatedly change together are coupled, whether or not either refers to the other. *(evidence; Logical coupling: Gall, Hajek and Jazayeri, Detection of Logical Coupling Based on Product Release History, 1998)* <!-- k-structure-quality-5 -->
- Repetition between parts is found reliably by comparing sequences of tokens. *(evidence; Kamiya, Kusumoto and Inoue, CCFinder: A Multilinguistic Token-Based Code Clone Detection System for Large Scale Source Code, 2002)* <!-- k-structure-quality-6 -->
- A measure used as a target is gamed along whatever it leaves out, so the qualities are balanced into one number and each known way of gaming one is kept as a case. *(theory; Goodhart 1975; Campbell 1979)* <!-- k-structure-quality-7 -->
- How well a division fits its subject, and whether two solutions are in truth one, can be judged from meaning and not from form. *(assumption; Chosen for the expert tier; untested until that tier is run)* <!-- k-structure-quality-8 -->
- Judging a structure by size alone missed most of the known kinds of fault that the balanced measure saw. *(evidence; result:score_structure_quality/file_size_only@2026-11-07)* <!-- k-structure-quality-9 -->

**Tags**: [{"tag": "restructuring", "risk_ids": ["prob-structure-rules-decay"]}, {"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters**: The project path, the stage (1 reads the project as it is, 2 adds its history of changes), and the budgets a consumer may tighten.

**Inputs**: The project's code, its specifications beside the code, its tests, the coherence report where specifications exist, and at stage two its history of changes.

**Outputs**: One balanced number from 0 to 1, the score of each quality, the qualities flagged and the worst places of each.

**Effects**: None: It reads and reports.

**Usage notes**: Run `esoi structure-quality [--stage 1|2] [path]` before a restructuring and `esoi structure-quality --compare <before> <after>` after it. A consumer tightens budgets and adds cases, and keeps no copy of the scorer.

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
- [prob-work-does-not-last](../../RECORDS.md#prob-work-does-not-last) (Short-lived work)

**Parent ideal ids**:
- [ideal-lasting-progress](../../RECORDS.md#ideal-lasting-progress) (Lasting progress)

**Authoritative metric id**: [metric-structure-quality-agreement](#metric-structure-quality-agreement) (Structure quality agreement)

**Delegates to**:
- [structure-check](../structure_check/RECORDS.md#structure-check) (Structure check)
- [structure-budget](../structure_budget/RECORDS.md#structure-budget) (Structure budget)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Governs metric ids, Change driver.

## Implementations

### structure-quality:balanced_static

<!-- esoi-base: solution_id=528efada name=862626cd description=47a901e3 advantages=1d267047 disadvantages=7e258fb7 artifacts=0aa32f35 -->

**Solution id**: [structure-quality](#structure-quality) (Structure quality)

**Name**: Balanced static scorer

**Description**: The structure is read as it stands, without running it and without a model. Seven qualities of its division (scope, size, coupling, reuse, flow, public surface and kept behavior) are each scored against budgets fixed beforehand, graded by how far a part exceeds its budget, and folded into one number by weights fixed before any structure was scored, so that no single quality can win it. A second stage adds what the history of changes shows: parts that change together without declaring a connection. Each quality comes with its worst places named, and a quality that cannot be measured is reported as not measured, never as perfect.

**Advantages**: Because it only reads, it costs nothing, takes seconds on a large structure and gives the same number every time, so it can be run before and after every restructuring. Because the weights and budgets are fixed beforehand, the number cannot be tuned to favor a preferred structure.

**Disadvantages**: It judges a division by what its form shows, so a division that is well formed and wrong for its subject scores the same as a right one. Its budgets are defaults that an intent tunes to its own niche. It reads one programming language.

**Artifacts**:
- [implementations/python/esoi/structure/structure_quality/interface.py::BalancedStatic](interface.py) | the entry that scores a project
- $ esoi structure-quality | reports the number, each quality and the worst places
- $ esoi structure-quality --compare | compares two structures
- The how-to page measure-structure-quality | how to measure before and after a restructuring

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### structure-quality:file_size_only

<!-- esoi-base: solution_id=528efada name=18588b4d description=a144933a advantages=8a9fd290 disadvantages=858bad48 artifacts=a756ff54 -->

**Solution id**: [structure-quality](#structure-quality) (Structure quality)

**Name**: File size only

**Description**: The structure is read as it stands and scored on size alone: whether each part, and each group of parts, stays within a budget fixed beforehand.

**Advantages**: Because size is the one quality nearly every tool already measures, it needs nothing new and is understood by everyone at once. It serves as the bound that a balanced measure must beat.

**Disadvantages**: Because only size counts, cutting a structure into smaller pieces always raises the score, whatever that does to the connections between them. It does not see parts with several purposes, repetition, hidden dependence or lost behavior.

**Artifacts**:
- [implementations/python/esoi/structure/structure_quality/interface.py::FileSizeOnly](interface.py) | the entry that scores a project on size alone

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### structure-quality:expert_review

<!-- esoi-base: solution_id=528efada name=fb372b33 description=a78078fe advantages=ae8bd799 disadvantages=e9d41dfc artifacts=284e0c9c -->

**Solution id**: [structure-quality](#structure-quality) (Structure quality)

**Name**: Expert scoping review

**Description**: An expert model reads an outline of the structure (its solutions, its parts, their sizes and what each depends on) and judges each quality of its division, naming the worst places in the same form as any other scorer. Each review is paid for, so it is run only with the approval of whoever pays, on a small staged sample first.

**Advantages**: Because an expert judges meaning, it can see what form does not show: whether the division fits its subject, and whether two solutions are in truth one.

**Disadvantages**: Each review costs money and time, and two reviews of the same structure can differ, so before and after are harder to compare. It reads an outline, so it can be wrong about what a part does.

**Artifacts**:
- [implementations/python/esoi/structure/structure_quality/interface.py::ExpertScopingReview](interface.py) | the entry that reviews a project's outline

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-structure-quality-agreement

<!-- esoi-base: name=49270f42 purpose=6c1ee02d record=a0328aef limitations=c86bd8eb cascading_conditionals=19869da4 expiration=c5fde7ce solution_ids=528efada command=d2d52acc parent_metric_ids=2714b0ba run_policy_ids=a8083038 cascading_conditionals_instruction=4491bf96 cascading_conditionals_rating=a03baa58 cascading_conditionals_pass=064386a5 cascading_conditionals_when=6fe7cdf8 -->

**Name**: Structure quality agreement

**Purpose**: Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be won by improving one quality at the expense of another.

**Record**: The share of structures of known quality that a scorer judges rightly, balanced with the cost and time of scoring by weights fixed before any scorer was run.

**Limitations**: The sample structures show that a scorer sees each known kind of fault, not how often real structures have it. The weights reflect a judgement of which faults cost most, not fitted evidence. Reading a structure cannot show behavior that was removed; only running what depends on it can. Whether a division fits its subject is seen only from the expert tier on.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- static [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction**: A check with no cost in which each scorer judges small sample structures of known quality: sound exemplars, structures with one known fault each, and pairs in which one structure is known to be the better, among them every known way of gaming a single quality.
  - **Rating**: A scorer judges a sample rightly when it calls a sound structure sound, flags the quality a known fault damages, or scores the better of two structures higher. The number a scorer reports for one structure weighs scope 0.20, coupling 0.20, size 0.15, reuse 0.15, behavior 0.15, flow 0.10 and public surface 0.05.
  - **Pass**: No other scorer judges more of them rightly on the balanced number.
  - **When**: After the idea tier passes.
- history [sample=full | real=no | gate=competitive | tier=4]
  - **Instruction**: The same check with coupling also read from the history of changes: sample structures whose parts change together with and without a declared connection, and one real restructuring taken from history.
  - **Pass**: No other scorer judges more of them rightly on the balanced number.
  - **When**: Where a structure has a history of changes to read.
- expert [sample=full | real=yes | gate=competitive | tier=5]
  - **Instruction**: The scorers that call a model judge the same sample structures, in stages of three, ten and thirty reviews.
  - **Pass**: No other scorer judges more of them rightly on the balanced number.
  - **When**: Once whoever pays has approved the spend.
- restructurings [sample=sample:30 | real=yes | gate=all-pass | tier=6 | by=either]
  - **Instruction**: Thirty real restructurings across three or more diverse intents, each since judged better or worse by its intent owner, are scored before and after, stopping at the first failure.
  - **Pass**: The number moves with the owner's judgement in all thirty.
  - **When**: After the history tier passes.
- seven-people [sample=sample:7 | real=yes | tier=final | by=human]
  - **Instruction**: Seven people who restructure an intent with the scorer indicate whether the worst places it named were where they would have improved next; any disagreement is addressed and re-evaluated with the same person where available.
  - **When**: After the restructurings tier passes.

**Expiration**: Results expire when a quality, a weight or a budget of the measure changes; a tier's result otherwise stands.

**Solution ids**:
- [structure-quality](#structure-quality) (Structure quality)

**Command**: esoi run score_structure_quality --impl balanced_static; esoi run score_structure_quality --impl file_size_only; esoi run score_structure_quality --impl expert_review

**Parent metric ids**:
- [metric-structure-cost-against-catches](../structure_budget/RECORDS.md#metric-structure-cost-against-catches) (Structure return for cost)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Measures metric ids**: text` to fill one): Measures metric ids.

### metric-structure-quality-agreement-fit

<!-- esoi-base: name=a7647480 purpose=71bc66e4 record=bc693501 limitations=eed9e61d cascading_conditionals=2f544929 expiration=be6923a0 solution_ids=528efada parent_metric_ids=d7e91467 measures_metric_ids=624bf955 cascading_conditionals_instruction=9c7d846e cascading_conditionals_when=941fb657 -->

**Name**: Structure quality agreement fit

**Purpose**: Ensures the metric of structure quality measures what its solution needs, as the intent owner judges it.

**Record**: The weighted average of the intent owner's ratings of the metric on the metric-fit scale: its coverage, its resistance to gaming and how representative its cases are.

**Limitations**: It is one judgement at one time, and it does not try the metric on cases.

**Cascading conditionals**: idea [kind=idea | scale=metric-fit | tier=1]

**Expiration**: Results expire when the specification of the metric it rates changes.

**Solution ids**:
- [structure-quality](#structure-quality) (Structure quality)

**Parent metric ids**:
- [metric-specification-quality](../../understanding/specification_writing/RECORDS.md#metric-specification-quality) (Specification quality)

**Measures metric ids**:
- [metric-structure-quality-agreement](#metric-structure-quality-agreement) (Structure quality agreement)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Command**: text` to fill one): Command, Run policy ids.
