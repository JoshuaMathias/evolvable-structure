# Specifications of structure_check

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../SPECS.md#structure)

## Problems

### prob-structure-rules-decay

<!-- esoi-base: name=02979502 description=ecc95e9d who_has_it=716c7af3 significance=7692b5f2 impediment=e9509ee0 constraints=b37ab4be workarounds=6ebff1a2 solution_ids=0d3190ab ideal_ids=808eae03 parent_problem_ids=0b42a250 -->

**Name:** Structure rules decay

**Description:** The rules a structure depends on are followed by whoever knows them and broken by whoever comes next, and each departure goes unnoticed until others have built on it.

**Who has it:** Intent owners, and all who contribute to or build on the structure.

**Significance:** On one extreme, a structure gives its benefits only while it holds, and a rule broken once is copied until the structure exists in name only; on the other extreme, rules are enforced so heavily that those who contribute work around them.

**Impediment:** Those who contribute arrive without knowledge of the rules, AI most of all, rules multiply, and verification that is slow or often wrong is skipped.

**Constraints:** Verify every rule on each change, at a cost small enough that verification is not skipped. Report each departure with where it is and the next action to take. Report only what departs. Let an intent choose which rules apply to it and add its own.

**Workarounds:** Writing the rules down, review by someone who knows them, and periodic audits.

