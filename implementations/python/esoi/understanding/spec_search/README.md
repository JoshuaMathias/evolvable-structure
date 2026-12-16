# Specification search

**Purpose:** Bring each reader the specifications that bear on their task.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Specification search

Part of [ESOI library's understanding tools](../README.md)

## [Specification search](README.md) (`spec-search`)

**Approach:** Rank an intent's specifications by their bearing on a task, and return the few that rank highest, each with what it connects to, or nothing where none bears.

**Application question:** What task are you beginning, and how many of the specifications that bear on it do you want to read?

**Out of scope:** Understanding what is found, or judging whether work satisfies it; this solution finds and the reader understands. It's also not a judge of meaning: where one is used, the intent that uses the search supplies it.

- **Entry call:** `esoi.run("spec-search", ...)`
- **Selected implementation:** **[Staged search with a confidence gate](SPECS.md#spec-searchlexical-vector-gated):** Relevance is found in stages of rising cost. Specifications are first ranked by the words they share with the task, as Word ranking proposes them, and that ranking is fused with a ranking by meaning when the intent supplies one. A gate then reads how strongly, and how alike, the two rankings point: a clear result or an empty one is returned at once, and any other is put once to a judge the intent supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no ranking by meaning or judge is supplied, or either fails, the ranking by words is the answer. **Uses:** [Word ranking](word_ranking/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-specification-search):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: tasks, each with the specifications it concerns, and tasks that concern none. Pass rule: a task passes when every specification it concerns is among the few returned and nothing is returned for a task that concerns nothing; the value is the average over tasks. Ensures: Ensures each reader receives the specifications that bear on their task, and an indication when none do. Limits: Which specifications a task concerns is a labeller's judgement, so the metric inherits what the labeller noticed. With no judgement of meaning supplied, a task that shares no words with what it concerns is expected to be missed, and what an intent's own judgement adds is seen only where that intent measures it.
    - **[Reference-set check](../../optimization/measurement_harness/reference_set_check/README.md):** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.
      - **Parameters:** For each task the specifications it concerns, none forbidden, and the cap of a few returned; a task that concerns nothing needs none, and anything returned for it fails.
- Implemented by: [`docs/explanation/choosing-by-metric.md`](../../../../../docs/explanation/choosing-by-metric.md), [`docs/explanation/first-stage-needs-no-model.md`](../../../../../docs/explanation/first-stage-needs-no-model.md), [`docs/explanation/one-search-for-specs-and-items.md`](../../../../../docs/explanation/one-search-for-specs-and-items.md), [`docs/how-to/search-specs-and-items.md`](../../../../../docs/how-to/search-specs-and-items.md), [`implementations/python/esoi/understanding/spec_search/spec_search.py`](spec_search.py), [`implementations/python/evaluation/components/spec_search/__init__.py`](../../../evaluation/components/spec_search/__init__.py), [`implementations/python/evaluation/components/spec_search/broken/__init__.py`](../../../evaluation/components/spec_search/broken/__init__.py), [`implementations/python/evaluation/components/spec_search/broken/naive_order.py`](../../../evaluation/components/spec_search/broken/naive_order.py) and 7 more

### Top implementations of Specification search

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `gated` | 100% (6 of 6 cases) | free |  |
| 2 | `lexical_only` | 100% (6 of 6 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Real measurement](SPECS.md#metric-for-specification-search)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Word ranking](word_ranking/README.md)** (solution with implementations): Narrow an intent's specifications to the few a task's words point to, at no cost, and let all of them be scanned in brief.

## Diagram

Each arrow points to a solution that uses the outputs of the one it comes from, and its label names those outputs.

```mermaid
flowchart LR
    s0["Specification search<br/>(spec-search)"]
    s1["Word ranking<br/>(word-ranking)"]
    s1 -->|"The specifications that share words with the task, best first, each with its score and the words matched"| s0
```

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Staged search with a confidence gate](SPECS.md#spec-searchlexical-vector-gated)** | `spec-search:lexical-vector-gated` | Relevance is found in stages of rising cost. Specifications are first ranked by the words they share with the task, as Word ranking proposes them, and that ranking is fused with a ranking by meaning when the intent supplies one. A gate then reads how strongly, and how alike, the two rankings point: a clear result or an empty one is returned at once, and any other is put once to a judge the intent supplies, over the best few candidates. Each specification returned brings the specifications it connects to. When no ranking by meaning or judge is supplied, or either fails, the ranking by words is the answer. | [`spec_search.py`](spec_search.py) | selected | [Word ranking](word_ranking/README.md) |
| **[Words alone](SPECS.md#spec-searchweighted-tfidf)** | `spec-search:weighted-tfidf` | The ranking by words is the whole search: the first few specifications that Word ranking proposes are returned, each with those it connects to, and no judgement of meaning is made. | [`spec_search.py`](spec_search.py) |  | [Word ranking](word_ranking/README.md) |

## Metrics

- **[Real measurement](SPECS.md#metric-for-specification-search):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `gated`, 6 of 6 cases)

## Problems

- **[Relevant specifications not found](SPECS.md#prob-intent-specs-not-found-for-new-input):** Among all that an intent specifies, the few specifications that bear on the task at hand are not found, or are found only by reading most of the rest.

## Ideals

- **[Focused attention](SPECS.md#ideal-right-spec-at-the-right-time):** Attention given to what does not bear on a task is taken from what does. Understanding is greatest when attention goes only to what bears on the task at hand, and nothing that bears on it is missing.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Down: [implementations/python/esoi/understanding/spec_search/word_ranking](word_ranking/README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
