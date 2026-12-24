# Adopt solutions defined elsewhere

**Purpose:** Let an intent build on solutions defined elsewhere while specifying only what is its own.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Structure Tools](../README.md) > Adopt solutions defined elsewhere

Part of [Structure Tools](../README.md)

## [Adopt solutions defined elsewhere](README.md) ([`library-adoption`](SPECS.md#library-adoption))

**Approach:** Refer to each solution an intent builds on at the intent that defines it, distinguish what is adopted, specialized and the intent's own, and report every reference that fails to resolve and every adopted solution that is restated.

**Application question:** What libraries does your intent build on, and where is each found?

**Out of scope:** The judgement that two solutions are the same; the intent owner makes it. It's also not the reuse of what is built or of its measured results, nor the verifying that what an intent built still works with a solution it depends on.

- **Problems:**
  - **[Borrowed solutions restated](SPECS.md#prob-copied-library-solutions):** An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.
  - **[Duplicate solution](../../SPECS.md#prob-duplicate-solution):** A new solution is added that duplicates an existing one.
  - **[Existing solution unused](../../SPECS.md#prob-existing-solution-unused):** The benefits of an existing solution are not leveraged, such as when its purpose partially overlaps a need.
- **Ideals:**
  - **[Clear provenance](SPECS.md#ideal-own-specs-only):** An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.
  - **[Leveraged structure](../../SPECS.md#ideal-declared-once):** Effort that builds on existing structure compounds, and effort that duplicates it divides. This holds wherever the advantages of what exists outweigh its disadvantages for the purpose at hand.
- **Uses:** [Hold intent specifications](../intent_registry/README.md), [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Ensure structure](../../README.md), [Provide evolvable approaches](../provide_evolvable_approaches/README.md)
- **Entry call:** `esoi.run("library-adoption", '.')`
- **Selected implementation:** **[Reference Kept on the Specification](SPECS.md#library-adoptionreference-column):** Each solution an intent adopts or specializes names the solution it refers to and the library that defines it. The intent states once where each library is found. Adopted solutions are kept apart from the intent's own wherever its solutions are listed, each reference is resolved against the library's specifications, and an adopted solution that restates its source is reported. A library's solution may itself adopt from another library: the reference is followed hop by hop, each read in the configuration of the library it lives in, to the root row that owns the words, and every reader of an adopted solution's words takes them from that root. A chain that cycles, has a missing link or runs past a documented depth bound is reported with the chain named. Where specifications are displayed, an adopted solution links to its page at the source.
- **Metric:** **[Check answers against labels](SPECS.md#metric-for-adopt-solutions-defined-elsewhere):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
  - **Formula:** [(labelled-answer-check, 1)]
  - **Measured by:**
    - **[Check answers against labels](../../optimization/measurement_harness/labelled_answer_check/README.md):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.
      - **Parameters:** Each intent's solutions labelled by the intent owner as adopted, specialised or its own, with the names a reader may give for each, and any solution restated from a source marked; fixed before any reader answers, and no implementation learns from them. Ensures: Ensures a reader of an intent knows which solutions it adopts, which it specializes and which are its own, and that each adopted solution is defined only at its source. Limits: Whether two solutions are truly the same is the intent owner's judgement, so a restatement in different words, made without a reference, is not seen. The sample intents cover the kinds of reference foreseen, not what real intents will invent. It does not see whether the library's solution suits the intent that adopts it.
- Implemented by: [`implementations/python/esoi/structure/library_adoption/applied.py`](applied.py), [`implementations/python/esoi/structure/library_adoption/applied_repo.py`](applied_repo.py), [`implementations/python/esoi/structure/library_adoption/evolvability.py`](evolvability.py), [`implementations/python/esoi/structure/library_adoption/inheritance.py`](inheritance.py), [`implementations/python/esoi/structure/library_adoption/interface.py`](interface.py), [`implementations/python/esoi/structure/library_adoption/move_approaches.py`](move_approaches.py), [`implementations/python/esoi/structure/library_adoption/resolve.py`](resolve.py), [`implementations/python/esoi/structure/provide_evolvable_approaches/evolvability/data_model.py`](../provide_evolvable_approaches/evolvability/data_model.py) and 4 more

### Top implementations of Adopt solutions defined elsewhere

| Implementation | Result | In use |
|---|---|---|
| Reference Kept on the Specification (`reference-column`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check answers against labels](SPECS.md#metric-for-adopt-solutions-defined-elsewhere)**. Show the people who rely on an implementation's answers how well it does on cases it has not seen.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Reference Kept on the Specification](SPECS.md#library-adoptionreference-column)** | `library-adoption:reference-column` | Each solution an intent adopts or specializes names the solution it refers to and the library that defines it. The intent states once where each library is found. Adopted solutions are kept apart from the intent's own wherever its solutions are listed, each reference is resolved against the library's specifications, and an adopted solution that restates its source is reported. A library's solution may itself adopt from another library: the reference is followed hop by hop, each read in the configuration of the library it lives in, to the root row that owns the words, and every reader of an adopted solution's words takes them from that root. A chain that cycles, has a missing link or runs past a documented depth bound is reported with the chain named. Where specifications are displayed, an adopted solution links to its page at the source. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../intent_registry/README.md), [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Check answers against labels](SPECS.md#metric-for-adopt-solutions-defined-elsewhere):** Show the people who rely on an implementation's answers how well it does on cases it has not seen.

## Problems

- **[Borrowed solutions restated](SPECS.md#prob-copied-library-solutions):** An intent that builds on solutions defined under another intent restates them as its own, so one solution is specified in two places and the two drift apart.

## Ideals

- **[Clear provenance](SPECS.md#ideal-own-specs-only):** An intent's specification is most valuable when it says what only that intent contributes, and names the source of everything it builds on. What is defined once at its source improves for all who build on it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Structure Tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
