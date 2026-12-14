# ESOI in Quest

Quest is an application by the framework's author in which people and teams pursue what they intend: quests, goals,
habits and the AI that helps with them. It is the one adopter this documentation names, because it is where an intent
specification is read and corrected by people who never open a repository. This page says how the two fit. It holds no
Quest code, and the library holds none: everything particular to Quest sits in Quest.

## How a quest maps to an intent

| In Quest | In ESOI |
|---|---|
| A quest | One intent of its own, which holds the quest's whole specification |
| The quest's vision statement | The intent's Vision Statement |
| The quest's purpose | The Purpose of the solution that contains the quest's intent (the same field, not a copy) |
| Completion criteria | The quest's final milestones |
| A goal | Work toward a milestone, referring to it by its id (`<solution ID>#<milestone key>`) |
| A goal's updates and notes | Latest work and Latest artifacts of that milestone |
| A person's edit of a field | A correction: kept with what it replaced, and the field marked as written by a person |

A quest's specification page is the same page as any intent's: problems, ideals, solutions, implementations and metrics,
every field of the specification templates.

Some of what a quest holds informs the AI and is not specification: measurable outcomes, current state and
preferences. They are context, and are never written into a problem, an ideal or a solution as if someone had
specified them.

## Tasks stay in Quest

ESOI has milestones and no tasks. A milestone is a solution's priority in its owner's words; the work done toward it is
tracked wherever the work happens. In Quest that is goals and tasks, each naming the milestone it serves. What to work
on next comes from the structure ([milestones and tasks](../reference/milestones-and-tasks.md)): the next unmet
milestone of the containing solution, then the next among the intent's own solutions by target completion time.

## Editing in either place

An intent specification kept in a repository and the same specification in Quest are kept in step by
[remote sync](../reference/remote-sync.md) (`esoi remote status`, `pull`, `push`, `sync`). The library defines only the
contract an adapter fulfils; the adapter for Quest is part of Quest's own AI runner, which is where anything that knows
about Quest belongs.

- A field changed on one side reaches the other as that field alone.
- Where both sides changed the same field, both texts are kept and the conflict is reported.
- Who wrote each field, a person or an AI, travels with it, so a person's words stay marked as theirs on both sides
  and an AI does not reword them unless told to.
- Milestones travel as structured data with their keys, and the latest work on each as its own item.

So a person can correct a specification where they already are: on the page of a repository
([edit specifications on a page](../how-to/edit-records-on-a-page.md)) or in Quest. Either way the correction is one
that later writing learns from.

## What Quest adds that ESOI does not have

- The people: accounts, teams, who may see and change what.
- The work: goals, tasks, habits, deadlines, reminders.
- The AI that carries intents out day to day, which starts from the next milestone and ends by rewriting the latest
  work on it.

ESOI stays the specification and the rules for writing, measuring and selecting. It makes no AI calls of its own in
this arrangement: the intelligence sits in the layers that use it.
