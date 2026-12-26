# Orient to where intents are specified

**Purpose:** Orient those who carry out intents to where each intent is specified.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Orient to where intents are specified

Part of [Pragmatic Understanding](../README.md)

## [Orient to where intents are specified](README.md) ([`local-application-index`](SPECS.md#local-application-index))

**Approach:** Point whoever begins work, from the place where they begin (a folder, a file or a request), to the intent that work belongs to, what to read first in its specification, and the intents it relates to.

**Out of scope:** What an intent's specification says, and which of its specifications bear on a task; this solution only points to where understanding begins.

- **Problems:**
  - **[Applied structure rediscovered](SPECS.md#prob-applied-structure-is-rediscovered):** Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.
  - **[Duplicate solution](../../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
- **Ideals:**
  - **[Known structure](SPECS.md#ideal-found-structure):** Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.
- **Uses:** [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("local-application-index", '.')`
- **Selected implementation:** **[Index Kept by the Person](SPECS.md#local-application-indexlive_index):** The person keeps an index of their own, outside every intent: one entry for each intent they work with, holding where it is kept, what to read first, where its specifications are and how it relates to others. A page for reading is generated from the entries, with the person's own notes kept apart from the generated part.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-orient-to-where-intents-are-specified):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: starts of work, each with the intents the work concerns; where no one begins (the offline tier) a start is a question of where to begin and only its answer is judged. Pass rule: a start passes when whoever begins is pointed to every intent the work concerns, with less attention spent before the first relevant specification is read than with the best available baseline. Ensures: Ensures those beginning work are pointed to where an intent is specified and to the intents it relates to, with less attention than finding them anew. Limits: The questions and the simulated starts are constructed, so the metric doesn't see how current a person keeps whatever the implementation asks them to keep, on which its value in use depends. It doesn't see whether being pointed correctly led to the specification being read. Attention is counted as what is read before the first relevant specification is reached, which is coarser than the effort a reader feels.
- Implemented by: [`implementations/python/esoi/understanding/local_application_index/interface.py`](interface.py), [`implementations/python/esoi/understanding/local_application_index/projects.py`](projects.py), [`implementations/python/evaluation/components/index_projects/__init__.py`](../../../evaluation/components/index_projects/__init__.py), [`implementations/python/evaluation/components/index_projects/broken/__init__.py`](../../../evaluation/components/index_projects/broken/__init__.py), [`implementations/python/evaluation/components/index_projects/broken/guess_by_folder.py`](../../../evaluation/components/index_projects/broken/guess_by_folder.py), [`implementations/python/evaluation/components/index_projects/cases.json`](../../../evaluation/components/index_projects/cases.json), [`implementations/python/evaluation/components/index_projects/impls/__init__.py`](../../../evaluation/components/index_projects/impls/__init__.py), [`implementations/python/evaluation/components/index_projects/impls/live_index.py`](../../../evaluation/components/index_projects/impls/live_index.py) and 4 more

### Top implementations of Orient to where intents are specified

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | Index Kept by the Person (`live_index`) | 100% (10 of 10 cases) | free | selected |
| 2 | Routing Written into the Guidance (`skill_rows`) | 60% (6 of 10 cases) | free |  |
| 3 | Each Intent's Own Specifications Only (`specs_only`) | 30% (3 of 10 cases) | free |  |

How sure: not yet. The lead of `live_index` over `skill_rows`, `specs_only` isn't enough to expect the same on other cases, and more would settle it.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-orient-to-where-intents-are-specified)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Index Kept by the Person](SPECS.md#local-application-indexlive_index)** | `local-application-index:live_index` | The person keeps an index of their own, outside every intent: one entry for each intent they work with, holding where it is kept, what to read first, where its specifications are and how it relates to others. A page for reading is generated from the entries, with the person's own notes kept apart from the generated part. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Routing Written into the Guidance](SPECS.md#local-application-indexskill_rows)** | `local-application-index:skill_rows` | The guidance that teaches the framework names particular intents itself: what to read first in each and which others it relates to. | [`skill_rows.py`](../../../evaluation/components/index_projects/impls/skill_rows.py) |  | none |
| **[Each Intent's Own Specifications Only](SPECS.md#local-application-indexspecs_only)** | `local-application-index:specs_only` | From wherever work begins, the nearest intent that contains it is found and its own specifications are read. Nothing is kept beyond what each intent already holds. | [`specs_only.py`](../../../evaluation/components/index_projects/impls/specs_only.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-orient-to-where-intents-are-specified):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_index`, 10 of 10 cases)

## Problems

- **[Applied structure rediscovered](SPECS.md#prob-applied-structure-is-rediscovered):** Each time work starts, it is rediscovered which intents already have a specification, what to read first in each, and how the intents relate.

## Ideals

- **[Known structure](SPECS.md#ideal-found-structure):** Structure that already exists can serve only where it is known to exist. Knowing where each intent is specified, and how intents relate, is what lets work begin from what exists.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
