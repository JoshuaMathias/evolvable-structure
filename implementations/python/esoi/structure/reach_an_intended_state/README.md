# Reach an intended state

**Purpose:** Move something from the state it is in to the state its owner intends.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Structure Tools](../README.md) > Reach an intended state

Part of [Structure Tools](../README.md)

## [Reach an intended state](README.md) ([`reach-an-intended-state`](SPECS.md#reach-an-intended-state))

**Approach:** Find what the intended state depends on, act on it in the direction that helps, and compare the state reached with the one intended.

**Application question:** What do you want to be different, and how will you know that it is?

**Out of scope:** Deciding what is worth intending, which belongs to the owner.

- **Problems:**
  - **[Effort apart from intention](../SPECS.md#prob-effort-apart-from-intention):** What someone wants to be different and what they do each day are decided apart, so much of the effort goes to what the result hardly depends on.
- **Ideals:**
  - **[Reasoned action](theory-guided-strategy/SPECS.md#ideal-every-step-has-its-reason):** What someone does works to the extent that it acts on what the result depends on.
- **Uses:** [Measure scientific utility](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-scientific-utility), [Measure fit with theory](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-fit-with-theory), [Brainstorm specifications](../../understanding/brainstorm_specifications/README.md), [Compare implementations by metric](../../optimization/leaderboard/README.md), [Explain a phenomenon](theory-guided-strategy/SPECS.md#explain-a-phenomenon), [Explain structure](theory-guided-strategy/SPECS.md#explain-structure), [Explain systems](theory-guided-strategy/SPECS.md#explain-systems), [Explain interaction](theory-guided-strategy/SPECS.md#explain-interaction), [Explain change](theory-guided-strategy/SPECS.md#explain-change), [Explain evolution](theory-guided-strategy/SPECS.md#explain-evolution), [Explain events](theory-guided-strategy/SPECS.md#explain-events), [Explain meaning](theory-guided-strategy/SPECS.md#explain-meaning), [Explain value](theory-guided-strategy/SPECS.md#explain-value), [Explain experience](theory-guided-strategy/SPECS.md#explain-experience), [Construct theory](theory-guided-strategy/SPECS.md#construct-theory)
- **Used by:** [Ensure structure](../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Theory-guided Strategy](theory-guided-strategy/README.md):** A strategy and a theory are one ladder read in two directions. Explain a phenomenon asks what the intended state depends on, and a theory answers with laws. Each law that names something a person can act on is the principle of an ideal, and guides the choice of solutions that move it in the direction the law gives. Where it isn't clear yet how to do one of them, the cause it acts on becomes the next goal, with a theory and solutions of its own, so the effect of a law is always the cause named one level above it. The ladder ends where the person can simply do the step: they know how to begin, and have what it takes. Read downward it says how, and read upward it says why.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-reach-an-intended-state):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: the state that the owner named beforehand is reached by the date they set. Period: from the start of the strategy to that date.
- Implemented by: [`implementations/python/esoi/structure/reach_an_intended_state/theory-guided-strategy/README.md`](theory-guided-strategy/README.md), [`implementations/python/esoi/structure/reach_an_intended_state/theory-guided-strategy/cases.json`](theory-guided-strategy/cases.json), [`docs/explanation/a-strategy-and-its-theory-are-one-ladder.md`](../../../../../docs/explanation/a-strategy-and-its-theory-are-one-ladder.md), [`implementations/python/esoi/optimization/provide_measuring_solutions/measuring/README.md`](../../optimization/provide_measuring_solutions/measuring/README.md), [`implementations/python/esoi/standards/apply_philosophy/SPECS.md`](../../standards/apply_philosophy/SPECS.md)

### Top implementations of Reach an intended state

| Implementation | Result | In use |
|---|---|---|
| Theory-guided Strategy (`theory-guided-strategy`) | not measured | selected |
| An Expert's Program (`expert-program`) | not measured |  |
| Trial and Error (`trial-and-error`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-reach-an-intended-state)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## One level below

- **[Theory-guided Strategy](theory-guided-strategy/README.md)** (sub-intent): Whoever wants something to change knows what to do next and why it works.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[An Expert's Program](SPECS.md#reach-an-intended-stateexpert-program)** | `reach-an-intended-state:expert-program` | Someone who has reached the state, or has helped others reach it, says what to do in what order, and it is followed as given. | no code yet |  | none |
| **[Trial and Error](SPECS.md#reach-an-intended-statetrial-and-error)** | `reach-an-intended-state:trial-and-error` | Something is tried, its result is noticed, and what helped is kept. | no code yet |  | none |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-reach-an-intended-state):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Structure Tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
