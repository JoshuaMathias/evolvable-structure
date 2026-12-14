# Records of ownership_map

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's structure tools](../RECORDS.md#structure)

## Solutions

### ownership-map

<!-- esoi-base: name=3905d755 description=da160848 purpose=a5be1ece approach=df15839f application_question=e75d60b9 out_of_scope=25bcd7b2 measures_of_success=998fe460 milestones=1daeb032 knowledge=4f242052 tags=7f0bd032 parameters=24d5e097 inputs=d45de118 outputs=79c8cddd effects=903ea500 usage_notes=475fa6bc problem_ids=fabf7b9e ideal_ids=852df924 metric_ids=bb13f5e4 interface_name=db20f0bd implementations=f2a23e9f selected=53e3914f authoritative_metric_id=bb13f5e4 delegates_to=dd5b36fd change_driver=f0371d4d ideal_ids_limitations=77a57f11 -->

> Chosen now: [Component rows](#ownership-mapcomponent-rows) (it is the one selected). The metric's leader is `live_checker`.

**Name**: Ownership Map

**Description**: Everything that exists under an intent serves a solution, and says which. Each part of what is built is assigned to one owner, and each owner to the solutions it serves, so any part leads to the problems and ideals that justify it. A part that leads nowhere is evident at once and can be removed as a routine decision, without fear of what it might have been for. The same trace runs the other way: from a solution to everything that exists for it, which is what must be understood, and what may be affected, when that solution changes.

**Purpose**: Give every part of what is built a known purpose.

**Approach**: Assign each part of what is built to one owner and each owner to the solutions it serves, so that everything is traced to a problem and an ideal and what serves no solution is evident.

**Application question**: How will each part of what you build be traced to the solution it serves?

**Out of scope**: What a part does, or how well; this solution says only what the part is for. It's also not the decision to remove a part that serves no solution, which stays with the intent owner.

**Measures of success**: The share of what is built that is traced, through a solution it serves, to a problem and an ideal.

**Milestones**:
1. In sample projects covering every way foreseen that a part can lose its purpose (owned by nothing, owned twice, owned by what serves no solution), every such part is reported and no traced part is. [met: 2026-10-26]
2. In all of 7 diverse real intents, every part is traced to a problem and an ideal, with less effort to keep the trace than with the best available baseline way of assigning ownership.
3. All of 5 humans, asked why each of 30 parts of an unfamiliar intent exists, answer correctly from the trace alone, and any part one of them could not explain has been addressed and re-evaluated on the same person if available.

**Knowledge**:
- Why each part exists stays known only when the link from a need to what fulfills it is kept as the work is done, since it is rarely recovered afterwards. *(evidence; Gotel and Finkelstein, An Analysis of the Requirements Traceability Problem, 1994)* <!-- k-ownership-map-1 -->
- Parts with one clear owner have fewer defects than parts that many touch and none owns. *(evidence; Bird, Nagappan, Murphy, Gall and Devanbu, Don't Touch My Code! Examining the Effects of Ownership on Software Quality, 2011)* <!-- k-ownership-map-2 -->
- Dependencies that point from what is particular toward what is stable keep a change to one part from spreading to the rest. *(theory; The dependency rule: Martin, Clean Architecture, 2017)* <!-- k-ownership-map-3 -->
- Everything implemented falls under a solution. *(assumption; Chosen by the author; principle 2 in the skill (comprehensiveness))* <!-- k-ownership-map-4 -->

**Tags**: [{"tag": "root-structure", "risk_ids": ["prob-dependents-unaware-of-change"]}]

**Parameters**: The order of layers, and the size ceiling of a module.

**Inputs**: The files of the project and its components.

**Outputs**: For each file, the component that owns it and the solutions it serves; the generated index of components.

**Effects**: None.

**Usage notes**: A new file joins a component in the same change; a file that fits no solution is a sign that it should go.

**Problem ids**:
- [prob-purposeless-oversized-code](../RECORDS.md#prob-purposeless-oversized-code) (Purpose untraceable)
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

**Ideal ids**:
- [ideal-purposeful-code](../RECORDS.md#ideal-purposeful-code) (Evident purpose)
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)
  - **Limitations**: Whether the purpose a part is traced to is understood as its intent owner means it is outside the measurement, which observes that the trace exists.

**Metric ids**:
- [metric-trace-completeness](#metric-trace-completeness) (Trace completeness)

**Interface name**: OwnershipMapping

**Implementations**:
- [component-rows](#ownership-mapcomponent-rows) (Component rows)
- [inferred-from-imports](#ownership-mapinferred-from-imports) (Ownership inferred from imports and declarations)

**Selected**: [component-rows](#ownership-mapcomponent-rows) (Component rows)

**Authoritative metric id**: [metric-trace-completeness](#metric-trace-completeness) (Trace completeness)

**Delegates to**:
- [intent-registry](../intent_registry/RECORDS.md#intent-registry) (Intent Registry)
- [structure-budget](../structure_budget/RECORDS.md#structure-budget) (Structure Budget)

**Change driver**: the system's own data model or code

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### ownership-map:component-rows

<!-- esoi-base: solution_id=d453eae8 name=a1de3048 description=ea0660b3 advantages=77d48c7e disadvantages=f355523d artifacts=5216ce2e -->

**Solution id**: [ownership-map](#ownership-map) (Ownership Map)

**Name**: Component rows

**Description**: One list names every component of what is built: the files it owns by pattern, its role, its layer and the solutions it serves. On each change every file is matched to exactly one component, and a file matched by none or by two, a component that serves no solution, and a pattern that matches nothing are each reported. An index of components is generated from the list for readers.

**Advantages**: Because ownership is stated explicitly in one small list, anyone can read why a part exists without tools, and a new part must be given a purpose before the change that adds it passes. Because a pattern covers many files, most new files are owned without any edit.

**Disadvantages**: The patterns are kept by hand and must follow files as they move. A file can match a pattern and still not serve what its component says. It traces the files of a repository; what an intent holds elsewhere is not traced.

**Artifacts**:
- [implementations/python/esoi/structure/ownership_map/interface.py::ComponentRows](interface.py) | the entry that reports each file's owner and the solutions it serves
- $ esoi check | matches every file to its component on each change
- The reference page component-documents | the list of components and the index generated from it

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### ownership-map:inferred-from-imports

<!-- esoi-base: solution_id=d453eae8 name=8a38af89 description=f5b4feb3 advantages=0392cb30 disadvantages=9b4ba8fe -->

**Solution id**: [ownership-map](#ownership-map) (Ownership Map)

**Name**: Ownership inferred from imports and declarations

**Description**: The solution each part serves is inferred from what the part declares about itself and from what depends on it, and only the parts that nothing declares or depends on are assigned by hand.

**Advantages**: Because ownership follows the dependencies that already exist, almost nothing is kept by hand and a moved part keeps its owner. The trace cannot fall behind what is built.

**Disadvantages**: An inference can be wrong without anyone noticing, since no one stated what was meant. Parts that nothing depends on, such as documents and data, still need assigning. A part reached from several solutions has no single evident owner.

> Not filled in (add a line such as `**Artifacts**: text` to fill one): Artifacts, Sub intent, Uses solution ids.

## Metrics

### metric-trace-completeness

<!-- esoi-base: name=e5320a9c purpose=dd0a2d63 record=b680a557 limitations=ed4223d0 cascading_conditionals=9cfb2e13 expiration=7ed6f6d5 solution_ids=d453eae8 command=a583cd0a parent_metric_ids=6954269e run_policy_ids=a8083038 cascading_conditionals_instruction=4e151597 cascading_conditionals_pass=d92dbc68 cascading_conditionals_when=2c3bec19 -->

**Name**: Trace completeness

**Purpose**: Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident.

**Record**: The share of the parts of what is built that are traced, through one owner and a solution, to a problem and an ideal, averaged over all intents evaluated.

**Limitations**: It sees that a part is assigned, not that the assignment is true: a part can be traced to a solution it does not serve. A purpose that was never specified cannot be traced to. It weighs every part equally, however much each matters.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- cases [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: A check with no cost that, in sample projects each with one known fault of ownership or none (a part with no owner, a part with two, an owner that serves no solution), every fault is reported and every sound project passes.
  - **Pass**: All pass.
  - **When**: After the idea tier passes.
- one-intent [sample=sample:1 | real=yes | gate=all-pass | tier=3 | by=either]
  - **Instruction**: Every part of one real intent is traced with the implementation and with the best available baseline way of assigning ownership, and the effort of keeping each trace is noted.
  - **Pass**: Every part is traced, with less effort than the baseline.
  - **When**: After the cases tier passes.
- seven-intents [sample=sample:7 | real=yes | gate=all-pass | tier=4 | by=either]
  - **Instruction**: Seven diverse real intents are traced in the same way, stopping at the first failure.
  - **Pass**: All pass.
  - **When**: After one intent passes.
- five-people [sample=sample:5 | real=yes | tier=final | by=human]
  - **Instruction**: Five people are each asked why thirty parts of an unfamiliar intent exist and answer from the trace alone; any part one of them could not explain is addressed and re-evaluated with the same person where available.
  - **When**: After seven intents pass.

**Expiration**: Results expire when the way a part is assigned to its owner changes; a tier's result otherwise stands.

**Solution ids**:
- [ownership-map](#ownership-map) (Ownership Map)

**Command**: esoi run own_every_file --impl live_checker

**Parent metric ids**:
- [metric-violation-detection](../structure_check/RECORDS.md#metric-violation-detection) (Violation detection)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
