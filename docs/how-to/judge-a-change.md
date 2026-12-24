# Tell whoever makes a change what it will be judged by

A rule that is written down and never reaches the person writing is broken again. Find what applies to a change from its files, hand that over first, and judge the work by the same finding. No model is needed
to find it.

```python
from esoi import change_quality
chosen = change_quality.select(root, ["src/page.py"])     # by the lines written since the last commit
print(chosen.brief())                                      # whose solution, the rules, the measures
```

## What is found, and where a project states it

| Question | Answered by | Stated in |
|---|---|---|
| Whose solution is changed? | the closest record that names the file | an implementation's `artifacts`; else the specifications beside the code; else a component's `path`, when it serves at most five solutions |
| Which rules apply? | the standards whose `Paths` and `When` match | the headers of the files in the standards folder (`docs/standards/` or `esoi/standards/`) |
| Which of many rules? | a routing table in a standard | its columns `Solution id` and `Applies when` |
| What judges it? | the tags of those standards | the `measuring_solution_ids` column of `tags.csv` |

A file that only a wide component covers has no owner, and the brief says so.

## Route many rules from one standard

When a subject has many rules, each a solution of its own, give its standard a table. The rule shown is the solution's approach:

```
| Concern | Solution id | Applies when |
|---|---|---|
| Words | `plain-words` | always |
| Buttons | `one-main-action` | `Button`, `onPress` |
```

`Applies when` is `always`, or code words, one of which the lines being written contain. It reads the lines and not the file: a long file holds nearly every word, so routing by the file returns nearly every
rule. Count the rules a usual change gets, and mend the words of a rule that comes up where it does not belong.

## Judge by the same finding

`change_quality.together(chosen, readings, made)` makes one result. Every measure called for has to be made and to pass, and one that was not made is owed. A rule only a model can judge is advice, until you
have shown the model to be right about it: ask it about work you know to be sound, and let a rule stop work only when it calls at most one in twenty of them broken. Rules that code can check belong in a
`Check` line, where they stop a commit and cost nothing.

The same holds for a measure. Name one in `measuring_solution_ids` once it is right about your work. A measure that does well on briefs written with care may refuse nearly everything on briefs that code fills.
