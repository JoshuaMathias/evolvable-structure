# Spec Search

**Purpose:** Find the records, standards and product items that a request concerns, cheapest first, each with the records it links to.

Breadcrumb: [Top](../../../../../esoi/README.md) > [How People and Agents Come to Apply ESOI](../README.md) > Spec Search

Part of [How People and Agents Come to Apply ESOI](../README.md)

## Spec Search (`spec-search`)

- Out of scope: Embeddings, vector stores, prompts and model calls, which the caller supplies; judging what the work is worth.
- Entry call: `esoi.run("spec-search", ...)`
- Selected implementation: Lexical vector gated (`lexical-vector-gated`)
- Metric: Spec search correctness, Specification recall at k
- Implemented by: [`implementations/python/esoi/understanding/spec_search/spec_index.py`](spec_index.py), [`implementations/python/esoi/understanding/spec_search/spec_search.py`](spec_search.py), [`implementations/python/evaluation/components/spec_index/__init__.py`](../../../evaluation/components/spec_index/__init__.py), [`implementations/python/evaluation/components/spec_index/cases.json`](../../../evaluation/components/spec_index/cases.json), [`implementations/python/evaluation/components/spec_index/impls/__init__.py`](../../../evaluation/components/spec_index/impls/__init__.py), [`implementations/python/evaluation/components/spec_index/impls/live.py`](../../../evaluation/components/spec_index/impls/live.py), [`implementations/python/evaluation/components/spec_index/impls/term_overlap.py`](../../../evaluation/components/spec_index/impls/term_overlap.py), [`implementations/python/evaluation/components/spec_index/impls/weighted_tfidf.py`](../../../evaluation/components/spec_index/impls/weighted_tfidf.py) and 12 more

### Top implementations of Spec Search

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `weighted_tfidf` | 89% (31 of 35 cases) | free |  |
| 2 | `term_overlap` | 74% (26 of 35 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Specification recall at k. Measures whether the records a request concerns are among the first few returned for labelled requests (direct, longer and noisier, naming two records, and concerning nothing), run on the live index of this repository's own records, and what share of the records' size the tier-0 scan costs.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Lexical only | `spec-search:lexical-only` | The baseline: the lexical top three, no vector search and no judge. Free and instant; shows what the rest adds. | [`implementations/python/esoi/understanding/spec_search/spec_search.py`](spec_search.py) |  |
| Lexical vector gated | `spec-search:lexical-vector-gated` | Lexical plus vector candidates, fused, then the gate: a clear case and an empty case are answered with no judge call, any other costs one call over the best ``gate.pool`` candidates. The lexical stage is the field-weighted index. ``strategy`` ``judge-all`` and ``lexical`` run the other two stagings with the same arguments. | [`implementations/python/esoi/understanding/spec_search/spec_search.py`](spec_search.py) | selected |
| Field-weighted TF-IDF over the index | `spec-search:weighted-tfidf` | The lexical stage on its own: each entry's terms carry the weight of the heaviest field they appeared in (id and name 3, summary 2, body 1); a query term scores that weight times its inverse document frequency, taken from the index itself; hits can pull in linked records. | [`implementations/python/esoi/understanding/spec_search/spec_index.py`](spec_index.py) |  |
| Plain term overlap | `spec-search:term-overlap` | Count the terms a request shares with a record, every term and field worth the same. | [`implementations/python/esoi/understanding/spec_search/spec_index.py`](spec_index.py) |  |

## Metrics

- Specification recall at k (`metric-spec-index-recall`): Measures whether the records a request concerns are among the first few returned for labelled requests (direct, longer and noisier, naming two records, and concerning nothing), run on the live index of this repository's own records, and what share of the records' size the tier-0 scan costs. Nothing is simulated: the index and both ranking functions are the shipped code; a request whose words share nothing with its record is expected to be missed here and is the job of a consumer's vector search. (leader `weighted_tfidf`, 31 of 35 cases)
- Spec search correctness (`metric-spec-search`): Measures whether the records and items a request concerns are among the ranked keys for labelled requests (plain words, an item of another source, and a request about nothing) on the live records of this repository. (leader `gated`, 6 of 6 cases)

## Problems

- Specifications not found for new input (`prob-intent-specs-not-found-for-new-input`): A new use case or input arrives, and it is hard for a person or an AI to tell which of a project's problems, ideals, solutions, implementations and metrics apply without reading most of them. The specifications exist, but finding the relevant few is left to whoever happens to remember them.
- Specifications hard to search (`prob-spec-search`): A system that finds a repository's records for a request, or finds them together with its own notes or documents, rebuilds the same stages inside its own code: lexical scoring, a semantic search, rank fusion, a confidence gate, one judging call and the way a ranked record brings its links. The copy in one product cannot be reused or improved by the next.

## Ideals

- Right specification at the right time (`ideal-right-spec-at-the-right-time`): For any new use case or input, whoever applies a project's specifications works from the few that bear on it, at a small fraction of the cost of reading them all.
- Shared specification search (`ideal-spec-search`): An application that finds specifications for a request writes only what is its own, and every improvement to finding them reaches it without a change on its side.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [How People and Agents Come to Apply ESOI](../README.md)
- Repository: [top README](../../../../../README.md)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
