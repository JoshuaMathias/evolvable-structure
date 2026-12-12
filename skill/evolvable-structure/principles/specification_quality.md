# Specification quality: the root metric

Read when you write or change any specification (intent, problem, ideal, solution, implementation, metric).
It makes principle 13 measurable: a scientist's precision, a poet's efficiency, a teacher's clarity.

The principles in `SKILL.md` decide what to specify and where to stop: specify what serves the intent's purpose, and stop when
more would no longer help. That is a judgement, not a rule. Fields marked optional are optional for people; an AI usually fills
them, since its words are cheap. This metric then judges how well what you wrote says what its owner means.

## Rate before you build on it

Judge the specification you are rating from its own text, the records it links to, the template's questions for its type, the
principles and the owner's own words. Answer each question with one level and a one-sentence reason. Below level 1, the reason quotes the words in
that specification that hold it at its level. Never write a bare number.

| Quality | Weight | How likely would the specification... |
|---|---|---|
| **Precision** | 0.5 | achieve the purpose of this metric with a scientist's precision: does each field answer its template question with all its owner means, and nothing its owner did not mean? |
| **Efficiency** | 0.25 | solve this problem (intent lost in its specification) with a poet's efficiency: is every sentence specific to this intent, with none a reader could drop? |
| **Clarity** | 0.25 | bring about this ideal (exact specification) with a teacher's clarity: would a reader who was not there act on this record and its links alone, as its owner would want? |

| Level | In a word | The specification... | Then |
|---|---|---|---|
| 0 | **Absent** | contradicts what the question asks for, or lacks it | start again from the owner's words |
| 0.25 | **Slight** | has what the question asks for only in small part | supply most of it |
| 0.5 | **Mostly** | has most of what the question asks for, and a part of it falls short | mend that part |
| 0.75 | **Complete** | has all of what the question asks for, and only the wording could be tighter | build on it; tighten when next touched |
| 1 | **Exact** | has all of what the question asks for, and no wording could be tighter or more exact | leave it alone |
| n/a | **Unknown** | neither the owner's words nor the records it links to say what is meant for this record | write your best reading into the record as an assumption, rate against that, and go on; the owner corrects it later |

**Passes:** every answer at least 0.75, none n/a: only all three together achieve pragmatic understanding. Below that, rewrite and rate again.

## Cheap and honest

- Rate as you write. Rewrite first when you already see the fault.
- A writer is lenient with its own record: where much else rests on a record (a top intent, a shared metric or scale), a rater that did not write it rates it blind.
- A person's rating overrides an AI's, and their corrections are shown to the next rater.
- An implementation's record: rate it before building. After that, iterate on the implementation by its solution's own metric,
  and rewrite and re-rate the record only when what it describes changes. This metric never chooses between implementations.
- A metric for one record type or one project builds on this one: it adds questions, and its pass level is at least this one.

With the Python tools: `esoi.specification_brief(cfg, record_id, owner_words=...)`, `esoi.rate_specification(cfg, record_id,
[(level, reason), ...])`, `esoi.specification_passes(cfg, record_id)`; in a metric of your own, `scale=specification-quality`.
The records behind this page: the solution `specification-writing` in the ESOI repository.
