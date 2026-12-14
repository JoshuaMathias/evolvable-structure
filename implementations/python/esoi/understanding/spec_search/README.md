# Specification search

**Purpose:** Bring each reader the specifications that bear on their task.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Specification search

Part of [ESOI library's understanding tools](../README.md)

## Specification search (`spec-search`)

- Out of scope: Understanding what is found, or judging whether work satisfies it; this solution finds and the reader understands. It's also not a judge of meaning: where one is used, the intent that uses the search supplies it.
- Entry call: `esoi.run("spec-search", ...)`
- Selected implementation: Staged search with a confidence gate (`lexical-vector-gated`)
- Metric: Search relevance, Candidate recall
- Implemented by: [`docs/explanation/choosing-by-metric.md`](../../../../../docs/explanation/choosing-by-metric.md), [`docs/explanation/first-stage-needs-no-model.md`](../../../../../docs/explanation/first-stage-needs-no-model.md), [`docs/explanation/one-search-for-records-and-items.md`](../../../../../docs/explanation/one-search-for-records-and-items.md), [`docs/how-to/search-specs-and-items.md`](../../../../../docs/how-to/search-specs-and-items.md), [`implementations/python/esoi/understanding/spec_search/spec_index.py`](spec_index.py), [`implementations/python/esoi/understanding/spec_search/spec_search.py`](spec_search.py), [`implementations/python/evaluation/components/spec_index/__init__.py`](../../../evaluation/components/spec_index/__init__.py), [`implementations/python/evaluation/components/spec_index/cases.json`](../../../evaluation/components/spec_index/cases.json) and 16 more

### Top implementations of Specification search

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `weighted_tfidf` | 89% (31 of 35 cases) | free |  |
| 2 | `term_overlap` | 74% (26 of 35 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Candidate recall. Ensures the specifications a task concerns are among the first few a search proposes before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Staged search with a confidence gate | `spec-search:lexical-vector-gated` | Relevance is found in stages of rising cost. Specifications are first ranked by the words they share with the task, a word counting more the rarer it is and more in a name than in the body, and that ranking is fused with a ranking by meaning when the intent supplies one. A gate then reads how strongly, and how alike, the two rankings point: a clear result or an empty one is returned at once, and any other is put once to a judge the intent supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no ranking by meaning or judge is supplied, or either fails, the ranking by words is the answer. | [`spec_search.py`](spec_search.py) | selected |
| Weighted words | `spec-search:weighted-tfidf` | The ranking by words is the whole search: a word counts more the rarer it is across all specifications, and more in a name than in a summary, and in a summary than in the body. The first few specifications are returned, and each can bring those it connects to. | [`spec_index.py`](spec_index.py) |  |
| Plain overlap of words | `spec-search:term-overlap` | Specifications are ranked by the count of words they share with a task, every word and every field counting the same. | [`spec_index.py`](spec_index.py) |  |

## Metrics

- Candidate recall (`metric-spec-index-recall`): Ensures the specifications a task concerns are among the first few a search proposes before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full. (leader `weighted_tfidf`, 31 of 35 cases)
- Search relevance (`metric-spec-search`): Ensures each reader receives the specifications that bear on their task, and an indication when none do. (leader `gated`, 6 of 6 cases)

## Problems

- Relevant specifications not found (`prob-intent-specs-not-found-for-new-input`): Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.

## Ideals

- Focused attention (`ideal-right-spec-at-the-right-time`): Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
