# Specification quality: the root metric

Read when you write or change any specification (intent, problem, ideal, solution, implementation, metric).
It makes principle 13 measurable: a scientist's precision, a poet's efficiency, a teacher's clarity.

It is one application of the general writing quality metric (the `writing-quality` scale, for any writing, its owner and its readers):
a specification is writing whose owner is the intent owner and whose readers bring only the intent's fields and connections. The values, their
principles and the pass come from that foundation; the questions and each area's meaning of every value below are this application's own
(`metrics.md`, "Reusing a metric solution").

The principles in `SKILL.md` decide what to specify and where to stop: specify what serves the intent's purpose, and stop when
more would no longer help. That is a judgement, not a rule. Fields marked optional are optional for people; an AI usually fills
them, since its words are cheap. This metric then judges how well what you wrote says what the intent owner means.

## Rate before you build on it

Judge the specification you are rating from its own text, the specifications it connects to, the template's prompt for each of its fields (its line
in `SKILL.md`), the principles and the owner's own words. Answer each question with one level and a one-sentence reason. Below level 1, the reason quotes the words in
that specification that hold it at its level. Never write a bare number.

The intent owner's meaning is what the intent came from: a person's words or the parent intent. An AI acting as intent owner rates against
those, not against its own reading.

| Area | Weight | How likely would the specification... |
|---|---|---|
| **Precision** | 0.5 | achieve the purpose of this metric with a scientist's precision: does each field answer its template prompt with all the intent owner means, and nothing the intent owner did not mean? |
| **Efficiency** | 0.25 | solve this problem (intent lost in its specification) with a poet's efficiency: do the specification's words together carry as much meaning and connotations as possible to represent the intent, while avoiding unintended meaning and words that could obfuscate or waste the reader's attention from what matters most? |
| **Clarity** | 0.25 | bring about this ideal (exact specification) with a teacher's clarity: would a reader with no other context than the specification fields and connections of this intent, understand it as the intent owner would want? |

A value means the same in every area. The base says what each value represents; each area says how much of its quality is present, in the same terms at every level, with its own short phrase.

| Level | In short | In every area, the specification... | Then |
|---|---|---|---|
| 0 | **Absent** | lacks the quality the question asks for, or works against it | start again from the owner's words |
| 0.25 | **Slight** | has the quality only in small part | rework most of it |
| 0.5 | **Partial** | has the quality in most of the specification, and the rest falls short in a way likely to affect readers | mend what falls short |
| 0.75 | **Sound** | has the quality throughout, and what remains to improve is unlikely to affect readers | fix what the reasons name, then build on it |
| 1 | **Full** | has the quality throughout, and nothing remains to improve | leave it alone |
| n/a | **Unknown** | neither the owner's words nor the specifications it connects to say what is meant for this specification | write your best reading into the specification as an assumption, rate against that, and go on; the parent intent's owner or a person can override it |

**Precision**

| Level | In short | Meaning |
|---|---|---|
| 0 Absent | **Wrong** | hardly any of it says what the intent owner means |
| 0.25 Slight | **Mostly off** | little of it says what the intent owner means |
| 0.5 Partial | **Partly off** | most of it says what the intent owner means, and the rest adds, omits or changes something likely to affect readers |
| 0.75 Sound | **Loosely right** | all of it says what the intent owner means, loosely in places, in ways unlikely to affect readers |
| 1 Full | **Exact** | all of it says exactly what the intent owner means, nothing added and nothing missing |

**Efficiency**

| Level | In short | Meaning |
|---|---|---|
| 0 Absent | **Hollow** | its words together carry little of the intent |
| 0.25 Slight | **Thin** | its words together carry part of the intent, diluted by many that add nothing |
| 0.5 Partial | **Uneven** | its words together carry most of the intent, and some dilute or blur it |
| 0.75 Sound | **Dense** | its words together carry the whole intent, and a few still dilute it or imply what was not meant |
| 1 Full | **Distilled** | every word carries the best known representation to translate the intent owner's intuition to the intuition of readers (whose backgrounds match the intent's background field while being different in all other respects), without wasting the readers' attention |

**Clarity**

| Level | In short | Meaning |
|---|---|---|
| 0 Absent | **Opaque** | such a reader could not tell what is meant |
| 0.25 Slight | **Subject only** | such a reader would grasp the subject and little else |
| 0.5 Partial | **Must ask on some** | such a reader would understand most of it as the intent owner would want, and have to ask or guess about the rest |
| 0.75 Sound | **With effort** | such a reader would come to understand all of it as the intent owner would want, with effort in places |
| 1 Full | **Readily** | such a reader would understand what they came to understand at first read, as the intent owner would want |

**Passes:** Sound (0.75) or Full in all three areas, none Unknown: only all three together achieve pragmatic understanding. Below that, rewrite and rate again.

## Every rating names its scale

Every rating in ESOI names its scale, and the scale defines every value (principle 10). A level may be given as its phrase (`Sound`) or its
number (`0.75`), in any case, and what is stored is the number. A score computed from several answers is shown as its number with the level it
reaches (0.6875 reads as `0.5 Partial`), never rounded up. The scale for how sure a person is of an answer is in `application_questions.md`.

## Cheap and honest

- Rate as you write. Rewrite first when you already see the fault.
- A rating exists to improve the specification, not to be kept fresh. The reasons name what holds a specification down: fix that at once, whatever the level, and rate again only to check the fix. A stale rating never justifies leaving a known fault.
- A writer is lenient with its own specification, so a blind rater (one that did not write it) is what makes a rating objective. It may be costly: use one only when improving the specification is the current task, or the specification is worth it as a foundation for other work expected. Not every edit to a specification needs a blind rater.
- The metric's tiers, cheapest first. Self-rating: The writer rates the specification, with no blind rater. Review: A blind rater rates it, under the condition above. Trial: For the set of specifications being measured, a delegate intent owner is told to apply their understanding of them, and the intent owner (AI or human) rates how well it matches how they would apply the specifications. Confirmation: The human intent owner rates, with optional feedback, or confirms directly, in which case their words or the prompt they were given is used to translate the confirmation into the rating values; the human or a project-specific policy may also define a non-human delegate for confirmation.
- An intent as a whole is also measured, as all the specifications directly in the intent container. This is the most important measurement.
- A rating expires per specification, when the language of its fields is changed.
- You rate as the owner of the specification's own intent; that is assumed, so say which intent only when you rate from a parent intent's
  perspective. A person's rating overrides an AI's, then a parent intent's perspective overrides a child's (principle 10), then the
  newest counts. Corrections are shown to the next rater.
- An implementation's specification: rate it before building. After that, iterate on the implementation by its solution's own metric,
  and rewrite and re-rate the specification only when what it describes changes. This metric never chooses between implementations.
- A metric for one specification type or one project builds on this one: it adds questions, and its pass level is at least this one.

With the Python tools: `esoi.specification_brief(cfg, record_id, owner_words=...)`, `esoi.rate_specification(cfg, record_id,
[(level, reason), ...])`, `esoi.specification_passes(cfg, record_id)`; in a metric of your own, `scale=specification-quality`.
The specifications behind this page: the solution `specification-writing` in the ESOI repository.
