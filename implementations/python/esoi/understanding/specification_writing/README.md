# Specification Writing

**Purpose:** Help any writer of specifications, an AI above all, say exactly what the owner means, briefly, so a reader can act on it alone.

Breadcrumb: [Top](../../../../../esoi/README.md) > [How People and Agents Come to Apply ESOI](../README.md) > Specification Writing

Part of [How People and Agents Come to Apply ESOI](../README.md)

## Specification Writing (`specification-writing`)

- Out of scope: Whether fields are filled and links resolve; whether the intent is worthwhile; how well an implementation or a metric fits its solution.
- Delegates to: structure-check, the-steps, the-standard, leaderboard
- Entry call: `esoi.run("specification-writing", '.')`
- Selected implementation: Rate and rewrite (`rate-and-rewrite`)
- Metric: Specification quality
- Implemented by: [`implementations/python/esoi/structure/intent_registry/corrections.py`](../../structure/intent_registry/corrections.py), [`implementations/python/esoi/understanding/specification_writing/interface.py`](interface.py), [`implementations/python/esoi/understanding/specification_writing/learning.py`](learning.py)

### Top implementations of Specification Writing

No implementation has a recorded result yet, so the choice is not backed by a measurement.

**How it is scored:** Specification quality. Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.
Result is the share of the metric's cases an implementation passes (its balanced score when it has one); cost per pass is dollars per passing case.

## Implementations

| Implementation | Handle | Purpose | Code | Selected |
|---|---|---|---|---|
| Rate and rewrite | `specification-writing:rate-and-rewrite` | The writer rates each record on the metric's three questions, each reason quoting the words in the record that hold it at its level, and rewrites what falls below the pass level; a rater that did not write it rates blind where much else rests on the record. | [`interface.py`](interface.py) | selected |
| Template questions alone | `specification-writing:template-questions-alone` | The writer answers the template's field questions and stops. | no code yet |  |
| Form check only | `specification-writing:form-check-only` | The structure check and its advisory word rules stand in for judging content. | no code yet |  |
| Owner reads every record | `specification-writing:owner-reads-every-record` | The owner reads and corrects each record before anything is built from it. | no code yet |  |
| Fresh reader restatement | `specification-writing:fresh-reader-restatement` | An agent holding only the records restates what it would build, and that is compared with the owner's words. | no code yet |  |
| Learn from corrections | `specification-writing:learn-from-corrections` | Each time a person changes a field over earlier text, the before and after pair is kept; the writing brief shows, for the field written, the author's confirmed example, the nearest correction and its lesson, and the pairs are labelled cases for the metric's raters. | [`learning.py`](learning.py) |  |

## Metrics

- Specification quality (`metric-specification-quality`): Ensures every specification represents its intent owner according to the role each field serves with the best wording possible, so that a delegated intent owner would act as the original.

## Problems

- Intent lost in its specification (`prob-intent-lost-in-specification`): A specification can pass every check of form and still misstate its owner's intent: vague where the intent is specific, padded, silent where a reader needs it, or adding what was not meant.
- Owner corrections unlearned (`prob-owner-corrections-unlearned`): An AI repeats a specification fault its owner already corrected, because the correction is not kept or shown to the next writer.

## Ideals

- Exact specification (`ideal-exact-specification`): Every specification says exactly what its owner means: enough for a reader to act alone, and no more.

## Where to go next

- Up: [implementations/python/esoi](../../README.md)
- Intent: [How People and Agents Come to Apply ESOI](../README.md)
- Repository: [top README](../../../../../README.md)
- Records as a document you can read, follow links through and edit: [RECORDS.md](RECORDS.md) (change a field there, then run `esoi records apply`; find any record by its id with `esoi records where ID`)

*Generated from the CSV files in this folder by `esoi readmes`. Edit the CSV files, not this page.*
