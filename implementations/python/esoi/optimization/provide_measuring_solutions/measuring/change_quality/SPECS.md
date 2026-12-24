# Specifications of change_quality

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Measuring Solutions](../SPECS.md#measuring)

## Problems

### prob-rule-known-and-not-met

<!-- esoi-base: name=2da4d362 description=1b6fb6a6 who_has_it=a10029a6 significance=f8a3ce1b impediment=442b40cc constraints=a7e00794 workarounds=61f3125c solution_ids=4af3b866 ideal_ids=800cf909 parent_problem_ids=0b42a250 -->

**Name:** A rule that is written and not met

**Description:** The rules that apply to a change are written down somewhere, and whoever makes the change is not told which they are, so a fault that a rule already forbids is made again.

**Who has it:** Whoever makes a change, and the owner who has to say the same thing twice.

**Significance:** On one extreme, everyone is expected to know every rule and nobody does; on the other extreme, every rule is judged on every change, and good work is stopped for house habits it never touched.

**Impediment:** The one who knows the rule is seldom the one who writes, and a list long enough to be complete is too long to read.

**Constraints:** Whoever writes and whoever judges read the same rules. A judge that is often wrong about a rule may not stop work with it.

**Workarounds:** An index of standards to be read first, and reviews that find the fault after the work is done.

**Solution ids:**
- [measure-change-quality](#measure-change-quality) (Measure change quality)

**Ideal ids:**
- [ideal-told-what-it-is-judged-by](#ideal-told-what-it-is-judged-by) (Foretold judgement)

**Parent problem ids:**
- [prob-work-does-not-last](../../../../SPECS.md#prob-work-does-not-last) (Short-lived work)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-told-what-it-is-judged-by

<!-- esoi-base: name=19421adf principle=aecc70c5 state_description=50745430 hints_of_measurement=bb1589ab problem_ids=6ab63935 solution_ids=4af3b866 parent_ideal_ids=357834a0 -->

**Name:** Foretold judgement

**Principle:** Work goes well when those who do it are told beforehand exactly what it will be judged by, and nothing that does not concern it.

**State description:** I sit down to change one thing. In front of me is a short list: whose work this is, the few rules that touch it, and what will be looked at when I finish. I write with the list beside me. When I am done, the same list comes back, and I have already met it.

**Hints of measurement:** Fewer faults that a written rule already forbids, a list short enough to be read, and few refusals of work its owner would accept.

**Problem ids:**
- [prob-rule-known-and-not-met](#prob-rule-known-and-not-met) (A rule that is written and not met)

**Solution ids:**
- [measure-change-quality](#measure-change-quality) (Measure change quality)

**Parent ideal ids:**
- [ideal-lasting-progress](../../../../SPECS.md#ideal-lasting-progress) (Lasting progress)

## Solutions

### measure-change-quality

<!-- esoi-base: name=0cd5c1da approach=27822146 purpose=ebf50612 description=02e755eb out_of_scope=4c94f16c measures_of_success=05e9a380 milestones=31fd461c limitations=20b19a76 knowledge=bfd54f65 tags=5c7bc81a parameters=e38f3f24 inputs=c8da412e outputs=2b239bc7 effects=7b1553bf usage_notes=455f483e application_question=a1c18af2 specializes=585c7005 problem_ids=6ab63935 ideal_ids=800cf909 metric_ids=ca68e54b interface_name=30665b30 implementations=9ce5ef29 selected=9ce5ef29 authoritative_metric_id=ca68e54b milestones_sentence=7764a9e7 -->

> Chosen now: [Each Rule, Then Together](#measure-change-qualityeach-rule-then-together) (it is the one selected).

**Name:** Measure change quality

**Approach:** Find what applies to a change from its files, hand that over before the work, and judge the work by the same finding.

**Purpose:** Ensures a change holds the rules that apply to it, and that whoever makes it knows them first.

**Description:** One result for one change, made only from what applies to it. What applies is found from the files with no model: whose solution they are, the rules routed to the lines being written, and the measures that the tags of those rules call for. The same finding is handed over before the work and read again after it, so nobody is judged by what they were not told. The parts stay apart: a measure that is called for has to be made and to pass, one that was not made is owed, and a rule that only a model can judge is advice until the project has shown the model to be right about it.

**Out of scope:** Choosing or writing the rules. Whether the change does what was asked. How the work is carried out.

**Measures of success:** The rules handed over are few, and include the one that would have stopped the fault. Work is refused only for what its owner would refuse.

**Milestones:**
- one-project-routed [metric=metric-change-quality@tier-3]
  - **Sentence:** One project routes its rules by the lines written, and whoever writes sees them first.
- judged-rules-trusted [metric=metric-change-quality@tier-4]
  - **Sentence:** For each rule that may stop work, a model calls it broken on at most one in twenty sound works.
- owners-agree [metric=metric-change-quality@tier-final]
  - **Sentence:** The final tier: for a month, fewer than one refusal in ten is overturned by the owner.

**Limitations:** A rule is routed by words in the lines written, so one about something missing from them is only found when it applies always. Files that no record names have no owner. A model judging house rules calls many sound works broken.

**Knowledge:**
- Rules routed by what a whole file contains were most of the rules there are, because a long file holds nearly every word. Routed by the lines being written, a usual change had about ten of thirty. *(evidence; owner:the first project to use it, 2026-12-22)* <!-- k-change-quality-1 -->
- A model asked whether each house rule holds called at least one broken on 23 of 26 sound screens, so its word on a rule is advice and not a gate. *(evidence; owner:the first project to use it, 2026-12-22)* <!-- k-change-quality-2 -->
- Structure fit, tested on briefs written with care, refused 10 of 11 real changes of code when its brief was filled by code from the lines written, good work included. It needs a brief that says what the change is for. *(evidence; owner:the first project to use it, 2026-12-22)* <!-- k-change-quality-3 -->

**Tags:** [{"tag": "measurement", "risk_ids": ["prob-duplicate-solution", "prob-existing-solution-unused"]}]

**Parameters:** deciding (the rules whose breach, as a model judges it, stops the work; none by default)

**Inputs:**
- selection (what applies: the solutions changed, the rules and the measures called for)
- shown (the lines written, or that pictures are attached)
- made (each measure already made, and whether it passed)

**Outputs:**
- passed (whether every measure called for was made and passed, and no deciding rule is broken)
- refused_by (what stops it)
- owed (the measures not made)
- advice (broken rules that do not stop it)

**Effects:** reports_only (it reports; whoever carries out the work or guards a commit acts on it)

**Usage notes:** Get the selection from change_selection.select, hand its brief over before the work, and select again on what was written. Say which measures a tag calls for in the measuring_solution_ids column of tags.csv, and only name one that is right about your work often enough to stop it.

**Application question:** Which rules is your judge right about often enough to stop work with?

**Specializes:** measure-by-perspective

**Problem ids:**
- [prob-rule-known-and-not-met](#prob-rule-known-and-not-met) (A rule that is written and not met)

**Ideal ids:**
- [ideal-told-what-it-is-judged-by](#ideal-told-what-it-is-judged-by) (Foretold judgement)

**Metric ids:**
- [metric-change-quality](#metric-for-measure-change-quality)

**Interface name:** ChangeQualityMeasuring

**Implementations:**
- [each-rule-then-together](#measure-change-qualityeach-rule-then-together) (Each Rule, Then Together)

**Selected:** [each-rule-then-together](#measure-change-qualityeach-rule-then-together) (Each Rule, Then Together)

**Authoritative metric id:** [metric-change-quality](#metric-for-measure-change-quality)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Parent problem ids:** text` to fill one): Parent problem ids, Parent ideal ids, Governs metric ids, Perspective, Holder.

## Implementations

### measure-change-quality:each-rule-then-together

<!-- esoi-base: name=57d20b47 description=27a36c7e advantages=6fa8466c disadvantages=e3b4ed6f artifacts=c774367d solution_id=4af3b866 uses_solution_ids=709df7ff -->

**Name:** Each Rule, Then Together

**Description:** A model reads the rules in one call and says of each whether it holds, is broken, or cannot be seen, naming the words that break it. Code then makes one result with the measures already made.

**Advantages:** Everything but the reading of rules is free and repeatable. A refusal names what stops it.

**Disadvantages:** The reading of rules is too strict to decide by itself.

**Artifacts:**
- [implementations/python/esoi/optimization/provide_measuring_solutions/measuring/change_quality/interface.py](interface.py)
- [implementations/python/esoi/understanding/spec_search/change_selection.py](../../../../understanding/spec_search/change_selection.py)

**Solution id:** [measure-change-quality](#measure-change-quality) (Measure change quality)

**Uses solution ids:**
- [spec-search](../../../../understanding/spec_search/SPECS.md#spec-search) (Search specifications)
- [measure-structure-fit](../structure_fit/SPECS.md#measure-structure-fit) (Measure structure fit)
- [measure-screen-quality](../screen_quality/SPECS.md#measure-screen-quality) (Measure screen quality)
- [ownership-map](../../../../structure/ownership_map/SPECS.md#ownership-map) (Map parts to purposes)
- [evolve-without-breaking-dependents](../../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-without-breaking-dependents) (Evolve without breaking dependents)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Measure change quality

<!-- esoi-base: cascading_conditionals=94176bf9 formula=6d3b68c5 expiration=93526be1 solution_ids=4af3b866 measuring_solution_ids=06a1716c command=150a914c parent_metric_ids=3845908f run_policy_ids=a8083038 cascading_conditionals_instruction=1efa9672 cascading_conditionals_pass=bbe15c95 cascading_conditionals_when=322167e9 parameters=2b22a729 -->

**Metric id:** metric-change-quality · **Measures:** [measure-change-quality](#measure-change-quality)

**Formula:** [(labelled-answer-check, 1)]

> **Measured by:**
>
> - **Check answers against labels** ([labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check)): Show the people who rely on an implementation's answers how well it does on cases it has not seen.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before it is built, the implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- form [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** Tests with no model: the closest record names the owner, a rule is routed by the lines written, a measure not made is owed, and a rule left out of a reply is never taken to hold.
  - **Pass:** Every test passes.
  - **When:** On every change to the code.
- one-project [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** In one project, the rules of a change its owner rejected include those the fault broke.
  - **Pass:** They are all routed.
  - **When:** After the form tier passes.
- labelled-work [sample=full | real=yes | gate=competitive | min-pass-rate=0.9 | tier=4]
  - **Instruction:** The adopting project's own sound and poor work: how often each rule is called broken on each.
  - **Pass:** Each deciding rule is called broken on at most one in twenty sound works.
  - **When:** Before a rule may stop work.
- owner [sample=full | real=yes | tier=final | by=human]
  - **Instruction:** For a month, what the owner says of the work it refused.
  - **Pass:** Fewer than one refusal in ten is overturned.
  - **When:** After a project has used it for a month.

**Expiration:** Results expire when the prompt, the model or the rules' wording changes; a tier's result otherwise stands.

**Solution ids:**
- [measure-change-quality](#measure-change-quality) (Measure change quality)

**Measuring solution ids:**
- [labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check) (Check answers against labels)

**Command:** python -m pytest implementations/python/tests/test_change_quality.py

**Parent metric ids:**
- [metric-evolvability](../../../../SPECS.md#metric-for-ensure-structure-evolvability)

**Run policy ids:**
- [when-metrics-are-run](../../../when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

**Parameters:**

- **Check answers against labels** ([labelled-answer-check](../../../measurement_harness/labelled_answer_check/SPECS.md#labelled-answer-check))
  - **Question:** Which labelled cases, accepted answers, parts and seed will this implementation's answers be checked against?
  - **Answer:** Labelled work: sound and poor. Accepted answers: whether each rule holds. Limits: a house rule says little about work made elsewhere.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Purpose:** text` to fill one): Purpose, Limitations.
