# Learn ESOI

**Purpose:** Give a newcomer the understanding to apply ESOI correctly the first time.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI User Interface](../../README.md) > [Follow application steps](../README.md) > Learn ESOI

Part of [Follow application steps](../README.md)

## [Learn ESOI](README.md) (`learn-esoi`)

**Approach:** Teach what each specification type is, is not and connects to, and which of risks, uncertainties and opportunities it carries, so that no problem is written as a task and no solution as code.

**Application question:** Who is applying ESOI for the first time, and what have they applied it to so far?

**Out of scope:** Applying ESOI to a particular intent, which is done as many times as there are intents.

- **Problems:**
  - **[Newcomers misapply ESOI](SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
  - **[No order to follow](../SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Correct first application](SPECS.md#ideal-newcomer-applies-correctly):** A newcomer's first application of ESOI is correct, so what they build on is sound from the start.
  - **[Evident next step](../SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Used by:** [Follow application steps](../README.md), [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Read, Then Try One Small Intent](SPECS.md#learn-esoiguided-reading):** Each type is read in the templates and explained by what it is not and what it connects to, and the newcomer then writes one small intent of their own, which a reviewer corrects type by type before the newcomer starts real work.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-learn-esoi):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 0.7), (measure-adoption-effort, 0.3)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
    - **[Measure application effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.

### Top implementations of Learn ESOI

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-learn-esoi)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Read, Then Try One Small Intent](SPECS.md#learn-esoiguided-reading)** | `learn-esoi:guided-reading` | Each type is read in the templates and explained by what it is not and what it connects to, and the newcomer then writes one small intent of their own, which a reviewer corrects type by type before the newcomer starts real work. | no code yet | selected | none |
| **[Read the Templates Only](SPECS.md#learn-esoiread-only)** | `learn-esoi:read-only` | The newcomer reads the specification templates and principles and begins on a real intent. | no code yet |  | none |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-learn-esoi):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## Problems

- **[Newcomers misapply ESOI](SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.

## Ideals

- **[Correct first application](SPECS.md#ideal-newcomer-applies-correctly):** A newcomer's first application of ESOI is correct, so what they build on is sound from the start.

## Where to go next

- Up: [implementations/python/esoi/ui/the_steps](../README.md)
- Intent: [ESOI User Interface](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
