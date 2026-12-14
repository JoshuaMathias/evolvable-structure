# Records of spec_search

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../RECORDS.md#understanding)

## Problems

### prob-intent-specs-not-found-for-new-input

<!-- esoi-base: name=c4eca9b8 description=9e85d690 who_has_it=56c78987 significance=4fbe7d05 impediment=99b27987 constraints=02d89d14 workarounds=73019434 solution_ids=d96dea04 ideal_ids=66e0fcc4 parent_problem_ids=4013cee1 -->

**Name**: Relevant specifications not found

**Description**: Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.

**Who has it**: Those who carry out an intent, and intent owners whose specifications would have been applied.

**Significance**: On one extreme, everything is read, and attention spent on what does not bear on the task dilutes what does; on the other extreme, a specification that would have changed the work goes unseen, and the work departs from the intent with no sign that it did. Both grow as more is specified.

**Impediment**: A task is rarely worded as the specifications that bear on it are, a specification's bearing often lies in what it connects to, and relevance can't be confirmed without understanding both the task and the specification.

**Constraints**: Bring the specifications that bear on a task to its reader when and only when they are useful, each with the connections needed to apply it. Indicate when no specification bears on the task. Cost a small fraction of the attention that reading everything would. Leverage a pragmatic balance of the cost of finding and the cost of what is missed.