**Solution ids:**
- [structure-check](#structure-check) (Check the structure rules)
- [find-risk-tags](../../understanding/risk_tags/SPECS.md#find-risk-tags) (Find the risk tags)
- [apply-risk-tags](../../understanding/risk_tags/SPECS.md#apply-risk-tags) (Apply the risk tags)

**Ideal ids:**
- [ideal-structural-integrity](#ideal-structural-integrity) (Structural integrity)

**Parent problem ids:**
- [prob-work-does-not-last](../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-structural-integrity

<!-- esoi-base: name=d2c6bf2b principle=168571b9 state_description=adea1470 hints_of_measurement=025b68e8 problem_ids=ddb44d9a solution_ids=0d3190ab parent_ideal_ids=357834a0 -->

**Name:** Structural integrity

**Principle:** A structure gives its benefits only while it holds. A departure is least costly to mend at the moment it is made, and a structure known to be sound after every change can be built on without inspection.

**State description:** I am weaving on a loom whose pattern I did not design. When I pass a thread over where it should go under, a small bell on the frame sounds before my hand has left the shuttle, and a card beside it shows the row and the stroke to redo. I undo one pass and go on. The bell has never rung for a row that was right. Once I choose to break the pattern, for a border this cloth needs; I pin a note to that edge, and the bell lets it be. Months later the border is cut away, and the bell reminds me of my note. I take it down. When the cloth comes off the loom I do not look it over, and others are already sewing with it.

**Hints of measurement:** The share of departures from a structure's rules that are noticed when they are made approaches one, and the time from a departure to its mending and the share of reports that are false decline toward none, while what verification takes from each change stays small enough that it is never skipped.

**Problem ids:**
- [prob-structure-rules-decay](#prob-structure-rules-decay) (Structure rules decay)

**Solution ids:**
- [structure-check](#structure-check) (Check the structure rules)
- [find-risk-tags](../../understanding/risk_tags/SPECS.md#find-risk-tags) (Find the risk tags)
- [apply-risk-tags](../../understanding/risk_tags/SPECS.md#apply-risk-tags) (Apply the risk tags)

**Parent ideal ids:**
- [ideal-lasting-progress](../../SPECS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### structure-check

<!-- esoi-base: name=020a5911 approach=7605f7ce purpose=2cc91701 description=85200474 out_of_scope=67c41789 measures_of_success=cd64c24b milestones=86100164 knowledge=b483e02c tags=7f0bd032 parameters=1c97d26a inputs=c5572986 outputs=3d0000b2 effects=9ee7bb4d usage_notes=2e1423bb application_question=9fb14689 problem_ids=7fe26150 ideal_ids=6f0d89f0 metric_ids=e6f92f59 interface_name=30f7f6a4 implementations=13dee203 selected=bf05a287 authoritative_metric_id=6954269e ideal_ids_limitations=cf3c41de metric_ids_limitations=34edbe1f milestones_sentence=12593aae -->

> Chosen now: [Whole-Intent Rule Runner](#structure-checkrule-script) (it is the one selected and it leads the metric, 76 of 76 cases).

**Name:** Check the structure rules

**Approach:** Verify every rule of the structure on each change and report each departure with its place and next action, flagging any accepted exception that no longer applies.

**Purpose:** Keep a structure true to its own rules as it changes.

**Description:** A departure from a structure is cheapest to mend at the moment it is made, and it is noticed then only if something looks. Every rule of a structure is verified on each change, cheaply enough that verification is never skipped, and each departure is reported with where it is and the next action to take, so whoever made the change, human or AI, can mend it at once without waiting for a person to review it. What is sound is never reported, so a report is always worth reading. An exception is granted in the open with its reason, and is reported once it no longer applies. The rules that keep measured evidence honest, such as that a recorded result still describes what it measured and that a metric stays one criterion, are verified in the same way, so results can be trusted without anyone inspecting them. Each rule is verified independently of the others, so an intent chooses which rules apply to it and adds its own.

**Out of scope:** Whether a rule deserves to exist. It's also not the mending of what it reports; it gives whoever mends direction.

**Measures of success:** The share of departures from a structure's rules that are reported with their next action when they are made, with nothing sound reported, every outdated exception reported, and verification quick enough to run on every change.

**Milestones:**
- tier-departure-detection [metric=metric-violation-detection@tier-2 | met=2026-11-07]
  - **Sentence:** Tier 2 of Departure detection passes: every kind of departure foreseen, injected one at a time into a sound sample structure, is reported under the right rule and place, no sound sample is reported, an outdated exception is reported, and a structure of hundreds of parts is verified within the time a change allows.
- tier-passes-real [metric=metric-violation-detection@tier-3]
  - **Sentence:** Tier 3 passes: in 1 real intent, over 30 consecutive changes, every departure its owner later finds was reported when it was made, no report is judged false, and verification was skipped on no change.
- tier-passes-same [metric=metric-violation-detection@tier-4]
  - **Sentence:** Tier 4 passes: the same holds in all of 3 diverse real intents.
- final-tier-humans [metric=metric-violation-detection@tier-final]
  - **Sentence:** The final tier: all of 7 humans who contribute to an intent indicate that each report told them what to do next, and any report one of them found unclear or false has been addressed and re-evaluated on the same person if available.

**Knowledge:**
- A defect costs less to mend the sooner after its making it is found, so each change is verified when it is made. *(evidence; Boehm, Software Engineering Economics, 1981)* <!-- k-structure-check-1 -->
- The intended form of a system is kept only when it is verified automatically and continually, since a written description of it is soon departed from. *(perspective; Fitness functions: Ford, Parsons and Kua, Building Evolutionary Architectures, 2017)* <!-- k-structure-check-2 -->
- People act on automated reports only when nearly all of them are true and each says what to do, so nothing sound is reported and every report names its next action. *(evidence; Sadowski, Aftandilian, Eagle, Miller-Cushon and Jaspan, Lessons from Building Static Analysis Tools at Google, 2018)* <!-- k-structure-check-3 -->
- A visible departure left unrepaired invites the next one. *(perspective; Broken windows: Hunt and Thomas, The Pragmatic Programmer, 1999)* <!-- k-structure-check-4 -->
- Specifications make clear how to improve and what the next highest priority improvement is without further instruction, so iteration can be automated. *(assumption; Chosen by the author; principle 5 in the skill)* <!-- k-structure-check-5 -->

**Tags:** [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** rules (Which rules apply), rule_settings (The settings of each)

**Inputs:** intent (An intent, whose specifications and built work are checked)

**Outputs:** departures (Each departure from a rule, with the rule, where it is and what would resolve it)

**Effects:** holds_back_change (Holds back a change that breaks a rule, where it is set to)

**Usage notes:** Verify on every change, before it is kept, and resolve or justify each departure where it is reported.

**Application question:** What intent should be checked, and what rules should its structure keep?

**Problem ids:**
- [prob-structure-rules-decay](#prob-structure-rules-decay) (Structure rules decay)
- [prob-purposeless-oversized-code](../SPECS.md#prob-purposeless-oversized-code) (Purpose untraceable)
- [prob-progress-waits-on-people](../../SPECS.md#prob-progress-waits-on-people) (Progress waits on people)
- [prob-measurements-untrusted](../../optimization/SPECS.md#prob-measurements-untrusted) (Results untrusted)
- [prob-metric-measures-a-stand-in](../../optimization/SPECS.md#prob-metric-measures-a-stand-in) (Metric measures a stand-in)

**Ideal ids:**
- [ideal-structural-integrity](#ideal-structural-integrity) (Structural integrity)
- [ideal-self-evolving-structure](../../SPECS.md#ideal-self-evolving-structure) (Self-sustaining progress)
  - **Limitations:** Whether a reported departure is then mended without instruction is outside the measurement, which ends at the report.
- [ideal-trustworthy-evidence](../../optimization/SPECS.md#ideal-trustworthy-evidence) (Trustworthy evidence)
  - **Limitations:** Trust in measured evidence as a whole is outside the measurement, which observes only departures from the rules that guard it.

**Metric ids:**
- [metric-violation-detection](#metric-for-check-the-structure-rules-violation-detection)
- [metric-check-dependability](#metric-for-check-the-structure-rules-check-dependability)
  - **Limitations:** It measures only the time verification takes from a change; what is found is measured by Departure detection.

**Interface name:** StructureChecking

**Implementations:**
- [rule-script](#structure-checkrule-script) (Whole-Intent Rule Runner)
- [linter-plugins](#structure-checklinter-plugins) (Rules inside Tools Already in Use)
- [prose-rules](#structure-checkprose-rules) (Rules in Prose)

**Selected:** [rule-script](#structure-checkrule-script) (Whole-Intent Rule Runner)

**Authoritative metric id:** [metric-violation-detection](#metric-for-check-the-structure-rules-violation-detection)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### structure-check:rule-script

<!-- esoi-base: name=04803cb6 description=8f6406d4 advantages=c27dd4cc disadvantages=77b0dde9 artifacts=7647bc60 solution_id=a5ee610b uses_solution_ids=9dc7f4f1 -->

**Name:** Whole-Intent Rule Runner

**Description:** One runner applies every rule, each written as an independent numbered rule to a common interface, to the whole of an intent at once: its files, its specifications, its recorded results and its granted exceptions. Each finding is led by its rule and place and states the next action. Rules whose inputs have not changed since the last run are not run again, so the whole check stays quick enough to run on every change. An intent disables rules, sets their limits and adds rules of its own, and an exception that no longer applies is itself reported.

**Advantages:** Because one runner sees the whole intent, a rule can compare specifications with what is built, which a tool that reads one file at a time cannot. Because each rule is independent and written to one interface, an intent adds or removes one without touching the others.

**Disadvantages:** It is a tool of its own to maintain, and those who contribute must run it, since the tools they already use do not show its findings. A rule exists for it only once someone has written it in code.

**Artifacts:**
- [implementations/python/esoi/structure/structure_check/interface.py::RuleScript](interface.py) | the entry that runs every rule and returns the findings
- [implementations/python/esoi/structure/structure_check/rules/](rules) | the rules, one module per group
- $ esoi check | runs every rule on the project
- $ esoi rules | lists the rules and what each verifies
- The how-to page run-the-check-in-ci | how to run it on every change
- $ esoi run check_the_structure --impl live_checker | measures this implementation on its solution's metric

**Solution id:** [structure-check](#structure-check) (Check the structure rules)

**Uses solution ids:**
- [intent-registry](../intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [ownership-map](../ownership_map/SPECS.md#ownership-map) (Map parts to purposes)
- [template-sync](../intent_registry/template_sync/SPECS.md#template-sync) (Follow the specification template)
- [structure-quality](../structure_quality/SPECS.md#structure-quality) (Assess how a structure divides work)
- [readable-specs](../../understanding/readable_specs/SPECS.md#readable-specs) (Display specifications readably)
- [specification-correction](../../understanding/specification_correction/SPECS.md#specification-correction) (Correct specifications in place)
- [review-tracker](../../understanding/review_tracker/SPECS.md#review-tracker) (Review intents with their results)
- [leaderboard](../../optimization/leaderboard/SPECS.md#leaderboard) (Compare implementations by metric)
- [implementation-selection](../../runtime/implementation_selection/SPECS.md#implementation-selection) (Select implementations by context)
- [evolve-python-code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### structure-check:linter-plugins

<!-- esoi-base: name=d548e294 description=71da8306 advantages=7deea122 disadvantages=f7208cb8 solution_id=a5ee610b -->

**Name:** Rules inside Tools Already in Use

**Description:** Each rule is written as a plugin of a checking tool that those who contribute already run, so departures appear where they already look: beside the line as it is written, and in the verification they already have.

**Advantages:** Because findings appear in tools already in use, there is nothing new to learn or run, and a departure is seen at the moment it is typed.

**Disadvantages:** Such tools read one file at a time, so a rule that compares a specification with what is built, or one part with another, cannot be expressed. Each tool reaches only the kind of file it was made for.

**Solution id:** [structure-check](#structure-check) (Check the structure rules)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids, Baseline.

## Baselines

### structure-check:prose-rules

<!-- esoi-base: name=77803275 description=402199ef advantages=487eb7c4 disadvantages=cd218f54 solution_id=a5ee610b baseline=d824a183 -->

**Name:** Rules in Prose

**Description:** The rules are written in a document, and those who contribute are expected to read and follow them, and a reviewer who knows the rules verifies every one of them on each change, by reading.

**Advantages:** Because nothing is built, a rule costs nothing to state or change, and it can express what no tool can verify. It applies to any intent, technical or not.

**Disadvantages:** A rule is followed only by whoever read and remembered it, which an AI that begins without memory has not. A departure is found only when a reviewer notices it, by which time it may have been copied.

**Solution id:** [structure-check](#structure-check) (Check the structure rules)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Check the structure rules (violation-detection)

<!-- esoi-base: purpose=801997a9 cascading_conditionals=d6a5905c formula=0099c5fa expiration=79712f6d solution_ids=a5ee610b measuring_solution_ids=554efb0d parameters=a088100d command=eb9687c0 parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=a1b96c15 cascading_conditionals_pass=af365341 cascading_conditionals_when=72c04b0a -->

**Metric id:** metric-violation-detection · **Measures:** [structure-check](#structure-check)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of cases judged rightly, over all cases evaluated: a departure reported under the right rule and place, a sound structure passed unreported, an outdated exception reported, and verification finished within the time a change allows.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would let a departure from a structure's rules be noticed when it is made, with nothing sound reported and at a cost every change can afford, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost in which each foreseen departure is injected alone into a sound sample structure, sound samples and an exception that no longer applies are verified, and a structure of hundreds of parts is verified on a first run and on a repeated one.
  - **Pass:** Every departure is reported under the right rule and place, every sound sample passes unreported, the outdated exception is reported, and the large structure is verified within the time ceiling its case sets.
  - **When:** After the idea tier passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction:** One real intent is followed through thirty consecutive changes; its owner judges every report true or false, and a departure the owner finds later, or a change on which verification was skipped for its cost, counts as missed.
  - **Pass:** None missed and none false.
  - **When:** After the cases tier passes.
- three-intents [sample=sample:3 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction:** Three diverse real intents are followed in the same way, stopping at the first failure.
  - **Pass:** None missed and none false in all three.
  - **When:** After one intent passes.
- seven-people [sample=sample:7 | real=yes | tier=final | by=human]
  - **Instruction:** Seven people who contribute to an intent indicate whether each report told them what to do next; any report one of them found unclear or false is addressed and re-evaluated with the same person where available.
  - **When:** After three intents pass.

**Expiration:** Results expire when a rule is added, removed or changed; a tier's result otherwise stands.

**Solution ids:**
- [structure-check](#structure-check) (Check the structure rules)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: structures each holding one injected departure from a rule, sound structures, outdated exceptions, and a structure of hundreds of parts timed. Pass rule: a case passes when a departure is reported under the right rule and place, a sound structure is passed unreported, an outdated exception is reported, and verification finishes within the time a change allows. Ensures: Ensures a departure from a structure's rules is noticed when it is made, nothing sound is reported, and verification stays affordable on every change. Limits: At its first tiers it sees only the kinds of departure someone foresaw and injected, so how often real work departs in ways no rule names is not seen. It does not see whether a rule deserves to exist. Whether a report tells its reader what to do next is seen only when people are asked.

**Command:** esoi run check_the_structure --impl live_checker

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.

### Metric for Check the structure rules (check-dependability)

<!-- esoi-base: purpose=4ccfdaf3 cascading_conditionals=44430ddd formula=702936b7 expiration=79712f6d solution_ids=a5ee610b measuring_solution_ids=e79d7745 parameters=21d730d9 command=eb9687c0 parent_metric_ids=6954269e run_policy_ids=a8083038 cascading_conditionals_instruction=c9583565 cascading_conditionals_pass=eae26a54 cascading_conditionals_when=9e9e930a -->

**Metric id:** metric-check-dependability · **Measures:** [structure-check](#structure-check)

**Formula:** [(measurement-harness.Passed share, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Meter case resources** ([resource-metering](../../optimization/measurement_harness/resource_metering/SPECS.md#resource-metering)): Keep every case within the time and money a person will accept, so readers can trust a measurement's cost was checked.

**Purpose:** The time verification of a structure of hundreds of parts takes, the longer of a first run and a repeated one.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would keep verification of a structure quick enough to run on every change, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost in which a structure of hundreds of parts is verified on a first run and on a repeated one.
  - **Pass:** Both runs finish within the time ceiling the case sets.
  - **When:** After the idea tier passes.

**Expiration:** Results expire when a rule is added, removed or changed; a tier's result otherwise stands.

**Solution ids:**
- [structure-check](#structure-check) (Check the structure rules)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)
- [resource-metering](../../optimization/measurement_harness/resource_metering/SPECS.md#resource-metering) (Meter case resources)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: a structure of hundreds of parts, verified on a first run and on a repeated one. Pass rule: the result is the longer of the two times, and the case fails when it exceeds the bound. Ensures: Ensures verifying a structure stays quick enough that it is run on every change. Limits: A sample structure is smaller and simpler than a real one, so verification can take longer in real work. It does not see how often verification is skipped.
- **Meter case resources** ([resource-metering](../../optimization/measurement_harness/resource_metering/SPECS.md#resource-metering))
  - **Question:** What is the most seconds and the most dollars one case may cost, and how many runs and which prices should settle it?
  - **Answer:** The seconds verification takes on a structure of hundreds of parts, first run and repeat, with the bound set at the time beyond which people begin to skip verification on a change; model calls and money are not spent.

**Command:** esoi run check_the_structure --impl live_checker

**Parent metric ids:**
- [metric-violation-detection](#metric-for-check-the-structure-rules-violation-detection)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
