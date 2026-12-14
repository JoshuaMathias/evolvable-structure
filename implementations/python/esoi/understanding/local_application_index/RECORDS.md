# Records of local_application_index

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-applied-structure-is-rediscovered

<!-- esoi-base: name=50c91efb description=750224df who_has_it=c374208d significance=b36e93bd impediment=4fa9cde0 constraints=72fd9639 workarounds=223d9f74 solution_ids=d1112797 ideal_ids=62a48992 parent_problem_ids=5ad31ec5 -->

**Name**: Applied structure rediscovered

**Description**: Which systems already hold an intent specification, where each begins and how they relate is rediscovered each time work starts, because it is known only to those who were there before.

**Who has it**: Those who carry out intents across more than one system, and the intent owners whose existing specifications go unread.

**Significance**: On one extreme, attention at the start of every task goes to finding what already exists; on the other extreme, work proceeds without the specification that existed, and what a related system already solved is built again.

**Impediment**: Systems are kept in different places and move over time, and which systems a person works with is particular to that person, so general guidance can't name them, and guidance that does name them goes stale.

**Constraints**: Hold what is particular to a person apart from guidance that is general. Give only a pointer to where understanding begins and how systems relate, leaving each system's specification as its own source of truth. Answer that a place belongs to no known system when that is so. Remain true as systems are added and moved, with little effort to keep.

**Workarounds**: Memory, personal notes of where things are, asking those who know, and searching anew.

