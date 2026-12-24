# Interpret philosophy

**Purpose:** Let anyone judge as a philosophy would, without its holder.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI Standards](../README.md) > Interpret philosophy

Part of [ESOI Standards](../README.md)

## Definitions

- **Evolvable**: Changeable towards a different purpose while retaining benefits from the past.
- **Structure**: Something that is relatively stable over time, and which enables other purposes which leverage the structure.
- **Evolvable Structure**: Structure that finds the ideal balance of longevity and changeability through predicting what will likely be useful to change in the future vs what is more useful as stable and unchanging. This is done through intentionally choosing a niche of changeability based on the purpose of the structure's creation and opportunities related to that purpose.
- **Adaptable**: Changeable to handle different situations or contexts in the moment.
- **Intent**: A conceptualization within consciousness which motivates a future state. Useful context can be lost when translating consciousness into the physical world. Consequently, ESOI specifies intent as Problems, Solutions, Implementations, Ideals, and Metrics. An intent brings insights on risks, uncertainties, and opportunities. Risks are addressed by considering disadvantages of Implementations and Metrics, uncertainties are addressed by Metrics, and opportunities are addressed by Solutions. Note: Downstream automation may create intents without consciousness, but any automated system originated as a conscious intent at some point. Intents of consciousness should be prioritized over non-conscious intents.

## [Interpret philosophy](README.md) ([`interpret-philosophy`](SPECS.md#interpret-philosophy))

**Approach:** Specify how the philosophy's assumptions about reality, knowledge, value and method decide judgements.

**Application question:** Whose words say what good judgement is here?

**Out of scope:** Choosing which philosophy to hold.

- **Problems:**
  - **[Intent lost in translation](../../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
  - **[Framework bound to its author](../the_standard/SPECS.md#prob-others-cannot-adopt):** ESOI is applied as its author intends only by those the author has taught, because what is written about it does not suffice alone.
- **Ideals:**
  - **[Understood intent](../../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Reuse unchanged outputs](../../runtime/reuse_outputs/README.md), [Evolve a philosophy](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy)
- **Used by:** [Design the framework](../../README.md)
- **Entry call:** `esoi.run("interpret-philosophy", {'person_layer': None})`
- **Selected implementation:** **[Judged Merge of a Person's Layer](SPECS.md#interpret-philosophyjudged-merge):** A person's or project's assumptions are laid over the author's. One call to claude-sonnet-5-5 (a foundational judgement: a layer is merged once, kept, and every judgement after it depends on it, so the model is a parameter in the cache key and not the cheapest tier) reads both lists and names which of the author's assumptions each of the person's contradicts. The author's assumption is kept wherever the person states nothing for it, and is dropped only where the person's contradicts it; every assumption of the person's is added with its source. With no layer it returns the author's framework without a call. The decision is kept under the base framework, the layer and the model, so the same layer is judged once.
- **Metric:** **[Measure intent fidelity](SPECS.md#metric-for-interpret-philosophy):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
  - **Formula:** [(measure-intent-fidelity, 1)]
  - **Measured by:**
    - **[Measure intent fidelity](../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-intent-fidelity):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
      - **Parameters:** Delegated decisions: the judgements made from an interpreted philosophy. Same decision: the judgement the owner or the panel would settle on. Perspective: the owner of the philosophy.
- Implemented by: [`implementations/python/esoi/standards/interpret_philosophy/author_framework.json`](author_framework.json), [`implementations/python/esoi/standards/interpret_philosophy/framework.py`](framework.py), [`implementations/python/esoi/standards/interpret_philosophy/interface.py`](interface.py), [`implementations/python/esoi/standards/interpret_philosophy/model_call.py`](model_call.py), [`implementations/python/esoi/runtime/implementation_selection/call_context.py`](../../runtime/implementation_selection/call_context.py)

### Top implementations of Interpret philosophy

| Implementation | Result | In use |
|---|---|---|
| Judged Merge of a Person's Layer (`judged-merge`) | not measured | selected |
| Author's Layer Alone (`author-layer`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure intent fidelity](SPECS.md#metric-for-interpret-philosophy)**. Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Author's Layer Alone](SPECS.md#interpret-philosophyauthor-layer)** | `interpret-philosophy:author-layer` | The framework is the author's philosophy and assumptions as recorded data (author_framework.json), with what each kind asks and how a judgement follows from it. It takes no person's layer: with none, nothing can contradict the author's assumptions, so it returns them whole and calls no model. A caller may pass its own philosophy and assumptions in place of the author's. | [`interface.py`](interface.py) |  | none |
| **[Judged Merge of a Person's Layer](SPECS.md#interpret-philosophyjudged-merge)** | `interpret-philosophy:judged-merge` | A person's or project's assumptions are laid over the author's. One call to claude-sonnet-5-5 (a foundational judgement: a layer is merged once, kept, and every judgement after it depends on it, so the model is a parameter in the cache key and not the cheapest tier) reads both lists and names which of the author's assumptions each of the person's contradicts. The author's assumption is kept wherever the person states nothing for it, and is dropped only where the person's contradicts it; every assumption of the person's is added with its source. With no layer it returns the author's framework without a call. The decision is kept under the base framework, the layer and the model, so the same layer is judged once. | [`interface.py`](interface.py) | selected | [Reuse unchanged outputs](../../runtime/reuse_outputs/README.md), [Evolve a philosophy](../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-philosophy) |

## Metrics

- **[Measure intent fidelity](SPECS.md#metric-for-interpret-philosophy):** Ensures those who carry out an intent act as its owner would, from the intent specification alone and with little attention from either.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI Standards](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
