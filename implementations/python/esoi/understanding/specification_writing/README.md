# specification_writing

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > specification_writing

Part of [ESOI library's understanding tools](../README.md)

## [Specification writing](README.md) (`specification-writing`)

**Purpose:** Represent the intent owner's meaning exactly in every specification.

**Approach:** Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing.

**Application question:** What specification do you want rated against what you mean, and who should rate it?

**Out of scope:** Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, and not a means of choosing between implementations.

- **Entry call:** `esoi.run("specification-writing", '.')`
- **Selected implementation:** **[Rated writing taught by corrections](SPECS.md#specification-writingrate-and-rewrite):** One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. **Uses:** [Cascading comparison](../../optimization/leaderboard/README.md), [Intent registry](../../structure/intent_registry/README.md), [Readable specifications](../readable_specs/README.md), [Guidance distribution](../the_standard/skill_distribution/README.md).
- **Metric:** **[Specification quality](SPECS.md#metric-for-specification-writing):** Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Specification quality](README.md):** Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/corrections.py`](../../structure/intent_registry/corrections.py), [`implementations/python/esoi/understanding/specification_writing/interface.py`](interface.py), [`implementations/python/esoi/understanding/specification_writing/learning.py`](learning.py), [`skill/evolvable-structure/principles/specification_lessons.md`](../../../../../skill/evolvable-structure/principles/specification_lessons.md), [`skill/evolvable-structure/principles/specification_quality.md`](../../../../../skill/evolvable-structure/principles/specification_quality.md)

### Top implementations of Specification writing

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Specification quality](SPECS.md#metric-for-specification-writing)**. Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## [Specification quality](README.md) (`measure-specification-quality`)

**Purpose:** Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

**Approach:** A specification is judged by what a reader holding only its words can recover of the owner's meaning, field by field. Precision asks whether the words state that meaning and nothing else. Revising asks whether every word earns its place and the field is understood at first read. Padding does not raise the result.

**Application question:** Which specifications do you want rated?

- **Entry call:** No entry declared
- **Selected implementation:** None selected

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rated writing taught by corrections](SPECS.md#specification-writingrate-and-rewrite)** | `specification-writing:rate-and-rewrite` | One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. | [`interface.py`](interface.py) | selected | [Cascading comparison](../../optimization/leaderboard/README.md), [Intent registry](../../structure/intent_registry/README.md), [Readable specifications](../readable_specs/README.md), [Guidance distribution](../the_standard/skill_distribution/README.md) |
| **[Owner reads and teaches](SPECS.md#specification-writingowner-reads-every-spec)** | `specification-writing:owner-reads-every-spec` | The intent owner reads each specification against what they mean, corrects it until precision, efficiency and clarity hold, and tells its writer the reason for each correction, so the writer brings it to the next. | no code yet |  | none |

## Metrics

- **[Specification quality](SPECS.md#metric-for-specification-writing):** Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

## Problems

- **[Intent lost in its specification](SPECS.md#prob-intent-lost-in-specification):** A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
- **[Corrections repeated](SPECS.md#prob-owner-corrections-unlearned):** A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.

## Ideals

- **[Exact specification](SPECS.md#ideal-exact-specification):** An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
