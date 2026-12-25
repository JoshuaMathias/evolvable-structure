# Record the latest interaction

**Purpose:** Keep what was last offered to a person, and what became of it, so nothing is asked twice and one authorized answer closes an act for everyone.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > Record the latest interaction

Part of [intent_registry](../README.md)

## [Record the latest interaction](README.md) ([`record-the-latest-interaction`](SPECS.md#record-the-latest-interaction))

**Approach:** Record each act offered to a person key with the digest of the specifications it rests on; accept an answer by choice id only while that digest holds; close the act for everyone on the first authorized answer.

**Application question:** What do you want to be asked about first?

**Out of scope:** The conversation, the words, and who the person is (the caller's); interpreting free text.

- **Problems:**
  - **[Asked twice or answered stale](SPECS.md#prob-asked-twice-or-stale):** A person is asked the same question again, or answers a question about specifications that have since changed, so effort is repeated and answers are applied to what they were not about.
- **Ideals:**
  - **[Lasting progress](../../../SPECS.md#ideal-lasting-progress):** Progress over time comes from iterating on the same things. What is changed in a way that is useful the next time accumulates, and what is done only for now is done again.
- **Uses:** [Evolve a data model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model)
- **Used by:** [Share a session](../../../ui/share_a_session/README.md), [Ensure structure](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[File store](SPECS.md#record-the-latest-interactionfile-store):** One JSON file per person key in `esoi/interactions/`, beside the specifications and committed-optional, read and written through a small store interface (`load`, `save`, `keys`) so a deployment can name a durable store with ESOI_INTERACTION_STORE.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-record-the-latest-interaction):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: an offered act is answered once and never offered again after the answer. Holder: code.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/record_the_latest_interaction/interactions.py`](interactions.py)

### Top implementations of Record the latest interaction

| Implementation | Result | In use |
|---|---|---|
| File store (`file-store`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-record-the-latest-interaction)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[File store](SPECS.md#record-the-latest-interactionfile-store)** | `record-the-latest-interaction:file-store` | One JSON file per person key in `esoi/interactions/`, beside the specifications and committed-optional, read and written through a small store interface (`load`, `save`, `keys`) so a deployment can name a durable store with ESOI_INTERACTION_STORE. | [`interactions.py`](interactions.py) | selected | [Evolve a data model](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-data-model) |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-record-the-latest-interaction):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## Problems

- **[Asked twice or answered stale](SPECS.md#prob-asked-twice-or-stale):** A person is asked the same question again, or answers a question about specifications that have since changed, so effort is repeated and answers are applied to what they were not about.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
