# Brainstorm specifications

**Purpose:** Put in front of whoever decides a set of specifications every candidate worth considering, reused where one exists and new where none does, including those they had not named.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Brainstorm specifications

Part of [Pragmatic Understanding](../README.md)

## [Brainstorm specifications](README.md) ([`brainstorm-specifications`](SPECS.md#brainstorm-specifications))

**Approach:** Find what already exists, apply what fits, and propose new candidates only for the rest. (1) Find the existing specifications of the type that could apply: for solutions with Find an applicable solution, foundational and library ones first; for problems or ideals, reusable ones from the library, if any. (2) For solutions only, apply each found candidate with Apply a solution to an intent, which answers its application question with a certainty, binds its parameters and applies its measures, and marks the candidate applies, does not apply, or applies but needs a new one. For each solution, also break its measures of success into potential purpose statements, one for each thing that would show success, covering every part of its approach and every ideal it works toward; find a metric solution for each purpose with Find an applicable solution (a metric is a solution, foundational measures first), apply it, or, when none is found, propose a new metric solution starting from that purpose. (3) Propose new candidates freely and widely for what is still uncovered, using the question the type exists to answer, read from the template data by the type.

**Application question:** What do you need ideas for?

**Out of scope:** Deciding which candidates belong, writing the new ones in full, linking them and judging whether they are true; a candidate is a proposal.

