# specification_writing

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > specification_writing

Part of [ESOI library's understanding tools](../README.md)

## Specification writing (`specification-writing`)

Represent the intent owner's meaning exactly in every specification.

- Out of scope: Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, and not a means of choosing between implementations.
- Delegates to: structure-check, leaderboard
- Entry call: `esoi.run("specification-writing", '.')`
- Selected implementation: Rated writing taught by corrections (`rate-and-rewrite`)
- Metric: none yet
- Implemented by: [`implementations/python/esoi/structure/intent_registry/corrections.py`](../../structure/intent_registry/corrections.py), [`implementations/python/esoi/understanding/specification_writing/interface.py`](interface.py), [`implementations/python/esoi/understanding/specification_writing/learning.py`](learning.py), [`skill/evolvable-structure/principles/specification_lessons.md`](../../../../../skill/evolvable-structure/principles/specification_lessons.md), [`skill/evolvable-structure/principles/specification_quality.md`](../../../../../skill/evolvable-structure/principles/specification_quality.md)

### Top implementations of Specification writing

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Specification quality. Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Specification quality (`measure-specification-quality`)

Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

- Entry call: no entry declared
- Selected implementation: none selected
- Metric: none yet

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Rated writing taught by corrections | `specification-writing:rate-and-rewrite` | One practice whose three parts run together: guidance, rating and retention. For the field at hand, the writer is shown its prompt, the intent owner's confirmed example, the nearest correction the owner made and the lesson drawn from it. The writer then rates what they wrote in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. The same pairs test raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. | [`interface.py`](interface.py) | selected |
| Owner reads and teaches | `specification-writing:owner-reads-every-spec` | The intent owner reads each specification against what they mean, corrects it until precision, efficiency and clarity hold, and tells its writer the reason for each correction, so the writer brings it to the next. | no code yet |  |

## Metrics

- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

## Problems

- Intent lost in its specification (`prob-intent-lost-in-specification`): A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
- Corrections repeated (`prob-owner-corrections-unlearned`): A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.

## Ideals

- Exact specification (`ideal-exact-specification`): An intent reaches as far as its specification carries it: a reader with nothing more acts as the intent owner would only when the words say all that is meant and nothing else. Meaning an intent owner has once given need not be given again.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Specifications as a document you can read, follow links through and edit: [SPECS.md](SPECS.md) (change a field there, then run `esoi specs apply`; find any specification by its id with `esoi specs where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
