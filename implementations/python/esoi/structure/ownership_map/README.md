# Purpose map

**Purpose:** Give every part of what is built a known purpose.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's structure tools](../README.md) > Purpose map

Part of [ESOI library's structure tools](../README.md)

## [Purpose map](README.md) (`ownership-map`)

**Approach:** Tie each part of what is built to the solutions it serves, so that every part is traced to a problem and an ideal.

**Application question:** What counts as built in your work, and what solutions does each part of it serve?

**Out of scope:** What a part does, or how well; this solution says only what the part is for. It's also not the decision to remove a part that serves no solution, which stays with the intent owner.

- **Entry call:** `esoi.run("ownership-map", '.')`
- **Selected implementation:** **[Written list of groups](SPECS.md#ownership-mapcomponent-rows):** One list names every group of parts as a component: the files it holds, by pattern, and the solutions it serves. On each change every file is matched to exactly one component, and a file matched by none or by two, a component that serves no solution, and a pattern that no file matches are each reported. An index of components is generated from the list for readers. **Uses:** [Intent registry](../intent_registry/README.md).
- **Metric:** **[Real measurement](SPECS.md#metric-for-purpose-map):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Real measurement](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: intents with the parts of what is built, some parts traced to a problem and an ideal through a solution they serve and some not. Pass rule: a part passes when it is traced, through a solution it serves, to a problem and an ideal; the value is the share of parts traced, averaged over intents. Ensures: Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident. Limits: It sees that a part is assigned, not that the assignment is true: a part can be traced to a solution it does not serve. A purpose that was never specified cannot be traced to. It weighs every part equally, however much each matters.
- Implemented by: [`implementations/python/esoi/structure/ownership_map/interface.py`](interface.py), [`implementations/python/esoi/structure/structure_check/rules/layout.py`](../structure_check/rules/layout.py), [`implementations/python/evaluation/components/own_every_file/__init__.py`](../../../evaluation/components/own_every_file/__init__.py), [`implementations/python/evaluation/components/own_every_file/broken/__init__.py`](../../../evaluation/components/own_every_file/broken/__init__.py), [`implementations/python/evaluation/components/own_every_file/broken/coverage_only.py`](../../../evaluation/components/own_every_file/broken/coverage_only.py), [`implementations/python/evaluation/components/own_every_file/cases.json`](../../../evaluation/components/own_every_file/cases.json), [`implementations/python/evaluation/components/own_every_file/impls/__init__.py`](../../../evaluation/components/own_every_file/impls/__init__.py), [`implementations/python/evaluation/components/own_every_file/impls/live_checker.py`](../../../evaluation/components/own_every_file/impls/live_checker.py) and 2 more

### Top implementations of Purpose map

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (16 of 16 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Real measurement](SPECS.md#metric-for-purpose-map)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Written list of groups](SPECS.md#ownership-mapcomponent-rows)** | `ownership-map:component-rows` | One list names every group of parts as a component: the files it holds, by pattern, and the solutions it serves. On each change every file is matched to exactly one component, and a file matched by none or by two, a component that serves no solution, and a pattern that no file matches are each reported. An index of components is generated from the list for readers. | [`interface.py`](interface.py) | selected | [Intent registry](../intent_registry/README.md) |
| **[Purpose inferred from dependence and declarations](SPECS.md#ownership-mapinferred-from-imports)** | `ownership-map:inferred-from-imports` | The solution each part serves is inferred from what the part declares about itself and from what depends on it, and only the parts that nothing declares or depends on are assigned by hand. | no code yet |  | none |

## Metrics

- **[Real measurement](SPECS.md#metric-for-purpose-map):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_checker`, 16 of 16 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's structure tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