**Solution ids**:
- [local-application-index](#local-application-index) (Local ESOI index)

**Ideal ids**:
- [ideal-found-structure](#ideal-found-structure) (Found structure)

**Parent problem ids**:
- [prob-intent-specs-not-found-for-new-input](../spec_search/RECORDS.md#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-found-structure

<!-- esoi-base: name=c50a0b52 principle=4108e5ad state_description=e713a9e5 hints_of_measurement=7814d845 problem_ids=7b095c78 solution_ids=d1112797 parent_ideal_ids=ade3d4a6 -->

**Name**: Found structure

**Principle**: Structure that already exists can serve only where it is known to exist. Awareness of where each intent is specified, and of how intents relate, is particular to each person's work, and it turns what exists into the place where work begins.

**State description**: I come home after dark to a house where I've lived for years, and I don't turn on a light. My hand finds the key on its hook, my feet know that the third stair is steep, and I know which door opens onto the room where I left my work. A friend has asked me to look in on the house next door, which I've never entered. Their key hangs on my own hook, with a tag in my handwriting that says which door to try first and that their cellar connects to mine. Later I'm handed a key that fits no house I know, and I know that too, before I've walked anywhere.

**Hints of measurement**: The attention spent at the start of work on locating which systems hold an intent specification, and where each begins, declines toward none, including for systems that general guidance never named, while occurrences of work begun without a specification that existed decline.

**Problem ids**:
- [prob-applied-structure-is-rediscovered](#prob-applied-structure-is-rediscovered) (Applied structure rediscovered)
- [prob-duplicate-solution](../../RECORDS.md#prob-duplicate-solution) (Duplicate solution)

**Solution ids**:
- [local-application-index](#local-application-index) (Local ESOI index)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### local-application-index

<!-- esoi-base: name=72a0b5b8 description=33016228 purpose=b1614836 approach=69f1533f application_question=e533d319 out_of_scope=8760362d measures_of_success=204773c4 milestones=2d0dbbd3 knowledge=5abb2806 parameters=3038a3fb inputs=e0371967 outputs=0b01f25f effects=e7fd6b77 usage_notes=02a12b14 problem_ids=38477a62 ideal_ids=62a48992 metric_ids=ba94b040 interface_name=4a2b9a1b implementations=8e7c8d5d selected=e902e47e authoritative_metric_id=ba94b040 delegates_to=d96dea04 change_driver=59e094f3 -->

> Chosen now: [Index folder in the user's home](#local-application-indexlive_index) (it leads the metric, 10 of 10 cases).

**Name**: Local ESOI index

**Description**: Understanding of an intent begins with knowing that its specification exists and where to start reading. Which systems a person works with is particular to that person, so it is kept by them, apart from guidance that is general to everyone, and it therefore serves systems that no guidance ever named. For each system it holds only a pointer to where understanding begins and how that system relates to others, so each system's specification remains its own source of truth and nothing is specified twice. A place that belongs to no known system is answered as such, which indicates where structure is yet to be applied.

**Purpose**: Orient those who carry out intents to where each intent is specified.

**Approach**: Keep a personal index of the systems that hold an intent specification, with where each begins and how they relate, and answer from it for any place or system asked.

**Application question**: Where do you keep track of the systems you apply ESOI to?

**Out of scope**: What a system's specification says, or which of its specifications bear on a task; this solution only points to where understanding begins.

**Measures of success**: The rate at which a question of where to begin is answered correctly, including for systems that general guidance never named.

**Milestones**:
1. Every lookup case is answered correctly (which system a place belongs to, how systems relate, what is listed, and a place outside every system), where the best available baselines answer six and three of the ten. [met: 2026-10-26]
2. For all of 5 simulated AIs beginning work that spans several systems, less attention is spent before the first relevant specification is read than with the best available baseline, with no system missed.
3. All of 3 people who work across several systems indicate the same over thirty starts of their own work between them, and any time they were pointed wrongly has improved the index and been re-evaluated on the same person if available.

**Knowledge**:
- Tools keep what is particular to a user in a known place in the user's home, apart from what is shared, so a personal index found by convention needs no setup in any system. *(perspective; XDG Base Directory Specification, freedesktop.org)* <!-- k-local-application-index-1 -->
- Awareness of existing structure is worth maintaining when and only when it is useful, so the index holds pointers and relations and never a copy of what a system specifies. *(assumption; Chosen by the author; principle 8 in the skill)* <!-- k-local-application-index-2 -->
- Reading only each system's own specifications answered three of ten lookup cases, and routing written into general guidance answered six, where a personal index answered all ten. *(evidence; This library's recorded results for the lookup cases, 2026-11-06)* <!-- k-local-application-index-3 -->

**Parameters**: Where the index is kept (an environment variable, otherwise a folder in the user's home).

**Inputs**: A path, the id of a system, or a request to list.

**Outputs**: The system that contains the path, with the first file to read and where its specifications are; the systems related to one in a given way; or every system listed.

**Effects**: Writes only the index folder; makes no network call.

**Usage notes**: The skill's index says to read the person's own index first. `esoi projects init`, `add`, `check`, `index` and `where` keep it and answer from it.

**Problem ids**:
- [prob-applied-structure-is-rediscovered](#prob-applied-structure-is-rediscovered) (Applied structure rediscovered)

**Ideal ids**:
- [ideal-found-structure](#ideal-found-structure) (Found structure)

**Metric ids**:
- [metric-local-index-lookup](#metric-local-index-lookup) (Orientation accuracy)

**Interface name**: LocalApplicationIndexing

**Implementations**:
- [live_index](#local-application-indexlive_index) (Index folder in the user's home)
- [skill_rows](#local-application-indexskill_rows) (Routing written into the guidance)
- [records_only](#local-application-indexrecords_only) (Each system's own specifications only)

**Selected**: [live_index](#local-application-indexlive_index) (Index folder in the user's home)

**Authoritative metric id**: [metric-local-index-lookup](#metric-local-index-lookup) (Orientation accuracy)

**Delegates to**:
- [spec-search](../spec_search/RECORDS.md#spec-search) (Specification search)

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### local-application-index:live_index

<!-- esoi-base: solution_id=d1112797 name=9e3f43bd description=3e14d711 advantages=d7c7bf70 disadvantages=68e0db81 artifacts=7738f708 -->

**Solution id**: [local-application-index](#local-application-index) (Local ESOI index)

**Name**: Index folder in the user's home

**Description**: A folder found by convention in the user's home, or where an environment variable says, holds one row for each system: where it is, the first file to read, where its specifications are and how it relates to others. A page for reading is generated from the rows, and the person's own notes on that page are kept apart from the generated part. A system kept online is listed like any other.

**Advantages**: It serves any system the person adds, including those no guidance named, and works without a network. Because it lives outside every system, nothing particular to the person enters a system that is shared.

**Disadvantages**: It's one more thing for the person to keep current, and it's only as complete as they make it. It belongs to one machine, so a person who works on several keeps one on each.

**Artifacts**:
- [implementations/python/esoi/understanding/local_application_index/interface.py::LiveIndex](interface.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### local-application-index:skill_rows

<!-- esoi-base: solution_id=d1112797 name=8612c962 description=f2ae6056 advantages=ac7b24c0 disadvantages=982f3e6d artifacts=02cf5712 -->

**Solution id**: [local-application-index](#local-application-index) (Local ESOI index)

**Name**: Routing written into the guidance

**Description**: The guidance that teaches the framework names particular systems itself: where each starts and what each uses.

**Advantages**: It needs no setup and nothing kept by the reader for the systems it names, and it's read at the same moment the guidance is.

**Disadvantages**: It names systems that other readers of the guidance don't work with, goes stale when a system moves, and can't know a system added after it was written.

**Artifacts**:
- [implementations/python/evaluation/components/index_projects/impls/skill_rows.py](../../../evaluation/components/index_projects/impls/skill_rows.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### local-application-index:records_only

<!-- esoi-base: solution_id=d1112797 name=5ae65a65 description=5ffc1c78 advantages=af48b12f disadvantages=a74675ab artifacts=87487c40 -->

**Solution id**: [local-application-index](#local-application-index) (Local ESOI index)

**Name**: Each system's own specifications only

**Description**: From any place, the nearest configuration above it is found and that system's own specifications are read. Nothing is kept beyond what each system already holds.

**Advantages**: There's nothing extra to keep, so nothing can go stale.

**Disadvantages**: It knows no system other than the one it is in: not how systems relate, not what exists elsewhere, and it can't list them.

**Artifacts**:
- [implementations/python/evaluation/components/index_projects/impls/records_only.py](../../../evaluation/components/index_projects/impls/records_only.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-local-index-lookup

<!-- esoi-base: name=b96f2036 purpose=e4b0140c record=452fa993 limitations=ebfa7fc8 cascading_conditionals=c3e6a8de solution_ids=d1112797 command=3e7b87de parent_metric_ids=954550da run_policy_ids=a8083038 cascading_conditionals_instruction=65df2de4 cascading_conditionals_rating=44136fa3 cascading_conditionals_pass=4ad1ef6d cascading_conditionals_when=073ef895 expiration=b44f6bf1 -->

**Name**: Orientation accuracy

**Purpose**: Ensures those beginning work are pointed to where an intent is specified and how its system relates to others, including for systems that general guidance never named.

**Record**: The share of questions of where to begin that are answered correctly, over all questions evaluated.

**Limitations**: The questions are posed over a constructed set of systems, so the metric doesn't see how current a person keeps their own index, on which its value in use depends. It doesn't see whether being pointed correctly led to the specification being read.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- offline [sample=full | real=no | gate=competitive | tier=2]
  - **Instruction**: Ten lookups (which system a place belongs to, how systems relate, what is listed, and a place outside every system) are answered over a constructed set of systems that the guidance never named.
  - **Pass**: No other implementation answers more.
  - **When**: After the idea tier passes, and when how a system is looked up changes.
- one-start [sample=sample:1 | real=yes | gate=all-pass | tier=3]
  - **Instruction**: One simulated AI begins a task that spans several systems, once with the implementation and once with the best available baseline; the attention spent before the first relevant specification is read is compared, and any system missed is counted.
  - **Pass**: Less attention than the baseline, and no system missed.
  - **When**: After the offline tier passes.
- five-starts [sample=sample:5 | real=yes | gate=all-pass | tier=4]
  - **Instruction**: Five simulated AIs with differing tasks and sets of systems do the same, stopping at the first failure.
  - **Pass**: All five spend less attention than their baseline, with no system missed.
  - **When**: After one start passes.
- three-people [sample=sample:30 | real=yes | tier=final | by=human]
  - **Instruction**: Three people who work across several systems use the implementation for thirty starts of their own work between them and indicate each time they were pointed wrongly or not at all; each such time improves the index and is re-evaluated with the same person where available.
  - **When**: After five starts pass.

**Solution ids**:
- [local-application-index](#local-application-index) (Local ESOI index)

**Command**: esoi run index_projects --impl live_index; esoi run index_projects --impl skill_rows; esoi run index_projects --impl records_only

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Application effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (Measurement policy)

**Expiration**: Results expire when how a system is looked up or the lookup cases change; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
