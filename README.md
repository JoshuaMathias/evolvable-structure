# ESOI: Evolvable Structure that Optimizes Intent

**ESOI helps you choose how to do something, and change your mind later without starting over.**

A hostel owner wants more guests to book directly. Free breakfast, or 10% off? She writes seven lines: what she wants, who decides, what's in the way, what has to be done, two ways to do it, how she'll tell which is better and what must not happen, and what she can do today. Within an hour she sees that breakfast can't pay for itself, and which way to try from April. (She was played by AI, trying this project.)

In code it's the same: two functions that do one job, the same examples for both, and the better one is used until a better one comes.

ESOI is a design framework for pragmatic understanding. It ensures every aspect of your ideas or code can measurably improve over time, while maintaining "evolvable structure."

The same specifications (problems, ideals, solutions, implementations, metrics) work for code, business, and life. In code, you declare a solution interface, implement alternatives, run them on metrics, and the esoi library ensures the best implementation is what's used at any given time.

ESOI doesn't check whether what you write down is true: that stays with you.

**Tested so far with people played by AI**, each with a task of their own. **Who got something to go on with:** those who had one choice to make and used the paper pages, such as a journalist with five stories, a nurse in a new country and four others ([an example like the nurse's](docs/how-to/apply-by-hand.md#an-example-from-a-life)). **Whom not:** those who used the program. All six stopped, five after a serious flaw, and AI agents wrote no better programs with it. Eleven more have tried its command `esoi compare` since. Each got the comparison they came for, and nine of them met a serious flaw on the way, each mended in the next release ([what changed](CHANGELOG.md)). The paper pages don't need it.

**Start where you are:**

- **With paper:** [Apply ESOI by hand](docs/how-to/apply-by-hand.md). Seven lines, about ten minutes, and [when to skip them](docs/how-to/apply-by-hand.md#when-to-skip-this).
- **With too much to do:** [Choose what comes first](docs/how-to/choose-what-comes-first.md), in about fifteen minutes.
- **With code or an AI agent:** [Quick Start](#quick-start). The `esoi` program compares ways in code. A plan without code needs only paper, an AI and a phone alarm.
- **With an AI over days:** [Two pages, one for each of you](docs/how-to/see-where-a-session-stands.md).
- **With questions:** [What ESOI is](docs/explanation/what-is-esoi.md).

If you came without code, one of the first two pages is all you need: most of what follows here is about studies and the program.

![ESOI at a glance: an intent holds a problem, an ideal, a solution, its implementations and the metric that picks the best one](docs/assets/esoi-structure.svg)

# Latest study

**Do AI agents write better programs over several sessions with ESOI than with a good one-page instructions file?** No, and we take back the claim for such work. On each of thirty contest problems, both sides wrote a program from the same task description. ESOI's programs did better on 38% of the test cases, where 50% is equal (a tie counts half), and cost 20% more (24 December 2026). By the rule set beforehand that is harm (p = 0.046); with a timing fault corrected afterwards, harm isn't shown (p = 0.084). Click the chart for the report.

[![Thirty problems, each a dot at the share of test cases ESOI's program won: a mean of 38 percent, with a 95 percent interval of 28 to 49](research/open-ended-progress/problems.svg)](research/open-ended-progress/report.md)

**Does ESOI fail with people who try it for a task of their own?** It fails with whoever meets a serious flaw. 2 of 3 did, after changes 3 of 3 others, and after more changes 2 of 3 others, nearly always in the program and once on a page. So it missed the first of four gates three times (26 December 2026). [The rule and the results](implementations/python/evaluation/components/would_they_use_it/how_to_run_a_round.md).

[Every study, with its question, result and limits](research/README.md)

# Quick Start

Install the skill in Claude Code, so your AI agent applies the principles (other ways: [Install the skill](docs/how-to/install-the-skill.md)):

```text
/plugin marketplace add JoshuaMathias/evolvable-structure
/plugin install evolvable-structure@esoi
```

Once installed, your agent may use it in most of its work, unasked. You can [limit or remove it](docs/how-to/install-the-skill.md#limit-or-remove-it), and [stop using ESOI](docs/how-to/stop-using-esoi.md) and keep what you made.

Install the latest `esoi` Python package:

```bash
pip install esoi
```

**Two functions, and a table of examples?** One command says how many each gets right, where they differ, and how sure that is. It needs no project and writes nothing:

```bash
esoi compare wards.py:by_rules wards.py:by_closest --cases labelled.csv --expected ward
```

`wards.py` and `labelled.csv` are your own files, `ward` the column with the right answer. Each function gets text, as the table has it, and gives back a text, a number, or true or false; that is right or wrong. If one mistake costs more than another, say how many times: `--worse yes=no:4`. If several lines come from one customer or one day, name that column: `--together customer`. An answer of several parts has a column for each: `--expected street,number,postcode`. For other inputs, or an amount such as a length, start a project. `--keep NAME` adds the comparison to a project, to run again when you add an example. Each function is called once for each example; answers that cost money go into the table instead, and [their columns are compared](docs/how-to/apply-with-tools.md), which calls nothing.

Start a project with a small example to run and change, in a new folder:

```bash
esoi init --example                             # your own project: only `esoi init`, then `esoi next`
git init && git add . && git commit -m Start    # so a result can name the code it measured
```

It declares a solution and two implementations beside their code, like this:

```python
from esoi import implementation, solution

@solution("greet-a-person")                   # the interface: what others call
def greet(name: str) -> str:
    """Greet one person by name in plain text."""

@implementation("greet-a-person", "plain")    # one way to do it
def plain(name: str) -> str:
    return f"Hello, {name}!"

@implementation("greet-a-person", "greet")    # another
def standard_greeting(name: str) -> str:
    words = [word.capitalize() if name.islower() else word for word in name.split()]
    return f"Hello, {' '.join(words)}!"

greet("Ada", using="plain")                   # one call by name; in a project, greet("Ada") runs the selected one
```

Measure both on the same cases, and let the better one be used:

```bash
esoi run greet_a_person --impl plain --record    # 2 of 5 cases pass
esoi run greet_a_person --impl greet --record    # 5 of 5
esoi select --promote                            # everything that calls it now gets `greet`, and it says how sure that is
esoi next                                        # one question at a time, for a project of your own
```

## One call for any solution or intent

By its id, from a Python session:

```pycon
>>> import esoi
>>> esoi.run("implementation-selection", "structure-check").name   # which implementation serves a solution now
'rule-script'
>>> esoi.run("structure-check", ".")                                # this folder's structural problems
[]
```

`esoi.run(id, input)` reaches any solution or intent of ESOI the same way. What you kept with `esoi compare --keep NAME`, you call with `esoi.resolve("name")(text)`, which gives you the function in use. `esoi.run(Interface)` returns a typed handle. Your package gets the same function with one line, `run = esoi.runtime.assemble_by_name.entry.runner(<your Assembler>)`: a user picks one of your parts by id, overrides one implementation (`arms=`), changes its parameters (`arm@option=value`) or registers their own, and every other part keeps its measured default. 

## Start here

1. **[What ESOI is](https://github.com/JoshuaMathias/evolvable-structure/wiki/What-ESOI-is)**: Five minutes.
2. **[The ESOI steps](https://github.com/JoshuaMathias/evolvable-structure/wiki/The-ESOI-steps)**: What to do, in order.
3. **[Apply ESOI by hand](https://github.com/JoshuaMathias/evolvable-structure/wiki/Apply-ESOI-by-hand)**: Seven lines, then fill-in templates.
4. **[The order of building with structure](https://github.com/JoshuaMathias/evolvable-structure/wiki/The-order-of-building-with-structure)**: From vision statements to continual improvement.
5. **[Code quality is structure quality](https://github.com/JoshuaMathias/evolvable-structure/wiki/Code-quality-is-structure-quality)**: one number for how well a project divides its work.

## Give the principles to an AI agent

The author's `evolvable-structure` skill carries the principles and the steps for Claude Code and similar agents.
[Install the skill](https://github.com/JoshuaMathias/evolvable-structure/wiki/Install-the-skill) as a plugin, a folder
download or with `esoi`.

## Check, measure and select with Python

`esoi check` runs every structural rule. What is still to write is no error; use `esoi check --strict` where it should be one, such as in CI.

In your own code: declare both as above, call the interface like any function, or name an implementation for one call with `greet("Ada", using="plain")`. Then `esoi specs sync` writes the specifications that follow from the declaration.

Every folder that holds specifications also has a generated `SPECS.md`, where each is a page with links. Edit a field there
(on GitHub or locally), run `esoi specs apply`, and the change is written into the CSV file; `esoi check` reports an edit not yet applied. Find any
specification with `esoi specs where ID`. See [Edit the specifications where you work](docs/explanation/edit-the-specs-where-you-work.md).

Say in what order an intent's solutions run with a flow, a plain function whose drawing is made from what it runs:

```bash
esoi flow new INTENT                             # write a starter flow in flow.py, for you to change
esoi run-flow INTENT --diagram                   # draw it; without --diagram it lists the steps, with --apply it runs them
```

For code: [Write code that can keep improving](docs/how-to/write-code-that-can-keep-improving.md).

More in [Apply ESOI with the Python tools](https://github.com/JoshuaMathias/evolvable-structure/wiki/Apply-ESOI-with-the-Python-tools),
[Declare, call, measure, promote](docs/explanation/graceful-selection.md) and [the package's README](implementations/python/README.md). When one solution needs another, see [Assemble the parts of a program by name](docs/how-to/assemble-by-name.md) and [what belongs in the library and what in an application](docs/explanation/what-belongs-where.md). It needs Python 3.11 or later and has no dependencies in
its core; Google Sheets sync is an optional extra (`esoi[sheets]`).

## What is in this repository

| Folder | What it holds |
|---|---|
| [`docs/`](docs/README.md) | The main feature: explanation, guides and templates, all non-code. The wiki is generated from it |
| [`skill/`](skill/) | The author's `evolvable-structure` skill as a self-contained folder and Claude Code plugin, generated from his own skill |
| [`implementations/python/`](implementations/python/) | The `esoi` package and command (`pip install esoi`): checks, measuring, a leaderboard, a review tracker |
| [`examples/`](examples/) | Repositories that adopted ESOI, as short testimonials |
| [`esoi/`](esoi/) | ESOI applied to this repository: its top intent and its specifications |
| [Specifications beside the code](docs/reference/specs-beside-code.md) | The standard for keeping each solution's specifications in the folder that holds its code, with a generated README in each |

## Contributing and licence

How to propose a change: [CONTRIBUTING.md](CONTRIBUTING.md). Edit pages in `docs/`, not on the wiki: the wiki is regenerated on
every push. Apache-2.0, see [LICENSE](LICENSE).
