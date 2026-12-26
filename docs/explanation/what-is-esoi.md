# What ESOI is

**ESOI, Evolvable Structure that Optimizes Intent, is a way to make sure what you intend actually happens, and keeps
getting better.** You write the intent down as five short kinds of specification, build more than one way to serve it, and let
a measurement pick the best.

## The five specifications, in one sentence each

| Specification | One sentence | Example: a weekly newsletter |
|---|---|---|
| **Problem** | What is in the way of the intent, for someone. | Readers stop opening it after a month. |
| **Ideal** | What it is like when the intent is reached, seen from one side. | Most readers open it every week. |
| **Solution** | How one or more problems can be addressed: what has to be done and what makes it good, and not which way it is carried out. | Give each issue a reason to be opened. |
| **Implementation** | One way of carrying it out, built already or still an idea. With two or more there is a choice; with one, there is nothing to choose between yet. | A: one story per issue. B: three short tips. |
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

What it adds by itself is structure: what you decided, why, and what else could be done stay findable, so quality can build up over time. How much that is worth in one situation is measured, and other research can inform it too. These are all the finished studies:

| Study | Question, in short | Result, as of 25 December 2026 |
|---|---|---|
| [Open-ended progress](../../research/open-ended-progress/report.md) | Do AI agents that are told to keep using ESOI do better work over many sessions than with a good instructions file? | **ESOI's programs did better on 38% of the test cases, where 50% is equal** (interval 28% to 49%), and cost more. The claim is withdrawn for such work. |
| [The same instruction](../../research/carrying-an-instruction/report.md) | Given the same instruction from a person, does ESOI lead to work that is worth more later, to better choices of what to do next, and to less correcting? | **9 of 30 preferred the work with ESOI, 14 the work without it**, 7 were undecided. The claim is withdrawn for such work. [A page written to repair it](../how-to/work-for-somebody.md) isn't shown to help either. |
| [Advice on what to do next](../../implementations/python/evaluation/components/attention_where_it_matters/) | Does our [guide for helpers](../how-to/help-someone-see-what-to-do-next.md) make an AI's advice on somebody's life or work better? | **4 of 30 were likely to be helped with our guide, 9 of 30 without it**, with equal averages. The judges gave nearly all answers of both kinds the same level, so this could hardly have shown a small difference. |
| [AI skeptics](../../implementations/python/evaluation/components/would_they_use_it/) | When people try ESOI for a task of their own, do they meet a flaw that clearly makes it look careless or unreliable, and would they use it? | **ESOI held with 1 of 3, then 0 of 3 and 1 of 3 others: it missed the first gate three times.** They found 15, 17 and 16 things to change. The second number decides nothing: None of 30 AI skeptics would yet choose it over their usual way: 7 would try it on something small, 19 said that it isn't for them, and 4 that something has to change first. By the same bar, 11 of the 30 were content with their usual way. Four earlier rounds with 48 others ended alike. |

- **The people and judges in them are AI of one family**, so they share blind spots. No person outside the author's own projects has been measured.
- **What decides is whether ESOI fails with people who try it**, and not whether they would adopt it: we don't expect everyone to want it. Three people have to pass, then 8 of 10, 24 of 30 and 90 of 100, and after a miss everything found is fixed before new people are asked. [The rule and how a round is run](../../implementations/python/evaluation/components/would_they_use_it/how_to_run_a_round.md).
- **Most numbers that ESOI prints were recalculated by somebody new**, who found faults that are mended. Not yet checked independently, and said so where they are printed: a stage that a person judges or that asks for other results
  (`by=human`, `requires`), scores and comparisons over several repositories, and how far people's ratings agree with an AI's.
- **In code**, the cost is known: a call through a solution takes a few millionths of a second longer, and a program that does real work is about 1% slower.
