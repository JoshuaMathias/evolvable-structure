# Ground problems in context

**Purpose:** Direct an intent to the problems people meet, so the work that follows is spent where it is needed.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Ground problems in context

Part of [Pragmatic Understanding](../README.md)

## [Ground problems in context](README.md) ([`ground-problems-in-context`](SPECS.md#ground-problems-in-context))

**Approach:** Gather what happened before deciding what the problems are, and account for every signal in the set.

**Application question:** How long can a problem stay quiet before you'd wonder whether it's still there?

**Out of scope:** Reading the places where signals are found, which needs access and judgement, deciding whether something said is a signal, and setting the significance of a problem.

- **Problems:**
  - **[Problems written from belief](SPECS.md#prob-problems-written-from-belief):** The problems of an intent are often written from what the writer already believes, so what has happened to people is missing from the set or is added to a problem afterwards to support it.
- **Ideals:**
  - **[Recognised problems](SPECS.md#ideal-problems-people-recognise):** The problems an intent sets out to solve are the ones people meet.
- **Uses:** [Hold intent specifications](../../structure/intent_registry/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Brainstorm specifications](../brainstorm_specifications/README.md), [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("ground-problems-in-context", '.')`
- **Selected implementation:** **[Occasions Read From The Record](SPECS.md#ground-problems-in-contextread-recorded-signals):** A person or an AI gathers the signals and writes them as lines, one per occasion. A reader with no model counts separate occasions and sources, dates each problem, orders the set, and returns every signal that no problem explains.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-ground-problems-in-context):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 0.5), (measure-exploration-yield, 0.5)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: a gathered signal that is in the context of a problem in the set, or set aside with a reason. Tries: the signals gathered before the set was decided. No number when none were gathered.
    - **[Measure exploration yield](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-exploration-yield):** Ensures the effort spent exploring brings a solution promising alternatives that its contributors had not considered.
      - **Parameters:** Alternatives: the problems the gathered signals suggested. Considered before: the problems the owner had named. Counted: a problem in the final set that had not been named.
- Implemented by: [`implementations/python/esoi/understanding/problem_context/grounding.py`](grounding.py), [`implementations/python/esoi/understanding/problem_context/interface.py`](interface.py), [`implementations/python/esoi/understanding/problem_context/signals.py`](signals.py), [`implementations/python/esoi/structure/structure_check/rules/problem_context_rules.py`](../../structure/structure_check/rules/problem_context_rules.py), [`implementations/python/evaluation/components/ground_problems/__init__.py`](../../../evaluation/components/ground_problems/__init__.py), [`implementations/python/evaluation/components/ground_problems/broken/__init__.py`](../../../evaluation/components/ground_problems/broken/__init__.py), [`implementations/python/evaluation/components/ground_problems/broken/asks_for_filler.py`](../../../evaluation/components/ground_problems/broken/asks_for_filler.py), [`implementations/python/evaluation/components/ground_problems/cases.json`](../../../evaluation/components/ground_problems/cases.json) and 5 more

### Top implementations of Ground problems in context

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `recorded_signals` | 100% (18 of 18 cases) | free |  |
| 2 | `count_the_items` | 44% (8 of 18 cases) | free |  |

How sure: chance alone would rarely give `recorded_signals` a lead this large.

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-ground-problems-in-context)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Occasions Read From The Record](SPECS.md#ground-problems-in-contextread-recorded-signals)** | `ground-problems-in-context:read-recorded-signals` | A person or an AI gathers the signals and writes them as lines, one per occasion. A reader with no model counts separate occasions and sources, dates each problem, orders the set, and returns every signal that no problem explains. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../../structure/intent_registry/README.md), [Evolve Python code](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Items Counted As Written](SPECS.md#ground-problems-in-contextcount-the-items)** | `ground-problems-in-context:count-the-items` | Every line of a context counts as one signal, and more lines mean a larger problem. | [`count_the_items.py`](../../../evaluation/components/ground_problems/impls/count_the_items.py) |  | none |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-ground-problems-in-context):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make. (leader `recorded_signals`, 18 of 18 cases)

## Problems

- **[Problems written from belief](SPECS.md#prob-problems-written-from-belief):** The problems of an intent are often written from what the writer already believes, so what has happened to people is missing from the set or is added to a problem afterwards to support it.

## Ideals

- **[Recognised problems](SPECS.md#ideal-problems-people-recognise):** The problems an intent sets out to solve are the ones people meet.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
