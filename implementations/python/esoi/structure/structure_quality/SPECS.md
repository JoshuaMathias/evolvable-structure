# Specifications of structure_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../SPECS.md#structure)

## Problems

### prob-scope-and-modularity-drift

<!-- esoi-base: name=466e0057 description=57cba614 who_has_it=cda5a901 significance=a36ed2c1 impediment=84fda02c constraints=27e93f3e workarounds=0dd7cfd5 solution_ids=528efada ideal_ids=432dc490 parent_problem_ids=0b42a250 -->

**Name:** Scope and modularity drift

**Description:** A structure that was divided well when it was made loses its shape as it is added to: parts take on more than one purpose, grow beyond what can be understood whole, repeat each other, and come to depend on one another's insides.

**Who has it:** Those who inherit a structure and must change it, human and AI, and the intent owner who relies on it staying changeable.

**Significance:** On one extreme, the faults spread unseen: parts are changed for the wrong reason, mended in one place and missed in another, and bound to whoever uses them; on the other extreme, only the visible symptom is treated, such as dividing everything into smaller pieces, which trades one fault for another.

**Impediment:** Each addition is reasonable on its own, and the faults lie between parts, where a review of a single change does not look.

**Constraints:** Judge the division of a structure as a whole, so that gaining one quality at the expense of another is not counted as improvement. Name where the division is worst, so the next improvement is clear. Judge before and after a change to the division, and before anything is built. Keep what the structure did for those who depend on it.

**Workarounds:** Limits on size, review by someone who knows the whole, periodic restructuring, and written accounts of why the division is as it is.

