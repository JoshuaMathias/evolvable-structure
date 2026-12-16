# Specifications of spec_search

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi specs pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new specification as a `### new` heading with its fields under the kind it belongs to. A field written by a person carries `[human]` inside its bold name (generated; leave it as it is). Then run `esoi specs apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [ESOI library's understanding tools](../SPECS.md#understanding)

## Problems

### prob-intent-specs-not-found-for-new-input

<!-- esoi-base: name=c4eca9b8 description=9e85d690 who_has_it=56c78987 significance=4fbe7d05 impediment=99b27987 constraints=02d89d14 workarounds=73019434 solution_ids=538a1b4d ideal_ids=66e0fcc4 parent_problem_ids=4013cee1 -->

**Name:** Relevant specifications not found

**Description:** Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.

**Who has it:** Those who carry out an intent, and intent owners whose specifications would have been applied.

**Significance:** On one extreme, everything is read, and attention spent on what does not bear on the task dilutes what does; on the other extreme, a specification that would have changed the work goes unseen, and the work departs from the intent with no sign that it did. Both grow as more is specified.

**Impediment:** A task is rarely worded as the specifications that bear on it are, a specification's bearing often lies in what it connects to, and relevance can't be confirmed without understanding both the task and the specification.

**Constraints:** Bring the specifications that bear on a task to its reader when and only when they are useful, each with the connections needed to apply it. Indicate when no specification bears on the task. Cost a small fraction of the attention that reading everything would. Leverage a pragmatic balance of the cost of finding and the cost of what is missed.

**Workarounds:** Reading everything, searching by keyword, asking those who know the intent, and relying on memory.

**Solution ids:**
- [spec-search](#spec-search) (Specification search)
- [word-ranking](word_ranking/SPECS.md#word-ranking) (Word ranking)

**Ideal ids:**
- [ideal-right-spec-at-the-right-time](#ideal-right-spec-at-the-right-time) (Focused attention)

**Parent problem ids:**
- [prob-intent-lost-between-person-and-code](../../SPECS.md#prob-intent-lost-between-person-and-code) (Intent lost in translation)

> Not filled in (add a line such as `**Parent ideal ids:** text` to fill one): Parent ideal ids.

## Ideals

### ideal-right-spec-at-the-right-time

<!-- esoi-base: name=2fc68ec1 principle=b81de378 state_description=9b12d412 hints_of_measurement=6e80b0f1 problem_ids=5ad31ec5 solution_ids=538a1b4d parent_ideal_ids=ade3d4a6 -->

**Name:** Focused attention

**Principle:** Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.

**State description:** I walk into a library that holds more than I could read in a lifetime, carrying one question. Before I reach the shelves, a few books are already open on the table nearest the door, each to the page I need, with a ribbon marking the passages elsewhere that the page depends on. I read for a few minutes and have my answer. On another day I bring a question that no book here addresses, and the table is empty; I know at once that the first page is mine to write. The shelves have doubled since I first came, and the table has never held more than I could read in one sitting.

**Hints of measurement:** The share of the specifications bearing on a task that reach its reader approaches one, while the share of the reader's attention spent on specifications that do not bear on it declines toward none, and both hold as the intent specification grows.

**Problem ids:**
- [prob-intent-specs-not-found-for-new-input](#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)

**Solution ids:**
- [spec-search](#spec-search) (Specification search)
- [word-ranking](word_ranking/SPECS.md#word-ranking) (Word ranking)

**Parent ideal ids:**
- [ideal-explicit-intent](../../SPECS.md#ideal-explicit-intent) (Understood intent)

## Solutions

### spec-search

<!-- esoi-base: name=0876747c approach=b80a9a60 purpose=32b4bdc0 description=b4a396bc out_of_scope=a6f30068 measures_of_success=8df78740 milestones=f2cf8ef5 knowledge=e6d222e1 parameters=32cd6c9d inputs=7252fa77 outputs=4a681e34 effects=903ea500 usage_notes=f5f1da72 application_question=54cf16a2 problem_ids=ddd843de ideal_ids=bb10f9da metric_ids=19500e18 interface_name=24193290 implementations=990bacb9 selected=969b3a17 authoritative_metric_id=19500e18 delegates_to=0a1344c5 change_driver=59e094f3 milestones_sentence=e4c71760 -->

> Chosen now: [Staged search with a confidence gate](#spec-searchlexical-vector-gated) (it is the one selected and it leads the metric, 6 of 6 cases).

**Name:** Specification search

**Approach:** Rank an intent's specifications by their bearing on a task, and return the few that rank highest, each with what it connects to, or nothing where none bears.

**Purpose:** Bring each reader the specifications that bear on their task.

**Description:** Understanding stays pragmatic as an intent specification grows only if each reader receives the few specifications that bear on their task. Every specification is ranked by its bearing on the task, and only the few that rank highest reach the reader, each with the specifications it connects to, since its meaning depends on them. When nothing bears on a task, that is itself an answer, and it indicates where the intent is yet to be specified. Finding works the same way for every intent, so each improvement to it benefits them all.

**Out of scope:** Understanding what is found, or judging whether work satisfies it; this solution finds and the reader understands. It's also not a judge of meaning: where one is used, the intent that uses the search supplies it.

**Measures of success:** The rate at which the specifications bearing on a task are among the few that reach its reader, with nothing returned for a task that nothing bears on.

**Milestones:**
- tier-search-relevance [metric=metric-spec-search@tier-2 | met=2026-11-06]
  - **Sentence:** Tier 2 of Search relevance passes: every labelled task over this library's own specifications returns what it concerns, and nothing where it concerns nothing, with no judgement of meaning supplied.
- tier-passes-real [metric=metric-spec-search@tier-4]
  - **Sentence:** Tier 4 passes: for all of 30 real tasks worded by those who don't know the specifications, with an intent's own judgement of meaning supplied, more of the specifications bearing on each task are returned than by words alone, the best available baseline.
- final-tier-people [metric=metric-spec-search@tier-final]
  - **Sentence:** The final tier: all of 7 people, each searching for five tasks from their own work on their own intents, indicate that what bears on each task reached them, and any miss has improved the search and been re-evaluated on the same person if available.

**Knowledge:**
- Fusing rankings by the rank each gives outperforms each ranking alone and needs no tuning, so the rankings of different stages are combined by rank. *(evidence; Reciprocal rank fusion: Cormack, Clarke and Buettcher, SIGIR 2009)* <!-- k-spec-search-1 -->
- Showing a little first and more on request keeps attention on what matters, so a specification can be read in brief before it is read in full. *(perspective; Progressive disclosure: Nielsen, Nielsen Norman Group, 2006)* <!-- k-spec-search-3 -->
- Calling a costly judge only when a cheap one is unsure keeps most of the quality at a fraction of the cost, so judgement of meaning is spent only on tasks the cheaper stages leave in doubt. *(evidence; Model cascades: Chen, Zaharia and Zou, FrugalGPT, 2023)* <!-- k-spec-search-4 -->
- A specification's meaning depends on the specifications it connects to, so whatever is found brings its connections. *(assumption; Chosen by the author; the specification templates in the skill, each of which names what it connects to)* <!-- k-spec-search-5 -->

**Parameters:** How many specifications are returned, whether what they connect to is brought along and of which kinds, and tags to narrow by.

**Inputs:** A task in its own words and the intent's specifications; optionally, the intent's own ranking by meaning and judge.

**Outputs:** The specifications that bear on the task, best first, each with what it connects to, and an indication when nothing bears on the task.

**Effects:** None.

**Usage notes:** Use at the start of a task, and again when the task changes.

**Application question:** What task are you beginning, and how many of the specifications that bear on it do you want to read?

**Problem ids:**
- [prob-intent-specs-not-found-for-new-input](#prob-intent-specs-not-found-for-new-input) (Relevant specifications not found)
- [prob-duplicate-solution](../../SPECS.md#prob-duplicate-solution) (Duplicate solution)

**Ideal ids:**
- [ideal-right-spec-at-the-right-time](#ideal-right-spec-at-the-right-time) (Focused attention)
- [ideal-declared-once](../../SPECS.md#ideal-declared-once) (Leveraged structure)

**Metric ids:**
- [metric-spec-search](#metric-for-specification-search)

**Interface name:** search

**Implementations:**
- [lexical-vector-gated](#spec-searchlexical-vector-gated) (Staged search with a confidence gate)
- [weighted-tfidf](#spec-searchweighted-tfidf) (Words alone)

**Selected:** [lexical-vector-gated](#spec-searchlexical-vector-gated) (Staged search with a confidence gate)

**Authoritative metric id:** [metric-spec-search](#metric-for-specification-search)

**Delegates to:**
- [word-ranking](word_ranking/SPECS.md#word-ranking) (Word ranking)

**Change driver:** alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) or Milestones (sentence, end condition) write a nested bullet such as `  - **Limitations:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### spec-search:lexical-vector-gated

