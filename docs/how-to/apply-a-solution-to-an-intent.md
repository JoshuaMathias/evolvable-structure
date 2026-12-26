# Apply a solution to an intent

An intent that needs what a solution already does applies it instead of writing it again. When you expect another implementation to be best for your use, or judge success differently, [specialize it](../explanation/a-solution-inherits-from-the-one-it-specializes.md#when-to-specialize) and apply that. The intent keeps one row per use in `applied_solutions.csv`, beside its `solutions.csv`. The row says only what is the intent's own; the solution's name, purpose, approach, interface, problems and ideals are read from where the solution lives.

## One solution

`esoi apply SOLUTION --to INTENT` shows what the solution is for, its application question, and each parameter with what it decides, its default and the choices it lists. The question is asked once, when the solution is added to the intent, of the end user or the intent's owner. The solution's inputs are explained there and never asked: they come from whoever carries it out, each time.

```
$ esoi apply measure-daily-streak --to sleep-well
Measure days done in a row, for sleep-well
What it is for: Ensures a person can see how many days in a row they have done a daily practice.
Asked once, of whoever decides what sleep-well needs: What must happen for a day to count as done, and are there days that should not break the run?
The answer chooses (give a value with --set NAME=VALUE, say it in words with --answer, or both):
- done_definition: what makes a day count as done. Now: not answered yet
- rest_days: days that do not break the run, such as days the practice is not expected; optional, none by default. Now: none
Given at each use, by whoever carries it out, not now: days (each with whether the practice was done)

$ esoi apply measure-daily-streak --to sleep-well --set "done_definition=in bed by eleven" --by person --apply
```

- **Values are a complete answer.** `--set NAME=VALUE` for each parameter, `--answer "WORDS"`, or both. ESOI reads no words: whoever runs the command, usually an AI, turns them into values. A required parameter that no value was found for stays open, and only that one is asked for. When a person runs it alone, their words are the value.
- **How sure they are is optional**: add `--certainty` (Open, Guessing, "Between a few", Leaning or Decided) where their words show it.
- **What an AI gives is a draft** (`--by ai`): it goes on with the work, and the intent's owner can confirm or change it. A draft never replaces what a person said. The owner says once whether they want a line, whoever carries it out; what an AI or an automation settles about its own work after that stops nobody.
- **What the project states already is read from there**: the `parameters` of a metric that uses the solution, and the defaults of the function of a named implementation. It is shown with where it is stated, and neither asked nor written again.
- A solution without parameters asks nothing. One that specializes another inherits its question and parameters.
- **Who carries it out** can be said for this use (`operator` on the row, written `name (type)`), whatever the solution itself says.
- Without `--apply` nothing is written.

## The whole list of an intent

From what somebody said, `esoi answer` does all of this in one call, together with the name, the problem, the ideal, how to tell that it works and the ways to do it ([the flow](../explanation/how-a-solution-is-applied-from-start-to-finish.md#from-what-somebody-says-to-somebody-doing-it)). For a list of solutions alone: Several things they could do are options there: they choose one before anything is asked about it. A list drafted with `esoi apply` is shown as a whole instead.

This is how Brainstorm specifications (`brainstorm-specifications`) is carried out for solutions: what exists is applied, and only the rest is new. An intent's solutions are drafted at once, one line each in the owner's words. The line is the answer to the application question of the solution it applies, so the same solution can serve several lines.

1. `esoi apply --to INTENT "LINE" "LINE"` gives, for each line, the solutions that may do it already, with their questions and parameters. Add `--json` for a list to fill in.
2. Fill in, for each line, `solution` and `values`; or `new`, a solution written so that others can use it too. What is true only here is a value or an input, never part of a name.

   ```json
   [{"answer": "Sell what is left after five at half price",
     "new": {"name": "Lower a price near its end", "purpose": "Sell what would otherwise be lost.",
             "application_question": "What gets cheaper, from when, and how much?",
             "parameters": "goods (what gets cheaper), start (from when), reduction (how much)", "inputs": "left_over (what is left)"},
     "values": {"goods": "bread", "start": "five in the afternoon", "reduction": "half"}},
    {"solution": "lower-a-price-near-its-end", "values": {"goods": "cakes", "start": "the last hour"}}]
   ```

3. `esoi apply --to INTENT --drafts FILE --apply` writes the rows and the new solutions as a draft, each line marked `applied` or `new`.
4. `esoi next INTENT` shows the owner the list with its drafted values, to keep, cut, change or add to in one reply. Keeping a line keeps the values it was shown with. Then it asks for what is still open, and hands the first line to whoever carries it out.

A parameter that several lines leave open is asked once: when the solution that contains the intent has a parameter of that name, it is passed down from there.

## How it is shown

The one-liner of an applied solution is the first line or sentence of its answer, with the solution's name behind it: "Sleep enough on work nights (Keep a daily habit)". The rest of a longer answer is on the intent's page. With values and no words it is a sentence made when it is shown, and never stored: "Use cakes as the goods and the last hour as the start". It holds up to three values that differ from their defaults. With neither, it is the solution's own approach, and an open question is said to be open. Pages, `esoi next`, search and the tracker all follow this.

## The row

The author's template defines the fields of a use beneath the solution's connection to the intent it is applied to. They are fields of the use and not of the solution, and every one is optional. An intent may apply one solution more than once: one row each.

| Column | Field | Meaning |
|---|---|---|
| `applied_id`, `intent_id` | | The row's id and the applying intent |
| `kind` | | `solution` (one of the intent's solutions) or `measure` (carries one measuring solution's parameters for the solution in `serves_solution_id`) |
| `origin` | | `@<library>/<solution>` (the same grammar and chains as `adopts`), `@esoi/<solution>` (a solution of the installed package) or `@intent:<intent>/<solution>` |
| `version_policy` | | `latest`, or `pinned:<version>`. Empty means `latest`; use `pinned` for a solution another person shared outside a library |
| `reason` | Applied solution: Reason | Why this solution was chosen for this intent, instead of other solutions. Choosing with `esoi answer` writes it |
| `operator` | Applied solution: Operator | Who carries out this use, as `name (type)`, if it is somebody else than the solution's own `operator` |
| `implementation_id` | Applied solution: Implementation | Which implementation is used here. Empty: the current best |
| `application_answer` | Application: Answer | What they answered, in their words. Its first sentence is the one-liner of the use |
| `parameters` | Application: Arguments | JSON: the value of each parameter, `{"pace": "weekly", "abilities": {"from": "abilities"}}`; `{"from": name}` passes down a parameter of the solution that contains the intent. The column and the key in the data keep the name `parameters`, so that nothing that reads them breaks; screens say Arguments |
| `certainty` | Application: Certainty | How sure the person is, where they said it (a level of the named scale `certainty`; none for a draft the person has not seen) |
| `answer_reason` | Application: Reason | Why the answer is this one, instead of others. Not shown by itself; it informs later answers |
| `sources`, `by` | | Where each value came from (`stated`, `known`, `default`, `inferred`), and who gave the answer (`person` or `ai draft`) |
| `state` | | `option` for a line that could be done and was not chosen, so nobody is asked about it; empty otherwise. `esoi answer` writes it |
| `serves_problem_ids`, `serves_ideal_ids` | | Which of the intent's own problems and ideals this use serves |
| `knowledge_ids` | | Reserved |

A metric may name a `measure` row in its `measuring_solution_ids`.

## Check it

`esoi check` reports rule S70: the origin resolves, a pinned version exists, each binding names a real item of the origin's interface, a pass-down names a parameter of the containing solution, every required parameter has a value (a parameter whose description says optional or default is not required; one still open is to write, not a failure), `serves_*` ids exist in the intent, an answer exists only where the origin has an application question, a certainty is on the scale and never on a draft, and the row copies nothing the origin says. An origin that cannot be read is informed, not failed. It also advises when a solution asks an application question and has no parameters for the answer to choose.

The intent's page lists what it applies, and shows each in its code view as a call of its origin.

## From code, with plain dicts

```python
import esoi

lookup = esoi.apply_solution_lookups(my_library_lookup, esoi.esoi_solution_lookup)
applied = esoi.apply_solution(row, lookup, scope=esoi.ApplyIntentScope(problem_ids, ideal_ids, solution_ids), containing_parameters=["abilities"])
applied.ok, applied.problems, applied.read_through, applied.update_available
```

The same functions as `esoi apply`, on plain data and without files:

```python
one = esoi.apply_solution_to_intent("@lib/keep-a-daily-habit", "sleep-well", lookup)      # one.question, one.choices, one.open, one.inputs
one = esoi.apply_solution_to_intent("@lib/keep-a-daily-habit", "sleep-well", lookup, held=one.row, values={"habit": "walk"}, certainty="Decided")
one.row, one.line, one.waits_for, one.problems                                              # keep the row; waits_for is "keep", "answer" or ""

found = esoi.apply_solution_candidates(lines, {origin: solution_row})                       # for each line, what may do it already
drafted = esoi.apply_solution_set(items, "sleep-well", lookup)                              # drafted.applications, .new_solutions, .problems, .notes
```

A lookup is a function `lookup(origin, version) -> row or None` returning the origin solution's columns (it may raise `esoi.ApplyOriginError`). `esoi.SolutionDictLookup(libraries={...}, intents={...}, versions={...})` builds one from dicts, and `esoi.esoi_solution_lookup` answers `@esoi/<solution>` from the package. `esoi.apply_solution_code(list_of_applied)` returns the code view lines.

The interface of this solution is declared in `implementations/python/esoi/understanding/apply_solution/interface.py`, and its arm reads each applied row through to its origin with the code above.
