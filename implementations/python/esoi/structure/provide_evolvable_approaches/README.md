# Provide evolvable approaches

**Purpose:** Give every solution an approach that lets its implementations change without effort or risk for those who depend on it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Structure Tools](../README.md) > Provide evolvable approaches

Part of [Structure Tools](../README.md)

## [Provide evolvable approaches](README.md) ([`provide-evolvable-approaches`](SPECS.md#provide-evolvable-approaches))

**Approach:** Hold each approach to staying changeable once, as a solution that implementations apply, and show which solutions have an implementation that applies one and which do not.

**Application question:** What is the solution made of, and what would break for those who depend on it if its implementation changed tomorrow?

**Out of scope:** Requiring a solution to name an approach, and measuring how much of its benefit a structure keeps through a change, which Measure evolvability does.

- **Problems:**
  - **[Reach of a change unknown](../SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
  - **[Change breaks dependents](evolvability/SPECS.md#prob-change-breaks-dependents):** A solution is specified as something whose implementation may change, but what depends on it is bound to the implementation itself: to the columns of a table, the wording of a page, the layout of a screen or the order of a routine.
- **Ideals:**
  - **[Change without disturbance](evolvability/SPECS.md#ideal-change-reaches-no-dependent):** What others rely on stays still while everything beneath it is free to become better.
- **Uses:** [Evolve a way of working](evolvability/SPECS.md#evolve-way-of-working), [Adopt solutions defined elsewhere](../library_adoption/README.md), [Measure evolvability](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-evolvability), [Evolve without breaking dependents](evolvability/SPECS.md#evolve-without-breaking-dependents), [Evolve a philosophy](evolvability/SPECS.md#evolve-philosophy), [Evolve a design](evolvability/SPECS.md#evolve-design), [Evolve a data model](evolvability/SPECS.md#evolve-data-model), [Evolve code](evolvability/SPECS.md#evolve-code), [Evolve Python code](evolvability/SPECS.md#evolve-python-code), [Evolve documentation](evolvability/SPECS.md#evolve-documentation), [Evolve research](evolvability/SPECS.md#evolve-research)
- **Used by:** [Ensure structure](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Approach Functions with a Report](SPECS.md#provide-evolvable-approachesapproach-functions-with-report):** An approach is a solution with an interface, and all approaches specialize a common one that asks what stays stable, what may change, how dependents are bound to the stable part, how a change reaches them and what shows that they still work. An approach's parameters are its own form of those questions. Where the solution is code, the approach is a function: filling in its parameters returns the changeable solution, ready to use, and the link between the two is read from that code. Where it isn't code, or the approach isn't built yet, the implementation names the approach among its dependencies, and the approach's questions are put to whoever builds it and its checks are applied to their answers. An implementation made of several materials applies several approaches. One report lists every solution with its approaches, whether each is carried out in code or only named, and the solutions that have none.
- **Metric:** **[Check promises with scripts](SPECS.md#metric-for-provide-evolvable-approaches):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
  - **Formula:** [(scripted-check, 1)]
  - **Measured by:**
    - **[Check promises with scripts](../../optimization/measurement_harness/scripted_check/README.md):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
      - **Parameters:** Promises: every solution names an approach that exists; every approach reaches Evolve without breaking dependents. Scripts: `esoi evolvability`. A solution that names none lowers the share and fails no check.
- Implemented by: [`implementations/python/esoi/structure/provide_evolvable_approaches/evolvability/data_model.py`](evolvability/data_model.py), [`implementations/python/esoi/structure/provide_evolvable_approaches/evolvability/interface.py`](evolvability/interface.py), [`implementations/python/esoi/structure/library_adoption/evolvability.py`](../library_adoption/evolvability.py)

### Top implementations of Provide evolvable approaches

| Implementation | Result | In use |
|---|---|---|
| Approach Functions with a Report (`approach-functions-with-report`) | not measured | selected |
| Approach Tags (`approach-tags`) | not measured |  |
| Inherited Interface (`inherited-interface`) | not measured |  |
| Approach Functions (`approach-functions`) | not measured |  |
| Evolvable Approaches (`evolvability`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Check promises with scripts](SPECS.md#metric-for-provide-evolvable-approaches)**. Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Evolvable Approaches](evolvability/README.md)** (sub-intent): Anything a solution is made of can change without its dependents noticing.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Approach Tags](SPECS.md#provide-evolvable-approachesapproach-tags)** | `provide-evolvable-approaches:approach-tags` | Each kind of material has a tag that names the risk it carries when it changes, and a solution lists the tags that apply to it. Whoever changes the solution is shown the guidance for its tags at that moment. | no code yet |  | none |
| **[Inherited Interface](SPECS.md#provide-evolvable-approachesinherited-interface)** | `provide-evolvable-approaches:inherited-interface` | An approach is an abstract class that declares the parts every solution of its kind must have, with working behavior where that is common to all. A solution extends the class, inherits its interface and behavior, and supplies what is missing. | no code yet |  | none |
| **[Approach Functions](SPECS.md#provide-evolvable-approachesapproach-functions)** | `provide-evolvable-approaches:approach-functions` | An approach is itself a solution with an interface. Its parameters are the decisions it asks for, such as which questions readers ask of the data and which stored shapes exist, and what it returns is the changeable solution, ready to use. An implementation applies an approach by filling in its parameters, so the link is read from the code that makes it, and one approach's result can be handed to another. For a solution that isn't code, the same parameters are the questions put to whoever builds it, and the approach's checks are what their answers are held to. | no code yet |  | none |
| **[Approach Functions with a Report](SPECS.md#provide-evolvable-approachesapproach-functions-with-report)** | `provide-evolvable-approaches:approach-functions-with-report` | An approach is a solution with an interface, and all approaches specialize a common one that asks what stays stable, what may change, how dependents are bound to the stable part, how a change reaches them and what shows that they still work. An approach's parameters are its own form of those questions. Where the solution is code, the approach is a function: filling in its parameters returns the changeable solution, ready to use, and the link between the two is read from that code. Where it isn't code, or the approach isn't built yet, the implementation names the approach among its dependencies, and the approach's questions are put to whoever builds it and its checks are applied to their answers. An implementation made of several materials applies several approaches. One report lists every solution with its approaches, whether each is carried out in code or only named, and the solutions that have none. | [`interface.py`](evolvability/interface.py) | selected | [Evolve a way of working](evolvability/SPECS.md#evolve-way-of-working) |

## Metrics

- **[Check promises with scripts](SPECS.md#metric-for-provide-evolvable-approaches):** Give builders and reviewers trustworthy evidence on whether each written promise (a contract, or the proof a task requires) holds in the situations where people rely on it.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Structure Tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
