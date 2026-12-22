# Problems from context: gather what happened before deciding what the problems are

Read when you define, review or rank the problems of an intent. `SKILL.md` holds the field: a problem's **Context** is "What real world
signals suggest that the problem is present, and when?" This file is the way to gather those signals and use them for the whole set.

## Why the set, and not each problem

A set of problems written from memory holds what the writer already believed. Context added afterwards, one problem at a time, only
decorates it: a sentence can be found to support almost anything. So the order is signals first, then problems. A signal that no
problem explains is the most useful one there is, because it shows a problem that is missing.

An example from the author's own work: the first problems of an AI assistant were general statements about its design. They were then
rewritten from what had happened: conversations that went wrong, what team members had reported and on which day, the owner's own
corrections, and tasks that failed. Sorting those signals gave twelve problems in the words of what people met, such as "a request can
end with nothing changed, or with the change reported done when nothing was stored." At that time the signals had no field of their own
and were kept inside Significance. They now belong in Context, and Significance says what the signals add up to.

## The steps

1. **List the places where the problem would show itself**, before looking: what people said, what they corrected or asked twice, what
   failed, what they do by hand, what was measured, what the intent's background says. Name a place you could not read, so the gap is known.
2. **Collect signals, not opinions about signals.** One item per occasion, with when it occurred, where it was seen and what was seen, in
   the words of whoever saw it where possible. Collect before grouping, and keep the ones that fit nothing.
3. **Group by what would have to be true for all of them to happen.** That statement is the problem. Two groups with one cause are one
   problem; one group with two causes is two.
4. **Account for every signal.** Each is in the context of a problem, or set aside with a reason (a single accident, already solved,
   outside this intent). What is left over is a missing problem or an open question.
5. **Weigh the problems against each other.** How many separate occasions, from how many separate sources, how recent. This informs
   Significance and the order; it does not decide them. One signal can outweigh thirty when the harm is large.
6. **Look again when something changes.** When the newest signal is old, ask whether the problem was solved, or only stopped being
   reported. When a solution ships, signals dated after it are the evidence of whether it worked.

## Writing an item

`2026-03-14 (support call): Asked for the change twice and was told both times it was done.`

- When, then the source in parentheses, then a colon and what was seen. A month or a year is enough when the day is unknown. One item per line.
- A reference to the intent's background has `background` as its source and quotes it exactly: `(background): "I plan only on Sundays"`.
- Say what happened, not what it means. "Asked three times" is a signal; "users are frustrated" is an interpretation.
- Several reports of one occasion are one signal.

## Leave it empty when there is nothing

Context is optional. A problem foreseen and not yet seen is a good problem: leave its context empty and it reads as assumed, which is
true. Never write an item to fill the field, never infer a date, and never turn a general belief into an event. An invented signal is
worse than none, since it is believed.

## Whose signals they are

A signal often comes from something a person wrote for themselves or said in confidence. It stays with that person until they choose
to put it in a specification others can read, and they see the exact words first. Take the least that shows the problem. In anything
public, describe the source by its kind and not by name.

## With the Python tools

`esoi problem-context` reads the context of every problem and shows, per intent, which problems rest on signals and which are assumed,
the order the signals support, and what has had no new signal for long. `--signals FILE` (a CSV with `when`, `source`, `text`, and
`problem_ids` or `set_aside`) adds the signals no problem explains yet. It calls no model. The solution behind it is Ground problems in
context, in the ESOI repository.
