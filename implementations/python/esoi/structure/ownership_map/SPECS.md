# Specifications of ownership_map

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Structure Tools](../SPECS.md#structure)

## Solutions

### ownership-map

<!-- esoi-base: name=675a75dd approach=73d94c6d purpose=a5be1ece description=2165d197 out_of_scope=25bcd7b2 measures_of_success=998fe460 milestones=9a6a25a1 knowledge=20a2ccd1 tags=7f0bd032 parameters=03fd4fb5 inputs=f32353c0 outputs=894c7629 effects=903ea500 usage_notes=738526a4 application_question=9ba8c572 problem_ids=d205da22 ideal_ids=852df924 metric_ids=bb13f5e4 interface_name=db20f0bd implementations=f2a23e9f selected=53e3914f authoritative_metric_id=bb13f5e4 ideal_ids_limitations=77a57f11 milestones_sentence=e0a81534 -->

> Chosen now: [Written List of Groups](#ownership-mapcomponent-rows) (it is the one selected and the metric determines it best, 16 of 16 cases).

**Name:** Map parts to purposes

**Approach:** Tie each part of what is built to the solutions it serves, so that every part is traced to a problem and an ideal.

**Purpose:** Give every part of what is built a known purpose.

**Description:** Everything that exists under an intent serves a solution, and says which. Each part of what is built is tied to the solutions it serves, and each group states the solutions it serves, so any part leads to the problems and ideals that justify it. A part that leads nowhere is evident at once and can be removed as a routine decision, without fear of what it might have been for. The same trace runs the other way: from a solution to everything that exists for it, which is what must be understood, and what may be affected, when that solution changes.

**Out of scope:** What a part does, or how well; this solution says only what the part is for. It's also not the decision to remove a part that serves no solution, which stays with the intent owner.

**Measures of success:** The share of what is built that is traced, through a solution it serves, to a problem and an ideal.

**Milestones:**
- tier-trace-completeness [metric=metric-trace-completeness@tier-2 | met=2026-10-26]
  - **Sentence:** Tier 2 of Trace completeness passes: in sample projects covering every way foreseen that a part can lose its purpose (a part in no group, a part in two, a group that serves no solution), every such part is reported and no traced part is.
- tier-passes-real [metric=metric-trace-completeness@tier-3]
  - **Sentence:** Tier 3 passes: in 1 real intent every part is traced to a problem and an ideal, with less effort to keep the trace than with the best available baseline.
- tier-passes-same [metric=metric-trace-completeness@tier-4]
  - **Sentence:** Tier 4 passes: the same holds in all of 7 diverse real intents.
- final-tier-humans [metric=metric-trace-completeness@tier-final]
  - **Sentence:** The final tier: all of 5 humans, asked why each of 30 parts of an unfamiliar intent exists and which parts a change to one of its solutions would touch, answer correctly from the trace alone, and any answer one of them could not give has been addressed and re-evaluated on the same person if available.

**Knowledge:**
- The link from a need to what fulfills it is rarely recovered after the work is done, so a part is given its purpose in the change that makes it. *(evidence; Gotel and Finkelstein, An Analysis of the Requirements Traceability Problem, 1994)* <!-- k-ownership-map-1 -->
- Everything implemented falls under a solution. *(assumption; Chosen by the author; principle 2 in the skill (comprehensiveness))* <!-- k-ownership-map-4 -->

**Tags:** [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters:** built_parts (Which parts count as built)

**Inputs:** parts (The parts of what is built), groups (The groups that state which solutions they serve)

**Outputs:** part_ownership (For each part, its group and the solutions it serves), solution_parts (For each solution, the parts that exist for it)

**Effects:** None.

**Usage notes:** A new part joins a group in the same change; a part that fits no solution is a sign that it should go.

**Application question:** What counts as built in your work, and what solutions does each part of it serve?

**Problem ids:**
- [prob-purposeless-oversized-code](../SPECS.md#prob-purposeless-oversized-code) (Purpose untraceable)
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)
- [prob-change-reach-unknown](../SPECS.md#prob-change-reach-unknown) (Reach of a change unknown)

**Ideal ids:**
- [ideal-purposeful-code](../SPECS.md#ideal-purposeful-code) (Evident purpose)
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)
  - **Limitations:** Whether the purpose a part is traced to is understood as its intent owner means it is outside the measurement, which observes that the trace exists.

**Metric ids:**
- [metric-trace-completeness](#metric-for-map-parts-to-purposes)

**Interface name:** OwnershipMapping

**Implementations:**
- [component-rows](#ownership-mapcomponent-rows) (Written List of Groups)
- [inferred-from-imports](#ownership-mapinferred-from-imports) (Purpose Inferred from Dependence and Declarations)

**Selected:** [component-rows](#ownership-mapcomponent-rows) (Written List of Groups)

**Authoritative metric id:** [metric-trace-completeness](#metric-for-map-parts-to-purposes)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### ownership-map:component-rows

<!-- esoi-base: name=34f3d8c3 description=9332f81c advantages=f419670c disadvantages=f355523d artifacts=b60769ce solution_id=d453eae8 uses_solution_ids=91456e90 -->

**Name:** Written List of Groups

**Description:** One list names every group of parts as a component: the files it holds, by pattern, and the solutions it serves. On each change every file is matched to exactly one component, and a file matched by none or by two, a component that serves no solution, and a pattern that no file matches are each reported. An index of components is generated from the list for readers.

**Advantages:** Because the trace is stated explicitly in one small list, anyone can read why a part exists without tools, and a new part must be given a purpose before the change that adds it passes. Because a pattern covers many files, most new files are placed without any edit.

**Disadvantages:** The patterns are kept by hand and must follow files as they move. A file can match a pattern and still not serve what its component says. It traces the files of a repository; what an intent holds elsewhere is not traced.

**Artifacts:**
- [implementations/python/esoi/structure/ownership_map/interface.py::ComponentRows](interface.py) | the entry that reports each file's component and the solutions it serves
- $ esoi check | matches every file to its component on each change
- The reference page component-documents | the list of components and the index generated from it
- $ esoi run own_every_file --impl live_checker | measures this implementation on its solution's metric

**Solution id:** [ownership-map](#ownership-map) (Map parts to purposes)

**Uses solution ids:**
- [intent-registry](../intent_registry/SPECS.md#intent-registry) (Hold intent specifications)
- [evolve-python-code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### ownership-map:inferred-from-imports

<!-- esoi-base: name=eb0d4b52 description=f5b4feb3 advantages=10e36a43 disadvantages=8cb04534 solution_id=d453eae8 -->

**Name:** Purpose Inferred from Dependence and Declarations

**Description:** The solution each part serves is inferred from what the part declares about itself and from what depends on it, and only the parts that nothing declares or depends on are assigned by hand.

**Advantages:** Because the trace follows the dependencies that already exist, almost nothing is kept by hand and a moved part keeps its purpose. The trace falls behind only for the parts assigned by hand.

**Disadvantages:** An inference can be wrong without anyone noticing, since no one stated what was meant. Parts that nothing depends on, such as documents and data, still need assigning. A part reached from several solutions has no single evident purpose.

**Solution id:** [ownership-map](#ownership-map) (Map parts to purposes)

> Not filled in (add a line such as `**Artifacts:** text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### Metric for Map parts to purposes

<!-- esoi-base: purpose=299a02a5 cascading_conditionals=9cfb2e13 formula=0099c5fa expiration=fdf6e9ea solution_ids=d453eae8 measuring_solution_ids=554efb0d parameters=4d9a12b0 command=a583cd0a parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=193f0e62 cascading_conditionals_pass=8ec5dc8c cascading_conditionals_when=2c3bec19 -->

**Metric id:** metric-trace-completeness · **Measures:** [ownership-map](#ownership-map)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of the parts of what is built that are traced, through a solution they serve, to a problem and an ideal, averaged over all intents evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would trace everything built under an intent to the problem and ideal it serves, so that what serves no solution is evident, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost in which sample projects, each sound or with one known fault of the trace (a part in no group, a part in two, a group that serves no solution), are traced.
  - **Pass:** Every fault is reported, and every sound project passes unreported.
  - **When:** After the idea tier passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction:** Every part of one real intent is traced with the implementation and with the best available baseline way of keeping a trace, and the effort of keeping each is noted.
  - **Pass:** Every part is traced, with less effort than the baseline.
  - **When:** After the cases tier passes.
- seven-intents [sample=sample:7 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction:** Seven diverse real intents are traced in the same way, stopping at the first failure.
  - **Pass:** All pass.
  - **When:** After one intent passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction:** Five people are each asked why thirty parts of an unfamiliar intent exist, and which parts a change to one of its solutions would touch, and answer from the trace alone; any answer one of them could not give is addressed and re-evaluated with the same person where available.
  - **When:** After seven intents pass.

**Expiration:** Results expire when the way a part is given its group changes; a tier's result otherwise stands.

**Solution ids:**
- [ownership-map](#ownership-map) (Map parts to purposes)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: intents with the parts of what is built, some parts traced to a problem and an ideal through a solution they serve and some not. Pass rule: a part passes when it is traced, through a solution it serves, to a problem and an ideal; the value is the share of parts traced, averaged over intents. Ensures: Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident. Limits: It sees that a part is assigned, not that the assignment is true: a part can be traced to a solution it does not serve. A purpose that was never specified cannot be traced to. It weighs every part equally, however much each matters.

**Command:** esoi run own_every_file --impl live_checker

**Parent metric ids:**
- [metric-evolvability](../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
