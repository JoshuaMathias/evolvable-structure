# Derive facts from what is built

**Purpose:** Spare those who specify an intent from restating what is already stated by what is built.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > Derive facts from what is built

Part of [intent_registry](../README.md)

## [Derive facts from what is built](README.md) ([`specify-from-code`](SPECS.md#specify-from-code))

**Approach:** Derive into each specification the facts that what is built already states of itself, and leave every written word untouched.

**Application question:** Where are your intent's specifications written, and what have you built that they should describe?

**Out of scope:** The meaning of a specification: its problems, ideals, purposes and metrics are written, never derived. It's also not running or changing what it reads.

- **Problems:**
  - **[Specification restates what is built](SPECS.md#prob-specs-copy-the-code):** A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.
- **Ideals:**
  - **[Consistent facts](SPECS.md#ideal-single-statement):** A fact has one place where it is first true, and every other statement of it is either derived from that place or a chance to disagree with it. Attention spent restating what is already stated is taken from what only a person can say.
- **Uses:** [Evolve Python code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Hold intent specifications](../README.md), [Ensure structure](../../../README.md)
- **Entry call:** `esoi.run("specify-from-code", '.')`
- **Selected implementation:** **[Declarations Derived into Specifications](SPECS.md#specify-from-codedeclarations-and-sync):** What is built declares, in the place where it is defined, which solution it belongs to and which implementation it is. The declarations are read as text, without running what is built; whatever is declared and not yet specified is reported, and one command writes the missing specifications with only what the declarations state. A new solution can be begun with its declarations already in place: one command writes its specification, the skeleton of its code and a place for its evaluation. A function or class that is no solution needs nothing written at all: the first sentence of its docstring is its one-line specification, the rest is read from the code, and a list names the few parts where more is worth most.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-derive-facts-from-what-is-built):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: facts stated by what is built, each with the specification before and after the facts are carried over. Pass rule: a fact passes when it is present and true in the specification without a person writing it; a fact a person had to write, or a written word that was changed, fails. Ensures: Ensures what is built and its specification never disagree on a fact that what is built already states, and that no written word is lost in keeping them agreed. Limits: It sees only what is declared in a way it can read, so a fact stated otherwise is not seen. It cannot tell whether a declaration is itself true of what is built. The meaning a person must still write is outside it.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/specify_from_code/declarations.py`](declarations.py), [`implementations/python/esoi/structure/intent_registry/specify_from_code/interface.py`](interface.py), [`implementations/python/esoi/structure/intent_registry/specify_from_code/newsolution.py`](newsolution.py), [`implementations/python/esoi/structure/intent_registry/specify_from_code/parts.py`](parts.py), [`implementations/python/esoi/__main__.py`](../../../__main__.py), [`implementations/python/esoi/command_table.py`](../../../command_table.py), [`implementations/python/esoi/structure/intent_registry/admit.py`](../admit.py), [`implementations/python/esoi/structure/structure_check/rules/declarations.py`](../../structure_check/rules/declarations.py) and 32 more

### Top implementations of Derive facts from what is built

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_declarations` | 100% (14 of 14 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-derive-facts-from-what-is-built)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Declarations Derived into Specifications](SPECS.md#specify-from-codedeclarations-and-sync)** | `specify-from-code:declarations-and-sync` | What is built declares, in the place where it is defined, which solution it belongs to and which implementation it is. The declarations are read as text, without running what is built; whatever is declared and not yet specified is reported, and one command writes the missing specifications with only what the declarations state. A new solution can be begun with its declarations already in place: one command writes its specification, the skeleton of its code and a place for its evaluation. A function or class that is no solution needs nothing written at all: the first sentence of its docstring is its one-line specification, the rest is read from the code, and a list names the few parts where more is worth most. | [`interface.py`](interface.py) | selected | [Evolve Python code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-derive-facts-from-what-is-built):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_declarations`, 14 of 14 cases)

## Problems

- **[Specification restates what is built](SPECS.md#prob-specs-copy-the-code):** A specification repeats facts that what is built already states, such as which implementations exist and where each one is, and the two statements of one fact fall out of step.

## Ideals

- **[Consistent facts](SPECS.md#ideal-single-statement):** A fact has one place where it is first true, and every other statement of it is either derived from that place or a chance to disagree with it. Attention spent restating what is already stated is taken from what only a person can say.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
