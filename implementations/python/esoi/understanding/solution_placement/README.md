# Place a new solution

**Purpose:** Put each new solution in the intent that implements the solution it belongs beneath.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Place a new solution

Part of [Pragmatic Understanding](../README.md)

## [Place a new solution](README.md) ([`solution-placement`](SPECS.md#solution-placement))

**Approach:** Propose the implementing intent of a matching solution as the home of a new solution, naming the problems and ideals that made it match.

**Application question:** Which solution does the new solution belong beneath?

**Out of scope:** Ordering the candidates, which Solution consideration does, and moving solutions that already exist.

- **Problems:**
  - **[Relevant solutions unknown](../solution_relevance/SPECS.md#prob-relevant-solutions-not-named):** A matter (a change, a proposal or a request) concerns some of an intent's solutions, and which ones is not known when work on it begins.
  - **[Duplicate solution](../../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Relevant awareness](../solution_relevance/SPECS.md#ideal-no-solution-skipped):** Awareness of a solution is useful when a matter concerns it, and only then. Awareness that is absent omits what the solution knows, and awareness that is everywhere costs the attention it was meant to save.
  - **[Leveraged structure](../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Consider existing solutions](../solution_consideration/README.md), [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Communicate intent](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Implementing Intent of the Match](SPECS.md#solution-placementimplementing-intent-of-match):** The best-ranked candidate from Solution consideration that has an implementing sub-intent, and shares both a problem and an ideal with the new solution, is proposed as its home; when the candidates share only problems, or none has a sub-intent, no intent is proposed and the new solution stays beside its siblings.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-place-a-new-solution):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Owner: the owner of the intent a new solution is proposed for. Specification: the intent's specifications. Decisions: where each new solution is placed, rated by the owner against where they would place it.

### Top implementations of Place a new solution

| Implementation | Result | In use |
|---|---|---|
| Implementing Intent of the Match (`implementing-intent-of-match`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent fidelity](SPECS.md#metric-for-place-a-new-solution)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Implementing Intent of the Match](SPECS.md#solution-placementimplementing-intent-of-match)** | `solution-placement:implementing-intent-of-match` | The best-ranked candidate from Solution consideration that has an implementing sub-intent, and shares both a problem and an ideal with the new solution, is proposed as its home; when the candidates share only problems, or none has a sub-intent, no intent is proposed and the new solution stays beside its siblings. | no code yet | selected | [Consider existing solutions](../solution_consideration/README.md), [Evolve a way of working](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |

## Metrics

- **[Measure intent fidelity](SPECS.md#metric-for-place-a-new-solution):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
