# Word ranking

**Purpose:** Narrow an intent's specifications to the few a task's words point to, at no cost, and let all of them be scanned in brief.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's understanding tools](../../README.md) > [Specification search](../README.md) > Word ranking

Part of [Specification search](../README.md)

## [Word ranking](README.md) (`word-ranking`)

**Approach:** Rank every specification by the words it shares with the task, propose the few that rank highest, and keep one line of each for scanning.

**Application question:** What task's words should be matched against your specifications, and how many specifications should be proposed?

**Out of scope:** Meaning beyond the words: a specification that bears on a task worded differently is not found here. It's also not the decision of what reaches the reader, only of what is proposed.

- **Entry call:** `esoi.run("word-ranking", ...)`
- **Selected implementation:** **[Weighted words](SPECS.md#word-rankingweighted-tfidf):** A word counts more the rarer it is across all specifications, and more in a name than in a summary, and in a summary than in the body. A specification's rank is the sum of what each word it shares with the task counts, with singular and plural forms taken as one word.
- **Metric:** **[Real measurement](SPECS.md#metric-for-word-ranking):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: labelled tasks over the library's own specifications, and the scan of one line for each specification. Pass rule: a task passes when every specification it concerns is among the first few ranked, and the scan passes when its lines, all taken together, are under a set fraction of every specification in full. Ensures: Ensures the specifications a task concerns are among the few proposed before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full. Limits: A task that shares no words with the specification it concerns is expected to be missed. The tasks are labelled over this library's own specifications, so the result may not hold for specifications written in another vocabulary.
    - **[Reference-set check](../../../optimization/measurement_harness/reference_set_check/README.md):** Give owners of a step that returns a set of items a trustworthy yes or no on whether each returned set was right.
      - **Parameters:** For each task the specifications it concerns, none forbidden, and the cap of the few ranked; the scan's cap is the set fraction of every specification in full.
- Implemented by: [`implementations/python/esoi/understanding/spec_search/spec_index.py`](../spec_index.py), [`implementations/python/evaluation/components/spec_index/__init__.py`](../../../../evaluation/components/spec_index/__init__.py), [`implementations/python/evaluation/components/spec_index/cases.json`](../../../../evaluation/components/spec_index/cases.json), [`implementations/python/evaluation/components/spec_index/impls/__init__.py`](../../../../evaluation/components/spec_index/impls/__init__.py), [`implementations/python/evaluation/components/spec_index/impls/live.py`](../../../../evaluation/components/spec_index/impls/live.py), [`implementations/python/evaluation/components/spec_index/impls/term_overlap.py`](../../../../evaluation/components/spec_index/impls/term_overlap.py), [`implementations/python/evaluation/components/spec_index/impls/weighted_tfidf.py`](../../../../evaluation/components/spec_index/impls/weighted_tfidf.py), [`implementations/python/evaluation/components/spec_index/interface.py`](../../../../evaluation/components/spec_index/interface.py) and 1 more

### Top implementations of Word ranking

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `weighted_tfidf` | 89% (31 of 35 cases) | free |  |
| 2 | `term_overlap` | 74% (26 of 35 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Real measurement](SPECS.md#metric-for-word-ranking)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Weighted words](SPECS.md#word-rankingweighted-tfidf)** | `word-ranking:weighted-tfidf` | A word counts more the rarer it is across all specifications, and more in a name than in a summary, and in a summary than in the body. A specification's rank is the sum of what each word it shares with the task counts, with singular and plural forms taken as one word. | [`spec_index.py`](../spec_index.py) | selected | none |
| **[Plain overlap of words](SPECS.md#word-rankingterm-overlap)** | `word-ranking:term-overlap` | Specifications are ranked by the count of words they share with a task, every word and every field counting the same. | [`spec_index.py`](../spec_index.py) |  | none |

## Metrics

- **[Real measurement](SPECS.md#metric-for-word-ranking):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `weighted_tfidf`, 31 of 35 cases)

## Where to go next

- Up: [implementations/python/esoi/understanding/spec_search](../README.md)
- Intent: [ESOI library's understanding tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
