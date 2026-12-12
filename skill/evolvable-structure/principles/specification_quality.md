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

Its owner's meaning is what the intent came from: a person's words or the parent intent. An AI acting as intent owner rates against
those, not against its own reading.

| Area | Weight | How likely would the specification... |
|---|---|---|
| **Precision** | 0.5 | achieve the purpose of this metric with a scientist's precision: does each field answer its template question with all its owner means, and nothing its owner did not mean? |
| **Efficiency** | 0.25 | solve this problem (intent lost in its specification) with a poet's efficiency: does every word carry meaning, so that no fewer words could say the same? |
| **Clarity** | 0.25 | bring about this ideal (exact specification) with a teacher's clarity: would a reader who was not there act on this record and its links alone, as its owner would want? |

A value means the same in every area. The base says what each value represents; each area says how much of its quality is present, in the same terms at every level, with its own short phrase.

| Level | In short | In every area, the specification... | Then |
|---|---|---|---|
| 0 | **Absent** | lacks the quality the question asks for, or works against it | start again from the owner's words |
| 0.25 | **Slight** | has the quality only in small part | rework most of it |
| 0.5 | **Partial** | has the quality in most of the record, and the rest falls short in a way likely to affect readers | mend what falls short |
| 0.75 | **Sound** | has the quality throughout, and what remains to improve is unlikely to affect readers | build on it; refine when next touched |
| 1 | **Full** | has the quality throughout, and nothing remains to improve | leave it alone |
| n/a | **Unknown** | neither the owner's words nor the records it links to say what is meant for this record | write your best reading into the record as an assumption, rate against that, and go on; the parent intent's owner or a person can override it |

| Level | Precision | Efficiency | Clarity |
|---|---|---|---|
| 0 Absent | **Wrong:** hardly any of it says what its owner means | **Hollow:** few of its words carry meaning of this intent | **Opaque:** a reader who was not there could not tell what is meant |
| 0.25 Slight | **Mostly off:** little of it says what its owner means | **Thin:** about half of its words carry meaning | **Must ask first:** such a reader would grasp the subject and have to ask before acting |
| 0.5 Partial | **Partly off:** most of it says what its owner means, and the rest adds, omits or changes something likely to affect readers | **Uneven:** most of its words carry meaning | **Must ask on some:** such a reader could act on most of it and would have to ask or guess about the rest |
| 0.75 Sound | **Loosely right:** all of it says what its owner means, loosely in places, in ways unlikely to affect readers | **Dense:** nearly every word carries meaning | **Second read:** such a reader could act on all of it, and a term or sentence takes a second read |
| 1 Full | **Exact:** all of it says exactly what its owner means, nothing added and nothing missing | **Distilled:** every word carries meaning, and no fewer words could say the same | **First read:** such a reader understands it at first read and acts as its owner would want |

**Passes:** Sound (0.75) or Full in all three areas, none Unknown: only all three together achieve pragmatic understanding. Below that, rewrite and rate again.

## Cheap and honest

- Rate as you write. Rewrite first when you already see the fault.
- A writer is lenient with its own record: where much else rests on a record (a top intent, a shared metric or scale), a rater that did not write it rates it blind.
- A person's rating overrides an AI's, and a parent intent's owner can override a child's ratings and specifications (principle 10).
  Their corrections are shown to the next rater.
- An implementation's record: rate it before building. After that, iterate on the implementation by its solution's own metric,
  and rewrite and re-rate the record only when what it describes changes. This metric never chooses between implementations.
- A metric for one record type or one project builds on this one: it adds questions, and its pass level is at least this one.

With the Python tools: `esoi.specification_brief(cfg, record_id, owner_words=...)`, `esoi.rate_specification(cfg, record_id,
[(level, reason), ...])`, `esoi.specification_passes(cfg, record_id)`; in a metric of your own, `scale=specification-quality`.
The records behind this page: the solution `specification-writing` in the ESOI repository.
