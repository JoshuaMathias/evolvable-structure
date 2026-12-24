# What ESOI is

**ESOI, Evolvable Structure that Optimizes Intent, is a way to make sure what you intend actually happens, and keeps
getting better.** You write the intent down as five short kinds of specification, build more than one way to serve it, and let
a measurement pick the best.

## The five specifications, in one sentence each

| Specification | One sentence | Example: a weekly newsletter |
|---|---|---|
| **Problem** | What is in the way: a challenge, or how the ideal is not reached. | Readers stop opening it after a month. |
| **Ideal** | The future state you want, in one dimension. | Most readers open it every week. |
| **Solution** | How one or more problems can be addressed: what has to be done and what makes it good, and not which way it is carried out. | Give each issue a reason to be opened. |
| **Implementation** | One built way of doing it. A solution has two or more, so there is a choice. | A: one story per issue. B: three short tips. |
| **Metric** | How to measure the distance between an implementation and the ideal. | Share of readers who open 4 issues in a row. |

The **intent** is the container: a name and a vision statement. The five specifications live inside it.
Fuller definitions, each in the author's words: [intent types](intent-types.md).

## How they fit

![How an intent holds a problem, an ideal, a solution, its implementations and the metric that picks the best one](../assets/esoi-structure.svg)

A network of solutions that solve problems through alternative implementations that iterate towards ideals, measured by metrics.

[How the specifications connect](how-they-connect.md) has the exact links between them.

## The loop

1. **Say why.** Name the intent. Write the problem and the ideal that opposes it.
2. **Say what.** Write the solution: what it must do and how you will know it works.
3. **Build alternatives.** Each way of doing it is an implementation. A second one is what makes a choice possible.
4. **Measure.** Run every implementation on the same cases and record the result.
   See [choosing by metric](choosing-by-metric.md).
5. **Choose and review.** The best implementation by the metric runs. People review the problems, ideals, metrics and
   results, not every implementation.
6. **Grow by intents.** Add a sub-intent only when it brings insights the parent does not.
   See [when to create a sub-intent](when-to-create-a-sub-intent.md).
7. **Evolve.** When the intent changes, a better implementation appears, or the metric proves wrong, change the specification
   and run the loop again.

## Why it is called evolvable

The specifications, the measurements and the choice live in a **structure that stays relatively stable** while the
implementations, and even the intent, change. Which parts stay stable is a deliberate choice, made from the structure's
purpose and a prediction of what will be useful to change. The structure itself is a solution with its own specifications, so
it evolves with the intent.

## Where it applies

Anything with an intent and more than one way to serve it: code, a data pipeline, a course, a coaching program, a team
process, a document, an AI agent's own behaviour. See [beyond code](beyond-code.md) and
[ESOI for AI](esoi-for-ai.md).

## A small start

One intent, one problem, one ideal, one solution with two implementations, one metric with a handful of cases.
[Apply ESOI by hand](../how-to/apply-by-hand.md) starts with seven lines, about ten minutes, and needs no tools.

## Good to know

- **Intent starts in a person's consciousness.** Some of its context is lost when written down, so the specifications are a
  limited translation. Automation can create intents of its own, but a conscious intent takes priority.
- **The aim is progress over time**, judged by the farthest future you can reasonably plan for. Fast progress now can be
  right for that future, but is not assumed to be.
- **The author's definitions, templates and principles are the authority**: [from the skill](from-the-skill.md). This page only
  orients you.
- **One word, one meaning**: every term is defined once in the [glossary](glossary.md), with the software word beside it.

## What is shown so far, and what isn't

ESOI doesn't make a choice right. It keeps your alternatives, measures them on cases you chose and uses the one that did best, which with few cases is a good guess
and is marked as one. A poor metric picks a poor winner.

Whether people are better off with it is measured, and the results so far are kept with their limits
([the metrics](../../implementations/python/esoi/optimization/keep_metric_record/SPECS.md)):

- **As advice on what to do next in someone's life or work, no advantage is shown.** Thirty AI judges, each playing one person, rated an AI that followed our
  [guide](../how-to/help-someone-see-what-to-do-next.md) and the same AI without it. Four of thirty were likely to be helped with the guide and nine without; the averages were the same.
- **Skeptics mostly wouldn't use it yet.** AI reviewers, each playing a person with a case of their own and a way they are used to, try a copy of this repository and decide. On 24 December 2026 we asked thirty of them about one version, once. The bar, set before, was 27 of 30 likely to use it and be better off. **None of the thirty reached it, against eleven for their
  usual way.** Seven would try it on something small, nineteen said it isn't for them, and four said something has to change first. Most of them found it honest and easy to leave (0.84 and 0.93 of 1) and saw too little that it does for them that their usual way doesn't (0.31). Four earlier rounds with 48 others, held to find faults, ended the same way. [Every review](../../implementations/python/evaluation/components/would_they_use_it/reviews.json).
- **No person outside the author's own projects has been measured.** The judges are AI of one family, so they share blind spots.
- **In code**, the cost is known: a call through a solution takes a few millionths of a second longer, and a program that does real work is about 1% slower.