**Solution ids:**
- [structure-quality](#structure-quality) (Assess how a structure divides work)

**Ideal ids:**
- [ideal-well-divided-work](#ideal-well-divided-work) (Well-divided work)

**Parent problem ids:**
- [prob-work-does-not-last](../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-well-divided-work

<!-- esoi-base: name=a70d0ea9 principle=c545fd18 state_description=32d17ba1 hints_of_measurement=30444f93 problem_ids=ea1250b0 solution_ids=528efada parent_ideal_ids=357834a0 -->

**Name:** Well-divided work

**Principle:** A structure serves change when each part has one purpose, is small enough to be understood whole, and connects to others only through what it declares. The qualities of a good division hold together: gaining one at the expense of another is not improvement.

**State description:** I walk the length of a long train standing in a station. Each carriage has one use, painted on its side, and I can see the whole of any carriage from its doorway. Between them is the same coupling every time: one hook, one hose, one cable. A porter uncouples the dining car, rolls it to a siding and brings in another from a different maker, and it locks on with the same sound. No passenger in the next carriage looks up. I realize that nobody has ever had to understand the whole train to change one carriage, and that I could add one myself.

**Hints of measurement:** The qualities of a division (one purpose for each part, parts understood whole, connection only through what is declared) hold or rise together through every change to it, with no repetition between parts and nothing lost that others depended on, while the resources needed to change one part without understanding its neighbors decline.

**Problem ids:**
- [prob-scope-and-modularity-drift](#prob-scope-and-modularity-drift) (Scope and modularity drift)

**Solution ids:**
- [structure-quality](#structure-quality) (Assess how a structure divides work)

**Parent ideal ids:**
- [ideal-lasting-progress](../../SPECS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### structure-quality

<!-- esoi-base: name=9d2f244d approach=903f3e5d purpose=9f5d6ccb description=a04ed0bd out_of_scope=d1234aeb measures_of_success=78967d9b milestones=e67d14b0 knowledge=4c1c5660 tags=f1cb5154 parameters=ce82965a inputs=6521e568 outputs=4e9dfe95 effects=338efaf3 usage_notes=4097fd92 application_question=f9183edc specializes=585c7005 problem_ids=ea1250b0 ideal_ids=432dc490 metric_ids=72b3ed85 interface_name=4cd5d9c6 implementations=6213ef4d selected=60fb4dd1 authoritative_metric_id=624bf955 milestones_sentence=1abf0c9c -->

> Chosen now: [Balanced Read-Only Scorer](#structure-qualitybalanced_static) (it is the one selected and it leads the metric, 49 of 49 cases).

> Inherited, and not written here: limitations from measure-by-perspective.

**Name:** Assess how a structure divides work

**Approach:** Measure how well a structure divides its work as one number, by qualities and weights fixed beforehand, and name where the division is worst.

**Purpose:** Show those who shape a structure how well it divides its work, and where to improve it next.

**Description:** How well a structure divides its work decides how easily it can change, and that quality is rarely seen, since it lies between parts where no single change shows it. The division is measured as one number, by qualities and weights fixed before any structure is scored: whether each part has one purpose, can be understood whole, connects to others only through what it declares, repeats nothing, and keeps what the structure did for those who depend on it. With the number come the places where the division is worst, so the next improvement is clear without instruction. A change to the division is then an alternative structure like any other, compared before and after, and those who shape the structure see whether the number holds or rises. A measure that weighs the qualities together shows a gain in one at the expense of another for what it is.

**Out of scope:** Whether any one part does its work correctly, and whether a solution's purpose is worth having. It's also not a rule that stops a change: the number informs those who decide.

**Measures of success:** The agreement of the measure with what is known of a structure's quality: a sound structure scores as sound, each known fault lowers the quality it damages, and a change that only moves a fault elsewhere does not raise the number.

**Milestones:**
- tier-division-quality [metric=metric-structure-quality-agreement@tier-2 | met=2026-11-07]
  - **Sentence:** Tier 2 of Division quality agreement passes: on sample structures covering every known kind of fault, and every known way of raising one quality at the cost of another, no other scorer has a higher score.
- tier-passes-same [metric=metric-structure-quality-agreement@tier-3]
  - **Sentence:** Tier 3 passes: the same holds with the history of changes also read, including 1 real restructuring.
- tier-passes-real [metric=metric-structure-quality-agreement@tier-5]
  - **Sentence:** Tier 5 passes: for each of 30 real restructurings across 3 or more diverse intents, whose outcome their owners have since judged better or worse, the number before and after moves with the owner's judgement.
- final-tier-humans [metric=metric-structure-quality-agreement@tier-final]
  - **Sentence:** The final tier: all of 7 humans who restructure an intent with the measure indicate that the worst places it named were where they would have improved next, and any disagreement has been addressed and re-evaluated on the same person if available.

**Knowledge:**
- A part is easiest to change when it hides much behind a small interface, and a part that only passes work on adds an interface and hides little. *(perspective; Deep modules: Ousterhout, A Philosophy of Software Design, 2018)* <!-- k-structure-quality-1 -->
- A division is judged by what each part hides from the others, since that decides what can change independently. *(theory; Parnas, On the Criteria To Be Used in Decomposing Systems into Modules, 1972)* <!-- k-structure-quality-2 -->
- What many parts depend on should itself depend on little, and parts should not depend on each other in a cycle. *(theory; Stable and acyclic dependencies: Martin, Agile Software Development: Principles, Patterns, and Practices, 2002)* <!-- k-structure-quality-3 -->
- Parts that repeatedly change together are coupled, whether or not either refers to the other. *(evidence; Logical coupling: Gall, Hajek and Jazayeri, Detection of Logical Coupling Based on Product Release History, 1998)* <!-- k-structure-quality-5 -->
- A measure used as a target is gamed along whatever it leaves out, so the qualities are weighed into one number and each known way of gaming one is kept as a case. *(theory; Goodhart 1975; Campbell 1979)* <!-- k-structure-quality-7 -->
- How well a division fits its subject, and whether two solutions are in truth one, can be judged from meaning and not from form. *(assumption; Chosen for a scorer that reads meaning; untested until such a scorer is run)* <!-- k-structure-quality-8 -->
- Judging a structure by size alone missed most of the known kinds of fault that a measure of all the qualities saw. *(evidence; result:score_structure_quality/file_size_only@2026-11-07)* <!-- k-structure-quality-9 -->

**Tags:** [{"tag": "restructuring", "risk_ids": ["prob-structure-rules-decay"]}, {"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** structure (The structure to measure), history_read (Whether its history of changes is also read), tightened_limits (The limits an intent may tighten for its own niche), perspective (from which it is applied, written kind or kind:name; automated by default), holder (who applies it, ai, human or code, each optionally with a name; code by default)

**Inputs:** built_work (What is built), specifications (Its specifications), tests (Its tests), change_history (Its history of changes where that is read)

**Outputs:** quality_number (One number from 0 to 1), quality_scores (The score of each quality), flagged_qualities (The qualities flagged), worst_places (The worst places of each)

**Effects:** reports_only (It reads and reports)

**Usage notes:** Score a structure before and after reshaping it, and compare the two.

**Application question:** What part of your work has become hard to change?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-scope-and-modularity-drift](#prob-scope-and-modularity-drift) (Scope and modularity drift)

**Ideal ids:**
- [ideal-well-divided-work](#ideal-well-divided-work) (Well-divided work)

**Metric ids:**
- [metric-structure-quality-agreement](#metric-for-assess-how-a-structure-divides-work)
- [metric-solution-consideration-fit](../../understanding/solution_consideration/SPECS.md#metric-for-consider-existing-solutions-fit)

**Interface name:** StructureQualityAssessing

**Implementations:**
- [balanced_static](#structure-qualitybalanced_static) (Balanced Read-Only Scorer)
- [file_size_only](#structure-qualityfile_size_only) (Size Only)
- [expert_review](#structure-qualityexpert_review) (Expert AI Review)

**Selected:** [balanced_static](#structure-qualitybalanced_static) (Balanced Read-Only Scorer)

**Authoritative metric id:** [metric-structure-quality-agreement](#metric-for-assess-how-a-structure-divides-work)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### structure-quality:balanced_static

<!-- esoi-base: name=8bef930c description=1eec6ecd advantages=fbb19fd7 disadvantages=16a325cc artifacts=0aa32f35 solution_id=528efada uses_solution_ids=06474cab -->

**Name:** Balanced Read-Only Scorer

**Description:** The structure is read as it stands, without running it and without AI. Seven measures of its division are taken: scope (one purpose for each part), size, coupling (what parts depend on beyond what is declared), reuse (repetition between parts), flow (whether parts call each other as the specifications say), public surface (whether what a part offers to others is used) and kept behavior. Each is scored against limits fixed beforehand, graded by how far a part exceeds its limit, and folded into one number by weights fixed before any structure was scored, so that no single measure can win it. A second stage adds what the history of changes shows: parts that change together without declaring a connection. Each measure comes with its worst places named, and one that cannot be taken is reported as not measured, never as perfect.

**Advantages:** Because it only reads, it costs nothing, takes seconds on a large structure and gives the same number every time, so it can be run before and after every restructuring. Because the weights and limits are fixed before a structure is scored, the number cannot be adjusted afterwards to favor a preferred structure.

**Disadvantages:** It judges a division by what its form shows, so a division that is well formed and wrong for its subject scores the same as a right one. Its default limits suit a typical structure, so an intent with a different niche must set its own before scoring. It reads one programming language.

**Artifacts:**
- [implementations/python/esoi/structure/structure_quality/interface.py::BalancedStatic](interface.py) | the entry that scores a project
- $ esoi structure-quality | reports the number, each quality and the worst places
- $ esoi structure-quality --compare | compares two structures
- The how-to page measure-structure-quality | how to measure before and after a restructuring

**Solution id:** [structure-quality](#structure-quality) (Assess how a structure divides work)

**Uses solution ids:**
- [evolve-python-code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### structure-quality:expert_review

<!-- esoi-base: name=71c155c4 description=94f95155 advantages=2381b4b9 disadvantages=e9d41dfc artifacts=284e0c9c solution_id=528efada -->

**Name:** Expert AI Review

**Description:** An AI model with expert knowledge of design reads an outline of the structure (its solutions, its parts, their sizes and what each depends on) and judges each quality of its division, naming the worst places in the same form as any other scorer.

**Advantages:** Because it judges meaning, it can see what form does not show: whether the division fits its subject, and whether two solutions are in truth one.

**Disadvantages:** Each review costs money and time, and two reviews of the same structure can differ, so before and after are harder to compare. It reads an outline, so it can be wrong about what a part does.

**Artifacts:**
- [implementations/python/esoi/structure/structure_quality/interface.py::ExpertScopingReview](interface.py) | the entry that reviews a project's outline

**Solution id:** [structure-quality](#structure-quality) (Assess how a structure divides work)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### structure-quality:file_size_only

<!-- esoi-base: name=9f43f3d2 description=65aa1712 advantages=b8bbeae8 disadvantages=858bad48 artifacts=a756ff54 solution_id=528efada baseline=d824a183 -->

**Name:** Size Only

**Description:** The structure is read as it stands and scored on one quality, size, which is given the whole weight beforehand: whether each part, and each group of parts, stays within a budget fixed beforehand.

**Advantages:** Because size is the one quality nearly every tool already measures, it needs nothing new and is understood by everyone at once.

**Disadvantages:** Because only size counts, cutting a structure into smaller pieces always raises the score, whatever that does to the connections between them. It does not see parts with several purposes, repetition, hidden dependence or lost behavior.

**Artifacts:**
- [implementations/python/esoi/structure/structure_quality/interface.py::FileSizeOnly](interface.py) | the entry that scores a project on size alone

**Solution id:** [structure-quality](#structure-quality) (Assess how a structure divides work)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Assess how a structure divides work

<!-- esoi-base: purpose=e356d90e cascading_conditionals=ae6f84c4 formula=702936b7 expiration=deefce9d solution_ids=528efada measuring_solution_ids=cd4c6f6b parameters=75f5a38c command=d2d52acc parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=aeb6d96f cascading_conditionals_rating=44c7934f cascading_conditionals_pass=1c284b18 cascading_conditionals_when=2c1fb1ca -->

**Metric id:** metric-structure-quality-agreement · **Measures:** [structure-quality](#structure-quality)

**Formula:** [(measurement-harness.Passed share, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Check answers against labels** ([labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Purpose:** A scorer's score: the share of structures of known quality it judges rightly, combined with the cost and time of scoring by weights fixed before any scorer was run (rightness 0.7, cost 0.15, time 0.15).

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would make a measure of how well a structure divides its work agree with what is known of structures, sound and faulty, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- static [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** A check with no cost in which each scorer judges small sample structures of known quality: sound exemplars, structures with one known fault each, and pairs in which one structure is known to be the better, among them every known way of raising one quality at the cost of another.
  - **Rating:** A scorer judges a sample rightly when it calls a sound structure sound, flags the quality a known fault damages, or gives the better of two structures the higher number.
  - **Pass:** No other scorer has a higher score.
  - **When:** After the idea tier passes.
- history [sample=full | real=no | gate=competitive | tier=3]
  - **Instruction:** The same check with the history of changes also read: sample structures whose parts change together with and without a declared connection, and one real restructuring taken from history.
  - **Pass:** No other scorer has a higher score.
  - **When:** After the static tier passes, where a structure has a history of changes to read.
- expert [sample=full | real=yes | gate=competitive | tier=4]
  - **Instruction:** A scorer whose judging has a cost for each structure judges the same sample structures in stages of three, ten and thirty, so that it is compared with the others on the same samples; a scorer with no such cost carries its result forward.
  - **Pass:** No other scorer has a higher score.
  - **When:** After the history tier passes, once whoever pays has approved the spend.
- restructurings [sample=sample:30 | real=yes | gate=all-pass | tier=5 | by=either]
  - **Instruction:** Thirty real restructurings across three or more diverse intents, each since judged better or worse by its intent owner, are scored before and after, stopping at the first failure.
  - **Pass:** The number a scorer gives moves with the owner's judgement in all thirty.
  - **When:** After the expert tier passes.
- seven-people [sample=sample:7 | real=yes | tier=final | by=human]
  - **Instruction:** Seven people who restructure an intent with the scorer indicate whether the worst places it named were where they would have improved next; any disagreement is addressed and re-evaluated with the same person where available.
  - **When:** After the restructurings tier passes.

**Expiration:** Results expire when a quality, a weight or a limit of a scorer changes; a tier's result otherwise stands.

**Solution ids:**
- [structure-quality](#structure-quality) (Assess how a structure divides work)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?
  - **Answer:** Cases: structures of known quality, sound and faulty, from samples read statically, from history and from experts' reading. Pass rule: a structure passes when the scorer judges it as its known quality; a scorer's result is the share passed, combined with its cost and time by the weights fixed before any scorer was run (rightness 0.7, cost 0.15, time 0.15). Ensures: Ensures a measure of how well a structure divides its work agrees with what is known of structures, sound and faulty, and cannot be raised by improving one quality at the expense of another. Limits: The sample structures show that a scorer sees each known kind of fault, not how often real structures have it. Reading a structure cannot show behavior that was removed; only running what depends on it can. The samples hold faults of form, so a division that is well formed and wrong for its subject is first met in the restructurings their owners judged.
- **Check answers against labels** ([labelled-answer-check](../../optimization/measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** What would you accept as a right answer in each of your cases?
  - **Answer:** The structures and the known quality of each, labelled before any scorer is run, with each restructuring from history labelled by its owner's judgement; a scorer that learns is scored only on structures it did not learn from.

**Command:** esoi run score_structure_quality --impl balanced_static; esoi run score_structure_quality --impl file_size_only; esoi run score_structure_quality --impl expert_review

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Measures metric ids.
