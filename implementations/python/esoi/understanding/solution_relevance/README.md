# solution_relevance

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > solution_relevance

Part of [ESOI library's understanding tools](../README.md)

## Solution relevance (`solution-relevance`)

Identify every solution a matter concerns.

- Out of scope: What each solution then makes of the matter. It's also not a search for a specification to read.
- Delegates to: spec-search
- Entry call: `esoi.run("solution-relevance", ...)`
- Selected implementation: Word matches weighted by connections (`index_with_links`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/understanding/solution_relevance/relevance.py`](relevance.py), [`implementations/python/esoi/understanding/solution_relevance/relevance_cases.py`](relevance_cases.py), [`implementations/python/evaluation/components/solution_relevance/__init__.py`](../../../evaluation/components/solution_relevance/__init__.py), [`implementations/python/evaluation/components/solution_relevance/build_cases.py`](../../../evaluation/components/solution_relevance/build_cases.py), [`implementations/python/evaluation/components/solution_relevance/cases.json`](../../../evaluation/components/solution_relevance/cases.json), [`implementations/python/evaluation/components/solution_relevance/hand_cases.json`](../../../evaluation/components/solution_relevance/hand_cases.json), [`implementations/python/evaluation/components/solution_relevance/impls/__init__.py`](../../../evaluation/components/solution_relevance/impls/__init__.py), [`implementations/python/evaluation/components/solution_relevance/impls/index_with_links.py`](../../../evaluation/components/solution_relevance/impls/index_with_links.py) and 5 more

### Top implementations of Solution relevance

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Metric fit. Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Relevance completeness (`measure-solution-relevance`)

Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Word matches weighted by connections | `solution-relevance:index_with_links` | A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts toward the solutions that specification names, and counts again at half weight for each solution or implementation it connects to, so a solution approached through several of its specifications rises. Scores are summed per solution, and a solution scoring under a quarter of the best is left out. | [`relevance.py`](relevance.py) | selected |
| Word matches alone | `solution-relevance:lexical_index` | A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts once toward the solutions that specification names; scores are summed per solution, and a solution scoring under a quarter of the best is left out. | [`relevance.py`](relevance.py) |  |
| AI reads every solution | `solution-relevance:model_classifier` | An AI of the fast tier reads the matter beside a one-line summary of every solution, taken from the index of specifications that search keeps, and names the solutions it concerns. | [`model_classifier.py`](../../../evaluation/components/solution_relevance/impls/model_classifier.py) |  |
| Word matches, then an AI | `solution-relevance:lexical_then_model` | Word matching proposes a wider list of candidate solutions, and an AI of the fast tier chooses among those candidates only. | [`lexical_then_model.py`](../../../evaluation/components/solution_relevance/impls/lexical_then_model.py) |  |

## Metrics

- Relevance completeness (`metric-solution-relevance`): Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear. (leader `index_with_links`, 53 of 86 cases)

## Problems

- Relevant solutions unknown (`prob-relevant-solutions-not-named`): A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.

## Ideals

- Relevant awareness (`ideal-no-solution-skipped`): Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
