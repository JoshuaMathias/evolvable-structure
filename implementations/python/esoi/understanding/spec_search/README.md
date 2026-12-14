# Spec Search

**Purpose:** Bring each reader the specifications that bear on their task.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Spec Search

Part of [ESOI library's understanding tools](../README.md)

## Spec Search (`spec-search`)

- Out of scope: Understanding what is found, or judging whether work satisfies it; this solution finds and the reader understands. It's also not a system's own means of judging meaning, which each system supplies.
- Entry call: `esoi.run("spec-search", ...)`
- Selected implementation: Staged search with a confidence gate (`lexical-vector-gated`)
- Metric: Search relevance, Recall by words alone
- Implemented by: [`implementations/python/esoi/understanding/spec_search/spec_index.py`](spec_index.py), [`implementations/python/esoi/understanding/spec_search/spec_search.py`](spec_search.py), [`implementations/python/evaluation/components/spec_index/__init__.py`](../../../evaluation/components/spec_index/__init__.py), [`implementations/python/evaluation/components/spec_index/cases.json`](../../../evaluation/components/spec_index/cases.json), [`implementations/python/evaluation/components/spec_index/impls/__init__.py`](../../../evaluation/components/spec_index/impls/__init__.py), [`implementations/python/evaluation/components/spec_index/impls/live.py`](../../../evaluation/components/spec_index/impls/live.py), [`implementations/python/evaluation/components/spec_index/impls/term_overlap.py`](../../../evaluation/components/spec_index/impls/term_overlap.py), [`implementations/python/evaluation/components/spec_index/impls/weighted_tfidf.py`](../../../evaluation/components/spec_index/impls/weighted_tfidf.py) and 12 more

### Top implementations of Spec Search

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `weighted_tfidf` | 89% (31 of 35 cases) | free |  |
| 2 | `term_overlap` | 74% (26 of 35 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Recall by words alone. Ensures ranking by words alone places the specifications a task concerns among the first few, at a small fraction of the attention that reading every specification would take.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Words only | `spec-search:lexical-only` | Specifications are ranked only by the words they share with a task, and the first few are returned with what they connect to. Nothing is supplied by the system and nothing is judged. | [`spec_search.py`](spec_search.py) |  |
| Staged search with a confidence gate | `spec-search:lexical-vector-gated` | Specifications are ranked by the words they share with a task, weighted by how rare each word is and where it appears, and that ranking is fused with a ranking by meaning when the system supplies one. A gate with named thresholds then decides: a clear result or an empty one is returned at once, and any other is put once to a judge the system supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no search by meaning or judge is supplied, or either fails, the cheaper ranking is the answer. | [`spec_search.py`](spec_search.py) | selected |
| Weighted words | `spec-search:weighted-tfidf` | The ranking by words on its own: a word counts more the rarer it is across all specifications, and more in a name than in a summary, and in a summary than in the body. The index of specifications carries these statistics itself, and a specification found can bring those it connects to. | [`spec_index.py`](spec_index.py) |  |
| Plain overlap of words | `spec-search:term-overlap` | Specifications are ranked by the count of words they share with a task, every word and every field counting the same. | [`spec_index.py`](spec_index.py) |  |

## Metrics

- Recall by words alone (`metric-spec-index-recall`): Ensures ranking by words alone places the specifications a task concerns among the first few, at a small fraction of the attention that reading every specification would take. (leader `weighted_tfidf`, 31 of 35 cases)
- Search relevance (`metric-spec-search`): Ensures each reader receives the specifications that bear on their task, and an indication when none do. (leader `gated`, 6 of 6 cases)

## Problems

- Relevant specifications not found (`prob-intent-specs-not-found-for-new-input`): Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.
- Finding rebuilt by each system (`prob-spec-search`): Each system that brings relevant specifications to its readers builds its own way of finding them, so what one learns about finding does not improve the others.

## Ideals

- Focused attention (`ideal-right-spec-at-the-right-time`): Attention is the scarcest resource of those who carry out an intent. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.
- Shared discovery (`ideal-spec-search`): How to find what is relevant among connected specifications is general to any system; only a system's own content and judgement of meaning are particular to it. What is general serves best when held once, where each improvement benefits every system that relies on it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
