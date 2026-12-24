# Map parts to purposes

**Purpose:** Give every part of what is built a known purpose.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Structure Tools](../README.md) > Map parts to purposes

Part of [Structure Tools](../README.md)

## [Map parts to purposes](README.md) ([`ownership-map`](SPECS.md#ownership-map))

**Approach:** Tie each part of what is built to the solutions it serves, so that every part is traced to a problem and an ideal.

**Application question:** What counts as built in your work, and what solutions does each part of it serve?

**Out of scope:** What a part does, or how well; this solution says only what the part is for. It's also not the decision to remove a part that serves no solution, which stays with the intent owner.

- **Problems:**
  - **[Purpose untraceable](../SPECS.md#prob-purposeless-oversized-code):** Parts of what is built can no longer be traced to a purpose they serve, and they are kept because what removing them would cost is unknown.
  - **[Intent lost in translation](../../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Reach of a change unknown](../SPECS.md#prob-change-reach-unknown):** When an intent changes, what the change touches among everything specified and built is not known.
- **Ideals:**
  - **[Evident purpose](../SPECS.md#ideal-purposeful-code):** Whatever exists in a structure exists to serve a solution, and its purpose stays evident for as long as it exists. What serves no solution takes attention that the rest deserves.
  - **[Understood intent](../../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Hold intent specifications](../intent_registry/README.md), [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Check the structure rules](../structure_check/README.md), [Measure change quality](../../optimization/provide_measuring_solutions/measuring/change_quality/README.md), [Ensure structure](../../README.md)
- **Entry call:** `esoi.run("ownership-map", '.')`
- **Selected implementation:** **[Written List of Groups](SPECS.md#ownership-mapcomponent-rows):** One list names every group of parts as a component: the files it holds, by pattern, and the solutions it serves. On each change every file is matched to exactly one component, and a file matched by none or by two, a component that serves no solution, and a pattern that no file matches are each reported. An index of components is generated from the list for readers.
- **Metric:** **[Measure implementations on real cases](SPECS.md#metric-for-map-parts-to-purposes):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
  - **Formula:** [(measurement-harness, 1)]
  - **Measured by:**
    - **[Measure implementations on real cases](../../optimization/measurement_harness/README.md):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
      - **Parameters:** Cases: intents with the parts of what is built, some parts traced to a problem and an ideal through a solution they serve and some not. Pass rule: a part passes when it is traced, through a solution it serves, to a problem and an ideal; the value is the share of parts traced, averaged over intents. Ensures: Ensures everything built under an intent is traced to the problem and ideal it serves, so that what serves no solution is evident. Limits: It sees that a part is assigned, not that the assignment is true: a part can be traced to a solution it does not serve. A purpose that was never specified cannot be traced to. It weighs every part equally, however much each matters.
- Implemented by: [`implementations/python/esoi/structure/ownership_map/interface.py`](interface.py), [`implementations/python/esoi/structure/structure_check/rules/layout.py`](../structure_check/rules/layout.py), [`implementations/python/evaluation/components/own_every_file/__init__.py`](../../../evaluation/components/own_every_file/__init__.py), [`implementations/python/evaluation/components/own_every_file/broken/__init__.py`](../../../evaluation/components/own_every_file/broken/__init__.py), [`implementations/python/evaluation/components/own_every_file/broken/coverage_only.py`](../../../evaluation/components/own_every_file/broken/coverage_only.py), [`implementations/python/evaluation/components/own_every_file/cases.json`](../../../evaluation/components/own_every_file/cases.json), [`implementations/python/evaluation/components/own_every_file/impls/__init__.py`](../../../evaluation/components/own_every_file/impls/__init__.py), [`implementations/python/evaluation/components/own_every_file/impls/live_checker.py`](../../../evaluation/components/own_every_file/impls/live_checker.py) and 2 more

### Top implementations of Map parts to purposes

| # | Implementation | Result | Cost per pass | In use |
|---|---|---|---|---|
| 1 | `live_checker` | 100% (16 of 16 cases) | free |  |

The one in use is chosen at the deciding stage of the cascade (see the leaderboard), which can differ from the latest run ranked here.

**How it is scored:** **[Measure implementations on real cases](SPECS.md#metric-for-map-parts-to-purposes)**. Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Written List of Groups](SPECS.md#ownership-mapcomponent-rows)** | `ownership-map:component-rows` | One list names every group of parts as a component: the files it holds, by pattern, and the solutions it serves. On each change every file is matched to exactly one component, and a file matched by none or by two, a component that serves no solution, and a pattern that no file matches are each reported. An index of components is generated from the list for readers. | [`interface.py`](interface.py) | selected | [Hold intent specifications](../intent_registry/README.md), [Evolve Python code](../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |
| **[Purpose Inferred from Dependence and Declarations](SPECS.md#ownership-mapinferred-from-imports)** | `ownership-map:inferred-from-imports` | The solution each part serves is inferred from what the part declares about itself and from what depends on it, and only the parts that nothing declares or depends on are assigned by hand. | no code yet |  | none |

## Metrics

- **[Measure implementations on real cases](SPECS.md#metric-for-map-parts-to-purposes):** Let people who choose between implementations of a solution rely on results that match how each implementation performs in real use. (leader `live_checker`, 16 of 16 cases)

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Structure Tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
