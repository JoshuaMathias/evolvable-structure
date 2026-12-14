# Records of structure_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../RECORDS.md#structure)

## Problems

### prob-structure-rules-decay

<!-- esoi-base: name=02979502 description=ecc95e9d who_has_it=716c7af3 significance=7692b5f2 impediment=e9509ee0 constraints=b37ab4be workarounds=6ebff1a2 solution_ids=a5ee610b ideal_ids=7e43951a parent_problem_ids=0b42a250 -->

**Name**: Structure rules decay

**Description**: The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.

**Who has it**: Intent owners, and all who contribute to or build on the structure.

**Significance**: On one extreme, a structure gives its benefits only while it holds, and a rule broken once is copied until the structure exists in name only; on the other extreme, rules are enforced so heavily that those who contribute work around them.

**Impediment**: Those who contribute arrive without knowledge of the rules, AI most of all, rules multiply, and verification that is slow or often wrong is skipped.

**Constraints**: Verify every rule on each change, at a cost small enough that verification is not skipped. Report each departure with where it is and the next action to take. Report only what departs. Let an intent choose which rules apply to it and add its own.

**Workarounds**: Writing the rules down, review by someone who knows them, and periodic audits.

**Solution ids**:
- [structure-check](#structure-check) (Structure check)

**Ideal ids**:
- [ideal-self-evolving-structure](../../RECORDS.md#ideal-self-evolving-structure) (Self-sustaining progress)

**Parent problem ids**:
- [prob-work-does-not-last](../../RECORDS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Solutions

### structure-check

<!-- esoi-base: name=081a8322 description=d0e609fc purpose=2cc91701 approach=7605f7ce application_question=44399a5a out_of_scope=820ca0a8 measures_of_success=41029b2e milestones=bd1f0b51 knowledge=b483e02c tags=28426f6a parameters=f6a66951 inputs=6e5ae616 outputs=796cd446 effects=bb6ce4bc usage_notes=4a7c7f2d problem_ids=ece9f64b ideal_ids=adaf6a29 metric_ids=e6f92f59 interface_name=30f7f6a4 implementations=13dee203 selected=bf05a287 authoritative_metric_id=6954269e delegates_to=bd0c89f3 change_driver=f0371d4d ideal_ids_limitations=cf3c41de metric_ids_limitations=b5a34da1 -->

> Chosen now: [Rule script](#structure-checkrule-script) (it is the one selected). The metric's leader is `live_checker`.

**Name**: Structure check

**Description**: A structure gives its benefits only while it holds, and it holds only if a departure from it is noticed when it is made. Every rule of a structure is verified on each change, cheaply enough that verification is never skipped, and each departure is reported with where it is and the next action to take, so whoever made the change, human or AI, can mend it at once without further instruction. What is sound is never reported, so a report is always worth reading. An exception is granted in the open with its reason, and is reported once it no longer applies. Each rule is verified independently of the others, so an intent chooses which rules apply to it and adds its own.

**Purpose**: Keep a structure true to its own rules as it changes.

**Approach**: Verify every rule of the structure on each change and report each departure with its place and next action, flagging any accepted exception that no longer applies.

**Application question**: How will a departure from your structure's rules be noticed when it is made?

**Out of scope**: Whether a rule deserves to exist, and the quality of what the rules do not cover. It's also not the mending of what it reports; it gives whoever mends direction.

**Measures of success**: The share of departures from a structure's rules that are reported with their next action when they are made, with nothing sound reported.

**Milestones**:
1. Every kind of departure foreseen, injected one at a time into a sound sample structure, is reported under the right rule and place, and no sound sample is reported. [met: 2026-10-26]
2. In 3 diverse real intents, over 30 consecutive changes each, every departure their owners later find was reported when it was made, and no report is judged false.
3. All of 7 humans who contribute to an intent indicate that each report told them what to do next, and any report one of them found unclear or false has been addressed and re-evaluated on the same person if available.

**Knowledge**:
- A defect costs less to mend the sooner after its making it is found, so each change is verified when it is made. *(evidence; Boehm, Software Engineering Economics, 1981)* <!-- k-structure-check-1 -->
- The intended form of a system is kept only when it is verified automatically and continually, since a written description of it is soon departed from. *(perspective; Fitness functions: Ford, Parsons and Kua, Building Evolutionary Architectures, 2017)* <!-- k-structure-check-2 -->
- People act on automated reports only when nearly all of them are true and each says what to do, so nothing sound is reported and every report names its next action. *(evidence; Sadowski, Aftandilian, Eagle, Miller-Cushon and Jaspan, Lessons from Building Static Analysis Tools at Google, 2018)* <!-- k-structure-check-3 -->
- A visible departure left unrepaired invites the next one. *(perspective; Broken windows: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-structure-check-4 -->
- Specifications make clear how to improve and what the next highest priority improvement is without further instruction, so iteration can be automated. *(assumption; Chosen by the author; principle 5 in the skill)* <!-- k-structure-check-5 -->

**Tags**: [{"tag": "low-quality-code", "risk_ids": ["prob-structure-rules-decay"]}]

**Parameters**: Strict mode; the rules to disable; the plugins to load; the settings of individual rules.

**Inputs**: The project: its files, its specifications, its recorded results, its exceptions and its configuration.

**Outputs**: A list of findings, each led by its rule and place with the next action, and an exit code.

**Effects**: Stops a commit or a test run that departs from a rule.

**Usage notes**: `esoi check` runs every rule and `esoi rules` lists them. A new rule is a rule group written to the rule interface, never a change to the runner.

**Problem ids**:
- [prob-structure-rules-decay](#prob-structure-rules-decay) (Structure rules decay)
- [prob-purposeless-oversized-code](../RECORDS.md#prob-purposeless-oversized-code) (Purpose untraceable)
- [prob-measurements-untrusted](../../optimization/RECORDS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../optimization/RECORDS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids**:
- [ideal-self-evolving-structure](../../RECORDS.md#ideal-self-evolving-structure) (Self-sustaining progress)
  - **Limitations**: Whether a reported departure is then mended without instruction is outside the measurement, which ends at the report.
- [ideal-trustworthy-evidence](../../optimization/RECORDS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
  - **Limitations**: Trust in measured evidence as a whole is outside the measurement, which observes only departures from the rules that guard it.

**Metric ids**:
- [metric-violation-detection](#metric-violation-detection) (Violation detection)
- [metric-check-dependability](#metric-check-dependability) (Check dependability)
  - **Limitations**: It measures whether verification can be trusted and afforded on every change, not how many departures are found.

**Interface name**: StructureChecking

**Implementations**:
- [rule-script](#structure-checkrule-script) (Rule script)
- [linter-plugins](#structure-checklinter-plugins) (Rules as linter plugins)
- [prose-rules](#structure-checkprose-rules) (Rules in prose)

**Selected**: [rule-script](#structure-checkrule-script) (Rule script)

**Authoritative metric id**: [metric-violation-detection](#metric-violation-detection) (Violation detection)

**Delegates to**:
- [structure-budget](../structure_budget/RECORDS.md#structure-budget) (Structure budget)
- [ownership-map](../ownership_map/RECORDS.md#ownership-map) (Ownership map)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### structure-check:rule-script

<!-- esoi-base: solution_id=a5ee610b name=e60c4633 description=8f6406d4 advantages=9e33cd63 disadvantages=77b0dde9 artifacts=168f3feb uses_solution_ids=229c77ff -->

**Solution id**: [structure-check](#structure-check) (Structure check)

**Name**: Rule script

**Description**: One runner applies every rule, each written as an independent numbered rule to a common interface, to the whole of an intent at once: its files, its specifications, its recorded results and its granted exceptions. Each finding is led by its rule and place and states the next action. Rules whose inputs have not changed since the last run are not run again, so the whole check stays quick enough to run on every change. An intent disables rules, sets their limits and adds rules of its own, and an exception that no longer applies is itself reported.

**Advantages**: Because one runner sees the whole intent, a rule can compare specifications with what is built, which a tool that reads one file at a time cannot. Because each rule is independent and written to one interface, an intent adds or removes one without touching the others. Because findings name the next action, AI can mend what is reported without instruction.

**Disadvantages**: It is a tool of its own to maintain, and those who contribute must run it, since the tools they already use do not show its findings. A rule exists for it only once someone has written it in code.

**Artifacts**:
- [implementations/python/esoi/structure/structure_check/interface.py::RuleScript](interface.py) | the entry that runs every rule and returns the findings
- [implementations/python/esoi/structure/structure_check/rules/](rules) | the rules, one module per group
- $ esoi check | runs every rule on the project
- $ esoi rules | lists the rules and what each verifies
- The how-to page run-the-check-in-ci | how to run it on every change

**Uses solution ids**:
- [ownership-map](../ownership_map/RECORDS.md#ownership-map) (Ownership map)
- [template-sync](../intent_registry/template_sync/RECORDS.md#template-sync) (Template sync)
- [structure-quality](../structure_quality/RECORDS.md#structure-quality) (Structure quality)
- [readable-records](../../understanding/readable_records/RECORDS.md#readable-records) (Readable specifications)
- [specification-correction](../../understanding/specification_correction/RECORDS.md#specification-correction) (Specification correction)
- [review-tracker](../../understanding/review_tracker/RECORDS.md#review-tracker) (Review tracker)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent.

### structure-check:linter-plugins

<!-- esoi-base: solution_id=a5ee610b name=ddb47053 description=71da8306 advantages=7deea122 disadvantages=f7208cb8 -->

**Solution id**: [structure-check](#structure-check) (Structure check)

**Name**: Rules as linter plugins

**Description**: Each rule is written as a plugin of a checking tool that those who contribute already run, so departures appear where they already look: beside the line as it is written, and in the verification they already have.

**Advantages**: Because findings appear in tools already in use, there is nothing new to learn or run, and a departure is seen at the moment it is typed.

**Disadvantages**: Such tools read one file at a time, so a rule that compares a specification with what is built, or one part with another, cannot be expressed. Each tool reaches only the kind of file it was made for.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

### structure-check:prose-rules

<!-- esoi-base: solution_id=a5ee610b name=3d08c9f0 description=edb694dd advantages=487eb7c4 disadvantages=cd218f54 -->

**Solution id**: [structure-check](#structure-check) (Structure check)

**Name**: Rules in prose

**Description**: The rules are written in a document, and those who contribute are expected to read and follow them, with review by someone who knows the rules as the verification.

**Advantages**: Because nothing is built, a rule costs nothing to state or change, and it can express what no tool can verify. It applies to any intent, technical or not.

**Disadvantages**: A rule is followed only by whoever read and remembered it, which an AI that begins without memory has not. A departure is found only when a reviewer notices it, by which time it may have been copied.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-violation-detection

<!-- esoi-base: name=fd43eeb8 purpose=16e55237 record=f3d20a08 limitations=51a4a675 cascading_conditionals=d6a5905c expiration=79712f6d solution_ids=a5ee610b command=eb9687c0 parent_metric_ids=087b8f57 run_policy_ids=a8083038 cascading_conditionals_instruction=59931553 cascading_conditionals_pass=7ad8d2a8 cascading_conditionals_when=72c04b0a -->

**Name**: Violation detection

**Purpose**: Ensures a departure from a structure's rules is noticed when it is made, with its next action, and that nothing sound is reported.

**Record**: The share of departures from a structure's rules that are reported under the right rule and place, with each sound structure that is reported counting against the share.

**Limitations**: At its first tiers it sees only the kinds of departure someone foresaw and injected, so how often real work departs in ways no rule names is not seen. It does not see whether a rule deserves to exist. A report that is right and unclear counts as right until people are asked.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that each foreseen departure, injected alone into a sound sample structure, is reported under the right rule and place, and that every sound sample passes unreported.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction**: One real intent is followed through thirty consecutive changes; its owner judges every report true or false, and a departure the owner finds later counts as missed.
  - **Pass**: None missed and none false.
  - **When**: After the cases tier passes.
- three-intents [sample=sample:3 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction**: Three diverse real intents are followed in the same way, stopping at the first failure.
  - **Pass**: None missed and none false in all three.
  - **When**: After one intent passes.
- seven-people [sample=sample:7 | real=yes | tier=final | by=human]
  - **Instruction**: Seven people who contribute to an intent indicate whether each report told them what to do next; any report one of them found unclear or false is addressed and re-evaluated with the same person where available.
  - **When**: After three intents pass.

**Expiration**: Results expire when a rule is added, removed or changed; a tier's result otherwise stands.

**Solution ids**:
- [structure-check](#structure-check) (Structure check)

**Command**: esoi run check_the_structure --impl live_checker

**Parent metric ids**:
- [metric-check-dependability](#metric-check-dependability) (Check dependability)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

### metric-check-dependability

<!-- esoi-base: name=fc379935 purpose=ce724354 record=c8344114 limitations=d2ee6f24 cascading_conditionals=44430ddd expiration=79712f6d solution_ids=a5ee610b command=eb9687c0 parent_metric_ids=954550da run_policy_ids=a8083038 cascading_conditionals_instruction=62d34341 cascading_conditionals_pass=35ba7e70 cascading_conditionals_when=9e9e930a -->

**Name**: Check dependability

**Purpose**: Ensures verification of a structure can be trusted and afforded on every change: what is sound is never reported, an exception that no longer applies is reported, and the time verification takes stays small.

**Record**: The share of sound sample structures that pass unreported and of outdated exceptions that are reported, with the time verification takes on a large structure.

**Limitations**: A sample structure is smaller and simpler than a real one, so both false reports and time can be worse in real work. It does not see how often verification is skipped.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that every sound sample structure passes unreported, that an exception which no longer applies is reported, and that a structure of hundreds of parts is verified within a fixed time, on a first run and on a repeated one.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.

**Expiration**: Results expire when a rule is added, removed or changed; a tier's result otherwise stands.

**Solution ids**:
- [structure-check](#structure-check) (Structure check)

**Command**: esoi run check_the_structure --impl live_checker

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Application effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
