# Display specifications readably

**Purpose:** Display an intent specification for people to understand at a glance.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Display specifications readably

Part of [Pragmatic Understanding](../README.md)

## [Display specifications readably](README.md) ([`readable-specs`](SPECS.md#readable-specs))

**Approach:** Generate, from the specifications, pages that give a reader first what they need first, and report any page that differs from its specifications.

**Application question:** What intent do you want to read as a page?

**Out of scope:** Holding the specifications; a page is a view, and the source of truth stays where tools read it. It's also not where a specification is corrected, nor a person's own account of the intent, which is kept apart from the generated pages and left as written.

- **Problems:**
  - **[Specifications unreadable at a glance](SPECS.md#prob-specs-unreadable-at-a-glance):** An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.
- **Ideals:**
  - **[Glanceable intent](SPECS.md#ideal-glanceable-intent):** Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.
- **Used by:** [Check the structure rules](../../structure/structure_check/README.md), [Correct specifications in place](../specification_correction/README.md), [Write specifications](../specification_writing/README.md), [Ensure structure](../../README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("readable-specs", '.')`
- **Selected implementation:** **[At a Glance, Full Specification below](SPECS.md#readable-specsat_a_glance):** The page opens with the intent's name, vision statement and opportunities, the paragraph on how its solutions fit together, and their diagram. Then come each solution with its selected implementation and how to use it, the problems and ideals in a line each, the metrics with the implementation that leads each, and links to the sub-intents and the parent intent. Below a divider, every specification follows in full.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-display-specifications-readably-readme-fidelity):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: pages generated from specifications, and pages made to differ from what their specifications generate. Pass rule: a case passes when a page equals what its specifications generate, or a page made to differ is reported. Ensures: Ensures a generated page says exactly what its specifications say, and that a page which differs is reported. Limits: It sees that a page matches its specifications, not that either is right or readable.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-display-specifications-readably-readme-glanceability):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: intents' pages as a first-time reader meets them at first sight, judged first by the properties of a clear page and then by simulated and real readers. Pass rule: the result is how much of what an intent is, how its solutions fit together and where to go next a reader gains; implementations compete and the best is kept. Ensures: Ensures a person who opens an intent understands at a glance what it is, how its solutions fit together and where to go next. Limits: Without a reader, it checks properties that a clear page has, which can't say whether a person finds the page clear. A simulated reader reads differently from a person. What a reader sees at first sight depends on where and how they read, which a count of lines only approximates.
- Implemented by: [`implementations/python/esoi/structure/structure_check/check.py`](../../structure/structure_check/check.py), [`implementations/python/esoi/structure/structure_check/coherence.py`](../../structure/structure_check/coherence.py), [`implementations/python/esoi/structure/structure_check/coherence_code_evidence.py`](../../structure/structure_check/coherence_code_evidence.py), [`implementations/python/esoi/structure/structure_check/coherence_diagram.py`](../../structure/structure_check/coherence_diagram.py), [`implementations/python/esoi/structure/structure_check/coherence_paragraph.py`](../../structure/structure_check/coherence_paragraph.py), [`implementations/python/esoi/structure/structure_check/coherence_specs.py`](../../structure/structure_check/coherence_specs.py), [`implementations/python/esoi/structure/structure_check/ratchet.py`](../../structure/structure_check/ratchet.py), [`implementations/python/esoi/structure/structure_check/rules/entry_rules.py`](../../structure/structure_check/rules/entry_rules.py) and 54 more

### Top implementations of Display specifications readably

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_readme` | 100% (10 of 10 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-display-specifications-readably-readme-fidelity)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Whole Specification in Order](SPECS.md#readable-specsfull_page)** | `readable-specs:full_page` | A page wherever an intent's specifications are kept states what the intent is and, in one paragraph, how its solutions fit together, and then gives every problem, ideal, solution, implementation and metric in full, one type after another. | [`interface.py`](interface.py) |  | none |
| **[At a Glance, Full Specification below](SPECS.md#readable-specsat_a_glance)** | `readable-specs:at_a_glance` | The page opens with the intent's name, vision statement and opportunities, the paragraph on how its solutions fit together, and their diagram. Then come each solution with its selected implementation and how to use it, the problems and ideals in a line each, the metrics with the implementation that leads each, and links to the sub-intents and the parent intent. Below a divider, every specification follows in full. | [`interface.py`](interface.py) | selected | none |
| **[Compact Page of Links](SPECS.md#readable-specslinks_page)** | `readable-specs:links_page` | The page holds the intent's name, its vision statement and links: to each sub-intent, the parent intent, the top of the repository and each file of specifications with its count. | [`interface.py`](interface.py) |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-display-specifications-readably-readme-fidelity):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_readme`, 10 of 10 cases)
- **[Measure implementations on real cases](SPECS.md#metric-for-display-specifications-readably-readme-glanceability):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `at_a_glance`, 2 of 4 cases)

## Problems

- **[Specifications unreadable at a glance](SPECS.md#prob-specs-unreadable-at-a-glance):** An intent specification complete enough to be a source of truth isn't readable at a glance: what the intent is, how its solutions fit together and where to go next are spread across many specifications and the connections between them.

## Ideals

- **[Glanceable intent](SPECS.md#ideal-glanceable-intent):** Understanding begins at a glance: a reader who sees at once what an intent is, how its solutions fit together and where to go next reads on with purpose. What is seen at a glance is trusted only when it can't differ from what is specified.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
