# Specifications of intent_registry

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../SPECS.md#structure)

## Problems

### prob-spec-far-from-code

<!-- esoi-base: name=3ad897ad description=f39c2d5c who_has_it=7cd49cb2 significance=f2b5cdc2 impediment=833570d9 constraints=221c247e workarounds=8e9eb95e solution_ids=841740c4 ideal_ids=5013e102 parent_problem_ids=4013cee1 -->

**Name:** Reason and result apart

**Description:** Those who work on a part of what is built do not come across the reason for it, and those who specify a reason do not see what fulfills it.

**Who has it:** Those who change what is built, those who change its specification, and the intent owner who relies on the two agreeing.

**Significance:** On one extreme, a specification is never seen where the work happens, so it goes stale and what is built drifts from what was meant; on the other extreme, every reason is repeated wherever it might be needed, and the repetitions come to disagree.

**Impediment:** One specification relates to many parts and one part to many specifications, so wherever a specification is kept, some of what it describes is elsewhere.

**Constraints:** Keep each specification once. Lead from every part to its specification, and from every specification to what fulfills it, in few steps. Let the whole network be read as one from any place in it. Keep every connection sound when a specification or a part moves.

**Workarounds:** A note written by hand beside each part, a separate document of reasons, and links kept current from memory.

**Solution ids:**
- [intent-registry](#intent-registry) (Hold intent specifications)

**Ideal ids:**
- [ideal-navigable-specs](#ideal-navigable-specs) (Navigable specification)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

### prob-review-not-recorded

<!-- esoi-base: name=d9841dd3 description=d5c072ba who_has_it=e5e57688 significance=d88272e2 impediment=44004220 constraints=043631dc workarounds=854bc5c8 solution_ids=841740c4 ideal_ids=ade3d4a6 parent_problem_ids=4013cee1 -->

**Name:** Authorship unknown

**Description:** A specification does not say whether its words are its intent owner's or were written on the owner's behalf and not yet confirmed, so words the owner chose are changed as freely as a draft, and a draft is trusted as the owner's.

**Who has it:** Intent owners, and the people and AI who change specifications on their behalf.

**Significance:** On one extreme, an intent owner's own words are overwritten without their knowledge, and the intent quietly becomes someone else's; on the other extreme, every specification is treated as untouchable and improves only when the owner attends to it.

**Impediment:** Text carries no trace of who chose it, and many hands, human and AI, write in the same place.

**Constraints:** Keep with each specification who last chose its words. Treat words of unknown authorship as the intent owner's. Bring a proposed change to an owner's words to the owner, and let all else improve freely.

**Workarounds:** Remembering who wrote what, telling each delegate which specifications to leave alone, and reviewing every change.

**Solution ids:**
- [intent-registry](#intent-registry) (Hold intent specifications)

**Ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-navigable-specs

<!-- esoi-base: name=ac58c12a principle=10dd0e19 state_description=7b4df9fc hints_of_measurement=b5a4fb2f problem_ids=ca2d89b0 solution_ids=841740c4 parent_ideal_ids=ade3d4a6 -->

**Name:** Navigable specification

**Principle:** A specification serves where it is met. The reason for a part is known at the part, and what fulfills a specification is known at the specification.

**State description:** I am walking a mountain trail I have never walked. At each fork a small marker stands exactly where I need it, and it tells me where each path leads and why the trail divides here. I never unfold a map. When I stop at a stone shelter, a line cut into its doorpost says whom it was built to keep dry, and I look up and see the pass it guards. On the way down I take the other fork out of curiosity, and the markers there read the same way. At the trailhead I realize I never once wondered where I was.

**Hints of measurement:** The steps needed to reach a part's specification from the part, and to reach what fulfills a specification from the specification, decline toward one for readers with no prior knowledge of the intent, while no specification is kept in two places.

**Problem ids:**
- [prob-spec-far-from-code](#prob-spec-far-from-code) (Reason and result apart)

**Solution ids:**
- [intent-registry](#intent-registry) (Hold intent specifications)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### intent-registry

<!-- esoi-base: name=a4ec719f approach=ef1b680e purpose=0a35a751 description=a6b7cb01 out_of_scope=d465f61e measures_of_success=09d9ed0a milestones=02d2f765 knowledge=e39650d1 tags=2cb0e73a parameters=8b3ff609 inputs=d67dea8a outputs=3f950f0c effects=287afa53 usage_notes=c00d6536 application_question=be13a064 problem_ids=3e2c385b ideal_ids=a7085812 metric_ids=afbdf2e0 interface_name=e4b76294 implementations=3524bbdb selected=5c2cfa6e authoritative_metric_id=6d4135ee ideal_ids_limitations=10647df9 metric_ids_limitations=2b5d54de milestones_sentence=0582a4fc -->

> Chosen now: [Specifications beside What Is Built](#intent-registrybeside_code) (it is the one selected and it leads the metric, 23 of 50 cases).

**Name:** Hold intent specifications

**Approach:** Keep each specification once in a consistent form, connected in both directions to those it relates to and marked with who chose its words, so that what is stable, what is changeable and what comes next are read from one network.

**Purpose:** Hold an intent's specifications as one source of truth for all who work on it.

**Description:** An intent is held as one network of specifications that is the source of truth for all who work on it, human and AI. Every problem, ideal, solution, implementation and metric is specified once, in a consistent form, and connected to the others in both directions, so any one of them leads to its reasons, to what fulfills it and to what a change to it would touch. The network itself says what stays and what may change: a solution's specification is what those who depend on it rely on, its implementations are free to change beneath it, and its milestones give its priorities in order. An intent owner's words are told apart from words written on their behalf, so the owner's meaning is never changed without them. Because the network has one form for any system and intent, everything else in a structure reads it the same way.

**Out of scope:** What a specification says, and how well it says it; this solution holds specifications and their connections. It's also not a store of measured results.

**Measures of success:** The share of an intent's solutions whose specification is reached from what is built and back, kept once, whole in its fields and connections, and marked with who chose its words.

**Milestones [human]:**
- tier-specification-navigabilit [metric=metric-navigable-records@tier-2 | met=2026-11-06]
  - **Sentence:** Tier 2 of Specification navigability passes: over every solution of the intents available, no alternative arrangement of the same specifications has more solutions passing every check of reach.
- network-wholeness-passes [met=2026-12-14]
  - **Sentence:** Network wholeness passes its cases tier: every sample network that is whole passes unreported, and each gap present is reported.
- tier-passes-simulated [metric=metric-navigable-records@tier-4]
  - **Sentence:** Tier 4 passes: all of 30 simulated AI readers across 7 or more diverse intents find more specifications, and tell whose words they hold, than with the best available baseline arrangement.
- tier-passes-person [metric=metric-navigable-records@tier-3]
  - **Sentence:** Tier 3 passes: a person, starting from what is built, finds the specification of each of 3 solutions within the steps allowed, and no alternative arrangement has more found.
- final-tier-humans [metric=metric-navigable-records@tier-final]
  - **Sentence:** The final tier: all of 5 humans find the same in intents they work on, and any place where one of them was lost has been addressed and re-evaluated on the same person if available.
- solution-three-real
  - **Sentence:** For every solution of three real intents, the next unmet milestone and the next act toward it are shown from the network alone, and a delegate acts on it without asking.

**Knowledge:**
- Each piece of knowledge has one authoritative representation, and whatever repeats it comes to contradict it, so each specification is kept once and everything else reads that one. *(theory; Don't Repeat Yourself: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-intent-registry-1 -->
- Documentation kept beside what it describes, and changed in the same act, stays current where documentation kept apart does not. *(perspective; Winters, Manshreck and Wright, Software Engineering at Google, 2020 (the chapter on documentation))* <!-- k-intent-registry-3 -->
- In the first comparison of two arrangements, no solution kept in one central folder passed every check of reach, while about half of those kept beside what they describe did, so where specifications are placed decides whether they are reached. *(evidence; result:navigable_specs/esoi_folder@2026-11-06)* <!-- k-intent-registry-4 -->
- A consistent structure provides a source of truth for iterating on implementations of solutions, knowing which is selected, and knowing the metrics. *(assumption; Chosen by the author; principle 3 in the skill)* <!-- k-intent-registry-6 -->

**Tags:** [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}, {"tag": "human-interaction", "risk_ids": ["prob-solution-misused"]}]

**Parameters:** specification_location (Where the intent keeps its specifications)

**Inputs:** intent (An intent), specifications (Its specifications of every type)

**Outputs:** specification_network (One connected network of the intent's specifications, read the same way by people and tools)

**Effects:** holds_network (Holds an intent's specifications as one network), field_level_change (A change alters only the field addressed and keeps who made it)

**Usage notes:** Keep each specification beside what it specifies, and change it through the registry so its connections stay whole.

**Application question:** Where do you want what you decide here to be kept?

**Problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-review-not-recorded](#prob-review-not-recorded) (Authorship unknown)
- [prob-spec-far-from-code](#prob-spec-far-from-code) (Reason and result apart)
- [prob-change-reach-unknown](../SPECS.md#prob-change-reach-unknown) (Reach of a change unknown)

**Ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)
  - **Limitations:** Whether a specification says what its intent owner means is outside the measurement, which observes that it is reached and whose words it holds.
- [ideal-navigable-specs](#ideal-navigable-specs) (Navigable specification)

**Metric ids:**
- [metric-navigable-records](#metric-for-hold-intent-specifications-navigable-records)
- [metric-spec-completeness](#metric-for-hold-intent-specifications-spec-completeness)
  - **Limitations:** It measures whether the network is whole in its fields and connections, not whether a specification is reached or whose words it holds.

**Interface name:** IntentRegistering

**Implementations:**
- [esoi_folder](#intent-registryesoi_folder) (Specifications in One Central Folder)
- [beside_code](#intent-registrybeside_code) (Specifications beside What Is Built)
- [sheet-as-source](#intent-registrysheet-as-source) (Shared Sheet as Source)
- [intent-from-confirmed-answers](#intent-registryintent-from-confirmed-answers) (Intent folder from confirmed answers)

**Selected:** [beside_code](#intent-registrybeside_code) (Specifications beside What Is Built)

**Authoritative metric id:** [metric-navigable-records](#metric-for-hold-intent-specifications-navigable-records)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

### evaluate-a-condition

<!-- esoi-base: name=734c2368 approach=e0738926 purpose=7dc643ec description=da889677 out_of_scope=f6280765 measures_of_success=f65f3fa5 milestones=889025bc parameters=294eb115 inputs=083ef848 outputs=01c7685d effects=2df657a8 problem_ids=b0f89d35 ideal_ids=6170bc12 metric_ids=d3d4b1c6 implementations=1a501a19 authoritative_metric_id=d3d4b1c6 milestones_sentence=ea748ad0 -->

> Chosen now: [Allowlisted Python expression](#evaluate-a-conditionallowlisted-python-expression) (it is the one selected).

**Name:** Evaluate a condition

**Approach:** Check a pure Python expression against an allowlist, bind its named values, evaluate it, and return the result with the names it read.

**Purpose:** Let a flow, a cascade and a milestone state a condition once and get the same exact answer everywhere.

**Description:** A flow, a cascade and a milestone each need to say what must be true, and they should get the same exact answer wherever the condition is written. A condition is a pure Python expression over named values: it is checked against an allowlist of syntax before it runs, every name it reads must be bound before it, and it returns the result with the names it read. The existing circumstances grammar is answered in the same shape, so callers have one evaluator.

**Out of scope:** Where the values come from, caching, and what is done with the result.

**Measures of success:** Every expression is evaluated as a person expects, the same expression and values always give the same result, and every seeded unsafe expression (an import, a dunder access, an unbound name) is refused without being run.

**Milestones:**
- circumstances-through-it
  - **Sentence:** Every existing circumstance expression gives an identical result through it.
- flow-conditions-through-it
  - **Sentence:** The `if` and `repeat until` conditions of a flow are evaluated through it.

**Parameters:** time_limit (how long a condition may take; none by default), size_limit (how long its text may be; 2000 characters by default), allowlist (what it may use; the syntax and pure builtins of `conditions.py` by default)

**Inputs:**
- expression
- values (the named values)

**Outputs:**
- result
- names_read
- findings (unbound names and disallowed constructs)

**Effects:** None: it writes nothing.

**Problem ids:**
- [prob-change-reach-unknown](../SPECS.md#prob-change-reach-unknown) (Reach of a change unknown)
- [prob-work-does-not-last](../../SPECS.md#prob-work-does-not-last) (Short-lived work)

**Ideal ids:**
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-evaluate-a-condition](#metric-for-evaluate-a-condition)

**Implementations:**
- [allowlisted-python-expression](#evaluate-a-conditionallowlisted-python-expression) (Allowlisted Python expression)

**Authoritative metric id:** [metric-evaluate-a-condition](#metric-for-evaluate-a-condition)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Knowledge, Tags, Usage notes, Application question, Specializes, Interface name, Selected, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### intent-registry:esoi_folder

<!-- esoi-base: name=b30a98bd description=09c58f67 advantages=5ca516e1 disadvantages=31d12276 artifacts=db2b998c solution_id=841740c4 uses_solution_ids=289155a5 -->

**Name:** Specifications in One Central Folder

**Description:** Every specification of an intent is kept in one folder set apart for the purpose, one table for each type of specification, with a sub-intent as a folder of its own inside it. What is built lives elsewhere and is referred to by its path.

**Advantages:** Because everything is in one place, the whole network is read, compared and moved as one, and nothing but specifications lives there. It fits a project whose arrangement of what is built is fixed by something else and cannot hold specifications beside it.

**Disadvantages:** A specification is far from what it describes, so whoever changes one seldom meets the other, and the two drift. The parts of what is built carry nothing that says why they exist. Many hands writing in the same few tables collide.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/interface.py::CsvSpecs](interface.py) | the entry that reads specifications kept in the central folder

**Solution id:** [intent-registry](#intent-registry) (Hold intent specifications)

**Uses solution ids:**
- [template-sync](template_sync/SPECS.md#template-sync) (Follow the specification template)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### intent-registry:beside_code

<!-- esoi-base: name=97ac788c description=0913ee0d advantages=78254483 disadvantages=13b140d2 artifacts=ced6cbe9 solution_id=841740c4 uses_solution_ids=e5b72fb7 -->

**Name:** Specifications beside What Is Built

**Description:** Each solution's specifications are kept once, in the folder that holds what is built from them; where a solution's implementations are spread over several folders, in the nearest folder that contains them all. The intent names which folders may hold specifications, and all of them are read as one network. A sub-intent is a folder that carries its own intent beside what it builds, so folders within folders show the hierarchy of intents as the work itself is organized. Each such folder gets a generated page that says what it is for.

**Advantages:** Because a specification sits with what it describes, whoever changes one meets the other, and the two are changed in the same act. Because every folder says what it is for, a reader arriving anywhere finds the reason for what they see. Nothing is copied to achieve this, so no specification exists twice.

**Disadvantages:** Problems and ideals that many solutions share have no folder of their own and are kept in the nearest folder that contains every solution sharing them, so the network as a whole is read through generated pages and not in one place. The folders of what is built carry files that are not part of it. It assumes that what is built is organized in folders by solution.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/interface.py::BesideCodeSpecs](interface.py) | the entry that reads specifications kept beside the code as one network
- $ esoi specs place | moves specifications beside what they describe
- The reference page specs-beside-code | the standard for this arrangement
- The how-to page keep-specs-beside-the-code | how to adopt it

**Solution id:** [intent-registry](#intent-registry) (Hold intent specifications)

**Uses solution ids:**
- [template-sync](template_sync/SPECS.md#template-sync) (Follow the specification template)
- [specify-from-code](specify_from_code/SPECS.md#specify-from-code) (Derive facts from what is built)
- [evolve-data-model](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) (Evolve a data model)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### intent-registry:sheet-as-source

<!-- esoi-base: name=ea3e2627 description=7191c993 advantages=a4edea08 disadvantages=d2353b48 solution_id=841740c4 uses_solution_ids=c1105401 -->

**Name:** Shared Sheet as Source

**Description:** The specifications are written and kept where people already write together, such as a shared spreadsheet, and the intent reads them from there. Nothing is specified beside what is built: a part leads to its specification only through a link to the shared place.

**Advantages:** Because people write where they already work, an intent owner needs no new tool or skill to specify and correct, and several people can refine the same specifications at once.

**Disadvantages:** The source lives apart from what is built, so the two are not changed in the same act and their histories are separate. Reading the intent depends on access to the remote place, which an openly shared project cannot require of everyone.

**Solution id:** [intent-registry](#intent-registry) (Hold intent specifications)

**Uses solution ids:**
- [remote-copy-sync](../../understanding/remote_copy_sync/SPECS.md#remote-copy-sync) (Sync remote copies)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent.

### intent-registry:intent-from-confirmed-answers

<!-- esoi-base: name=72a254b5 description=3ec4d310 advantages=828e5a53 disadvantages=c6a8c63e artifacts=306bf992 solution_id=841740c4 -->

**Name:** Intent folder from confirmed answers

**Description:** Built as `esoi intent add NAME --vision TEXT [--owner NAME] [--under PATH]`, which extends the `esoi intent` command and not `esoi init`. From the name, vision statement and owner the person confirmed it creates a new intent folder under the project's structure folder, with an `intent.csv` of one row (an id derived from the name) and the five specification files holding only their header lines: no example solution and no example code. It refuses to overwrite an existing folder and, without `--apply`, only reports what it would write. Each new intention is its own top-level intent with no parent, and the link is recorded later by the Specify loop.

**Advantages:** Because it extends the existing scaffold, no new command or solution is needed, and an intent owner is never left with an example that is not theirs.

**Disadvantages:** Until the Specify loop records the link, the new intent has no parent, so `esoi check` reports it as a sub-intent that implements nothing; it does not yet fill the intent's opportunities or background.

**Artifacts:**
- [implementations/python/esoi/structure/intent_registry/add_intent.py](add_intent.py)

**Solution id:** [intent-registry](#intent-registry) (Hold intent specifications)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

### evaluate-a-condition:allowlisted-python-expression

<!-- esoi-base: name=503e048d description=6ce71ebb advantages=20cc6f51 disadvantages=179ee238 artifacts=f0ae44b7 solution_id=15909672 uses_solution_ids=b4c2e16c -->

**Name:** Allowlisted Python expression

**Description:** `conditions.evaluate(expression, values)` parses the expression, refuses any syntax or call outside the allowlist and any name not bound, evaluates the rest with no builtins but the pure ones, and returns the result, the names read and the findings; `evaluate_circumstance` answers the existing circumstances grammar in the same shape.

**Advantages:** One evaluator for a flow, a cascade bar and a milestone, with an unsafe or unbound expression refused before it runs.

**Disadvantages:** It does not yet replace the cascade bar comparison or the milestone end condition, and an expression is Python, which a person must be able to read.

**Artifacts:**
- [implementations/python/esoi/runtime/evaluate_a_condition/conditions.py](../../runtime/evaluate_a_condition/conditions.py)

**Solution id:** [evaluate-a-condition](#evaluate-a-condition) (Evaluate a condition)

**Uses solution ids:**
- [evolve-code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) (Evolve code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Hold intent specifications (spec-completeness)

<!-- esoi-base: purpose=a609fdf8 cascading_conditionals=44430ddd formula=0099c5fa expiration=09776922 solution_ids=841740c4 measuring_solution_ids=554efb0d parameters=c39153d7 command=fd09896f parent_metric_ids=6d4135ee run_policy_ids=a8083038 cascading_conditionals_instruction=3978598f cascading_conditionals_pass=35c7e7ba cascading_conditionals_when=9e9e930a -->

**Metric id:** metric-spec-completeness · **Measures:** [intent-registry](#intent-registry)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of sample networks, each whole or with one known gap, in which exactly the gap present is reported.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would keep the network an intent registry holds whole, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost in which each foreseen gap (an unanswered field, a connection held from one end only, a specification that connects to nothing) is placed alone in a whole sample network.
  - **Pass:** Every gap is reported, and every whole network passes unreported.
  - **When:** After the idea tier passes.

**Expiration:** Results expire when the specification templates change what a whole network requires; a tier's result otherwise stands.

**Solution ids:**
- [intent-registry](#intent-registry) (Hold intent specifications)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?
  - **Answer:** Cases: sample networks of an intent's specifications, each whole or holding exactly one known gap. Pass rule: a network passes when exactly the gap present is reported, and a whole network is reported as whole. Ensures: Ensures a gap in the network an intent registry holds is reported, and a whole network is reported as whole. Limits: It sees that a field is answered and a connection held, not that either is right. A connection that should exist and was never made is not seen. The sample networks hold only the gaps foreseen.

**Command:** esoi run record_intent --impl live_checker

**Parent metric ids:**
- [metric-navigable-records](#metric-for-hold-intent-specifications-navigable-records)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.

### Metric for Hold intent specifications (navigable-records)

<!-- esoi-base: purpose=9ab19384 cascading_conditionals=9eb4db12 formula=0099c5fa expiration=e590c795 solution_ids=841740c4 measuring_solution_ids=554efb0d parameters=62d19ab9 command=541f4496 parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=5108bc10 cascading_conditionals_pass=c91f3911 cascading_conditionals_when=d77da898 -->

**Metric id:** metric-navigable-records · **Measures:** [intent-registry](#intent-registry)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of an intent's solutions whose specification is found within the steps allowed, from what is built and from the intent's entry, and is kept in one place only, over all intents evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let anyone working on a part of an intent reach the specification of that part, and from any specification reach what fulfills it, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** A check with no cost, for every solution of the intents available, of what an arrangement itself shows: the specification and what is built from it are one step apart, the specification is reached from the intent's entry page in three steps or fewer, each specification is kept in one place only, and generating the pages that link them a second time changes nothing, so no link is kept by hand.
  - **Pass:** No alternative arrangement has more solutions passing every check.
  - **When:** After the idea tier passes.
- human [sample=sample:3 | real=yes | gate=competitive | tier=3 | by=human]
  - **Instruction:** A person, starting from what is built, looks for the specification of each of three solutions in each alternative arrangement, and those found within the steps allowed are counted.
  - **Pass:** No alternative arrangement has more found.
  - **When:** After the offline tier passes.
- thirty-readers [sample=sample:30 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Thirty simulated AI readers across seven or more diverse intents are each given one part and look for its specification, and given one specification look for what fulfills it and say whether its words are the intent owner's, with the implementation and with the best available baseline arrangement, stopping at the first failure.
  - **Pass:** Every reader finds more, and tells authorship rightly more often, than with the baseline.
  - **When:** After the human tier passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction:** Five people who work on intents of their own do the same in those intents, against what they used before; any place where one of them was lost is addressed and re-evaluated with the same person where available.
  - **When:** After thirty readers pass.

**Expiration:** Results expire when where specifications are kept, or how they connect to what is built, changes; a tier's result otherwise stands.

**Solution ids:**
- [intent-registry](#intent-registry) (Hold intent specifications)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** What does your solution meet in real use, what must never go wrong there, and how do you know it went right?
  - **Answer:** Cases: an intent's solutions with the two places a person starts from, what is built and the intent's entry, and the number of steps allowed. Pass rule: a solution passes when its specification is found within the steps allowed from both starts and is kept in one place only; arrangements compete on the share passed. Ensures: Ensures anyone working on a part of an intent reaches the specification of that part, and from any specification reaches what fulfills it. Limits: At the offline tier it reads only what an arrangement shows, so whether a person finds a specification sooner, and whether they can tell whose words it holds, are seen only in the tiers where readers look. A specification can be reached and still be wrong.

**Command:** esoi run navigable_specs --impl beside_code; esoi run navigable_specs --impl esoi_folder

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.

### Metric for Evaluate a condition

<!-- esoi-base: purpose=e25cd3a5 cascading_conditionals=4d86e4a7 formula=740fdc59 expiration=1509b020 solution_ids=15909672 measuring_solution_ids=f9028ead parameters=b9efeb18 cascading_conditionals_instruction=46f98034 -->

**Metric id:** metric-evaluate-a-condition · **Measures:** [evaluate-a-condition](#evaluate-a-condition)

**Formula:** [(measure-success-share, 1)]

> **Measured by:**
>
> - **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share)): Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

**Purpose:** The share of expressions evaluated as a person expects, with every seeded unsafe expression refused unrun.

**Cascading conditionals:**
- idea [kind=idea | scale=default | tier=1]
  - **Instruction:** Before it is built, the owner, or an AI acting as them, reads the specification and answers how likely it would give one exact answer to a condition.
- expressions [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Every example expression, safe and unsafe, is evaluated and the results are compared with the expected ones.
- thirty [sample=sample:30 | real=yes | tier=4]
  - **Instruction:** Thirty conditions written by people are evaluated and each is read back by its writer.

**Expiration:** Results expire when the allowlist changes; a tier's result otherwise stands.

**Solution ids:**
- [evaluate-a-condition](#evaluate-a-condition) (Evaluate a condition)

**Measuring solution ids:**
- [measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share) (Measure the share of tries that turned out right)

**Parameters:**

- **Measure the share of tries that turned out right** ([measure-success-share](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share))
  - **Question:** What counts as a try, and what makes one turn out right?
  - **Answer:** Right outcome: the expression is evaluated as a person expects, or is refused unrun when it is unsafe. Holder: code.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Command, Parent metric ids, Run policy ids.
