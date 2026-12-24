# Interpret a request

**Purpose:** Take a request in the person's own words to the act or solution it means, without ESOI reading the words.

Breadcrumb: [Top](../../../../../../esoi/README.md) > [Structure Tools](../../README.md) > [intent_registry](../README.md) > Interpret a request

Part of [intent_registry](../README.md)

## [Interpret a request](README.md) ([`interpret-a-request`](SPECS.md#interpret-a-request))

**Approach:** Give the text and the candidates to the caller's classifier, accept only an answer that names a candidate, and otherwise ask one question whose choices are exact commands.

**Application question:** What, if anything, should match a person's words to the choices, and may it cost money?

**Out of scope:** Understanding the words (the classifier's), and doing what the request asks (the chosen act's).

- **Problems:**
  - **[Request reaches no act](../../SPECS.md#prob-request-reaches-no-act):** A person says what they want in their own words, and the same request worded another way lands somewhere else or nowhere, because nothing connects the words to the act or solution that serves it.
  - **[Progress waits on people](../../../SPECS.md#prob-progress-waits-on-people):** Progress stops when no person is attending to it, because knowing what to improve next and whether a change is better depends on a person's instruction and review.
- **Ideals:**
  - **[Rooted intention](../../../SPECS.md#ideal-adoptable-structure):** An intention is fulfilled through the structure beneath it. A foundation that is ready when an intention forms lets effort go to the intention itself, and where it is shared across intents it brings what was learned under the others.
- **Uses:** [Evolve Python code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code)
- **Used by:** [Understand next focus](../../../optimization/keep_metric_record/README.md), [Ensure structure](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[One question with the candidates as commands](SPECS.md#interpret-a-requestquestion-with-commands):** `esoi interpret --person KEY TEXT` builds the candidates from the person's open acts and `esoi focus`, calls the classifier named by ESOI_CLASSIFIER when there is one and it is allowed, and otherwise prints the question and a numbered list of exact commands.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-interpret-a-request):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/interpret_a_request/interpret.py`](interpret.py)

### Top implementations of Interpret a request

| Implementation | Result | In use |
|---|---|---|
| One question with the candidates as commands (`question-with-commands`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-interpret-a-request)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[One question with the candidates as commands](SPECS.md#interpret-a-requestquestion-with-commands)** | `interpret-a-request:question-with-commands` | `esoi interpret --person KEY TEXT` builds the candidates from the person's open acts and `esoi focus`, calls the classifier named by ESOI_CLASSIFIER when there is one and it is allowed, and otherwise prints the question and a numbered list of exact commands. | [`interpret.py`](interpret.py) | selected | [Evolve Python code](../../provide_evolvable_approaches/evolvability/SPECS.md#evolve-python-code) |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-interpret-a-request):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## Where to go next

- Up: [implementations/python/esoi/structure/intent_registry](../README.md)
- Intent: [Structure Tools](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