- **Problems:**
  - **[Set decided from what was named](SPECS.md#prob-set-decided-from-what-was-named):** The set of problems, ideals or solutions of an intent is decided from what its owner or writer can name at the time, so something that matters is left out.
- **Ideals:**
  - **[Nothing that matters missed](SPECS.md#ideal-nothing-that-matters-missed):** A set is decided among everything worth considering, including what its owner had not thought of.
- **Uses:** [Follow the specification template](../../structure/intent_registry/template_sync/README.md), [Find an applicable solution](../find_applicable_solution/README.md), [Apply a solution to an intent](../apply_solution/README.md), [Ground problems in context](../problem_context/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Follow application steps](../../ui/the_steps/README.md), [Write specifications](../specification_writing/README.md), [Write the implementations](../../ui/the_steps/write_the_implementations/README.md), [Communicate intent](../../README.md), [Reach an intended state](../../structure/reach_an_intended_state/README.md)
- **Entry call:** `esoi.run("brainstorm-specifications", '.')`
- **Selected implementation:** **[Proposals for What a Search Leaves Uncovered](SPECS.md#brainstorm-specificationspropose-from-context):** First, the existing specifications of the type that could apply are found: for solutions with Find an applicable solution, foundational and library solutions first, and for problems or ideals the reusable ones from the library, if any. For solutions only, each found candidate is then applied with Apply a solution to an intent and marked applies, does not apply, or applies but needs a new one. Each solution's measures of success are broken into purpose statements, and a metric solution is found for each purpose with Find an applicable solution and applied, or a new one is proposed from the purpose. Last, from the question the type exists to answer, read from the template data by the parameter, and the intent's vision, background, what is already specified and, for problems, the signals from Ground problems in context that no problem explains yet, many new candidates are proposed, only for what is still uncovered, favouring coverage and surprise over correctness. Each candidate is a name and a sentence with what it draws on, marked reused or new, and the choice is left to the owner or to Write specifications. All of this can be worked out by anyone from what is given; one step has a required operator, the intent's owner (human): choosing what to keep, cut, change or add. For solutions, `esoi apply --to INTENT` with the drafted lines hands over what may already do each, and with `--drafts` keeps the set as a draft, each line marked applied or new.
- **Metric:** **[Measure exploration yield](SPECS.md#metric-for-brainstorm-specifications):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
  - **Formula:** [(measure-exploration-yield, 0.25), (measure-perspective-coverage, 0.25), (measure-intent-owner-value-efficiency, 0.25), (measure-success-share, 0.25)]
  - **Measured by:**
    - **[Measure exploration yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
      - **Parameters:** Alternatives: the candidates proposed for one set. Considered before: what the owner had named. Counted: a candidate that is in the final set and had not been named.
    - **[Measure perspective coverage](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-perspective-coverage):** Ensures a person can see whether every kind of use and every kind of perspective that bears on a set of specifications, a metric or a result was heard, and what they still argue for.
      - **Parameters:** Subject: the set of candidates. Perspectives: those that bear on the set, from the framework's judgement of what counts as known. Counted: a perspective that contributed a candidate or was named as missing.
    - **[Measure intent owner value efficiency](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-owner-value-efficiency):** Ensures an intent owner's contributions fulfill as much of their intent as possible, for the resources they spend, through ESOI's structure.
      - **Parameters:** Owner: the intent owner. Contribution: the owner's time spent deciding the set. Fulfilment: how much of the intent the final set covers, rated by the owner.
    - **[Measure the share of tries that turned out right](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a candidate that the owner or Write specifications accepts into the set. Tries: the candidates proposed.
- Implemented by: [`implementations/python/esoi/understanding/brainstorm_specifications/interface.py`](interface.py), [`implementations/python/esoi/structure/library_adoption/apply_to_intent.py`](../../structure/library_adoption/apply_to_intent.py)

### Top implementations of Brainstorm specifications

| Implementation | Result | In use |
|---|---|---|
| Proposals for What a Search Leaves Uncovered (`propose-from-context`) | not measured | selected |
| Choice among What Was Named (`decide-among-what-was-named`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure exploration yield](SPECS.md#metric-for-brainstorm-specifications)**. Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Proposals for What a Search Leaves Uncovered](SPECS.md#brainstorm-specificationspropose-from-context)** | `brainstorm-specifications:propose-from-context` | First, the existing specifications of the type that could apply are found: for solutions with Find an applicable solution, foundational and library solutions first, and for problems or ideals the reusable ones from the library, if any. For solutions only, each found candidate is then applied with Apply a solution to an intent and marked applies, does not apply, or applies but needs a new one. Each solution's measures of success are broken into purpose statements, and a metric solution is found for each purpose with Find an applicable solution and applied, or a new one is proposed from the purpose. Last, from the question the type exists to answer, read from the template data by the parameter, and the intent's vision, background, what is already specified and, for problems, the signals from Ground problems in context that no problem explains yet, many new candidates are proposed, only for what is still uncovered, favouring coverage and surprise over correctness. Each candidate is a name and a sentence with what it draws on, marked reused or new, and the choice is left to the owner or to Write specifications. All of this can be worked out by anyone from what is given; one step has a required operator, the intent's owner (human): choosing what to keep, cut, change or add. For solutions, `esoi apply --to INTENT` with the drafted lines hands over what may already do each, and with `--drafts` keeps the set as a draft, each line marked applied or new. | [`interface.py`](interface.py) | selected | [Follow the specification template](../../structure/intent_registry/template_sync/README.md), [Find an applicable solution](../find_applicable_solution/README.md), [Apply a solution to an intent](../apply_solution/README.md), [Ground problems in context](../problem_context/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Choice among What Was Named](SPECS.md#brainstorm-specificationsdecide-among-what-was-named)** | `brainstorm-specifications:decide-among-what-was-named` | No candidates are generated: the set is decided among what the owner or writer has named. | no code yet |  | none |

## Metrics

- **[Measure exploration yield](SPECS.md#metric-for-brainstorm-specifications):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.

## Problems

- **[Set decided from what was named](SPECS.md#prob-set-decided-from-what-was-named):** The set of problems, ideals or solutions of an intent is decided from what its owner or writer can name at the time, so something that matters is left out.

## Ideals

- **[Nothing that matters missed](SPECS.md#ideal-nothing-that-matters-missed):** A set is decided among everything worth considering, including what its owner had not thought of.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
