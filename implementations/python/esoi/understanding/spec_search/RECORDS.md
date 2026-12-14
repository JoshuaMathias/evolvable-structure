# Records of spec_search

*Generated from the CSV files in this folder by `esoi check --write-docs` (or `esoi records pages`). You may edit the fields below, here on GitHub or in an editor: write each field as `**Name**: text`, a list as bullets, a new record as a `### new` heading with its fields under the kind it belongs to. Then run `esoi records apply`, which writes your changes into the CSV files; `esoi check` reports a page with changes not yet applied. Lines that start with `>` are generated and are not read back.*

**Go to**: [Overview of this folder](README.md) · Part of intent: [How People and Agents Come to Apply ESOI](../RECORDS.md#understanding)

## Problems

### prob-intent-specs-not-found-for-new-input

<!-- esoi-base: name=4a17b665 description=71a66c10 who_has_it=ec88ddad significance=ad319c6c impediment=bbc7c12b workarounds=2a032a61 solution_ids=d96dea04 ideal_ids=66e0fcc4 parent_problem_ids=4013cee1 -->

**Name**: Specifications not found for new input

**Description**: A new use case or input arrives, and it is hard for a person or an AI to tell which of a project's problems, ideals, solutions, implementations and metrics apply without reading most of them. The specifications exist, but finding the relevant few is left to whoever happens to remember them.

**Who has it**: An AI system or person applying a project's specifications to a new request, and the maintainers of a repository whose records have outgrown one reading.

**Significance**: Applying the wrong specifications, or skipping them, loses the intent behind a request; loading every one costs tokens and attention and drowns the relevant ones. Reuse of ESOI depends on reaching the right record at the right moment.

**Impediment**: Words in a request rarely match a record's own words; records are linked, so a good hit's neighbours matter too; the cheap lexical step must narrow without discarding the right record, and semantic search and a model's final choice belong to a system on top, not to this library.

**Workarounds**: Reading the folder's README; grep over the CSV files; a vector store with a model's final selection (an application's own retrieval); the local ESOI index, which routes to projects, not to records.

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Ideal ids**:
- [ideal-right-spec-at-the-right-time](#ideal-right-spec-at-the-right-time) (Right specification at the right time)

**Parent problem ids**:
- [prob-intent-lost-between-person-and-code](../../RECORDS.md#prob-intent-lost-between-person-and-code) (Intent lost between person and code)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

### prob-spec-search

<!-- esoi-base: name=fa74b711 description=938e5d6a who_has_it=fa960102 significance=d36bbc19 impediment=26fef0df workarounds=00e075b9 solution_ids=d96dea04 ideal_ids=4b330879 parent_problem_ids=5ad31ec5 -->

**Name**: Specifications hard to search

**Description**: A system that finds a repository's records for a request, or finds them together with its own notes or documents, rebuilds the same stages inside its own code: lexical scoring, a semantic search, rank fusion, a confidence gate, one judging call and the way a ranked record brings its links. The copy in one product cannot be reused or improved by the next.

**Who has it**: Maintainers of an application that selects specifications or context for an AI run, and the next application that wants the same.

**Significance**: The stages hold no product knowledge. Kept in an application they drift from the library's index, are measured only there, and are copied again by the next adopter.

**Impediment**: Only the vector search and the judging prompt are the product's own, and they sit in the middle of the pipeline, so the general stages are easy to leave tangled with them.

**Workarounds**: The specification index narrows lexically and stops there; an application wrote the rest beside it (a vector search, a gated model call, a merged ranking over its cards and records).

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Ideal ids**:
- [ideal-spec-search](#ideal-spec-search) (Shared specification search)

**Parent problem ids**:
- [prob-intent-specs-not-found-for-new-input](#prob-intent-specs-not-found-for-new-input) (Specifications not found for new input)

> Not filled in (add a line such as `**Constraints**: text` to fill one): Constraints, Parent ideal ids.

## Ideals

### ideal-right-spec-at-the-right-time

<!-- esoi-base: name=e47e330f principle=789fe879 state_description=2a5bdb90 hints_of_measurement=aef6e282 problem_ids=5ad31ec5 solution_ids=d96dea04 parent_ideal_ids=ade3d4a6 -->

**Name**: Right specification at the right time

**Principle**: For any new use case or input, whoever applies a project's specifications works from the few that bear on it, at a small fraction of the cost of reading them all.

**State description**: A person or an AI starting on a new request has in front of it the specifications that bear on it, each with its linked records, and none that do not. Nothing relevant is missed, and nothing is read in full that was not needed.

**Hints of measurement**: For labelled requests, the expected records are among the top few results, and the scan of every record is a small fraction of the records' full size.

**Problem ids**:
- [prob-intent-specs-not-found-for-new-input](#prob-intent-specs-not-found-for-new-input) (Specifications not found for new input)

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Parent ideal ids**:
- [ideal-explicit-intent](../../RECORDS.md#ideal-explicit-intent) (Explicit intent)

### ideal-spec-search

<!-- esoi-base: name=d54a1ebf principle=4f554c0a state_description=dd5b3da4 hints_of_measurement=af473a45 problem_ids=2ed8f2cf solution_ids=d96dea04 parent_ideal_ids=66e0fcc4 -->

**Name**: Shared specification search

**Principle**: An application that finds specifications for a request writes only what is its own, and every improvement to finding them reaches it without a change on its side.

**State description**: An application's code for finding specifications holds only its own parts, such as its vector search and its judging prompt. When finding specifications improves in the library, every application that relies on it gets the improvement on its next upgrade.

**Hints of measurement**: Offline cases over the live records pass, and an adopter holds no function that reads the same with its domain words removed.

**Problem ids**:
- [prob-spec-search](#prob-spec-search) (Specifications hard to search)

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Parent ideal ids**:
- [ideal-right-spec-at-the-right-time](#ideal-right-spec-at-the-right-time) (Right specification at the right time)

## Solutions

### spec-search

<!-- esoi-base: name=9310f74d description=f3729250 purpose=68cd27ab approach=6c3e43ed out_of_scope=43db25e7 measures_of_success=e967d3b5 milestones=19143647 knowledge=51670f67 parameters=4b94bf2d inputs=8f41fe31 outputs=c67d627f effects=15ed1eef usage_notes=55b07917 problem_ids=fbcdaeaf ideal_ids=e2accc63 metric_ids=51e1ad24 interface_name=24193290 implementations=ebdfb22c selected=969b3a17 authoritative_metric_id=19500e18 delegates_to=140bedbf change_driver=59e094f3 -->

> Chosen now: [Lexical vector gated](#spec-searchlexical-vector-gated) (it is the one selected). The metric's leader is `gated`.

**Name**: Spec Search

**Description**: Gives any system one search over a repository's records, standards and its own items, cheapest first, with the semantic search and the judge supplied by the caller, so no model or embedding lives in the library. Its first stage is the model-free lexical index, which stays available alone as the weighted-terms arms.

**Purpose**: Find the records, standards and product items that a request concerns, cheapest first, each with the records it links to.

**Approach**: Score the records lexically with the index's own formula, fuse that ranking with an optional semantic search the caller supplies, let only confident results through a gate with named thresholds, and let a judge the caller supplies choose at most once, keeping the candidates when it fails.

**Out of scope**: Embeddings, vector stores, prompts and model calls, which the caller supplies; judging what the work is worth.

**Measures of success**: Offline cases over the live records pass for the selected arm and the lexical baseline is no better; adopters hold no copy of the stages.

**Milestones**:
1. Spec search correctness: the offline cases over the live records pass, 6 of 6.
2. Each adopter's search is a thin binding over this module and measures its own vector search and judge on its own records.
3. Spec index recall: for labelled requests the expected records appear in the top results, and the first stage's scan of all records stays a small fraction of the full records.

**Knowledge**:
- Reciprocal rank fusion. *(best guess; the solution's knowledge field of spec-search, migrated 2026-11-08)* <!-- k-spec-search-1 -->
- field-weighted TF-IDF as an application's context-card retrieval uses. *(best guess; the solution's knowledge field of spec-search, migrated 2026-11-08)* <!-- k-spec-search-2 -->
- progressive disclosure. *(best guess; the solution's knowledge field of spec-search, migrated 2026-11-08)* <!-- k-spec-search-3 -->
- confidence-gated model use. *(best guess; the solution's knowledge field of spec-search, migrated 2026-11-08)* <!-- k-spec-search-4 -->
- the intent records' own link columns. *(best guess; the solution's knowledge field of spec-search, migrated 2026-11-08)* <!-- k-spec-search-5 -->

**Parameters**: strategy (gated, judge-all, lexical); k_lexical and k_vector; max_ranked; expand; ranked_kinds and link_kinds; tags and tag_mode; the Gate thresholds; batch_size; unjudged_top; for the index stage k, how many records to return, and tier, how much of one record to show.

**Inputs**: A request text, a list of views (from the index or from the caller's items), and optionally vector_search(text, k) and judge(task, lines, limit).

**Outputs**: A Selection: ranked items best first with their linked items, the candidates, which search proposed each, the number of judge calls, the route and the no-solution cue.

**Effects**: None of its own: it calls only the functions the caller injects. A failing vector search or judge leaves the lexical or fused answer.

**Usage notes**: Build views with views_from_index and views_from_items, call search(task, views, judge=..., vector_search=...). `esoi spec find TEXT` narrows by the index alone and `esoi spec show ID --tier N` reads one record. See docs/how-to/search-specs-and-items.md.

**Problem ids**:
- [prob-spec-search](#prob-spec-search) (Specifications hard to search)
- [prob-intent-specs-not-found-for-new-input](#prob-intent-specs-not-found-for-new-input) (Specifications not found for new input)
- [prob-duplicate-solution](../../RECORDS.md#prob-duplicate-solution) (Duplicate solution)

**Ideal ids**:
- [ideal-spec-search](#ideal-spec-search) (Shared specification search)
- [ideal-right-spec-at-the-right-time](#ideal-right-spec-at-the-right-time) (Right specification at the right time)

**Metric ids**:
- [metric-spec-search](#metric-spec-search) (Spec search correctness)
- [metric-spec-index-recall](#metric-spec-index-recall) (Specification recall at k)

**Interface name**: search

**Implementations**:
- [lexical-vector-gated](#spec-searchlexical-vector-gated) (Lexical vector gated)
- [lexical-only](#spec-searchlexical-only) (Lexical only)
- [weighted-tfidf](#spec-searchweighted-tfidf) (Field-weighted TF-IDF over the index)
- [term-overlap](#spec-searchterm-overlap) (Plain term overlap)

**Selected**: [lexical-vector-gated](#spec-searchlexical-vector-gated) (Lexical vector gated)

**Authoritative metric id**: [metric-spec-search](#metric-spec-search) (Spec search correctness)

**Delegates to**:
- none

**Change driver**: alignment with humans or policies

> Edge fields (optional): under an item of Metric ids (limitations) or Ideal ids (limitations) write a nested bullet such as `  - **Limitations**: text`.

> Not filled in (add a line such as `**Application question**: text` to fill one): Application question, Application answer, Certainty, Tags, Parent problem ids, Parent ideal ids, Governs metric ids.

## Implementations

### spec-search:lexical-only

<!-- esoi-base: solution_id=d96dea04 name=29667eda description=120f8e14 advantages=07648ba2 disadvantages=45839c3c artifacts=aa87f0d0 -->

**Solution id**: [spec-search](#spec-search) (Spec Search)

**Name**: Lexical only

**Description**: The baseline: the lexical top three, no vector search and no judge. Free and instant; shows what the rest adds.

**Advantages**: Free, instant and deterministic; shows what the vector search and judge add.

**Disadvantages**: Finds nothing when the request shares no word with a record.

**Artifacts**:
- [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### spec-search:lexical-vector-gated

<!-- esoi-base: solution_id=d96dea04 name=ac26cd00 description=35c42448 advantages=6b4db0ec disadvantages=c2baba59 artifacts=aa87f0d0 -->

**Solution id**: [spec-search](#spec-search) (Spec Search)

**Name**: Lexical vector gated

**Description**: Lexical plus vector candidates, fused, then the gate: a clear case and an empty case are answered with no judge call, any other costs one call over the best ``gate.pool`` candidates. The lexical stage is the field-weighted index. ``strategy`` ``judge-all`` and ``lexical`` run the other two stagings with the same arguments.

**Advantages**: A clear or empty case costs no judge call and every other costs one; the judge is kept for requests that need it; with no judge the fused candidates are the answer.

**Disadvantages**: The gate thresholds were tuned for one product's records and embedding model and need measuring on another's.

**Artifacts**:
- [implementations/python/esoi/understanding/spec_search/spec_search.py](spec_search.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### spec-search:weighted-tfidf

<!-- esoi-base: solution_id=d96dea04 name=a8b66529 description=74d2757e advantages=925adf7c disadvantages=0f421e32 artifacts=72c7a12c -->

**Solution id**: [spec-search](#spec-search) (Spec Search)

**Name**: Field-weighted TF-IDF over the index

**Description**: The lexical stage on its own: each entry's terms carry the weight of the heaviest field they appeared in (id and name 3, summary 2, body 1); a query term scores that weight times its inverse document frequency, taken from the index itself; hits can pull in linked records.

**Advantages**: Rare terms count more and a word in a record's name counts more than one in its body; deterministic; the index carries its own statistics, so a consumer needs no corpus pass. Selected because: the metric: it must rank the expected records higher than plain term overlap on the same cases

**Disadvantages**: Lexical only: a request that shares no word with a record's text finds nothing, which is why a consumer adds semantic search.

**Artifacts**:
- [implementations/python/esoi/understanding/spec_search/spec_index.py](spec_index.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

### spec-search:term-overlap

<!-- esoi-base: solution_id=d96dea04 name=ab20b061 description=09a22840 advantages=3506604f disadvantages=bc71c9ff artifacts=72c7a12c -->

**Solution id**: [spec-search](#spec-search) (Spec Search)

**Name**: Plain term overlap

**Description**: Count the terms a request shares with a record, every term and field worth the same.

**Advantages**: The simplest possible baseline; shows what weighting buys.

**Disadvantages**: Common words in a long record outweigh the rare word that identifies it.

**Artifacts**:
- [implementations/python/esoi/understanding/spec_search/spec_index.py](spec_index.py)

> Not filled in (add a line such as `**Sub intent**: text` to fill one): Sub intent, Uses solution ids.

## Metrics

### metric-spec-index-recall

<!-- esoi-base: name=3fd1e693 purpose=f5e27d1d record=50e177d7 solution_ids=d96dea04 command=7c4b6a52 parent_metric_ids=b0d9e928 run_policy_ids=a8083038 -->

**Name**: Specification recall at k

**Purpose**: Measures whether the records a request concerns are among the first few returned for labelled requests (direct, longer and noisier, naming two records, and concerning nothing), run on the live index of this repository's own records, and what share of the records' size the tier-0 scan costs. Nothing is simulated: the index and both ranking functions are the shipped code; a request whose words share nothing with its record is expected to be missed here and is the job of a consumer's vector search.

**Record**: Cases passed out of cases run for each implementation on the same cases (a case passes when every expected record is in the top k, or the scan stays under its size ceiling), one row per run in the results log pinned to the commit and the case hash.

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Command**: esoi run spec_index --impl weighted_tfidf; esoi run spec_index --impl term_overlap

**Parent metric ids**:
- [metric-keep-metric-record](../../optimization/keep_metric_record/RECORDS.md#metric-keep-metric-record) (Metric record kept)
- [metric-spec-search](#metric-spec-search) (Spec search correctness)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Limitations**: text` to fill one): Limitations, Cascading conditionals.

### metric-spec-search

<!-- esoi-base: name=87655986 purpose=b2ad4cc6 record=9c3817fb limitations=7c2950d6 solution_ids=d96dea04 command=cfb62a1b parent_metric_ids=954550da run_policy_ids=a8083038 -->

**Name**: Spec search correctness

**Purpose**: Measures whether the records and items a request concerns are among the ranked keys for labelled requests (plain words, an item of another source, and a request about nothing) on the live records of this repository.

**Record**: Cases passed out of cases run for each implementation on the same cases, one row per run in the results log pinned to the commit and the case hash.

**Limitations**: No vector search or judge is injected, because a stand-in would measure the stand-in, so the selected arm and the baseline tie here. What the vector search, the judge and the gate thresholds add is measured by the adopter that supplies them.

**Solution ids**:
- [spec-search](#spec-search) (Spec Search)

**Command**: esoi run spec_search --impl gated; esoi run spec_search --impl lexical_only

**Parent metric ids**:
- [metric-adoption-effort](../../RECORDS.md#metric-adoption-effort) (Adoption effort)

**Run policy ids**:
- [when-metrics-are-run](../../optimization/when_metrics_are_run/RECORDS.md#when-metrics-are-run) (When Metrics Are Run)

> Edge fields (optional): under an item of Cascading conditionals (instruction, rating, pass, when) write a nested bullet such as `  - **Instruction**: text`.

> Not filled in (add a line such as `**Cascading conditionals**: text` to fill one): Cascading conditionals.