**Workarounds**: Reading everything, searching by keyword, asking those who know the intent, and relying on memory.

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Ideal ids**:
- [ideal-right-spec-at-the-right-time](#ideal-right-spec-at-the-right-time) (Focused attention)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

### prob-spec-search

<!-- esoi-base: name=4cd700e6 description=fbb5e5e3 who_has_it=969c42f3 significance=04dce62a impediment=5c0b213d constraints=36135f2f workarounds=5013323e solution_ids=d96dea04 ideal_ids=4b330879 parent_problem_ids=db1e4c34 -->

**Name**: Finding rebuilt by each system

**Description**: Each system that brings relevant specifications to its readers builds its own way of finding them, so what one learns about finding does not improve the others.

**Who has it**: Those who build systems that carry out intents, and the readers each system serves.

**Significance**: On one extreme, a system finds crudely and its readers miss what bears on their task; on the other extreme, the effort to find well is spent again in every system, and an improvement made in one doesn't reach the rest.

**Impediment**: Finding is entangled with what is particular to each system: its own content, its own means of judging meaning and its own limits of cost, so what is general is hard to see apart from them.

**Constraints**: Hold only what is general to finding, and leave each system's content and judgement of meaning to that system. Work at no cost when no such judgement is supplied. Deliver an improvement in finding to every system that relies on it, without them changing.

**Workarounds**: Building search anew, copying another system's search, and general search tools that are unaware of how specifications connect.

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Ideal ids**:
- [ideal-spec-search](#ideal-spec-search) (Shared discovery)

**Parent problem ids**:
- [prob-structure-reinvented](../../RECORDS.md#prob-structure-reinvented) (Structure reinvented)

> Not filled in (add a line such as `**Parent ideal ids**: text` to fill one): Parent ideal ids.

## Ideals

### ideal-right-spec-at-the-right-time

<!-- esoi-base: name=2fc68ec1 principle=6c35d05f state_description=9b12d412 hints_of_measurement=6e80b0f1 problem_ids=5ad31ec5 solution_ids=d96dea04 parent_ideal_ids=ade3d4a6 -->

**Name**: Focused attention

**Principle**: Attention is the scarcest resource of those who carry out an intent. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.

**State description**: I walk into a library that holds more than I could read in a lifetime, carrying one question. Before I reach the shelves, a few books are already open on the table nearest the door, each to the page I need, with a ribbon marking the passages elsewhere that the page depends on. I read for a few minutes and have my answer. On another day I bring a question that no book here addresses, and the table is empty; I know at once that the first page is mine to write. The shelves have doubled since I first came, and the table has never held more than I could read in one sitting.

**Hints of measurement**: The share of the specifications bearing on a task that reach its reader approaches one, while the share of the reader's attention spent on specifications that do not bear on it declines toward none, and both hold as the intent specification grows.

**Problem ids**:
- [prob-intent-specs-not-found-for-new-input](#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Understood intent)

### ideal-spec-search

<!-- esoi-base: name=43085816 principle=4d1de5fe state_description=bcf1ecf9 hints_of_measurement=c5174580 problem_ids=2ed8f2cf solution_ids=d96dea04 parent_ideal_ids=6170bc12 -->

**Name**: Shared discovery

**Principle**: How to find what is relevant among connected specifications is general to any system; only a system's own content and judgement of meaning are particular to it. What is general serves best when held once, where each improvement benefits every system that relies on it.

**State description**: I open a small shop in a town I've only just arrived in, and I don't draw my own map of its streets. I hang the town's map on my wall and mark on it only where my shop stands and what I sell. One morning a new road has appeared on the map, though I did nothing. That afternoon a visitor asks the way to a street I've never walked, and I trace the route for them with my finger. They thank me as if I had lived here all my life.

**Hints of measurement**: The share of a system's means of finding that is particular to that system declines toward only its own content and judgement of meaning, while the number of systems that benefit from one improvement in finding rises.

**Problem ids**:
- [prob-spec-search](#prob-spec-search) (Finding rebuilt by each system)

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Parent ideal ids**:
- [ideal-declared-once](../../RECORDS.md#ideal-declared-once) (Leveraged structure)

## Solutions

### spec-search

<!-- esoi-base: name=9310f74d description=f8afe2e6 purpose=32b4bdc0 approach=34c8672a application_question=76908253 out_of_scope=686866f4 measures_of_success=35afffcb milestones=86e8fc21 knowledge=2611245b parameters=9cf2a881 inputs=ee7d3d79 outputs=7f60aa29 effects=9eb76d8a usage_notes=8c9b1e49 problem_ids=fbcdaeaf ideal_ids=e2accc63 metric_ids=51e1ad24 interface_name=24193290 implementations=ebdfb22c selected=969b3a17 authoritative_metric_id=19500e18 delegates_to=140bedbf change_driver=59e094f3 -->

> Chosen now: [Staged search with a confidence gate](#spec-searchlexical-vector-gated) (it is the one selected). The metric's leader is `gated`.

**Name**: Spec Search

**Description**: Understanding stays pragmatic as an intent specification grows only if each reader receives the few specifications that bear on their task. Relevance is found in stages of rising cost: what is cheap and certain is settled first, and judgement of meaning is spent only where the cheaper stages leave doubt. A specification arrives with the specifications it connects to, since its meaning depends on them. When nothing bears on a task, that is itself an answer, and it indicates where the intent is yet to be specified. What is general to finding is held apart from any system's own content and judgement, so every system that carries out intents finds in the same way and benefits from each improvement.

**Purpose**: Bring each reader the specifications that bear on their task.

**Approach**: Rank specifications by their bearing on a task through stages of rising cost, return the few that matter with what each connects to, and spend judgement only where cheaper stages leave doubt.

**Application question**: How are the specifications relevant to a task found?

**Out of scope**: Understanding what is found, or judging whether work satisfies it; this solution finds and the reader understands. It's also not a system's own means of judging meaning, which each system supplies.

**Measures of success**: The rate at which the specifications bearing on a task are among the few that reach its reader.

**Milestones**:
1. All labelled tasks over this library's own specifications return what they concern with no judgement supplied, and ranking by weighted words finds more of them than the plain overlap of words does. [met: 2026-11-06]
2. For all of 30 real tasks worded by those who don't know the specifications, with a system's own judgement supplied, more of the specifications bearing on each task are returned than by words alone, the best available baseline.
3. All of 7 people, each searching for five tasks from their own work on their own intents indicate that what bears on each task reached them, and any miss has improved the search and been re-evaluated on the same person if available.

**Knowledge**:
- Fusing rankings by the rank each gives outperforms each ranking alone and needs no tuning, so the rankings of different stages are combined by rank. *(evidence; Reciprocal rank fusion: Cormack, Clarke and Buettcher, SIGIR 2009)* <!-- k-spec-search-1 -->
- A word that is rare across documents identifies a document better than a common one, and a word in a title better than one in the body, so words are weighted by rarity and by the field they appear in. *(theory; Sparck Jones, A Statistical Interpretation of Term Specificity, 1972; Robertson, Zaragoza and Taylor, Simple BM25 Extension to Multiple Weighted Fields, 2004)* <!-- k-spec-search-2 -->
- Showing a little first and more on request keeps attention on what matters, so a specification is read at the depth a task needs. *(perspective; Progressive disclosure: Nielsen, 2006)* <!-- k-spec-search-3 -->
- Calling a costly judge only when a cheap one is unsure keeps most of the quality at a fraction of the cost, so judgement of meaning is spent only on tasks the cheaper stages leave in doubt. *(evidence; Model cascades: Chen, Zaharia and Zou, FrugalGPT, 2023)* <!-- k-spec-search-4 -->
- A specification's meaning depends on the specifications it connects to, so whatever is found brings its connections. *(assumption; Chosen by the author; the specification templates in the skill, each of which names what it connects to)* <!-- k-spec-search-5 -->

**Parameters**: The strategy (gated, judge every task, or words only); how many candidates each stage keeps and how many are returned; whether connections are brought along and of which kinds; tags to narrow by; and the thresholds of the gate.

**Inputs**: The text of a task, the specifications and any items of the system's own to search, and optionally the system's search by meaning and its judge.

**Outputs**: The specifications that bear on the task, best first, each with what it connects to; which stage proposed each; how many times the judge was called; and an indication when nothing bears on the task.

**Effects**: None of its own: it calls only the search by meaning and the judge it is given, and when either fails the cheaper ranking is the answer.

**Usage notes**: `esoi spec find TEXT` finds by words alone and `esoi spec show ID --tier N` reads one specification at the depth asked. A system binds its own search by meaning and judge as docs/how-to/search-specs-and-items.md shows.

**Problem ids**:
- [prob-spec-search](#prob-spec-search) (Finding rebuilt by each system)
- [prob-intent-specs-not-found-for-new-input](#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)
- [prob-duplicate-solution](../../RECORDS.md#prob-duplicate-solution) (Duplicate solution)

**Ideal ids**:
- [ideal-spec-search](#ideal-spec-search) (Shared discovery)
- [ideal-right-spec-at-the-right-time](#ideal-right-spec-at-the-right-time) (Focused attention)

**Metric ids**:
- [metric-spec-search](#metric-spec-search) (Search relevance)
- [metric-spec-index-recall](#metric-spec-index-recall) (Recall by words alone)

**Interface name**: search

**Implementations**:
- [lexical-vector-gated](#spec-searchlexical-vector-gated) (Staged search with a confidence gate)
- [lexical-only](#spec-searchlexical-only) (Words only)
- [weighted-tfidf](#spec-searchweighted-tfidf) (Weighted words)
- [term-overlap](#spec-searchterm-overlap) (Plain overlap of words)

**Selected**: [lexical-vector-gated](#spec-searchlexical-vector-gated) (Staged search with a confidence gate)

**Authoritative metric id**: [metric-spec-search](#metric-spec-search) (Search relevance)

**Delegates to**:
- none

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application answer**: text` to fill one): Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### spec-search:lexical-only

<!-- esoi-base: solution_id=d96dea04 name=fb56d1dc description=f5721214 advantages=d7853bbe disadvantages=718a2295 artifacts=aa87f0d0 -->

**Solution id**: [spec-search](#spec-search) (Spec Search)

**Name**: Words only

**Description**: Specifications are ranked only by the words they share with a task, and the first few are returned with what they connect to. Nothing is supplied by the system and nothing is judged.

**Advantages**: It costs nothing, answers at once and always gives the same answer, so it needs no setup. As the simplest complete search, it shows what judgement of meaning adds.

**Disadvantages**: A task worded differently from the specifications it concerns finds nothing, and a weak match can't be told from a task that nothing bears on.

**Artifacts**:
- [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### spec-search:lexical-vector-gated

<!-- esoi-base: solution_id=d96dea04 name=6d727924 description=6f6cc3ad advantages=24d7c49b disadvantages=093e9528 artifacts=aa87f0d0 -->

**Solution id**: [spec-search](#spec-search) (Spec Search)

**Name**: Staged search with a confidence gate

**Description**: Specifications are ranked by the words they share with a task, weighted by how rare each word is and where it appears, and that ranking is fused with a ranking by meaning when the system supplies one. A gate with named thresholds then decides: a clear result or an empty one is returned at once, and any other is put once to a judge the system supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no search by meaning or judge is supplied, or either fails, the cheaper ranking is the answer.

**Advantages**: Most tasks are answered at no cost, since judgement is spent only where the cheaper stages leave doubt and never more than once for a task. Because the search by meaning and the judge are supplied by the system, the same search serves any system and holds no model of its own. It can answer that nothing bears on a task.

**Disadvantages**: The thresholds of the gate suit the specifications and the measure of meaning they were set on, so each system must measure them on its own. A result the gate reads as clear is never judged, so a confident wrong ranking passes unseen. Its full quality depends on what each system supplies.

**Artifacts**:
- [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### spec-search:weighted-tfidf

<!-- esoi-base: solution_id=d96dea04 name=ab152d06 description=fc4e9234 advantages=6c3aeff7 disadvantages=e45f25f2 artifacts=673bb7cd -->

**Solution id**: [spec-search](#spec-search) (Spec Search)

**Name**: Weighted words

**Description**: The ranking by words on its own: a word counts more the rarer it is across all specifications, and more in a name than in a summary, and in a summary than in the body. The index of specifications carries these statistics itself, and a specification found can bring those it connects to.

**Advantages**: The rare word that identifies a specification outweighs the common words of a long one. A system needs no pass over the specifications of its own, since the index carries its statistics. It costs nothing and always gives the same answer.

**Disadvantages**: It finds only by shared words, and the weight of each field is chosen and not learned from use.

**Artifacts**:
- [implementations/python/esoi/understanding/spec_search/spec_index.py](spec_index.py)
- $ esoi spec find TEXT | finds by weighted words alone

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### spec-search:term-overlap

<!-- esoi-base: solution_id=d96dea04 name=aa376435 description=2daa015b advantages=9fd92712 disadvantages=e80981ee artifacts=72c7a12c -->

**Solution id**: [spec-search](#spec-search) (Spec Search)

**Name**: Plain overlap of words

**Description**: Specifications are ranked by the count of words they share with a task, every word and every field counting the same.

**Advantages**: Nothing is simpler to build or to explain, so it shows what weighting adds.

**Disadvantages**: The common words of a long specification outweigh the rare word that identifies a short one.

**Artifacts**:
- [implementations/python/esoi/understanding/spec_search/spec_index.py](spec_index.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-spec-index-recall

<!-- esoi-base: name=b0da185e purpose=eeba2d66 record=885ae6c1 limitations=b8e41bb7 solution_ids=d96dea04 command=7c4b6a52 parent_metric_ids=b0d9e928 run_policy_ids=a8083038 -->

**Name**: Recall by words alone

**Purpose**: Ensures ranking by words alone places the specifications a task concerns among the first few, at a small fraction of the attention that reading every specification would take.

**Record**: The share of cases passed: a labelled task passes when every specification it concerns is among the first few returned, and the scan of all specifications passes when it stays under its ceiling of size.

**Limitations**: A task that shares no words with the specification it concerns is expected to be missed. The tasks are labelled over this library's own specifications, so the result may not hold for specifications written in another vocabulary.

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Command**: esoi run spec_index --impl weighted_tfidf; esoi run spec_index --impl term_overlap

**Parent metric ids**:
- [metric-keep-metric-record](../../optimization/keep_metric_record/RECORDS.md#metric-keep-metric-record) (Metric record kept)
- [metric-spec-search](#metric-spec-search) (Search relevance)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals, Expiration.

### metric-spec-search

<!-- esoi-base: name=5fda9e2a purpose=52acaeb1 record=c95cf572 limitations=acd5f04c cascading_conditionals=0417d86f solution_ids=d96dea04 command=cfb62a1b parent_metric_ids=954550da run_policy_ids=a8083038 cascading_conditionals_instruction=8085dd60 cascading_conditionals_rating=3c3021d1 cascading_conditionals_pass=a941aec0 cascading_conditionals_when=31fd9855 expiration=0f671a7c -->

**Name**: Search relevance

**Purpose**: Ensures each reader receives the specifications that bear on their task, and an indication when none do.

**Record**: The average rate at which every specification a task concerns is among the few returned, and nothing is returned for a task that concerns nothing, over all tasks evaluated.

**Limitations**: Which specifications a task concerns is a labeller's judgement, so the metric inherits what the labeller noticed. With no judgement of meaning supplied, a task that shares no words with what it concerns is expected to be missed, and what a system's own judgement adds is seen only where that system measures it.

**Cascading conditionals**:
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction**: The implementation's specification is rated on the default first-tier questions from the intent owner's perspective.
  - **Pass**: Sound or above.
  - **When**: Before an implementation is built.
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction**: Labelled tasks over this library's own specifications (in plain words, naming an item of another source, and concerning nothing) are searched with no search by meaning and no judge supplied.
  - **Rating**: A task passes when every specification it concerns is among those returned, or nothing is returned when it concerns nothing; the value is the share of tasks passed.
  - **Pass**: All pass.
  - **When**: After the idea tier passes, and when the search changes.
- one-task [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction**: One real task, worded by someone who doesn't know the specifications, is searched with a system's own search by meaning and judge supplied, and by words alone as the baseline; a simulated AI intent owner who has read every specification labels which bear on the task.
  - **Pass**: Every specification bearing on the task is returned, and no fewer than the baseline returns.
  - **When**: After the offline tier passes, once a system supplies its own judgement and its owner approves the cost.
- thirty-tasks [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction**: Thirty diverse real tasks are searched and labelled in the same way, stopping at the first task that loses a specification the baseline found.
  - **Pass**: The value is above the baseline's.
  - **When**: After one task passes.
- seven-people [sample=sample:35 | real=yes | tier=final | by=human]
  - **Instruction**: Seven people each search for five tasks from their own work on their own intents and indicate what bears on each task that didn't reach them; each miss improves the search and is searched again with the same person where available.
  - **When**: After thirty tasks pass.

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Command**: esoi run spec_search --impl gated; esoi run spec_search --impl lexical_only

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Application effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

**Expiration**: Results expire when the ranking, the thresholds of the gate or the labelled tasks change; a tier's result otherwise stands.

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.
