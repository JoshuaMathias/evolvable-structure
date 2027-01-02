# Apply ESOI with the Python tools

The `esoi` package checks the structure you wrote, runs and records measurements, ranks the alternatives, and builds a review
sheet. It is for projects with code: a plan without code needs only [paper, an AI and an alarm](apply-by-hand.md).

## Two flows: what to do next, and writing specifications

Applying ESOI in general means asking what to do next on any intent and doing what the answer says. `esoi next [solution | intent | milestone id]` is that command line. Today it says the one thing that comes first: a day to look again that has come, a question still open, or else the next milestone and the next measurement toward it. `--all` always lists the milestone too (see [Milestones and tasks](../reference/milestones-and-tasks.md)); the design is that it returns the next solution to apply, with its application question (which asks for the parameters, when you are building a structure), each input with a prompt of its own for how to answer it, the context from the specifications connected to that solution in the intent, and an ordered list of candidates when the question is whether to use an existing solution. A parameter is set once, when a solution is put into a structure; an input is supplied each time the system uses it.

Writing specifications is one use of that interface, not the whole of it: the Specify loop (brainstorm one-liners, write the full specifications, the owner's feedback at the end of each iteration) is reached when the next step is to specify. Learning ESOI happens only when you lack what the moment needs; you do not read the whole skill at every turn. Learning it comes after you see value, not before.

Outputs a solution computes are kept under an exact key (solution, implementation version, inputs, parameters); a person's own words are interpreted once into a structured specification so that different phrasings share the later caches. For the flow of solutions and what is built, see [How a solution is applied, from start to finish](../explanation/how-a-solution-is-applied-from-start-to-finish.md); for each step's code and the proposals, see [the detail for AI and for checking](../reference/how-a-solution-is-applied-ai-detail.md).

## Install

```bash
pip install esoi
```

To pin a version, `esoi==VERSION`. Python 3.11 or later; no dependencies in the core. For Google Sheets sync:
`esoi[sheets]`.

The tools check the specifications against [the repository standard](../reference/templates/repository-standard.md). An AI agent that applies
them follows [ESOI applied to AI behaviour](../explanation/esoi-for-ai.md); a piece of work records its metric before and after as in
[keep a metric's value before and after](measure-before-and-after.md); a program built on a library is kept in step as in
[keep a consumer current with an AI agent](keep-a-consumer-current-with-an-ai-agent.md).

## The graceful path: declare, call, measure, promote

State each fact once, where the code is ([the full page](../explanation/graceful-selection.md)):

```python
from esoi import implementation, solution

@solution("greet-a-person")                  # declare the interface once
def greet(name: str) -> str: ...

@implementation("greet-a-person", "plain")   # and each alternative beside its code
def plain(name: str) -> str:
    return f"Hello, {name}!"

# A way whose answers you typed in says so: its docstring begins with "GUESS:", and its result is shown as a guess.

greet("Ada")                                 # call: runs the project default from the specifications
greet("Ada", using="plain")                  # this call only; a block: `with override("greet-a-person", "plain"):`
```

```bash
esoi specs sync                            # the specifications follow the declaration (you write only the text it leaves empty)
esoi run greet_a_person --impl plain --record    # measure it beside the others; no wrapper file needed
esoi select --promote                        # switch to the winner when its own metric says so (or print the proposal)
```

The selection table (below) is the advanced layer underneath. `esoi new solution <id> "WHAT IT IS FOR"` starts a solution as one line, and without the sentence it writes the whole skeleton.

## A new repository

`esoi init` starts your project with only what is needed: `esoi.toml` and the folder `esoi/`, whether or not it is software. It never overwrites a file that is there.

```bash
esoi init
esoi next                                  # one question at a time, starting with what is on your mind
```

Type each answer where it asks. Everything is saved: "skip" passes over a question until tomorrow, an empty line does too and stops.

When the project has Python code, name its package at the top of `esoi.toml`, so esoi reads what the code declares. `esoi check` and `esoi next` say so once they find a declaration:

```toml
package = "shop"
package_dir = "src/shop"                   # only when the folder isn't at the root
```

```bash
esoi specs sync                            # records the solutions and implementations the code declares
esoi new solution ship-an-order --apply    # or starts one: its specifications, code and first case
esoi new metric price-an-order "Share of orders priced right" --apply   # the cases of a solution that has none
```

To see all of it working first, write the example into a folder of its own:

```bash
esoi init --example esoi-example && cd esoi-example
git init && git add . && git commit -m "esoi example"
esoi run greet_a_person --impl plain --record
esoi check                                 # names what only you can write; with --strict it fails until that is written
esoi leaderboard
```

The example is a top intent (a folder with an `intent.csv`) holding a single top solution, `project-purpose`, and the solutions it builds on: the evolvable structure the project applies (`project-structure`) and a stand-in for your own work (`greet-a-person`). The check names, until you fill them, the top intent's name and vision statement (why your project exists, in your words) and the top solution (what it is for). To make it your own project, rename its parts and replace its text.

## An existing repository

**To choose between two functions you have**, no setup is needed. With your examples in a CSV file, one per line, and the right answer in a column of it:

```bash
esoi compare wards.py:by_rules wards.py:by_closest --cases labelled.csv --expected ward
```

It shows how many each gets right, wrong and empty, every example where they differ, and how sure the difference is. Your folder stays as it is.

- **When an answer costs money**, such as one of a language model: each function is called once for each example, every time you run the command. So let your own code write the answers into the table, a column for each way, and compare the columns: `esoi compare prompt_a prompt_b --cases notes.csv --expected must_say`. That calls nothing, as often as you run it.
- **What goes in** is the column called as the function's parameter, or the only other column. `--input town,date` names the columns, in the order the function takes them.
- **When an answer is right**: a text when it is the same letter by letter, without the spaces around it; a number by its value, so 1 is 1.0; Python's `True` beside `TRUE`, `True` or `true`. None is an empty answer. An answer that is only written otherwise, such as `neph` for `NEPH` or 7 for 007, is counted as wrong and pointed out.
- **When nothing can be said**, that comes first: no function gives an expected answer, or one never writes its answers as the column does. An error is counted as an error, with the first one shown.
- **The file** can have commas, semicolons or tabs between its cells. A line with only empty cells is left out, and you are told.
- **Lines that are the same** are all counted. Where counting each once would say something else, you get both counts and no winner. For separate cases that look alike, give each line its own value in a column called `id`; where one example was copied, take the copies out. `--keep` needs this settled first.
- **Lines that are alike**, such as two messages of one customer: `--together customer` names the column that says so, and each customer counts once for how sure the result is ([more](#when-a-case-is-more-than-right-or-wrong)).
- **Two versions of a file** can be compared: `old/wards.py:by_rules new/wards.py:by_rules`. Each file is loaded with what lies beside it.
- **An empty cell in the answer column** means that no answer is right, so a function that gives none is right there. If it means that nobody knows, add `--skip-empty`, and those lines are left out.
- **An empty answer** counts as a wrong one. If it is better than a wrong one, say how much: with `--empty 0.7`, a right answer is worth 1, an empty one 0.7 and a wrong one 0, and the average of these decides.
- **When an answer has several parts**, such as an address: `--expected street,number,postcode`. The function gives back a dict or an object with these names, or a tuple in this order. It is right when every part is, and you also see how often each part was.
- **When a function gives back a list**, as a search does: `--among-first 3` counts it right when the right answer is among the first three.
- **When one kind of mistake is far worse**, such as a fault that is missed: `--never-miss True` says that no example whose right answer is `True` may be missed. A function that misses one may not be adopted, however many others it gets right. Once the comparison is kept, that holds for every new line too.
- **When one thing is taken for another, and that costs more than other mistakes**: `--worse silence=speech:10` counts a silence that is called speech as ten usual mistakes. Name several with commas between them. Each answer then has a score between 0 and 1, and the scores decide.
- **An example that must be right**, whatever the rest: write `yes` in a column called `gate`. Once the comparison is kept, `esoi run --stale --all` ends with 1 when the function in use fails it, so [a nightly job stops](../reference/exit-codes.md).
- **To keep it**, add `--keep "ward from text"`. That starts a project if there is none, and writes a `score.py` with one line for the examples and one for each function. After you add an example, `esoi run --stale` runs all of them again and `esoi leaderboard` says which is ahead. Keeping it calls each function once for each example, and not a second time for the record. One that reached another machine while it answered is listed under `paid_arms` in `esoi.toml`, since it may cost money: `esoi run --stale` then leaves it out until you name it (`--include COMPONENT/NAME`), and asks only what is new. Your code calls the functions as before, or the one in use, whichever it is then: `esoi.resolve("ward-from-text")(text)`. `esoi/README.md` shows the results and which one is in use. In a project under git, commit before `esoi select --promote`, which adopts nothing on uncommitted code.
- **Which one is then in use:** the first you named, unless another is shown to be better. That is what ESOI watches: `esoi run --stale --all` ends with 1 when it drops by more than chance explains, and `esoi leaderboard --no-drop` on any drop. Your own code goes on calling what it calls.

**To specify the whole repository:**

1. Run `esoi init` at the root: it writes `esoi.toml` and `esoi/` and leaves your files alone. Then complete `esoi.toml` (see the [configuration reference](../../implementations/python/docs/configuration.md)):
   at least the package name, and the layers of your code.
2. Write `components.csv` first: every file in exactly one component. `esoi check` names the files that are not.
3. Write the top intent (`intent.csv`: name and vision statement), then its solutions, with a gap noted where no metric
   exists yet. Problems and solutions need not pair up: a problem can need several solutions, and a solution can address
   several problems. Create a sub-intent only as
   [when-to-create-a-sub-intent.md](../explanation/when-to-create-a-sub-intent.md) describes. A repository that still
   uses the two-level overall layout is loaded as before; see [migrate-to-intents.md](migrate-to-intents.md).
4. Turn gaps into evaluation components one at a time (`evaluation/components/<name>/` with cases, a scorer and
   implementations), and record a run for each with `esoi run <component> --impl <name> --record`.
5. Keep the rules that fit. Switch off those that do not (`disable = [...]`), and record a justified exception as a waiver
   with a reason. Waivers can only shrink: the check reports one that no longer applies.
6. Add your own rules as a plugin when a mistake has happened twice.

## When two versions play each other

In a list of games, as of a chess engine against its other version, no column is an input of the functions, so there is nothing to call. Compare the results: one line for each game, a column for each version
with `won`, `lost` or, for a draw, nothing, and a column that always says what is wanted. From a list with the columns `white`, `black` and `result`:

```python
import csv

with open("games.csv", newline="") as file, open("by_game.csv", "w", newline="") as out:
    table = csv.writer(out)
    table.writerow(["id", "material", "position", "wanted"])
    for number, game in enumerate(csv.DictReader(file), 1):
        winner = {"1-0": game["white"], "0-1": game["black"]}.get(game["result"])
        table.writerow([number, *("" if winner is None else "won" if winner == way else "lost" for way in ("material", "position")), "won"])
```

```bash
esoi compare material position --cases by_game.csv --expected wanted --empty 0.5      # a draw counts half
```

It says who won more, how often chance alone would do that, and about how many games show a given lead. Two things it can't see: let each version have the white side equally often, and start the games from
different positions, because the same game played twice is one game.

## When a case is more than right or wrong

If only some mixed-up answers cost more than others, `esoi compare --worse` says it in one line, and you need nothing of this section.

A forecast that is off by 2 mm is better than one that is off by 8, and "passed" doesn't show it. First let `esoi compare` keep the comparison, which writes everything that has to be there. With a table
`depths.csv`, the right answer in its column `came`, and two functions in `forecast.py`:

```bash
esoi compare forecast.py:last_week forecast.py:four_weeks --cases depths.csv --expected came --keep "forecast the depth"
```

Then give each case a score between 0 and 1, where 1 is best. Add this at the end of the `score.py` in `evaluation/components/forecast_the_depth/`, where it takes the place of right or wrong:

```python
LARGEST = 10      # mm: further off than that counts no worse
ENOUGH = 3      # mm: up to here it is good enough to use


def score_case(fn, case):
    answer = fn("", case["args"])
    if answer is None or answer == "":
        return {"ok": False, "score": 0, "note": "no answer"}      # or what an empty answer is worth to you
    error = abs(float(answer) - float(case["expect"]))
    return {"ok": error <= ENOUGH, "score": max(0, 1 - error / LARGEST), "note": f"{error:.1f} mm off"}


def aggregate(rows):
    off = [float(row["note"].split()[0]) for row in rows if row["note"].endswith("mm off")]
    return {"average error in mm": round(sum(off) / len(off), 2) if off else "none", "without a number": len(rows) - len(off)}
```

- For `LARGEST`, take the largest error that any of your ways could make, the same for all of them.
- Where **too little is worse than too much**, or the other way round, let the error say so: `error = missing * 300 + extra * 30`.
- `ok` is whether it is good enough to use. The leaderboard shows it as "passed" beside the score, and the score decides.
- What `aggregate` gives back stands beside the result and decides nothing.

Say in `esoi.toml` that the scores decide, measure, and look:

```toml
[balance.forecast_the_depth]
weights = { accuracy = 1 }
```

```bash
esoi run --stale --all
esoi leaderboard
```

`esoi leaderboard` compares them case by case on the score ([how sure that is](../explanation/choosing-by-metric.md)). After you add a line to the table, run both again. To try another way, add a line with
`register(...)` to `score.py`, as the ones there: `esoi run --stale` measures it and writes it into the specifications. If you wrote it after looking at your examples, test it on some that you hadn't looked at. To let cost and time count too, give them a weight and a budget ([one number](write-a-cascade-that-stays-one-number.md)).

**Cases that belong together**, such as the hours of one day or the orders of one customer, are alike, and counted one by one they make a lead look surer than it is. Name the column that says so,
`--together day`, and for how sure the result is, each day counts once. Where nobody is ahead any more once each day counts once, you are told that, and no winner. In a `load_cases()` of your own, give each case a `together`.

Cases of any other form, or from another place, come from a `load_cases()` in `score.py` that gives back a list, each with an `id`. Delete a `cases.json` that only held an example.

## When to run what

Run a metric when what it teaches is worth its cost: run the part you changed while you work, and measure for a decision when a
choice turns on the number; paid ones run only when a decision depends on them, staged and under a call budget. No commit hook and no
CI step runs metrics, and a changed file only informs. Write your repository's version down with the [metric run policy template](../reference/templates/metric-run-policy.md) and
read [when metrics are run](../explanation/when-metrics-are-run.md). In day-to-day use:

```bash
esoi run <component> --impl <name>        # the part you changed
esoi check                                # before committing
git commit ...                            # measured code and cases committed
esoi run --stale --plan                   # which recorded results no longer describe the code, which file and owner, and why each is or is not re-run
esoi run --stale --for-decision           # when a decision or release depends on the selected arms: re-run and record those that are stale
esoi check --strict                       # lists each stale recorded result as advice (plain `esoi check` prints one info line with the count; never a failure)
esoi check --for-decision                 # when a decision or release depends on the results: a stale one is then a to do
```

`esoi run --stale` reports a row whose measured code changed and re-runs what is worth running (whatever is free and over in seconds, a selected arm never measured, an expiration that has passed, `--for-decision`, `--include`; `--all` re-runs every stale arm); which files count as measured code is the staleness rule ([Choose when a result is stale](choose-when-a-result-is-stale.md)). `esoi run --stale --plan` lists what would run and why, and runs nothing; a real `--stale` pass can be killed and run again, because the recorded rows are the progress and it starts at the arm that was in flight. `esoi run --stale` re-runs the selected arm of each solution and the rivals recorded beside it (a verdict that rests on a rival
recorded before the measured code changed is listed by `esoi check --strict`, waive one as `S20 <solution>:<implementation>`),
on the sample the selected arm's latest row used (`--full` runs the whole set), so a re-record stays comparable; a rival
recorded on another sample is not stale, it is not comparable, and is re-run too. It never runs an arm that may spend money: one that declares `PAID = True`, is listed in `paid_arms`, or whose last run called a
model (unless it declares `SIMULATED = True`, a deterministic stand-in that counts calls and spends nothing). Those are listed as skipped with the command to run them; opt in with `--include <component>/<impl>` or `--include-paid`. An arm included with `--include-paid` is still skipped, with the reason, when another arm already passed every case on the same cases and sample at no higher cost (or, with a balanced score, when it cannot win on cost or time either); naming it with `--include` runs it.
Code the measurement depends on may sit in a sibling repository: name it in `code_paths` (`../sibling/pkg`) and the results log
records that repository's commit in a `code_shas` column. Give `prices` in the configuration and a model run's `cost_usd` is
computed from its tokens; with no price it is left blank, never `0`.

`esoi check` keeps a small cache of what it learned about each module in `.esoi_cache/` (git ignores it, by a `.gitignore` inside that folder), so a second run reads
only the files that changed; `cache = false` in the configuration turns it off.

## Keeping the templates in step with the skill

The questions in the templates come from the author's `SKILL.md`. After it changes:

```bash
ESOI_TEMPLATE_SOURCE=path/to/SKILL.md esoi template sync
```

regenerates the parsed field list, every document in `docs/reference/templates/` and the quoted excerpts. `esoi template check`
tells you whether they are stale; a new field appears as a missing column in your specifications until you fill it.

## Commands

| Command | Does |
|---|---|
| `esoi check [--strict] [--write-docs]` | Runs every rule; `--strict` fails on what is not written yet, lists stale results |
| `esoi rules` | Lists the rules |
| `esoi run <component> --impl <name> [--record]` | Runs and records one implementation (`--sample N`, `--only IDS`, `--max-calls N` for staged, budgeted runs). With no other flag it works the tier in hand: cases that never passed, then unsteady ones, then cases not run yet, then earlier passes to recheck, saying why each is next and stopping at the first failure to be fixed ([why](../explanation/when-metrics-are-run.md#iterate-on-the-failing-cases-before-the-whole-set)). Every run is saved case by case in `runs.csv` beside the results log, and `--record` writes the first answer of each case on this version, running only the cases that have none. When the scorer changed since, the kept answers are scored again without running the implementation; where that may cost money, only with `--rescore` ([why](choose-when-a-result-is-stale.md#when-the-scorer-changed)). `--only 'CHAT-*'` works a named set the same way. `--keep-going "reason"` surveys every case past its failures, rarely ([when it pays](../explanation/when-metrics-are-run.md#when-to-run-every-case-past-its-failures)); `--fresh` makes another independent run of every case. Refuses a run that cannot inform a decision unless `--differs \"harness: ...\"` or `--force \"reason\"` ([why](../explanation/when-metrics-are-run.md), [how to declare the public benchmark](use-public-evidence.md#4-skip-runs-whose-answer-is-already-public)) |
| `esoi run --stale [--plan] [--full] [--for-decision \| --all] [--include-paid \| --include C/I]` | Reports every selected implementation and rival whose result is stale and why; re-runs and records only what is worth running (never measured, expired, a pending decision with `--for-decision`, named with `--include`, or everything with `--all`); paid arms are skipped unless included |
| `esoi stale --explain COMPONENT \| --count` | The changed files that count for each arm of a component and who owns them; how many rows each staleness rule calls stale now |
| `esoi compare FILE.py:FUNCTION ... --cases FILE.csv --expected COLUMN` | Runs functions on your own examples: how many each gets right, where they differ and how sure that is; writes nothing, or with `--keep NAME` what repeats it |
| `esoi leaderboard [--strict] [--no-drop]` | Ranks implementations, names the cases where two of them differ, prints a verdict per solution, and says when the selected one dropped, or a result is stale, can't be compared or was scored by an older scorer; `--strict` fails on these (on a drop only beyond chance) and on a failed gate case, `--no-drop` on any drop too ([exit codes](../reference/exit-codes.md)) |
| `esoi tracker build\|check` | Builds the review sheet tabs |
| `esoi diagram [--check]` | Draws each intent's solution diagram (Mermaid, `diagram.md` beside its specifications) from the solutions' outputs and the implementations' `uses_solution_ids`; `--check` lists the ones out of date. `esoi check --write-docs` writes them too |
| `esoi readmes [--check]` | Writes the README of every intent folder (at a glance: vision, solution coherence, diagram, entry calls, links, then the full specification); `--check` lists the stale ones. `esoi check --write-docs` writes them too |
| `esoi sheet-sync sync\|push\|pull\|check` | Syncs those tabs with a Google Sheet |
| `esoi template sync\|check` | Parses the template source and regenerates the templates |
| `esoi skill sync\|check\|install` | Generates and verifies the public copy of the skill, or installs it ([guide](install-the-skill.md)) |
| `esoi consumer check` | Checks a repository that builds on a library |
| `esoi hygiene [--history]` | Scans for secrets and private data before a public push (a folder that is not a git checkout is walked; `[hygiene.patterns]` adds your own secret shapes) |
| `esoi next [subject] [--json] [--all] [--once]` | At a terminal, asks one question at a time and saves each answer, until there is something to do (`--once` prints one question and its command). Otherwise shows the one next step for a solution, an intent (the top intent by default) or a milestone id; `--all` adds the next milestone and the other choices |
| `esoi intent add NAME --vision TEXT [--owner NAME] [--by ai\|owner] [--implements SOLUTION_ID] [--unplaced] [--peer] [--apply]` | Writes an intent: the first of a project is its top intent, later ones are placed below it, or stand beside it with no parent (`--peer`); a dry run without `--apply` |
| `esoi intent design NAME --vision TEXT --areas "A;B;C" [--apply]` | In an empty project, the integrated self with one area solution and one sub-intent per area |
| `esoi answer [INTENT] [--from FILE] [--said TEXT] [--keep all\|IDS] [--cut IDS] [--answer NUMBER=ANSWER] [--certainty LETTER=LEVEL] [--option TEXT] [--choose OPTION] [--because WHY] [--options [LINE]] [--does-it SOLUTION] [--went ID=RESULT] [--learned ID=TEXT] [--wrong WHY] [--reached WHAT] [--again WHY] [--json] [--apply]` | Shows everything that is understood and open for an intent, each with the exact field it fills, and takes back many answers at once from what somebody said, each stated, implied or suggested. `--choose` says which of several options they will do and `--because` why, `--options` shows all of them (or every way to do one line), and `--wrong`, `--reached` and `--again` open them again. `IDS` can be the numbers and letters that are shown; see [From what somebody says to somebody doing it](../explanation/how-a-solution-is-applied-from-start-to-finish.md#from-what-somebody-says-to-somebody-doing-it) |
| `esoi answer SOLUTION ["WORDS"] [--apply]` | Answers what `esoi next` asks about a solution, or an earlier question the words begin with ("how often: every week"). A sentence stays words, and the list is shown. `--look YYYY-MM-DD` sets the day. Without words it shows the question |
| `esoi apply SOLUTION --to INTENT [--set NAME=VALUE] [--answer TEXT] [--certainty LEVEL] [--by ai\|person] [--apply]` | Shows what a solution asks when it is added to an intent, and keeps the answer; `esoi apply --to INTENT "LINE" "LINE"`, `--drafts FILE` and `--keep`/`--cut` do it for a whole list ([how](apply-a-solution-to-an-intent.md)) |
| `esoi place CHILD --solution ID [--apply] [--replace]` | Connects an intent to the solution of its parent that it helps carry out; `--solution none` makes it an equal with no parent |
| `esoi specs add\|write\|move ...` | Adds a specification, writes a field in a mode (upsert, create, update, keep), moves a specification between intents |
| `esoi run-flow INTENT_ID [--budget ...] [--apply]` | Runs an intent's flow, a function in `flow.py` or data in `flow.json`, with a budget cap and a failure record |
| `esoi rollback ID --why TEXT`, `esoi retire ID [--into ID]`, `esoi override`, `esoi override-finding`, `esoi away` | Roll back a person's recorded change, retire or merge a specification, an owner's override of a choice or a finding, an owner away |
| `esoi affects --tests [FILE] [--since COMMIT]` | The test files your changes can reach, one per line, to run while you develop ([how](run-the-check-in-ci.md#while-you-develop-only-what-the-change-can-reach)) |
| `esoi affects ID`, `esoi reviewed ID --of ID`, `esoi why ID` | Which specifications depend on a changed one, closing a review, and what a specification rests on |
| `esoi next --person KEY --focus ID`, `esoi pending`, `esoi reply`, `esoi defer`, `esoi focus` | The latest-interaction record: open acts, answering one by its choice id, deferring one |
| `esoi flow new INTENT [--template converge\|loop]`, `esoi learn flows` | Write a starter flow, a function in `flow.py` (`--data` for `flow.json`), and explain how a flow is written (as data: `bind`, `if`, `for_each`, `repeat_until`, `pause`, `ask_model`, `call`) |
| `esoi run-flow INTENT [--simulate-calls] [--explain-budget] [--max-iterations N] [--budget calls=N] [--answer STEP=VALUE] [--apply]` | Run the flow (an answer not in a pause's choices ends `invalid-answer`, exit 2); `--simulate-calls` answers every model call with a free placeholder and writes nothing; `--explain-budget` prints what the calls cost against the cap |
| `esoi accept INTENT --why TEXT --by NAME [--apply]` | A person accepts a stopped flow (limit reached, budget out) where it stands |
| `esoi place INTENT --show`, `esoi place INTENT --solution ID --replace --by PARENT_OWNER [--agreed-by A,B]` | List each owner's answer to a placement; the parent's owner resolves a disagreement, or the co-owners agree |
| `esoi disagree ID [FIELD] [--answer TEXT --by NAME] [--apply]` | A different answer on a field, held beside the written one and shown on the page. An owner's is resolved with `esoi specs set ID FIELD TEXT --by NAME --confirm` (the parent owner decides; with no parent owner the co-owners agree: `--agreed-by A,B`); anyone else's is a dissent and not binding ([how](edit-specs-on-a-page.md#when-someone-sees-a-field-differently)) |
| `esoi away OWNER --intent ID --until DATE --why TEXT [--stand-in NAME [--may-choose]]`, `esoi defer`, `esoi pending` | An owner away (a stand-in gets the act, and with `--may-choose` may also choose an implementation), deferring an open act, listing what is open for a person |
| `esoi new metric SOLUTION_ID "TEXT" [--apply]`, `esoi specs add INTENT metric "TEXT" --solution ID --apply` | Create a metric for a solution and its header-only cases file (a dry run unless `--apply`); `esoi next SOLUTION` names the next empty field |
| `esoi specs group A B --under PARENT [--apply]`, `esoi new implementation SOLUTION NAME [--apply]`, `esoi run COMPONENT [--fallback]` | Move up to three intents under a parent; write an implementation stub and its specification row; `esoi run` without `--impl` refuses when the selected implementation is only a stub, and `--fallback` runs the declared one |
| `esoi components set ID role\|path "TEXT" [--apply]` | Say what a component is for (a role is the owner's to say) or create one with a path; `esoi retrofit` writes the component rows |
| `esoi new solution ID ["WHAT IT IS FOR"] [--apply]`, `esoi knowledge add ... [--apply]` | Both are dry runs until `--apply`; knowledge added with `--solution ID` is listed on that solution's page |
| `esoi find TEXT [--json]` | Finds a solution by words, with what is decided about it and what was ruled out; on a poor match prints the create route |
| `esoi next --prompt TEXT` | With text that is not "I don't know", returns an `interpret-request` act: find, learn, new-intention, whole-life, each with its exact command. The words are saved, and `esoi next` goes on from them |
| `esoi interpret`, `esoi learn`, `esoi feedback`, `esoi labels`, `esoi import`, `esoi retrofit` | Offer the open acts for a free-text answer, explain a topic once (six specification types, then the principles), record feedback as a review, review a metric's case labels, import a document (text, Markdown or .docx) as knowledge, every word kept, and write component rows for an existing project |
| `esoi select <solution>` | Shows which implementation runs and which layer of the cascade chose it |
| `esoi select --promote [solution] [--dry-run]` | Switches `selected` to the rival with the highest result on the solution's metric (the verdict says if the lead is significant), or prints the proposal |
| `esoi follow [--parent P] [--solution ID] [--plan] [--run-free] [--json]` | Judges a parent repository's current selections on your own metric: adopt, keep an override, drop it, or not measured ([how-to](follow-a-parent-repositorys-selections.md)) |
| `esoi lock [--update\|--diff\|--status]` | Pins the selected implementation per solution in `esoi.lock.json` and moves it on your schedule ([how-to](pin-selections-for-production.md), [reference](../reference/lock.md)) |
| `esoi select --snapshot FILE` | Writes the defaults and modules for a package shipped without the specifications |
| `esoi specs sync [--intent ID] [--dry-run]` | Writes the rows the code declares and the specifications lack |
| `esoi new solution <id> ["WHAT IT IS FOR"] [--intent ID]` | With the sentence, one line that has nothing to fix yet; without it, writes the specifications, a code skeleton with the decorators and an evaluation folder for a new solution |
| `esoi projects init\|add\|list\|check\|index\|where` | Keeps a local index of the projects ESOI is applied to ([local-index.md](../explanation/local-index.md)) |
| `esoi init` | Starts a project: `esoi.toml` and the folder `esoi/`; with `--example`, a small working example |
