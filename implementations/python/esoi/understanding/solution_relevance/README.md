# Solution relevance

**Purpose:** Identify every solution a change, proposal or request concerns.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Solution relevance

Part of [ESOI library's understanding tools](../README.md)

## Solution relevance (`solution-relevance`)

- Out of scope: What each solution then makes of the matter. It's also not a search for a specification to read, and not a judgement of what kind of answer a request wants.
- Delegates to: spec-search
- Entry call: `esoi.run("solution-relevance", ...)`
- Selected implementation: Word matches carried along connections (`index_with_links`)
- Metric: Relevance completeness
- Implemented by: [`implementations/python/esoi/understanding/solution_relevance/relevance.py`](relevance.py), [`implementations/python/esoi/understanding/solution_relevance/relevance_cases.py`](relevance_cases.py), [`implementations/python/evaluation/components/solution_relevance/__init__.py`](../../../evaluation/components/solution_relevance/__init__.py), [`implementations/python/evaluation/components/solution_relevance/build_cases.py`](../../../evaluation/components/solution_relevance/build_cases.py), [`implementations/python/evaluation/components/solution_relevance/cases.json`](../../../evaluation/components/solution_relevance/cases.json), [`implementations/python/evaluation/components/solution_relevance/hand_cases.json`](../../../evaluation/components/solution_relevance/hand_cases.json), [`implementations/python/evaluation/components/solution_relevance/impls/__init__.py`](../../../evaluation/components/solution_relevance/impls/__init__.py), [`implementations/python/evaluation/components/solution_relevance/impls/index_with_links.py`](../../../evaluation/components/solution_relevance/impls/index_with_links.py) and 5 more

### Top implementations of Solution relevance

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Word matches carried along connections (`index_with_links`) | score 0.63 (53 of 86 cases) | free | selected |
| 2 | Word matches alone (`lexical_index`) | score 0.62 (53 of 86 cases) | free |  |
| 3 | Word matches, then an AI (`lexical_then_model`) | score 0.50 (64 of 86 cases) | $0.0001 |  |

1 more compared; the full list is in the results log.

**How it is scored:** Relevance completeness. Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Word matches carried along connections | `solution-relevance:index_with_links` | A matter is matched by its words against every specification, weighting the fields that say most. Each match is carried to the solution it belongs to and, at half weight, to the solutions and implementations it connects to; scores are summed per solution, and those near the best are kept. | [`relevance.py`](relevance.py) | selected |
| Word matches alone | `solution-relevance:lexical_index` | A matter is matched by its words against every specification, weighting the fields that say most, and each match is carried only to the solution it belongs to. | [`relevance.py`](relevance.py) |  |
| AI reads every solution | `solution-relevance:model_classifier` | An AI of the fast tier reads a one-line summary of every solution beside the matter and names the solutions it concerns. | [`model_classifier.py`](../../../evaluation/components/solution_relevance/impls/model_classifier.py) |  |
| Word matches, then an AI | `solution-relevance:lexical_then_model` | Word matching proposes a wider list of candidate solutions, and an AI of the fast tier chooses among those candidates only. | [`lexical_then_model.py`](../../../evaluation/components/solution_relevance/impls/lexical_then_model.py) |  |

## Metrics

- Relevance completeness (`metric-solution-relevance`): Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear. (leader `index_with_links`, 53 of 86 cases)
- Fit of relevance completeness (`metric-solution-relevance-fit`): Ensures the metric Relevance completeness measures what its solution exists to achieve, as the intent owner judges it.

## Problems

- Relevant solutions unknown (`prob-relevant-solutions-not-named`): A change, a proposal or a request concerns some of an intent's solutions, and which ones is not known when work on it begins.

## Ideals

- Relevant awareness (`ideal-no-solution-skipped`): Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
