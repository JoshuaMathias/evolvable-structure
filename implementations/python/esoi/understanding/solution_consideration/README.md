# Consider existing solutions

**Purpose:** Inform every judgement about a solution, and everyone who carries it out, with what that solution has already learned.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Consider existing solutions

Part of [Pragmatic Understanding](../README.md)

## [Consider existing solutions](README.md) ([`solution-consideration`](SPECS.md#solution-consideration))

**Approach:** Prepare, for each solution a matter concerns, a briefing of what that solution has specified, measured and learned, placing what decides the judgement first within the attention available, and for each new solution list the existing and the more foundational candidates in order of the similarity of their problems and then their ideals.

**Application question:** What matter do you need to judge, what solution does it concern (or is it a new solution), and how much can the briefing hold?

**Out of scope:** Reaching the verdict; this solution prepares what whoever judges reads, and they decide. It's also not the choice of which solutions a matter concerns. How candidates are found and ordered is Find an applicable solution's, whose implementation the repository adopts.

- **Problems:**
  - **[Uninformed judgement](SPECS.md#prob-solution-skipped-in-a-broad-pass):** A matter that concerns several solutions is judged in one broad pass, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.
  - **[Solution misused](../../SPECS.md#prob-solution-misused):** A solution is applied to a case it was not meant for.
- **Ideals:**
  - **[Informed judgement](SPECS.md#ideal-each-solution-considered):** A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.
  - **[Leveraged structure](../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Identify relevant solutions](../solution_relevance/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Place a new solution](../solution_placement/README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("solution-consideration", {'project': '.', 'solution_id': ''})`
- **Selected implementation:** **[Network by Closeness](SPECS.md#solution-considerationnetwork_tiered):** A briefing is assembled from the network of specifications in rings of closeness to the solution: first its definition, its recorded results and which implementation is selected; then its metric, problems, ideals, implementations and the findings awaiting action on it; then its parent in brief, its children and the solutions it depends on by purpose and interface, and the solutions that depend on it by what they rely on. A solution with children adds how they combine. The rings fill the attention allowed in order, and what is cut is named. The solution's knowledge items are offered with the briefing: those that share rare words with the matter, with what is contradicted or expired left out.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-consider-existing-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: cases, each with the facts a supported verdict depends on and what to leave out, and where an AI judges, the supported verdict. Pass rule: a case passes when the briefing holds the facts the verdict depends on and leaves out what the case says to leave out (where an AI judges, when the supported verdict is reached); the result is balanced with cost and time by weights fixed before any implementation was scored (accuracy 0.7, cost 0.15, time 0.15). Ensures: Ensures a judgement about a solution is informed by what that solution has specified, measured and learned, most of all where the deciding fact is held nowhere else. Limits: Where no one judges (tier 2), it sees whether the deciding fact is present, not whether a reader uses it. Most cases are constructed after one real occasion or drawn from ESOI's own specifications, so other intents may differ. The cases on knowledge are few and were written alongside the selection they test.
- **Metric:** **[Rate a measure's specification](SPECS.md#metric-for-consider-existing-solutions-fit):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
  - **Formula:** [(measure-rating, 1)]
  - **Measured by:**
    - **[Rate a measure's specification](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/measure_rating/README.md):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.
      - **Parameters:** Measure: the metric of a solution whose implementations may call an AI, one at a time (the metrics named under Measures metric ids). Role: what its solution needs. Rater: the intent owner. Scale: the metric-fit scale (the measure-rating arm metric-fit), one question of validity, a level from 0 to 1. Was the solution Metric fit (measure-solution-consideration-fit), now only these parameters. Purpose: Ensures the metric of a solution whose implementations may call an AI measures what that solution needs, as its intent owner judges it. Approach: Rate one metric at a time on one question of validity, from the intent owner's judgement of its design and of what its runs have covered, as a level from 0 to 1. Measures of success: The share of the listed metrics rated by their intent owner, and the agreement of a second rater with the owner on the level given to a sample of them. Limitations: It is one judgement at one time, of the metric's design and of what its runs have covered. It runs no case itself, so a fault that shows only when implementations are scored is not seen.
- Implemented by: [`implementations/python/esoi/understanding/solution_consideration/experiments.py`](experiments.py), [`implementations/python/esoi/understanding/solution_consideration/fan_out.py`](fan_out.py), [`implementations/python/esoi/understanding/solution_consideration/investigations.py`](investigations.py), [`implementations/python/esoi/understanding/solution_consideration/knowledge.py`](knowledge.py), [`implementations/python/esoi/understanding/solution_consideration/knowledge_template.py`](knowledge_template.py), [`implementations/python/esoi/understanding/solution_consideration/network_specs.py`](network_specs.py), [`implementations/python/esoi/understanding/solution_consideration/solution_prompt.py`](solution_prompt.py), [`implementations/python/esoi/structure/structure_check/rules/consideration_rules.py`](../../structure/structure_check/rules/consideration_rules.py) and 18 more

### Top implementations of Consider existing solutions

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Network by Closeness (`network_tiered`) | score 1.00 (22 of 22 cases) | free | selected |
| 2 | No Knowledge Included (`no_knowledge`) | score 0.68 (12 of 22 cases) | free |  |
| 3 | All Knowledge Included (`all_knowledge`) | score 0.68 (12 of 22 cases) | free |  |

1 more compared; the full list is in the results log.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-consider-existing-solutions)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Network by Closeness](SPECS.md#solution-considerationnetwork_tiered)** | `solution-consideration:network_tiered` | A briefing is assembled from the network of specifications in rings of closeness to the solution: first its definition, its recorded results and which implementation is selected; then its metric, problems, ideals, implementations and the findings awaiting action on it; then its parent in brief, its children and the solutions it depends on by purpose and interface, and the solutions that depend on it by what they rely on. A solution with children adds how they combine. The rings fill the attention allowed in order, and what is cut is named. The solution's knowledge items are offered with the briefing: those that share rare words with the matter, with what is contradicted or expired left out. | [`fan_out.py`](fan_out.py) | selected | [Identify relevant solutions](../solution_relevance/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Specification Alone](SPECS.md#solution-considerationdefinition_only)** | `solution-consideration:definition_only` | The solution's own specification and nothing connected to it, cut to the attention allowed. | [`definition_only.py`](../../../evaluation/components/solution_consideration/impls/definition_only.py) |  | none |
| **[All Knowledge Included](SPECS.md#solution-considerationall_knowledge)** | `solution-consideration:all_knowledge` | A briefing drawn from the solution's network of specifications, with every knowledge item of the solution written into it, those contradicted or expired labelled as such. | [`all_knowledge.py`](../../../evaluation/components/solution_consideration/impls/all_knowledge.py) |  | none |
| **[No Knowledge Included](SPECS.md#solution-considerationno_knowledge)** | `solution-consideration:no_knowledge` | A briefing drawn from the solution's network of specifications, with no knowledge item of the solution. | [`no_knowledge.py`](../../../evaluation/components/solution_consideration/impls/no_knowledge.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-consider-existing-solutions):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `network_tiered`, 22 of 22 cases)
- **[Rate a measure's specification](SPECS.md#metric-for-consider-existing-solutions-fit):** Hold every measure to reflecting the likelihood that the solution it measures fulfills its role toward its intent's ideals.

## Problems

- **[Uninformed judgement](SPECS.md#prob-solution-skipped-in-a-broad-pass):** A matter that concerns several solutions is judged in one broad pass, from general knowledge, so what each solution has already specified, measured and learned does not inform the judgement.

## Ideals

- **[Informed judgement](SPECS.md#ideal-each-solution-considered):** A judgement about a solution is only as sound as what informs it, and what a solution has specified, measured and learned is the expertise that judging it requires. Each level of a hierarchy is a scope of its own, with value in how its parts combine.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
