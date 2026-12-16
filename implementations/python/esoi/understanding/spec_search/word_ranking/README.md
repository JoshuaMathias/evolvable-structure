# word_ranking

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI library's understanding tools](../../README.md) > [spec_search](../README.md) > word_ranking

Part of [spec_search](../README.md)

## Word ranking (`word-ranking`)

Narrow an intent's specifications to the few a task's words point to, at no cost, and let all of them be scanned in brief.

- Out of scope: Meaning beyond the words: a specification that bears on a task worded differently is not found here. It's also not the decision of what reaches the reader, only of what is proposed.
- Entry call: `esoi.run("word-ranking", ...)`
- Selected implementation: Weighted words (`weighted-tfidf`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/understanding/spec_search/spec_index.py`](../spec_index.py), [`implementations/python/evaluation/components/spec_index/__init__.py`](../../../../evaluation/components/spec_index/__init__.py), [`implementations/python/evaluation/components/spec_index/cases.json`](../../../../evaluation/components/spec_index/cases.json), [`implementations/python/evaluation/components/spec_index/impls/__init__.py`](../../../../evaluation/components/spec_index/impls/__init__.py), [`implementations/python/evaluation/components/spec_index/impls/live.py`](../../../../evaluation/components/spec_index/impls/live.py), [`implementations/python/evaluation/components/spec_index/impls/term_overlap.py`](../../../../evaluation/components/spec_index/impls/term_overlap.py), [`implementations/python/evaluation/components/spec_index/impls/weighted_tfidf.py`](../../../../evaluation/components/spec_index/impls/weighted_tfidf.py), [`implementations/python/evaluation/components/spec_index/interface.py`](../../../../evaluation/components/spec_index/interface.py) and 1 more

### Top implementations of Word ranking

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `weighted_tfidf` | 89% (31 of 35 cases) | free |  |
| 2 | `term_overlap` | 74% (26 of 35 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** Candidate recall. Ensures the specifications a task concerns are among the few proposed before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Candidate recall (`measure-spec-index-recall`)

Ensures the specifications a task concerns are among the few proposed before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Weighted words | `word-ranking:weighted-tfidf` | A word counts more the rarer it is across all specifications, and more in a name than in a summary, and in a summary than in the body. A specification's rank is the sum of what each word it shares with the task counts, with singular and plural forms taken as one word. | [`spec_index.py`](../spec_index.py) | selected |
| Plain overlap of words | `word-ranking:term-overlap` | Specifications are ranked by the count of words they share with a task, every word and every field counting the same. | [`spec_index.py`](../spec_index.py) |  |

## Metrics

- Candidate recall (`metric-spec-index-recall`): Ensures the specifications a task concerns are among the few proposed before any judgement of meaning, and that scanning every specification in brief stays a small fraction of reading them all in full. (leader `weighted_tfidf`, 31 of 35 cases)

## Where to go next

- Up: [implementations/python/esoi/understanding/spec_search](../README.md)
- Intent: [ESOI library's understanding tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
