# ESOI: Evolvable Structure that Optimizes Intent

ESOI is a design framework for pragmatic understanding. It ensures every aspect of your ideas or code can measurably improve over time, while maintaining "evolvable structure." You declare a solution interface, implement alternatives, run them on metrics, and the esoi library ensures the best implementation is what's used at any given time.

The same specifications (problems, ideals, solutions, implementations, metrics) work for code, business, and life.

In plain words: say what you want and what gets in the way, write down at least two ways to do it, try them on the same examples, keep the one that did better, and be able to swap it later without redoing the rest.

**Not a programmer?** You need no code and nothing to install: [Apply ESOI by hand](docs/how-to/apply-by-hand.md) starts with seven lines on paper. **Too much to do?** [Choose what comes first](docs/how-to/choose-what-comes-first.md) takes fifteen minutes. **Deciding whether to use it?** Read [what is shown so far, and what isn't](docs/explanation/what-is-esoi.md), and [how to stop](docs/how-to/stop-using-esoi.md).

**In danger or in a crisis**, call for help now; ESOI can't give it. What else it leaves to people: [where ESOI stops](docs/explanation/what-is-esoi.md#where-esoi-stops).

![ESOI at a glance: an intent holds a problem, an ideal, a solution, its implementations and the metric that picks the best one](docs/assets/esoi-structure.svg)

# Does it work?

**Does telling AI agents to use ESOI make their work better over several sessions than a good one-page instructions file?** Not on programming contest problems, for ESOI as it was on 24 December 2026: ESOI's programs did better on 38% of the test cases, where 50% is equal, so the claim is withdrawn for such work.

[![Thirty problems, each a dot at the share of test cases ESOI's program won: a mean of 38 percent, with a 95 percent interval of 28 to 49](research/open-ended-progress/problems.svg)](research/open-ended-progress/report.md)

Click the chart for the report. The other finished studies show no advantage either, and the people in them are played by AI:

- [The same instruction](research/carrying-an-instruction/report.md): 9 of 30 preferred the work with ESOI, 14 the work without it.
- [Advice on what to do next](implementations/python/evaluation/components/attention_where_it_matters/): 4 of 30 were likely to be helped with our guide, 9 of 30 without it.
- [AI skeptics](implementations/python/evaluation/components/would_they_use_it/): None of 30 AI skeptics would yet choose it over their usual way; 7 would try it on something small.

[All studies, with their questions and limits](research/README.md).

# Quick Start

Install the skill in Claude Code, so your AI agent applies the principles (other ways: [Install the skill](docs/how-to/install-the-skill.md)):

```text
/plugin marketplace add JoshuaMathias/evolvable-structure
/plugin install evolvable-structure@esoi
```

Once installed, your agent may use it in most of its work and not only when you ask. You can [limit or remove it](docs/how-to/install-the-skill.md#limit-or-remove-it).

Install the latest `esoi` Python package:

```bash
pip install esoi
```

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

Run any solution or intent by its id from a Python session:

```pycon
>>> import esoi
>>> esoi.run("implementation-selection", "structure-check").name   # which implementation serves a solution now
'rule-script'
>>> esoi.run("structure-check", ".")                                # this folder's structural problems
[]
```

`esoi.run(id, input)` reaches any solution or intent the same way, and `esoi.run(Interface)` returns a typed handle. Your package gets the same function with one line, `run = esoi.runtime.assemble_by_name.entry.runner(<your Assembler>)`: a user picks one of your parts by id, overrides one implementation (`arms=`), changes its parameters (`arm@option=value`) or registers their own, and every other part keeps its measured default. 

## Start here

1. **[What ESOI is](https://github.com/JoshuaMathias/evolvable-structure/wiki/What-ESOI-is)**: The idea in five minutes.
2. **[The ESOI steps](https://github.com/JoshuaMathias/evolvable-structure/wiki/The-ESOI-steps)**: What to do, in order,
   from your purpose to choosing by a measurement.
3. **[Apply ESOI by hand](https://github.com/JoshuaMathias/evolvable-structure/wiki/Apply-ESOI-by-hand)**: Seven lines
   in ten minutes, then fill-in templates if you want more; no tools.
4. **[The order of building with structure](https://github.com/JoshuaMathias/evolvable-structure/wiki/The-order-of-building-with-structure)**: The whole
   sequence from the hierarchy and vision statements to the loop of continual improvement.
5. **[Code quality is structure quality](https://github.com/JoshuaMathias/evolvable-structure/wiki/Code-quality-is-structure-quality)**: one balanced
   number for how well a project divides its work, and `esoi structure-quality` to read it.

The wiki is generated from [docs/](docs/README.md) in this repository, so the same pages are here too.

## Give the principles to an AI agent

The author's `evolvable-structure` skill carries the principles and the steps for Claude Code and similar agents.
[Install the skill](https://github.com/JoshuaMathias/evolvable-structure/wiki/Install-the-skill) as a plugin, a folder
download or with `esoi`.

## Check, measure and select with Python

`esoi check` runs every structural rule. In a new project it lists only what is still to write, which isn't an error; use `esoi check --strict` where it should be one, such as in CI.

In your own code: declare the interface and its implementations as above, call the interface like any function, or name an implementation for one call with `greet("Ada", using="plain")`. Then `esoi specs sync` writes the specifications that follow from the declaration.

Every folder that holds specifications also has a generated `SPECS.md`: each specification as a page with links to the specifications it connects to. Edit a field there
(on GitHub or locally), run `esoi specs apply`, and the change is written into the CSV file; `esoi check` reports an edit not yet applied. Find any
specification with `esoi specs where ID`. See [Edit the specifications where you work](docs/explanation/edit-the-specs-where-you-work.md).

Say in what order an intent's solutions run with a flow, a plain function whose drawing is made from what it runs:

```bash
esoi flow new INTENT                             # write a starter flow in flow.py, for you to change
esoi run-flow INTENT --diagram                   # draw it; without --diagram it lists the steps, with --apply it runs them
```

How to write the code itself, so every part can be replaced without its callers noticing: [Write code that can keep improving](docs/how-to/write-code-that-can-keep-improving.md).

The selection table is the advanced layer underneath, for a project that wants every choice as data.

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
| [Edit the specifications where you work](docs/explanation/edit-the-specs-where-you-work.md) | Where the specifications are, how to edit them on GitHub (`SPECS.md`, then `esoi specs apply`), and how to keep a copy in another system in step |
| [Specifications beside the code](docs/reference/specs-beside-code.md) | The standard for keeping each solution's specifications in the folder that holds its code, with a generated README in each |

## Contributing and licence

How to propose a change: [CONTRIBUTING.md](CONTRIBUTING.md). Edit pages in `docs/`, not on the wiki: the wiki is regenerated on
every push. Apache-2.0, see [LICENSE](LICENSE).