<!-- esoi-base: name=6d727924 description=54f3857d advantages=ef21b9c2 disadvantages=9f91e77d artifacts=dbc47b12 solution_id=d96dea04 uses_solution_ids=0a1344c5 -->

**Name:** Staged search with a confidence gate

**Description:** Relevance is found in stages of rising cost. Specifications are first ranked by the words they share with the task, as Word ranking proposes them, and that ranking is fused with a ranking by meaning when the intent supplies one. A gate then reads how strongly, and how alike, the two rankings point: a clear result or an empty one is returned at once, and any other is put once to a judge the intent supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no ranking by meaning or judge is supplied, or either fails, the ranking by words is the answer.

**Advantages:** Most tasks are answered at no cost, since judgement is spent only where the cheaper stages leave doubt and never more than once for a task. Because the ranking by meaning and the judge are supplied by the intent that uses it, the same search serves any intent and holds no model of its own. It can answer that nothing bears on a task.

**Disadvantages:** The levels at which the gate calls a result clear suit the specifications and the ranking by meaning they were set with, so each intent must measure its own. A result the gate reads as clear is never judged, so a confident wrong ranking passes unseen. Its full quality depends on what each intent supplies.

**Artifacts:**
- [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search.py)
- [docs/how-to/search-specs-and-items.md](../../../../../docs/how-to/search-specs-and-items.md) | how an intent supplies its own ranking by meaning and judge
- $ esoi run spec_search --impl gated | measures this implementation on its solution's metric

