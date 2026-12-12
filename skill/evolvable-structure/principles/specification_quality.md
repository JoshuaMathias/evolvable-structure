# Specification quality: the root metric

Read when you write or change any specification (intent, problem, ideal, solution, implementation, metric).
It makes principle 13 measurable: a scientist's precision, a poet's efficiency, a teacher's clarity.

## Rate before you build on it

Judge from the record, the records it links to, the template's questions for its type, and the owner's own words.
Answer each question with one level and a one-sentence reason that quotes the phrase keeping the record from the next level.
Never write a bare number.

| Weight | How likely would the specification... |
|---|---|
| 0.5 | achieve the purpose of this metric with a scientist's precision: does it say all its owner means for this record, and nothing its owner did not mean? |
| 0.25 | solve this problem (intent lost in its specification) with a poet's efficiency: is every sentence specific to this intent, with none a reader could drop? |
| 0.25 | bring about this ideal (exact specification) with a teacher's clarity: would a reader who was not there act on this record and its links alone, as its owner would want? |

| Level | The record... | Then |
|---|---|---|
| 0 | contradicts what the question asks for, or lacks it | start again from the owner's words |
| 0.25 | has what the question asks for only in small part | supply most of it |
| 0.5 | has most of what the question asks for, and a part a reader needs is missing, invented or unclear | supply the missing part |
| 0.75 | has all of what the question asks for, no sentence could be dropped or would fit another intent, and only the wording could be tighter | build on it; tighten when next touched |
| 1 | has all of what the question asks for, and no word could be cut or made more exact | leave it alone |
| n/a | neither the owner's words nor the records it links to say what is meant for this record | ask the owner |

**Passes:** 0.75 on balance, no answer below 0.5, none n/a. Below that, rewrite and rate again.

## Cheap and honest

- Rate as you write. Rewrite first when you already see the fault.
- A writer is lenient with its own record: where much else rests on a record (a top intent, a shared metric or scale), a rater that did not write it rates it blind.
- A person's rating overrides an AI's, and their corrections are shown to the next rater.
- A metric for one record type or one project builds on this one: it adds questions, and its pass and floor are at least these.

With the Python tools: `esoi.specification_brief(cfg, record_id, owner_words=...)`, `esoi.rate_specification(cfg, record_id,
[(level, reason), ...])`, `esoi.specification_passes(cfg, record_id)`; in a metric of your own, `scale=specification-quality`.
The records behind this page: the solution `specification-writing` in the ESOI repository.
