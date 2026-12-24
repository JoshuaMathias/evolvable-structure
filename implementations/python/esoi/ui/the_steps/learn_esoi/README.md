# learn_esoi

Breadcrumb: [Top](../../../../../../esoi/README.md) > [ESOI User Interface](../../README.md) > [Follow application steps](../README.md) > learn_esoi

Part of [Follow application steps](../README.md)

## [Learn ESOI](README.md) ([`learn-esoi`](SPECS.md#learn-esoi))

**Purpose:** Give whoever is about to apply a part of ESOI the understanding of just that part.

**Approach:** Take what needs to be learned in this moment and explain just that topic in a short text drawn from ESOI's existing explanation text: what it is, what it is not and what it connects to. Run only when the context-sufficiency judge says the person lacks what the topic needs.

**Out of scope:** Applying ESOI to a particular intent, and judging whether the person lacks what the topic needs, which the context-sufficiency judge does.

- **Problems:**
  - **[Parts of ESOI misapplied](SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
  - **[No order to follow](../SPECS.md#prob-no-order-to-follow):** Those who apply ESOI know its parts and not the order in which to apply them, so they begin with what is most familiar and omit what addresses the greatest risks.
- **Ideals:**
  - **[Correct first application](SPECS.md#ideal-newcomer-applies-correctly):** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.
  - **[Evident next step](../SPECS.md#ideal-followable-process):** Work proceeds well when the next step is evident at every point, including the point to return to when something changes. What is evident is done, and what has to be remembered is what gets omitted.
- **Uses:** [Evolve a way of working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working)
- **Used by:** [Follow application steps](../README.md), [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[The Topic's Part of ESOI's Text](SPECS.md#learn-esoiexplain-the-topic):** The topic is matched to the passages of ESOI's explanation text and templates that bear on it, and those are condensed into a short explanation of what the topic is, what it is not and what it connects to. It is shown only when the context-sufficiency judge says the person lacks what the topic needs.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-learn-esoi):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 0.5), (measure-adoption-effort, 0.5)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: after the explanation the person applies the topic correctly to work of their own. Perspective: the person learning.
    - **[Measure application effort](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-adoption-effort):** Ensures an intent owner can establish ESOI as the root structure of their intent with as little of their own time and attention as possible.
      - **Parameters:** Followed intent: the topic explained, applied to work of their own. Later change: the same topic applied a second time. Baseline: reading the page of the topic without the explanation.

### Top implementations of Learn ESOI

| Implementation | Result | In use |
|---|---|---|
| The Topic's Part of ESOI's Text (`explain-the-topic`) | not measured | selected |
| Every Template Up Front (`show-all-templates`) | not measured |  |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-learn-esoi)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Judge context sufficiency](README.md) ([`judge-context-sufficiency`](SPECS.md#judge-context-sufficiency))

**Purpose:** Say whether a person lacks what a topic needs, so ESOI explains only then.

**Approach:** Ask the caller's judge, a model, whether the person lacks what the topic needs, and where there is none ask the person one question with exact commands; remember what they say they know.

**Out of scope:** Explaining the topic (Learn ESOI) and reading the person's words.

- **Problems:**
  - **[Parts of ESOI misapplied](SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.
- **Ideals:**
  - **[Correct first application](SPECS.md#ideal-newcomer-applies-correctly):** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.
- **Uses:** [Evolve code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code)
- **Used by:** [Apply the framework](../../../README.md)
- **Entry call:** No entry declared
- **Selected implementation:** **[Remembered First Answer](SPECS.md#judge-context-sufficiencyask-then-remember):** `esoi learn TOPIC --person KEY` asks the one question, `--known --apply` records the answer in the person's record, and ESOI_JUDGE (paid unless the caller approves it) replaces the question.
- **Metric:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-judge-context-sufficiency):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
  - **Formula:** [(measure-success-share, 1)]
  - **Measured by:**
    - **[Measure the share of tries that turned out right](../../../optimization/provide_measuring_solutions/measuring/SPECS.md#measure-success-share):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
      - **Parameters:** Right outcome: after an explanation that was needed, what the person writes on the topic is right. Perspective: the person learning.
- Implemented by: [`implementations/python/esoi/ui/the_steps/learn_esoi/learn.py`](learn.py)

### Top implementations of Judge context sufficiency

| Implementation | Result | In use |
|---|---|---|
| Remembered First Answer (`ask-then-remember`) | not measured | selected |

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure the share of tries that turned out right](SPECS.md#metric-for-judge-context-sufficiency)**. Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[The Topic's Part of ESOI's Text](SPECS.md#learn-esoiexplain-the-topic)** | `learn-esoi:explain-the-topic` | The topic is matched to the passages of ESOI's explanation text and templates that bear on it, and those are condensed into a short explanation of what the topic is, what it is not and what it connects to. It is shown only when the context-sufficiency judge says the person lacks what the topic needs. | no code yet | selected | [Evolve a way of working](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-way-of-working) |
| **[Every Template Up Front](SPECS.md#learn-esoishow-all-templates)** | `learn-esoi:show-all-templates` | Every specification template and principle is given to the person to read before they begin, whatever topic they are about to apply and whatever they already know. | no code yet |  | none |
| **[Remembered First Answer](SPECS.md#judge-context-sufficiencyask-then-remember)** | `judge-context-sufficiency:ask-then-remember` | `esoi learn TOPIC --person KEY` asks the one question, `--known --apply` records the answer in the person's record, and ESOI_JUDGE (paid unless the caller approves it) replaces the question. | [`learn.py`](learn.py) | selected | [Evolve code](../../../structure/provide_evolvable_approaches/evolvability/SPECS.md#evolve-code) |

## Metrics

- **[Measure the share of tries that turned out right](SPECS.md#metric-for-learn-esoi):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.
- **[Measure the share of tries that turned out right](SPECS.md#metric-for-judge-context-sufficiency):** Ensures a person can see how often their tries turn out the way they intended, apart from how many tries they make.

## Problems

- **[Parts of ESOI misapplied](SPECS.md#prob-newcomer-misapplies-esoi):** Those who have read ESOI's definitions but not tried them write problems as tasks, solutions as code and ideals as tools, so structure that looks complete cannot be trusted.

## Ideals

- **[Correct first application](SPECS.md#ideal-newcomer-applies-correctly):** Whoever applies a part of ESOI for the first time applies it correctly, so what they build on is sound from the start.

## Where to go next

- Up: [implementations/python/esoi/ui/the_steps](../README.md)
- Intent: [ESOI User Interface](../../README.md)
- Repository: [top README](../../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
