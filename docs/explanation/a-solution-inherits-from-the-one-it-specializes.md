# A solution inherits from the one it specializes

A narrower kind of a solution does the same job for less. *Evolve code in Python* is all of *Evolve code*, for Python. Most of what is true of the general one
is true of the narrower one, and writing it twice lets the two drift apart. So the narrower one names the general one in `specializes` and states only what
differs. This is also known as subclassing.

```csv
solution_id,name,specializes,approach
greet-a-person,Greet a person,,Say hello by name.
greet-a-guest,Greet a guest,greet-a-person,
```

*Greet a guest* has the approach "Say hello by name", its metric and its best implementation, until it states its own.

## Specialize or apply

Is it a narrower kind of the other solution, doing the same job for less? Then it specializes it. Does it, or its implementation, make use of the other solution
to do a different job? Then it applies it, and the implementation names it among its Dependencies (`uses_solution_ids`). Nothing is inherited that way.

## What is inherited

| | From the solution it specializes | Its own |
|---|---|---|
| Fields | every field it leaves empty: description, purpose, approach, parameters, inputs, outputs, knowledge, milestones, operator and the rest | its name, its id, its interface name and what it states |
| Metric | the whole metric, when it states none | the whole metric, when it states one |
| Current best implementation | the one selected for the general solution | the one it selects itself |
| Other connections | none | its problems, ideals, implementations and dependents |

Tags and settings add up instead: a caution written on the general solution, such as "never reuse an answer", stays when the narrower one has tags of its own.

A solution specializes one other. That one may specialize another in turn, and what neither states comes from further up. `@library/solution` names a solution of
[a library](adopting-solutions-from-a-library.md).

## When it has its own metric

A different metric is not a different implementation. The best implementation of the general solution stays the narrower one's best until it selects its own, or
the results of its own metric choose another. It is shown as inherited and as not yet measured by the solution's own metric. The general solution's results never
count as the narrower one's: they answer another question.

## Where you see it

Nothing inherited is written into the narrower solution's files, so a change to the general one reaches it at once. Pages, `esoi spec show ID --tier 2`,
`esoi select ID` and `esoi why ID` show it with where it comes from. To state something yourself, write it: `esoi specs set ID FIELD "TEXT"`. To go back to the
inherited one, empty the field.

An inherited milestone is offered by `esoi next` once, at the solution that states it.

## When it can't be followed

`esoi check --findings` names a solution that specializes one that isn't there, several, or, in a circle, itself, and says how to correct it (rule S53). Until
then it inherits nothing and works with what it states.
