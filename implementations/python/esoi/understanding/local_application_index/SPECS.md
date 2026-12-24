# Specifications of local_application_index

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [Pragmatic Understanding](../SPECS.md#understanding)

## Problems

### prob-applied-structure-is-rediscovered

<!-- esoi-base: name=50c91efb description=fd97b186 who_has_it=d5761a7c significance=35bf7082 impediment=92133db8 constraints=4f20ce1a workarounds=223d9f74 solution_ids=d1112797 ideal_ids=62a48992 parent_problem_ids=5ad31ec5 -->

**Name:** Applied structure rediscovered

**Description:** Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.

**Who has it:** Those who carry out more than one intent, and the intent owners whose existing specifications go unread.

**Significance:** On one extreme, attention at the start of every task goes to finding what already exists; on the other extreme, work proceeds without the specification that existed, and what a related intent already solved is built again.

**Impediment:** Which intents a person works with differs from person to person and changes over time, as does where each specification is kept.

**Constraints:** Specify nothing twice. Indicate when work belongs to no specified intent. Remain true as intents are added and moved. Cost less attention than the rediscovery it saves.

**Workarounds:** Memory, personal notes of where things are, asking those who know, and searching anew.

**Solution ids:**
- [local-application-index](#local-application-index) (Orient to where intents are specified)

**Ideal ids:**
- [ideal-found-structure](#ideal-found-structure) (Known structure)

**Parent problem ids:**
- [prob-intent-specs-not-found-for-new-input](../spec_search/SPECS.md#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)

> Not filled in (add a line such as `**Context:** text` to fill one): Context, Parent ideal ids.

## Ideals

### ideal-found-structure

<!-- esoi-base: name=c6311816 principle=e20852d4 state_description=049a7fcc hints_of_measurement=9d7ebd98 problem_ids=7b095c78 solution_ids=d1112797 parent_ideal_ids=ade3d4a6 -->

**Name:** Known structure

**Principle:** Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.

**State description:** I come home after dark to a house where I've lived for years, and I don't turn on a light. My hand finds the key on its hook, my feet know that the third stair is steep, and I walk straight to the room where I left my work. A friend has asked me to look in on the house next door, which I've never entered. I let myself in and find I'm walking there the same way, unhurried, to the one room that matters, and I notice the wall it shares with my own. Later I'm handed a key that fits no house I know, and I know that too, before I've walked anywhere.

**Hints of measurement:** The attention spent at the start of work on locating which intents are specified, and what to read first in each, declines toward none, while occurrences of work begun without a specification that existed decline.

**Problem ids:**
- [prob-applied-structure-is-rediscovered](#prob-applied-structure-is-rediscovered) (Applied structure rediscovered)
- [prob-duplicate-solution](../../SPECS.md#prob-duplicate-solution) (Duplicate solution)

**Solution ids:**
- [local-application-index](#local-application-index) (Orient to where intents are specified)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### local-application-index

<!-- esoi-base: name=8990fdba approach=e4840fa9 purpose=b1614836 description=e1e4b97d out_of_scope=513f9895 measures_of_success=6ab5d4e1 milestones=be849b54 knowledge=9a561310 parameters=903ea500 inputs=ce2cedc3 outputs=994c6c7c effects=979a4d99 usage_notes=d194a6dc application_question=01baf72a problem_ids=7b095c78 ideal_ids=62a48992 metric_ids=ba94b040 interface_name=4a2b9a1b implementations=e8d9d677 selected=e902e47e authoritative_metric_id=ba94b040 milestones_sentence=e7c6457b -->

> Chosen now: [Index Kept by the Person](#local-application-indexlive_index) (it is the one selected and the metric determines it best, 10 of 10 cases).

**Name:** Orient to where intents are specified

**Approach:** Point whoever begins work, from the place where they begin (a folder, a file or a request), to the intent that work belongs to, what to read first in its specification, and the intents it relates to.

**Purpose:** Orient those who carry out intents to where each intent is specified.

**Description:** Understanding of an intent begins with knowing that its specification exists and what to read first. Whoever begins work is pointed, from wherever they begin, to the intent that work belongs to and to the intents it relates to, before anything is searched for. Only the pointer is held, so each intent's specification remains its own source of truth and nothing is specified twice. Work that belongs to no specified intent is answered as such, which indicates where structure is yet to be applied.

**Out of scope:** What an intent's specification says, and which of its specifications bear on a task; this solution only points to where understanding begins.

**Measures of success:** The rate at which those beginning work are pointed correctly to where an intent is specified, for the attention spent.

**Milestones:**
- tier-orientation-accuracy [metric=metric-local-index-lookup@tier-2 | met=2026-10-26]
  - **Sentence:** Tier 2 of Orientation accuracy passes: more questions of where to begin are answered correctly than by any baseline.
- tier-passes-simulated [metric=metric-local-index-lookup@tier-4]
  - **Sentence:** Tier 4 passes: for all of 5 simulated AIs beginning work that spans several intents, less attention is spent before the first relevant specification is read than with the best available baseline, with no intent missed.
- final-tier-people [metric=metric-local-index-lookup@tier-final]
  - **Sentence:** The final tier: all of 3 people who work across several intents indicate the same over 30 starts of their own work between them, and any time they were pointed wrongly has improved the implementation and been re-evaluated on the same person if available.

**Knowledge:**
- What is particular to one person is conventionally kept apart from what is shared, in a known place of that person's own, so an index kept there needs no setup in any intent. *(perspective; XDG Base Directory Specification, freedesktop.org)* <!-- k-local-application-index-1 -->
- Awareness of existing structure is worth maintaining when and only when it is useful, so only pointers and relations are held, never a copy of what an intent specifies. *(assumption; Chosen by the author; principle 8 in the skill)* <!-- k-local-application-index-2 -->
- Reading only each intent's own specifications answered 3 of 10 questions of where to begin, and routing written into general guidance answered 6, where an index kept by the person answered all 10. *(evidence; This library's recorded results for the questions of where to begin, 2026-11-06)* <!-- k-local-application-index-3 -->

**Parameters:** None.

**Inputs:** work_location (Where work is beginning), intent_name (The name of an intent), all_intents_request (A request for every intent known)

**Outputs:** owning_intent (The intent that the work belongs to, with what to read first and where its specifications are kept), related_intents (The intents related to it), known_intents (Every intent known), no_intent_indication (An indication that the work belongs to no specified intent)

**Effects:** answering_changes_nothing (Answering changes nothing)

**Usage notes:** Use at the start of work, before anything is searched for.

**Application question:** Where are you beginning work, or what intent are you looking for?

**Problem ids:**
- [prob-applied-structure-is-rediscovered](#prob-applied-structure-is-rediscovered) (Applied structure rediscovered)
- [prob-duplicate-solution](../../SPECS.md#prob-duplicate-solution) (Duplicate solution)

**Ideal ids:**
- [ideal-found-structure](#ideal-found-structure) (Known structure)

**Metric ids:**
- [metric-local-index-lookup](#metric-for-orient-to-where-intents-are-specified)

**Interface name:** LocalApplicationIndexing

**Implementations:**
- [live_index](#local-application-indexlive_index) (Index Kept by the Person)
- [skill_rows](#local-application-indexskill_rows) (Routing Written into the Guidance)
- [specs_only](#local-application-indexspecs_only) (Each Intent's Own Specifications Only)

**Selected:** [live_index](#local-application-indexlive_index) (Index Kept by the Person)

**Authoritative metric id:** [metric-local-index-lookup](#metric-for-orient-to-where-intents-are-specified)

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Specializes, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### local-application-index:live_index

<!-- esoi-base: name=56b0f7a7 description=c37945fe advantages=55b8d741 disadvantages=4d996ae5 artifacts=2ea7efca solution_id=d1112797 uses_solution_ids=06474cab -->

**Name:** Index Kept by the Person

**Description:** The person keeps an index of their own, outside every intent: one entry for each intent they work with, holding where it is kept, what to read first, where its specifications are and how it relates to others. A page for reading is generated from the entries, with the person's own notes kept apart from the generated part.

**Advantages:** Because the person keeps it, it covers exactly the intents they work with, including one added yesterday. Because it lives outside every intent, nothing particular to the person enters an intent that is shared. It answers without a network.

**Disadvantages:** It's one more thing for the person to keep current, and it's only as complete as they make it. It belongs to one device, so a person who works on several keeps one on each.

**Artifacts:**
- [implementations/python/esoi/understanding/local_application_index/interface.py::LiveIndex](interface.py)
- $ esoi projects init | creates the index in the user's home (or where ESOI_HOME says)
- $ esoi projects add | adds an intent to the index
- $ esoi projects where | answers which intent a path belongs to
- $ esoi projects check | reports entries that no longer hold

**Solution id:** [local-application-index](#local-application-index) (Orient to where intents are specified)

**Uses solution ids:**
- [evolve-python-code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) (Evolve Python code)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Baseline.

### local-application-index:skill_rows

<!-- esoi-base: name=3b145366 description=b0787a57 advantages=aee6dc4d disadvantages=56f9bc03 artifacts=02cf5712 solution_id=d1112797 -->

**Name:** Routing Written into the Guidance

**Description:** The guidance that teaches the framework names particular intents itself: what to read first in each and which others it relates to.

**Advantages:** Nothing is kept by the reader, and the routing is read at the same moment the guidance is.

**Disadvantages:** It names intents that other readers of the guidance don't work with, goes stale when an intent moves, and can't know an intent added after it was written.

**Artifacts:**
- [implementations/python/evaluation/components/index_projects/impls/skill_rows.py](../../../evaluation/components/index_projects/impls/skill_rows.py)

**Solution id:** [local-application-index](#local-application-index) (Orient to where intents are specified)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids, Baseline.

## Baselines

### local-application-index:specs_only

<!-- esoi-base: name=211483f2 description=6d811ba5 advantages=af48b12f disadvantages=5567aa86 artifacts=ee1619cc solution_id=d1112797 baseline=d824a183 -->

**Name:** Each Intent's Own Specifications Only

**Description:** From wherever work begins, the nearest intent that contains it is found and its own specifications are read. Nothing is kept beyond what each intent already holds.

**Advantages:** There's nothing extra to keep, so nothing can go stale.

**Disadvantages:** It knows no intent other than the one that contains the work: not how intents relate, not what exists elsewhere, and it can't list them.

**Artifacts:**
- [implementations/python/evaluation/components/index_projects/impls/specs_only.py](../../../evaluation/components/index_projects/impls/specs_only.py)

**Solution id:** [local-application-index](#local-application-index) (Orient to where intents are specified)

**Baseline:** 2026-12-14: a workaround kept to measure against, not an implementation of the solution's approach (never selectable or promotable).

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent, Uses solution ids.

## Metrics

### Metric for Orient to where intents are specified

<!-- esoi-base: purpose=16a9373d cascading_conditionals=c3e6a8de formula=0099c5fa expiration=43b9367b solution_ids=d1112797 measuring_solution_ids=554efb0d parameters=f1c006e7 command=4b8ff71d parent_metric_ids=954550da run_policy_ids=a8083038 cascading_conditionals_instruction=bda1388c cascading_conditionals_rating=44136fa3 cascading_conditionals_pass=9a40a394 cascading_conditionals_when=80f13f91 -->

**Metric id:** metric-local-index-lookup · **Measures:** [local-application-index](#local-application-index)

**Formula:** [(measurement-harness, 1)]

> **Measured by:**
>
> - **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.

**Purpose:** The share of starts of work in which whoever begins is pointed correctly to every intent the work concerns, with less attention spent before the first relevant specification is read than with the best available baseline, over all starts evaluated. Where no one begins work (tier 2), a start is a question of where to begin, and only its answer is judged.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would point those beginning work to where an intent is specified and to the intents it relates to, with less attention than finding them anew, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction:** A check with no cost: ten questions of where to begin (which intent a location belongs to, how intents relate, which intents are known, and a location outside every intent) are answered over a set of intents constructed for the check.
  - **Pass:** No other implementation answers more.
  - **When:** After the idea tier passes, and when how an answer is found changes.
- one-start [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction:** One simulated AI begins a task that spans several intents, once with the implementation and once with the best available baseline; the attention spent before the first relevant specification is read is compared, and any intent missed is counted.
  - **Pass:** Less attention than the baseline, and no intent missed.
  - **When:** After the offline tier passes.
- five-starts [sample=sample:5 | real=yes | gate=all-pass | tier=4]
  - **Instruction:** Five simulated AIs with differing tasks and sets of intents do the same, stopping at the first failure.
  - **Pass:** All five spend less attention than their baseline, with no intent missed.
  - **When:** After one start passes.
- three-people [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction:** Three people who work across several intents use the implementation for thirty starts of their own work between them and indicate each time they were pointed wrongly or not at all; each such time improves the implementation and is re-evaluated with the same person where available.
  - **When:** After five starts pass.

**Expiration:** Results expire when how an answer is found or the questions change; a tier's result otherwise stands.

**Solution ids:**
- [local-application-index](#local-application-index) (Orient to where intents are specified)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Measure implementations on real cases)

**Parameters:**

- **Measure implementations on real cases** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: starts of work, each with the intents the work concerns; where no one begins (the offline tier) a start is a question of where to begin and only its answer is judged. Pass rule: a start passes when whoever begins is pointed to every intent the work concerns, with less attention spent before the first relevant specification is read than with the best available baseline. Ensures: Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew. Limits: The questions and the simulated starts are constructed, so the metric doesn't see how current a person keeps whatever the implementation asks them to keep, on which its value in use depends. It doesn't see whether being pointed correctly led to the specification being read. Attention is counted as what is read before the first relevant specification is reached, which is coarser than the effort a reader feels.

**Command:** esoi run index_projects --impl live_index; esoi run index_projects --impl skill_rows; esoi run index_projects --impl specs_only

**Parent metric ids:**
- [metric-adoption-effort](../../SPECS.md#metric-for-apply-the-framework)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Run metrics when they can change a decision)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
