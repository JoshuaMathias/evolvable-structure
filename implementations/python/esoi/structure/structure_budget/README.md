# Weigh structure against its cost

**Purpose:** Keep a structure worth more than it costs those who contribute to it.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Structure Tools](../README.md) > Weigh structure against its cost

Part of [Structure Tools](../README.md)

## [Weigh structure against its cost](README.md) ([`structure-budget`](SPECS.md#structure-budget))

**Approach:** Admit each element of structure with the mistake or opportunity that justifies it, weigh what the structure costs each change against what it prevents or opens up, and remove what no longer returns its cost.

**Application question:** What elements of your structure do you want weighed, and what has each cost and prevented?

**Out of scope:** The worth of what a structure holds; only the structure's own cost and return are weighed. It's also not a ceiling: where more structure returns its cost, more is admitted.

- **Problems:**
  - **[Structure costs more than it returns](SPECS.md#prob-structure-costs-more-than-it-returns):** Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.
  - **[Rules unjustified](SPECS.md#prob-rules-unjustified):** A rule is kept with no account of the mistake that justified it or of what it has prevented since, so whether it still earns its place cannot be told.
- **Ideals:**
  - **[Proportionate structure](SPECS.md#ideal-proportionate-structure):** Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.
  - **[Justified rules](SPECS.md#ideal-rules-earn-their-place):** A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.
- **Uses:** [Check the structure rules](../structure_check/README.md), [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Ensure structure](../../README.md)
- **Entry call:** `esoi.run("structure-budget", '.')`
- **Selected implementation:** **[Written Weighing Rule](SPECS.md#structure-budgetwritten-weighing-rule):** A written rule of judgement, applied by whoever proposes an element of structure: before a rule, a specification or a sub-intent is added, its cost to build and to keep is weighed against what it would prevent or open up before the next highest priority milestone, and it is weighed again at each milestone. A count of the rules and exceptions the structure carries, and how that count has moved, informs the judgement.
- **Metric:** **[Measure structure return for cost](SPECS.md#metric-for-weigh-structure-against-its-cost):** Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
  - **Formula:** [(measure-structure-cost-against-catches, 1)]
  - **Measured by:**
    - **[Measure structure return for cost](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-structure-cost-against-catches):** Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
- Implemented by: [`implementations/python/esoi/structure/structure_budget/interface.py`](interface.py)

### Top implementations of Weigh structure against its cost

| Implementation | Result | In use |
|---|---|---|
| Written Weighing Rule (`written-weighing-rule`) | not measured | selected |
| Measured Cost and Prevention (`measured-cost-and-catches`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure structure return for cost](SPECS.md#metric-for-weigh-structure-against-its-cost)**. Ensures a structure returns more to those who contribute to an intent than it costs them on each change.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Written Weighing Rule](SPECS.md#structure-budgetwritten-weighing-rule)** | `structure-budget:written-weighing-rule` | A written rule of judgement, applied by whoever proposes an element of structure: before a rule, a specification or a sub-intent is added, its cost to build and to keep is weighed against what it would prevent or open up before the next highest priority milestone, and it is weighed again at each milestone. A count of the rules and exceptions the structure carries, and how that count has moved, informs the judgement. | [`interface.py`](interface.py) | selected | [Check the structure rules](../structure_check/README.md), [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Measured Cost and Prevention](SPECS.md#structure-budgetmeasured-cost-and-catches)** | `structure-budget:measured-cost-and-catches` | What the structure adds to each change, in time and in work, is noted as changes are made, together with each mistake an element of structure prevented. Elements that prevented no mistake over a chosen period are proposed for removal, with the evidence, to the intent owner. | no code yet |  | none |

## Metrics

- **[Measure structure return for cost](SPECS.md#metric-for-weigh-structure-against-its-cost):** Ensures a structure returns more to those who contribute to an intent than it costs them on each change.

## Problems

- **[Structure costs more than it returns](SPECS.md#prob-structure-costs-more-than-it-returns):** Every rule, specification and check adds work to each change, and past a point contributors spend more on satisfying the structure than the structure returns to them.
- **[Rules unjustified](SPECS.md#prob-rules-unjustified):** A rule is kept with no account of the mistake that justified it or of what it has prevented since, so whether it still earns its place cannot be told.

## Ideals

- **[Proportionate structure](SPECS.md#ideal-proportionate-structure):** Structure is worth what it returns beyond what it costs, for the purpose and niche it serves. A small change carries a small cost, and less structure is better wherever more would not return its cost.
- **[Justified rules](SPECS.md#ideal-rules-earn-their-place):** A rule is a cost paid on every change, and what justifies it is the mistake it prevents. A rule whose mistake can no longer happen has finished its work.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Structure Tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
