# Roll back a change

**Purpose:** Put a specification back to what it said before a person's change, with why recorded.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > Roll back a change

Part of [intent_registry](../README.md)

## [Roll back a change](README.md) ([`roll-back-a-change`](SPECS.md#roll-back-a-change))

**Approach:** Step one change back through the recorded corrections of the field, refuse when the text changed since, and record who rolled back and why; where nothing is recorded give the git commands to read the earlier text.

**Application question:** Which specification and field, and why back?

**Out of scope:** Undoing a selection or a link (they have no recorded history here), and any git write.

- **Problems:**
  - **[Change cannot be undone](SPECS.md#prob-change-cannot-be-undone):** A change to a specification that turns out wrong cannot be put back by anyone except by reading the history of the files, so people avoid changing or lose what was right.
- **Ideals:**
  - **[Lasting progress](../../../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Evolve a way of working](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Ensure structure](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Recorded corrections history](SPECS.md#roll-back-a-changecorrections-history):** `esoi rollback ID [--field F] [--by person] [--force] --why TEXT [--apply]` reads corrections.csv, steps further back on each use, and prints git commands (never run) where nothing is recorded.
- **Metric:** **[Reproduce results from kept records](SPECS.md#metric-for-roll-back-a-change):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
  - **Formula:** [(measure-provenance-completeness, 1)]
  - **Measured by:**
    - **[Reproduce results from kept records](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-provenance-completeness):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/roll_back_a_change/rollback.py`](rollback.py)

### Top implementations of Roll back a change

| Implementation | Result | In use |
|---|---|---|
| Recorded corrections history (`corrections-history`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Reproduce results from kept records](SPECS.md#metric-for-roll-back-a-change)**. Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Recorded corrections history](SPECS.md#roll-back-a-changecorrections-history)** | `roll-back-a-change:corrections-history` | `esoi rollback ID [--field F] [--by person] [--force] --why TEXT [--apply]` reads corrections.csv, steps further back on each use, and prints git commands (never run) where nothing is recorded. | [`rollback.py`](rollback.py) | selected | [Evolve a way of working](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |

## Metrics

- **[Reproduce results from kept records](SPECS.md#metric-for-roll-back-a-change):** Ensures a result describes the implementation as those who depend on the solution experience it, and can be produced again by anyone.

## Problems

- **[Change cannot be undone](SPECS.md#prob-change-cannot-be-undone):** A change to a specification that turns out wrong cannot be put back by anyone except by reading the history of the files, so people avoid changing or lose what was right.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
