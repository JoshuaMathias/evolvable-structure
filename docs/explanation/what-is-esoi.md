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
| **Implementation** | One built way of doing it. With two or more there is a choice; with one, there is nothing to choose between yet. | A: one story per issue. B: three short tips. |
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

## Where ESOI stops

**Where ESOI stops.** In danger or in a crisis it is no help: call the emergency number, a helpline or someone you trust, now. Where health, safety, law or a lot of money is at stake, the person who answers for it decides, and not a number. Trying ways out on people needs their consent, and with patients, pupils or a study often an ethics review before you begin; comparing cases that are already over is safer. Leave out private names, also when you paste a list into an AI: "child A" is enough. ESOI doesn't tell you whether what you want is worth wanting. And what you hope for colours what you see, so look at a sign that you don't judge yourself, and look again once the new has worn off.

## What is shown so far, and what isn't

ESOI doesn't make a choice right. It keeps your alternatives, measures them on cases you chose and uses the one that did best, which with few cases is a good guess
and is marked as one. A poor metric picks a poor winner.

Whether people are better off with it is measured. These are all the finished studies, and none has shown an advantage yet:

| Study | Question, in short | Result, as of 24 December 2026 |
|---|---|---|
| [Open-ended progress](../../research/open-ended-progress/report.md) | Do AI agents that are told to keep using ESOI do better work over many sessions than with a good instructions file? | **ESOI's programs did better on 38% of the test cases, where 50% is equal** (interval 28% to 49%), and cost more. The claim is withdrawn for such work. |
| [The same instruction](../../research/carrying-an-instruction/report.md) | Given the same instruction from a person, does ESOI lead to work that is worth more later, to better choices of what to do next, and to less correcting? | **9 of 30 preferred the work with ESOI, 14 the work without it**, 7 were undecided. The claim is withdrawn for such work. [A page written to repair it](../how-to/work-for-somebody.md) isn't shown to help either. |
| [Advice on what to do next](../../implementations/python/evaluation/components/attention_where_it_matters/) | Does our [guide for helpers](../how-to/help-someone-see-what-to-do-next.md) make an AI's advice on somebody's life or work better? | **4 of 30 were likely to be helped with our guide, 9 of 30 without it**, with equal averages. The judges gave nearly all answers of both kinds the same level, so this could hardly have shown a small difference. |
| [AI skeptics](../../implementations/python/evaluation/components/would_they_use_it/) | Would people who doubt ESOI, each with a case of their own, use it and be better off than with their usual way? | **None of 30 AI skeptics would yet choose it over their usual way; 7 would try it on something small.** 11 were content with their usual way by the same bar, 19 said that ESOI isn't for them, and 4 that something has to change first. Four earlier rounds with 48 others ended the same way. |

- **The people and judges in them are AI of one family**, so they share blind spots. No person outside the author's own projects has been measured.
- **What the skeptics were asked is whether they would adopt ESOI.** We ask them for a second thing too: which flaws they find that we would mend had we thought of them ourselves. The last round still brought new ones, by an AI's judgement of what we would say. We don't expect everyone to want ESOI.
- **In code**, the cost is known: a call through a solution takes a few millionths of a second longer, and a program that does real work is about 1% slower.