**Solution id:** [spec-search](#spec-search) (Specification search)

**Uses solution ids:**
- [word-ranking](word_ranking/SPECS.md#word-ranking) (Word ranking)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

### spec-search:weighted-tfidf

<!-- esoi-base: name=ddf08278 description=a6be48ab advantages=aeeae0fb disadvantages=718a2295 artifacts=7c35181f solution_id=d96dea04 uses_solution_ids=0a1344c5 -->

**Name:** Words alone

**Description:** The ranking by words is the whole search: the first few specifications that Word ranking proposes are returned, each with those it connects to, and no judgement of meaning is made.

**Advantages:** Because it calls no AI, it costs nothing, answers at once and gives the same answer every time.

**Disadvantages:** A task worded differently from the specifications it concerns finds nothing, and a weak match can't be told from a task that nothing bears on.

**Artifacts:**
- [implementations/python/esoi/understanding/spec_search/spec_search.py::lexical_only](spec_search.py) | measured as the baseline of Search relevance
- $ esoi run spec_search --impl lexical_only | measures this implementation on its solution's metric

**Solution id:** [spec-search](#spec-search) (Specification search)

**Uses solution ids:**
- [word-ranking](word_ranking/SPECS.md#word-ranking) (Word ranking)

> Not filled in (add a line such as `**Sub intent:** text` to fill one): Sub intent.

## Metrics

### Metric for Specification search

<!-- esoi-base: purpose=c95cf572 cascading_conditionals=0417d86f expiration=76f84392 solution_ids=d96dea04 measuring_solution_ids=54af77c5 parameters=b3f61564 command=cfb62a1b parent_metric_ids=954550da run_policy_ids=a8083038 cascading_conditionals_instruction=ea97e5d2 cascading_conditionals_rating=3c3021d1 cascading_conditionals_pass=c06e91f3 cascading_conditionals_when=37691e97 -->

**Metric id:** metric-spec-search · **Measures:** [spec-search](#spec-search)

> **Formula:** The average rate at which every specification a task concerns is among the few returned, and nothing is returned for a task that concerns nothing, over all tasks evaluated.

**Formula:**

> **Measured by:**
>
> - **Real measurement** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness)): Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
> - **Reference-set check** ([reference-set-check](../../optimization/measurement_harness/reference_set_check/SPECS.md#reference-set-check)): Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.

**Purpose:** The average rate at which every specification a task concerns is among the few returned, and nothing is returned for a task that concerns nothing, over all tasks evaluated.

**Cascading conditionals:**
- idea [kind=idea | scale=specification-quality | tier=1]
  - **Instruction:** Before anything is built, the intent owner, or an AI acting as them, reads the implementation's specification and answers how likely the implementation would bring each reader the specifications that bear on their task, and an indication when none do, and how likely it would resolve each problem and bring about each ideal connected to the solution. Each answer is a level from Absent to Full.
  - **Pass:** Every answer is Sound or Full.
  - **When:** Before an implementation is built.
- offline [sample=full | real=no | gate=all-pass | tier=2]
  - **Instruction:** A check with no cost: labelled tasks over this library's own specifications (some worded plainly, some concerning an item that is not a specification, some concerning nothing) are searched with no ranking by meaning and no judge supplied.
  - **Rating:** A task passes when every specification it concerns is among those returned, or nothing is returned when it concerns nothing; the value is the share of tasks passed.
  - **Pass:** All pass.
  - **When:** After the idea tier passes, and when the search changes.
- one-task [sample=sample:1 | real=yes | gate=competitive | tier=3]
  - **Instruction:** One real task, worded by someone who doesn't know the specifications, is searched with an intent's own ranking by meaning and judge supplied, and by weighted words alone as the best available baseline; a simulated AI intent owner who has read every specification labels which bear on the task.
  - **Pass:** Every specification bearing on the task is returned, and no fewer than the baseline returns.
  - **When:** After the offline tier passes, once an intent supplies its own judgement of meaning and its owner approves the cost.
- thirty-tasks [sample=sample:30 | real=yes | gate=competitive | tier=4]
  - **Instruction:** Thirty diverse real tasks are searched and labelled in the same way, stopping at the first task that loses a specification the baseline found.
  - **Pass:** The value is above the baseline's.
  - **When:** After one task passes.
- seven-people [sample=sample:35 | real=yes | tier=final | by=human]
  - **Instruction:** Seven people each search for five tasks from their own work on their own intents and indicate what bears on each task that didn't reach them; each miss improves the search and is searched again with the same person where available.
  - **When:** After thirty tasks pass.

**Expiration:** Results expire when the ranking, the gate or the labelled tasks change; a tier's result otherwise stands.

**Solution ids:**
- [spec-search](#spec-search) (Specification search)

**Measuring solution ids:**
- [measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness) (Real measurement)
- [reference-set-check](../../optimization/measurement_harness/reference_set_check/SPECS.md#reference-set-check) (Reference-set check)

**Parameters:**

- **Real measurement** ([measurement-harness](../../optimization/measurement_harness/SPECS.md#measurement-harness))
  - **Question:** Which kinds of case does your solution meet in real use, which of them must never fail, and how will you know the right outcome of each?
  - **Answer:** Cases: tasks, each with the specifications it concerns, and tasks that concern none. Pass rule: a task passes when every specification it concerns is among the few returned and nothing is returned for a task that concerns nothing; the value is the average over tasks. Ensures: Ensures each reader receives the specifications that bear on their task, and an indication when none do. Limits: Which specifications a task concerns is a labeller's judgement, so the metric inherits what the labeller noticed. With no judgement of meaning supplied, a task that shares no words with what it concerns is expected to be missed, and what an intent's own judgement adds is seen only where that intent measures it.
- **Reference-set check** ([reference-set-check](../../optimization/measurement_harness/reference_set_check/SPECS.md#reference-set-check))
  - **Question:** Which items must each case's returned set hold, and which must it never hold?
  - **Answer:** For each task the specifications it concerns, none forbidden, and the cap of a few returned; a task that concerns nothing needs none, and anything returned for it fails.

**Command:** esoi run spec_search --impl gated; esoi run spec_search --impl lexical_only

**Parent metric ids:**
- [metric-adoption-effort](../../SPECS.md#metric-for-framework-application)

**Run policy ids:**
- [when-metrics-are-run](../../optimization/when_metrics_are_run/SPECS.md#when-metrics-are-run) (Measurement policy)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction:** text`.

> Not filled in (add a line such as `**Limitations:** text` to fill one): Limitations.
