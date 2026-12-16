# spec_search

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > spec_search

Part of [ESOI library's understanding tools](../README.md)

## Specification search (`spec-search`)

Bring each reader the specifications that bear on their task.

- Out of scope: Understanding what is found, or judging whether work satisfies it; this solution finds and the reader understands. It's also not a judge of meaning: where one is used, the intent that uses the search supplies it.
- Delegates to: word-ranking
- Entry call: `esoi.run("spec-search", ...)`
- Selected implementation: Staged search with a confidence gate (`lexical-vector-gated`)
- Metric: none yet
- Implemented by: [`docs/explanation/choosing-by-metric.md`](../../../../../docs/explanation/choosing-by-metric.md), [`docs/explanation/first-stage-needs-no-model.md`](../../../../../docs/explanation/first-stage-needs-no-model.md), [`docs/explanation/one-search-for-specs-and-items.md`](../../../../../docs/explanation/one-search-for-specs-and-items.md), [`docs/how-to/search-specs-and-items.md`](../../../../../docs/how-to/search-specs-and-items.md), [`implementations/python/esoi/understanding/spec_search/spec_search.py`](spec_search.py), [`implementations/python/evaluation/components/spec_search/__init__.py`](../../../evaluation/components/spec_search/__init__.py), [`implementations/python/evaluation/components/spec_search/broken/__init__.py`](../../../evaluation/components/spec_search/broken/__init__.py), [`implementations/python/evaluation/components/spec_search/broken/naive_order.py`](../../../evaluation/components/spec_search/broken/naive_order.py) and 7 more

### Top implementations of Specification search

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `gated` | 100% (6 of 6 cases) | free |  |
| 2 | `lexical_only` | 100% (6 of 6 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Search relevance. Ensures each reader receives the specifications that bear on their task, and an indication when none do.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Search relevance (`measure-spec-search`)

Ensures each reader receives the specifications that bear on their task, and an indication when none do.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## One level below

- [Word ranking](word_ranking/README.md) (solution with implementations): Narrow an intent's specifications to the few a task's words point to, at no cost, and let all of them be scanned in brief.
- [Candidate recall](word_ranking/README.md) (solution with implementations): Ensures the specifications a task concerns are among the few proposed before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full.

## Diagram

An arrow runs from the solution that provides to the solution that builds on it; its label is what the provider outputs.

```mermaid
flowchart LR
    s0["Specification search<br/><i>spec-search</i>"]
    s1["Word ranking<br/><i>word-ranking</i>"]
    s1 -->|"The specifications that share words with the task, best first, each with its score and the words matched"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Staged search with a confidence gate | `spec-search:lexical-vector-gated` | Relevance is found in stages of rising cost. Specifications are first ranked by the words they share with the task, as Word ranking proposes them, and that ranking is fused with a ranking by meaning when the intent supplies one. A gate then reads how strongly, and how alike, the two rankings point: a clear result or an empty one is returned at once, and any other is put once to a judge the intent supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no ranking by meaning or judge is supplied, or either fails, the ranking by words is the answer. | [`spec_search.py`](spec_search.py) | selected |
| Words alone | `spec-search:weighted-tfidf` | The ranking by words is the whole search: the first few specifications that Word ranking proposes are returned, each with those it connects to, and no judgement of meaning is made. | [`spec_search.py`](spec_search.py) |  |

## Metrics

- Search relevance (`metric-spec-search`): Ensures each reader receives the specifications that bear on their task, and an indication when none do. (leader `gated`, 6 of 6 cases)

## Problems

- Relevant specifications not found (`prob-intent-specs-not-found-for-new-input`): Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.

## Ideals

- Focused attention (`ideal-right-spec-at-the-right-time`): Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Down: [implementations/python/esoi/understanding/spec_search/word_ranking](word_ranking/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
