# Write code that can keep improving

These are the practices for code in a project that applies ESOI. Each lets a part be replaced or improved without effort or risk for what depends on it.

## The practices

1. **Write functions.** A function takes what it needs and returns its result. Use a class only for what has to stay open between calls, such as a connection.
2. **Pass typed objects.** Several values that belong together are a frozen dataclass with named, typed fields, not a dictionary. The solution that makes the object owns its fields. Change
   one with `dataclasses.replace`, which makes a new object and shares the parts that stay. Inside a function, build a long result in an ordinary list and freeze it at the end.
3. **Say what each part is for in one line.** The first sentence of the docstring of a function or class is its specification. Do not copy a specification into comments
   ([Specify small parts in one line](../explanation/specify-small-parts-in-one-line.md)).
4. **Make a part a solution when alternatives exist or are likely.** Mark its interface `@solution("id")` and each alternative `@implementation("id", "name")`. Everything else calls the
   interface and never imports an implementation. A part with one likely implementation stays a function.
5. **Call something that can vary like anything else.** A solution may ask a model, read a file or use the time, and others may call it without knowing. An answer is
   reused only when everything its code reaches is known to give the same each time, so what can vary is worked out again. Pass a value in when the caller should choose it, such as the day to plan for.
6. **Let one function show the order of the work.** The flow is a function that calls the solutions in turn, so what is read is what runs. Do not keep a second description of the order beside it.

```python
from dataclasses import dataclass
from esoi import implementation, solution


@dataclass(frozen=True)
class Week:
    """The goals of one week, in the order they are done."""
    goals: tuple[str, ...]


@solution("order-goals")
def order_goals(goals: list[str]) -> list[str]:
    """Put goals in the order they should be done."""


@implementation("order-goals", "by-name")
def by_name(goals: list[str]) -> list[str]:
    """Order goals by name."""
    return sorted(goals)


def plan_week(goals: list[str]) -> Week:
    """Plan a week from its goals."""
    return Week(tuple(order_goals(goals)))
```

## When what is asked changes

Whoever relies on the program relies on what it did yesterday. So a change has two halves: what is new, and what must stay as it was. These steps keep both, and each is short.

1. **Know what was promised.** Every rule the program was asked for is a case: an input and what comes out, run through the same entry its users have. Before you change anything, run the cases there are, and add one for each earlier rule that has none, above all where the change comes near it.
2. **Read the new request as a list of rules.** Go through it sentence by sentence and write each as a case before the code: the examples as given, character for character, then the empty input, the limit itself and one beyond it, the order of results, what an error says and which one comes first when
   two apply. What isn't said and can be read two ways: take the reading that changes least of what exists, and write down that you did.
3. **Find the one place that decides it.** If there are several, bring them together first. If the function already decides several things, split it by decision first. In both, change no behaviour and run the cases, so that the restructuring and the change are never mixed.
4. **Add beside, not into.** A new kind of thing is a new function and one more entry where the kinds are listed, not one more `if` in the middle. A function that needs more than about ten branches is several functions.
5. **Translate old forms at the edge.** An old file, option or request is turned into today's form where it comes in. Everything behind that knows one form.
6. **Run all cases, the oldest too,** then read the request once more against what the program really prints. Take out what nothing uses any more.

## How much of ESOI a program needs

| The program | What is enough |
|---|---|
| Small, one way to do each thing | The steps above, a docstring line for each part, and the cases in a test file. No `esoi/` folder, and no import of `esoi`. |
| Somewhere two ways compete, and which is better can be measured | That part is a solution with its implementations, a metric and recorded results. The rest stays as it is. |
| Several people or programs depend on its parts | Specifications for the parts they depend on, so that they can see what will stay. |

What the *caller* chooses by name on each request (a format, a policy, a sort order) isn't a competition between implementations: it is one function for each choice, and a table from name to function. What is there because *you* don't yet know which way is best is a solution.

## Settings nobody has to know

A setting such as whether an answer may be reused is worked out for each solution. Its own declaration decides, if it has one. Otherwise caution comes from any of these: a solution it
specializes, an approach its implementation applies, a tag (`settings` in `standards/tags.csv`), or what its code does. `esoi select ID` shows what was set and why, and where the code that runs is. When a call fails, the error names the
solution, the implementation that ran and its file.

An answer is kept only when all its code reaches is known: code and plain values of its own package, other solutions, and the parts of Python that give the same each time. It comes back as it was:
a tuple as a tuple, a date as a date. It is replaced when the input, that code or one of those values is different. Everything else is worked out again each time: a file, the clock, another package, printing, an open connection, a table of functions, a name that
is picked while running, a function that picks its handler by type (`singledispatch`), and code that changes the input it was given. What is logged isn't logged again when an answer is reused, since
nothing ran. When you know that such a thing never changes the answer, declare `keep="always"`.

In a flow, a person's answer belongs to the question, its choices and what was shown with it. While the flow is under way, the same question about the same thing isn't asked again; about
another thing it is. Once the flow is done its approvals end, so the next run asks again before it pays or sends anything. When nothing is
shown, the answer belongs to the flow's own code, the inputs of the run and all it had learned by then, and the question is refused if any of that can't be compared, such as an open connection. So show what is decided about
(`ask_person("Delete this folder?", show=folder)`), and an approval can't reach further than what the person saw.

## Where not to use them

A direct call of a solution costs a few microseconds. That is nothing beside work that takes a millisecond, and too much inside a loop that does millions of tiny steps: make the whole loop the
solution. A call by id through `run` costs more, about half a millisecond and more when there is much code beneath it, because it checks that a kept answer still holds. Use it at the edge of the program and call the
function itself inside. An interface that no second implementation will ever compete for only adds a step for the reader.
