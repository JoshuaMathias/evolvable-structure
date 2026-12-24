# Apply philosophy

**Purpose:** Give every decision in the framework a judgement traced to its philosophy.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Standards](../README.md) > Apply philosophy

Part of [ESOI Standards](../README.md)

## Definitions

- **Evolvable**: Changeable towards a different purpose while retaining benefits from the past.
- **Structure**: Something that is relatively stable over time, and which enables other purposes which leverage the structure.
- **Evolvable Structure**: Structure that finds the ideal balance of longevity and changeability through predicting what will likely be useful to change in the future vs what is more useful as stable and unchanging. This is done through intentionally choosing a niche of changeability based on the purpose of the structure's creation and opportunities related to that purpose.
- **Adaptable**: Changeable to handle different situations or contexts in the moment.
- **Intent**: A conceptualization within consciousness which motivates a future state. Useful context can be lost when translating consciousness into the physical world. Consequently, ESOI specifies intent as Problems, Solutions, Implementations, Ideals, and Metrics. An intent brings insights on risks, uncertainties, and opportunities. Risks are addressed by considering disadvantages of Implementations and Metrics, uncertainties are addressed by Metrics, and opportunities are addressed by Solutions. Note: Downstream automation may create intents without consciousness, but any automated system originated as a conscious intent at some point. Intents of consciousness should be prioritized over non-conscious intents.

## [Apply philosophy](README.md) ([`apply-philosophy`](SPECS.md#apply-philosophy))

**Approach:** Judge each decision through the interpretive framework, and name the assumptions the judgement rests on.

**Application question:** Whose way of judging things do you trust here?

**Out of scope:** Decisions the intent owner has already made.

- **Problems:**
  - **[Intent lost in translation](../../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Framework bound to its author](../the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- **Ideals:**
  - **[Understood intent](../../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Reuse unchanged outputs](../../runtime/reuse_outputs/README.md), [Evolve a philosophy](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy)
- **Used by:** [Weigh metric parts](../../optimization/measurement_harness/weighing/README.md), [Design the framework](../../README.md), [Provide measuring solutions](../../optimization/provide_measuring_solutions/README.md)
- **Entry call:** `esoi.run("apply-philosophy", ...)`
- **Selected implementation:** **[Model Judge with the Framework in Its Prompt](SPECS.md#apply-philosophymodel-judge):** A cheap pinned model is given the interpretive framework of the call (or one passed in), the solution and the decision, and answers with a judgement and the assumptions it applies, each with how. Assumption ids the framework does not hold are dropped. The judgement is kept under the framework's fingerprint, the decision and the model, so it is not paid for again until an assumption changes. Its upstream operation walks a recorded judgement back through the assumptions applied (with their holders, sources and interpretations) to the framework, and writes the question for the owner, with no model call.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-apply-philosophy):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Delegated decisions: the judgements made by applying a philosophy to a case. Same decision: the judgement the owner or the panel would settle on. Perspective: the owner of the philosophy.
- Implemented by: [`implementations/python/esoi/standards/apply_philosophy/interface.py`](interface.py), [`implementations/python/esoi/standards/apply_philosophy/upstream.py`](upstream.py), [`implementations/python/esoi/standards/interpret_philosophy/model_call.py`](../interpret_philosophy/model_call.py)

### Top implementations of Apply philosophy

| Implementation | Result | In use |
|---|---|---|
| Model Judge with the Framework in Its Prompt (`model-judge`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent fidelity](SPECS.md#metric-for-apply-philosophy)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Model Judge with the Framework in Its Prompt](SPECS.md#apply-philosophymodel-judge)** | `apply-philosophy:model-judge` | A cheap pinned model is given the interpretive framework of the call (or one passed in), the solution and the decision, and answers with a judgement and the assumptions it applies, each with how. Assumption ids the framework does not hold are dropped. The judgement is kept under the framework's fingerprint, the decision and the model, so it is not paid for again until an assumption changes. Its upstream operation walks a recorded judgement back through the assumptions applied (with their holders, sources and interpretations) to the framework, and writes the question for the owner, with no model call. | [`interface.py`](interface.py) | selected | [Reuse unchanged outputs](../../runtime/reuse_outputs/README.md), [Evolve a philosophy](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy) |

## Metrics

- **[Measure intent fidelity](SPECS.md#metric-for-apply-philosophy):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Standards](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
