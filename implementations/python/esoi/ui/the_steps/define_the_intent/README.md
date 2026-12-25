# Define the intent

**Purpose:** Give the work one stated top intent so that everything below it can be judged by what it is for.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI User Interface](../../README.md) > [Follow application steps](../README.md) > Define the intent

Part of [Follow application steps](../README.md)

## [Define the intent](README.md) ([`define-intent`](SPECS.md#define-intent))

**Approach:** Draft the intent's name, its present-tense vision, who it serves and its next milestone from the owner's own words, and ask the owner to confirm each before anything below is written.

**Application question:** How big is what you're setting out to do?

**Out of scope:** Anything written below the intent, and sizes, dates and budgets beyond its next milestone, which follow or have a default.

- **Problems:**
  - **[Intent left unstated](SPECS.md#prob-intent-unstated):** Work begins without a stated intent, so those carrying it out cannot tell which problems matter, what better would be, or when to stop.
  - **[No order to follow](../SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Stated intent](SPECS.md#ideal-stated-intent):** Work begins from a stated intent, so that every later choice is accountable to what the work is for.
  - **[Evident next step](../SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Evolve a way of working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Follow application steps](../README.md), [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Draft from the Owner's Words, with Questions](SPECS.md#define-intentdraft-and-ask):** Each field is drafted from the owner's words, together with everything else those words answer, and the index is checked for an existing intent. The owner sees all of it at once, with the words each part came from, and confirms or changes it in one reply. Saying what is on their mind and confirming have a required operator, the intent's owner (human); the drafting can be worked out by anyone. Without anyone to read their words, a person is asked one field at a time.
- **Metric:** **[Rate a field against its definition](SPECS.md#metric-for-define-the-intent):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
  - **Formula:** [(measure-field-rating, 0.5), (measure-success-share, 0.5)]
  - **Measured by:**
    - **[Rate a field against its definition](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-field-rating):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
      - **Parameters:** Sufficient line: Sound on the scale specification-quality, for each field an intent has. Holder: ai or human.
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the owner confirms the intent as what they meant. Perspective: the intent owner. Holder: human.

### Top implementations of Define the intent

| Implementation | Result | In use |
|---|---|---|
| Draft from the Owner's Words, with Questions (`draft-and-ask`) | not measured | selected |
| Unstated Intent (`do-nothing`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Rate a field against its definition](SPECS.md#metric-for-define-the-intent)**. Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Draft from the Owner's Words, with Questions](SPECS.md#define-intentdraft-and-ask)** | `define-intent:draft-and-ask` | Each field is drafted from the owner's words, together with everything else those words answer, and the index is checked for an existing intent. The owner sees all of it at once, with the words each part came from, and confirms or changes it in one reply. Saying what is on their mind and confirming have a required operator, the intent's owner (human); the drafting can be worked out by anyone. Without anyone to read their words, a person is asked one field at a time. | no code yet | selected | [Evolve a way of working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |
| **[Unstated Intent](SPECS.md#define-intentdo-nothing)** | `define-intent:do-nothing` | Begin work and let the intent emerge from what is built. | no code yet |  | none |

## Metrics

- **[Rate a field against its definition](SPECS.md#metric-for-define-the-intent):** Say how well a value meets its field's definition, part by part, and what to ask for each part that fails.

## Problems

- **[Intent left unstated](SPECS.md#prob-intent-unstated):** Work begins without a stated intent, so those carrying it out cannot tell which problems matter, what better would be, or when to stop.

## Ideals

- **[Stated intent](SPECS.md#ideal-stated-intent):** Work begins from a stated intent, so that every later choice is accountable to what the work is for.

## Where to go next

- Up: [implementations/python/esoi/ui/the_steps](../README.md)
- Intent: [ESOI User Interface](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
