# Specification writing

**Purpose:** Represent the intent owner's meaning exactly in every specification.

Breadcrumb: [Top](../../../../../esoi/README.md) > [ESOI library's understanding tools](../README.md) > Specification writing

Part of [ESOI library's understanding tools](../README.md)

## Specification writing (`specification-writing`)

- Out of scope: Whether the intent is worthwhile; a mistaken intent stated exactly is well written. It's also not whether a specification is complete in form, and not a means of choosing between implementations.
- Delegates to: structure-check, the-steps, the-standard, leaderboard
- Entry call: `esoi.run("specification-writing", '.')`
- Selected implementation: Rate and rewrite (`rate-and-rewrite`)
- Metric: Specification quality
- Implemented by: [`implementations/python/esoi/structure/intent_registry/corrections.py`](../../structure/intent_registry/corrections.py), [`implementations/python/esoi/understanding/specification_writing/interface.py`](interface.py), [`implementations/python/esoi/understanding/specification_writing/learning.py`](learning.py)

### Top implementations of Specification writing

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Specification quality. Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Rate and rewrite | `specification-writing:rate-and-rewrite` | The writer rates each specification in the three areas, each reason quoting the words that hold it at its level, and rewrites until it passes. Where more depends on a specification, a rater that did not write it rates it blind, then the work of a delegate who acts from it serves as a trial, and the intent owner confirms. | [`interface.py`](interface.py) | selected |
| Template prompts alone | `specification-writing:template-questions-alone` | The writer answers the prompt of each field of the specification template, and the specification stands as written, judged by no one. | no code yet |  |
| Check of form | `specification-writing:form-check-only` | A specification is accepted when every required field is filled, every connection resolves, and no word from a list of vague or absolute words appears. | no code yet |  |
| Owner reads every specification | `specification-writing:owner-reads-every-record` | The intent owner reads each specification and corrects it before anything is built from it. | no code yet |  |
| Restatement by a fresh reader | `specification-writing:fresh-reader-restatement` | A reader who holds only the specifications states what they would do from them, and the intent owner compares that statement with what they mean. | no code yet |  |
| Learning from corrections | `specification-writing:learn-from-corrections` | Each time a person changes a field that already held text, what it said before and after is retained, with nothing asked of them. Whoever next writes a field of that kind is shown the intent owner's confirmed example, the nearest correction and the general lesson drawn from it, within a small budget of attention. The same pairs serve as labelled cases for raters: a rater that does not prefer the owner's text to what it replaced is miscalibrated. | [`learning.py`](learning.py) |  |

## Metrics

- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

## Problems

- Intent lost in its specification (`prob-intent-lost-in-specification`): A specification can be complete in form and still misrepresent what its intent owner means: vague where the meaning is specific, diluted by words that add nothing, silent where a reader needs it, or adding what was not meant.
- Corrections repeated (`prob-owner-corrections-unlearned`): A correction an intent owner makes to one specification improves that specification alone, and the same fault returns in the next one written.

## Ideals

- Exact specification (`ideal-exact-specification`): A specification is exact when it says all its intent owner means and nothing else, in words that carry that meaning to a reader who has nothing more. Exactness is reached through correction, and a correction once understood need not be made again.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [ESOI library's understanding tools](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
