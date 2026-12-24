# Identify relevant solutions

**Purpose:** Identify every solution a matter concerns.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Identify relevant solutions

Part of [Pragmatic Understanding](../README.md)

## [Identify relevant solutions](README.md) ([`solution-relevance`](SPECS.md#solution-relevance))

**Approach:** Compare a matter, in its own words, with what an intent's specifications say, and return the solutions it most concerns, best first, with the level above each.

**Application question:** What matter do you want matched to your solutions, and to how many of them?

**Out of scope:** What each solution then makes of the matter. It's also not a search for a specification to read.

- **Problems:**
  - **[Relevant solutions unknown](SPECS.md#prob-relevant-solutions-not-named):** A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.
  - **[Existing solution unused](../../SPECS.md#prob-existing-solution-unused):** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- **Ideals:**
  - **[Relevant awareness](SPECS.md#ideal-no-solution-skipped):** Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
  - **[Leveraged structure](../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Search specifications](../spec_search/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Consider existing solutions](../solution_consideration/README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("solution-relevance", ...)`
- **Selected implementation:** **[Word Matches Weighted by Connections](SPECS.md#solution-relevanceindex_with_links):** A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts toward the solutions that specification names, and counts again at half weight for each solution or implementation it connects to, so a solution approached through several of its specifications rises. Scores are summed per solution, and a solution scoring under a quarter of the best is left out.
- **Metric:** **[Rate a measure's specification](../solution_consideration/SPECS.md#metric-for-consider-existing-solutions-fit):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the metric of a solution whose implementations may call an AI, one at a time (the metrics named under Measures metric ids). Role: what its solution needs. Rater: the intent owner. Scale: the metric-fit scale (the measure-rating arm metric-fit), one question of validity, a level from 0 to 1. Was the solution Metric fit (measure-solution-consideration-fit), now only these parameters. Purpose: Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it. Approach: Rate one metric at a time on one question of validity, from the intent owner's judgement of its design and of what its runs have covered, as a level from 0 to 1. Measures of success: The share of the listed metrics rated by their intent owner, and the agreement of a second rater with the owner on the level given to a sample of them. Limitations: It is one judgement at one time, of the metric's design and of what its runs have covered. It runs no case itself, so a fault that shows only when implementations are scored is not seen.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-identify-relevant-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness.Passed share, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: matters, drawn from requests and from summaries of changes in history, each with the solutions it concerns. Pass rule: the average over cases of an F-score in which recall weighs four times precision, balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15). Ensures: Ensures every solution a matter concerns is identified for its own consideration, with few that it does not concern, at a cost every matter can bear. Limits: A case drawn from history takes the summary of a change as the matter, which is shorter and more technical than a person's request, and a change that altered something for an unrelated reason labels a solution it did not concern. The cases labelled by hand are few. The cost of an implementation that calls an AI is an estimate.
    - **[Check answers against labels](../../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** The matters and the solutions each concerns, labelled by hand and from history before any implementation is scored; an implementation that learns is scored only on matters it did not learn from.
- Implemented by: [`implementations/python/esoi/understanding/solution_relevance/relevance.py`](relevance.py), [`implementations/python/esoi/understanding/solution_relevance/relevance_cases.py`](relevance_cases.py), [`implementations/python/evaluation/components/solution_relevance/__init__.py`](../../../evaluation/components/solution_relevance/__init__.py), [`implementations/python/evaluation/components/solution_relevance/build_cases.py`](../../../evaluation/components/solution_relevance/build_cases.py), [`implementations/python/evaluation/components/solution_relevance/cases.json`](../../../evaluation/components/solution_relevance/cases.json), [`implementations/python/evaluation/components/solution_relevance/hand_cases.json`](../../../evaluation/components/solution_relevance/hand_cases.json), [`implementations/python/evaluation/components/solution_relevance/impls/__init__.py`](../../../evaluation/components/solution_relevance/impls/__init__.py), [`implementations/python/evaluation/components/solution_relevance/impls/index_with_links.py`](../../../evaluation/components/solution_relevance/impls/index_with_links.py) and 5 more

### Top implementations of Identify relevant solutions

| Implementation | Result | In use |
|---|---|---|
| Word Matches Weighted by Connections (`index_with_links`) | not measured | selected |
| Word Matches Alone (`lexical_index`) | not measured |  |
| AI Reading of Every Solution (`model_classifier`) | not measured |  |
| Word Matches, then an AI (`lexical_then_model`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a measure's specification](../solution_consideration/SPECS.md#metric-for-consider-existing-solutions-fit)**. Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Word Matches Weighted by Connections](SPECS.md#solution-relevanceindex_with_links)** | `solution-relevance:index_with_links` | A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts toward the solutions that specification names, and counts again at half weight for each solution or implementation it connects to, so a solution approached through several of its specifications rises. Scores are summed per solution, and a solution scoring under a quarter of the best is left out. | [`relevance.py`](relevance.py) | selected | [Search specifications](../spec_search/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Word Matches Alone](SPECS.md#solution-relevancelexical_index)** | `solution-relevance:lexical_index` | A matter is matched by its words against every specification, a word counting more the rarer it is and more in a name than in the body. Each match counts once toward the solutions that specification names; scores are summed per solution, and a solution scoring under a quarter of the best is left out. | [`relevance.py`](relevance.py) |  | [Search specifications](../spec_search/README.md) |
| **[AI Reading of Every Solution](SPECS.md#solution-relevancemodel_classifier)** | `solution-relevance:model_classifier` | An AI of the fast tier reads the matter beside a one-line summary of every solution, taken from the index of specifications that search keeps, and names the solutions it concerns. | [`model_classifier.py`](../../../evaluation/components/solution_relevance/impls/model_classifier.py) |  | [Search specifications](../spec_search/README.md) |
| **[Word Matches, then an AI](SPECS.md#solution-relevancelexical_then_model)** | `solution-relevance:lexical_then_model` | Word matching proposes a wider list of candidate solutions, and an AI of the fast tier chooses among those candidates only. | [`lexical_then_model.py`](../../../evaluation/components/solution_relevance/impls/lexical_then_model.py) |  | [Search specifications](../spec_search/README.md) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-identify-relevant-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `index_with_links`, 53 of 86 cases)

## Problems

- **[Relevant solutions unknown](SPECS.md#prob-relevant-solutions-not-named):** A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.

## Ideals

- **[Relevant awareness](SPECS.md#ideal-no-solution-skipped):** Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
