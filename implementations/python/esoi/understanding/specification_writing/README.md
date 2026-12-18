# Write specifications

**Purpose:** Represent the intent owner's meaning exactly in every specification.

Breadcrumb: [Top](../../../../../esoi/README.md) > [Pragmatic Understanding](../README.md) > Write specifications

Part of [Pragmatic Understanding](../README.md)

## [Write specifications](README.md) (`specification-writing`)

**Approach:** Judge each specification against its intent owner's meaning for precision, efficiency and clarity, rewrite until all three hold, and bring the owner's earlier corrections to each new writing.

**Application question:** What specification do you want rated against what you mean, and who should rate it?

**Out of scope:** Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, and not a means of choosing between implementations.

- **Problems:**
  - **[Intent lost in its specification](SPECS.md#prob-intent-lost-in-specification):** A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
  - **[Corrections repeated](SPECS.md#prob-owner-corrections-unlearned):** A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.
  - **[Intent lost in translation](../../SPECS.md#prob-intent-lost-between-person-and-code):** An intention loses useful context each time it is translated: from consciousness into words, from words into the understanding of those who carry it out, and from their understanding into what is built.
- **Ideals:**
  - **[Exact specification](SPECS.md#ideal-exact-specification):** An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.
  - **[Understood intent](../../SPECS.md#ideal-explicit-intent):** An intention is fulfilled only to the degree that it is understood by those who carry it out, and it is understood only where its specification is precise, efficient and clear together.
- **Uses:** [Compare implementations by metric](../../optimization/leaderboard/README.md), [Hold intent specifications](../../structure/intent_registry/README.md), [Display specifications readably](../readable_specs/README.md), [Distribute guidance](../../structure/skill_distribution/README.md)
- **Used by:** [Communicate intent](../../README.md)
- **Entry call:** `esoi.run("specification-writing", '.')`
- **Selected implementation:** **[Rated Writing Taught by Corrections](SPECS.md#specification-writingrate-and-rewrite):** One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated.
- **Metric:** **[Measure content representation](SPECS.md#metric-for-write-specifications):** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
  - **Formula:** No formula is written yet
  - **Measured by:**
    - **[Measure content representation](../../optimization/provide_measuring_solutions/measuring/metric_refinement/measurement-quality/content_representation/README.md):** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
      - **Parameters:** Medium: words, as the specification-quality application of the content-representation measure. Owner: the intent owner whose meaning each specification states. Audience: a reader holding only the specification's words. Areas: Precision, Efficiency and Clarity (the last two together are revising), each rated field by field by a rater who did not write the specification, the three combined into one rating whose weights, level steps and pass bar Weighing records. Was the solution Specification quality (measure-specification-quality), now only these parameters. Purpose: Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original. Approach: A specification is judged by what a reader holding only its words can recover of the owner's meaning, field by field. Precision asks whether the words state that meaning and nothing else. Revising asks whether every word earns its place and the field is understood at first read. Padding does not raise the result. Measures of success: Precision: the share of fields whose stated content matches the owner's meaning, as judged by a blind rater. Efficiency: the share of fields in which a blind rater finds every word carrying meaning. Clarity: the share of fields a blind rater understands at first read. Combined rating: the share of specifications that pass. Delegation: the share of rated fields on which a delegate given only the specification acts as the owner would. Limitations: It judges words against the owner's stated meaning, so an intent that is mistaken but clearly stated passes. Requires a blind rater to be objective, which may be costly. A rating is a judgement, so two raters can differ.
- Implemented by: [`implementations/python/esoi/structure/intent_registry/corrections.py`](../../structure/intent_registry/corrections.py), [`implementations/python/esoi/understanding/specification_writing/interface.py`](interface.py), [`implementations/python/esoi/understanding/specification_writing/learning.py`](learning.py), [`skill/evolvable-structure/principles/specification_lessons.md`](../../../../../skill/evolvable-structure/principles/specification_lessons.md), [`skill/evolvable-structure/principles/specification_quality.md`](../../../../../skill/evolvable-structure/principles/specification_quality.md)

### Top implementations of Write specifications

*No implementation has a recorded result yet, so the choice is not backed by a measurement.*

**How it is scored:** **[Measure content representation](SPECS.md#metric-for-write-specifications)**. Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected | Depends on |
|---|---|---|---|---|---|
| **[Rated Writing Taught by Corrections](SPECS.md#specification-writingrate-and-rewrite)** | `specification-writing:rate-and-rewrite` | One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. | [`interface.py`](interface.py) | selected | [Compare implementations by metric](../../optimization/leaderboard/README.md), [Hold intent specifications](../../structure/intent_registry/README.md), [Display specifications readably](../readable_specs/README.md), [Distribute guidance](../../structure/skill_distribution/README.md) |
| **[Owner Reading and Teaching](SPECS.md#specification-writingowner-reads-every-spec)** | `specification-writing:owner-reads-every-spec` | The intent owner reads each specification against what they mean, corrects it until precision, efficiency and clarity hold, and tells its writer the reason for each correction, so the writer brings it to the next. | no code yet |  | none |

## Metrics

- **[Measure content representation](SPECS.md#metric-for-write-specifications):** Measure how likely a piece of content fulfills its role of conveying its owner's meaning to its audience.

## Problems

- **[Intent lost in its specification](SPECS.md#prob-intent-lost-in-specification):** A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
- **[Corrections repeated](SPECS.md#prob-owner-corrections-unlearned):** A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.

## Ideals

- **[Exact specification](SPECS.md#ideal-exact-specification):** An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [Pragmatic Understanding](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
