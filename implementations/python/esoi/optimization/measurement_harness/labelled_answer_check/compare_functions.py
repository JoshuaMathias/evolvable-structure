"""``esoi compare``: which of two functions gets more of a person's own examples right, where they differ, and how sure that is.

It needs no project and writes nothing. ``--keep NAME`` writes the few lines that make the same comparison a part of an ESOI project, where ``esoi run --stale`` repeats it."""
from __future__ import annotations

import importlib.util
import json
import os
import sys
from pathlib import Path
from typing import Any, Callable, Dict, List, NamedTuple, Optional, Sequence

from esoi.optimization.leaderboard import stats
from esoi.optimization.measurement_harness.labelled_answer_check.labelled_cases import EMPTY, RIGHT, WRONG, Labels, as_text, judge
from esoi.optimization.measurement_harness.run_errors import SetupError
from esoi.terminal_text import amount

SCORE = '''"""{title}: how each way does on the labelled cases."""
from esoi import labelled, register

CASES = "{cases}"
load_cases, score_case, adapt, aggregate = labelled(__file__, CASES, "{expected}"{options})
{ways}
'''


class Way(NamedTuple):
    """One function to compare, with its answer and how it was judged for each case."""
    name: str
    target: str
    answers: List[str]
    outcomes: List[str]


def function_named(spec: str) -> Callable:
    """The function of ``FILE.py:NAME`` or ``module:NAME``. The file is run as a module, as an import would."""
    where, colon, name = spec.rpartition(":")
    if not colon or not where or not name:
        raise SetupError(f"{spec!r} is not FILE.py:FUNCTION, such as wards.py:by_rules")
    file = Path(where)
    folder = str(file.resolve().parent) if where.endswith(".py") else os.getcwd()
    if where.endswith(".py") and not file.is_file():
        raise SetupError(f"There is no file {where} here")
    if folder not in sys.path:
        sys.path.insert(0, folder)
    try:
        found = getattr(importlib.import_module(file.stem if where.endswith(".py") else where), name, None)
    except Exception as error:   # the person's own file: any error in it stops the comparison and is said as it is
        raise SetupError(f"{where} can't be loaded: {type(error).__name__}: {error}") from error
    if not callable(found):
        raise SetupError(f"{where} has no function {name}")
    return found


def tried(spec: str, labels: Labels, cases: List[Dict[str, Any]]) -> Way:
    """The function's answer to every case. One that raises an error counts as wrong, and the error is shown as its answer."""
    fn, answers, outcomes = function_named(spec), [], []
    labels.arguments(fn, cases[0]["args"])   # a parameter that no column fits is said once, not as an error of every case
    for case in cases:
        try:
            answer = labels.call(fn, case["args"])
            answers.append(as_text(answer))
            outcomes.append(judge(answer, case["expect"]))
        except Exception as error:   # whatever the person's function raises is its result for this case
            answers.append(f"{type(error).__name__}: {error}")
            outcomes.append(WRONG)
    return Way(spec.rpartition(":")[2], spec, answers, outcomes)


def table(rows: Sequence[Sequence[str]], right: Sequence[int] = ()) -> List[str]:
    """Rows as aligned columns, those in ``right`` set to the right."""
    widths = [max(len(row[at]) for row in rows) for at in range(len(rows[0]))]
    return ["  " + "  ".join(cell.rjust(widths[at]) if at in right else cell.ljust(widths[at]) for at, cell in enumerate(row)).rstrip() for row in rows]


def how_sure(first: Way, second: Way, labels: Labels) -> str:
    """How sure the lead of one of the two is, in plain words, by the exact test every comparison of ESOI uses."""
    a, b = ([labels.worth(o) for o in way.outcomes] for way in (first, second))
    ahead, behind = sum(x > y for x, y in zip(a, b)), sum(y > x for x, y in zip(a, b))
    if not ahead + behind:
        return f"{first.name} and {second.name} do equally well on every one of these examples."
    counts = f"{first.name} does better on {ahead}, {second.name} on {behind}."
    chance = stats.mcnemar_exact(ahead, behind)
    often = f"Two ways that are equally good would differ at least this much in {'fewer than 1' if chance < 0.01 else f'about {round(100 * chance)}'} of 100 such tries."
    lead = round(sum(a) - sum(b), 9)
    if not lead:
        return f"{counts} They come out level, so these examples don't say which is better."
    best = first if lead > 0 else second
    if chance < stats.ALPHA and (lead > 0) == (ahead > behind):
        return f"{counts} {often} So {best.name} is better on examples like these."
    if (lead > 0) != (ahead > behind):
        return f"{counts} {best.name} comes out ahead, but it may be chance."
    return f"{counts} {best.name} is ahead, but it may be chance. {often}"


def report(ways: List[Way], labels: Labels, cases: List[Dict[str, Any]]) -> List[str]:
    """What a person reads: the counts, where the ways differ, and how sure it is."""
    without = sum(not case["expect"] for case in cases)
    lines = [f"{amount(len(cases), 'example')} in {labels.path.name}" + (f". In {without} the {labels.expected} is empty: there, an empty answer is the right one" if without else ""), ""]
    scored = labels.empty is not None
    counts = [["", RIGHT, WRONG, EMPTY] + (["score"] if scored else [])]
    counts += [[w.name, *(str(w.outcomes.count(o)) for o in (RIGHT, WRONG, EMPTY))] + ([f"{sum(map(labels.worth, w.outcomes)) / len(cases):.3f}"] if scored else []) for w in ways]
    lines += table(counts, range(1, 5))
    if scored:
        lines.append(f"  The score is the average: a right answer is worth 1, an empty one {labels.empty:g}, a wrong one 0.")
    differ = [at for at in range(len(cases)) if len({(w.answers[at], w.outcomes[at]) for w in ways}) > 1]
    if len(ways) > 1 and differ:
        lines += ["", f"They answer {len(differ)} of {len(cases)} differently:"]
        lines += table([["", labels.expected, *(w.name for w in ways)]] + [[cases[at]["id"], cases[at]["expect"] or "(empty)", *(f"{w.answers[at] or '(empty)'}{', right' if w.outcomes[at] == RIGHT else ''}" for w in ways)] for at in differ])
    for other in ways[1:]:
        lines += ["", how_sure(ways[0], other, labels)]
    return lines


def keep(name: str, ways: List[Way], labels: Labels, say: Callable[[str], None]) -> int:
    """Write the comparison into the ESOI project of this folder (started when there is none), measure each way, and say how to run it again. The first way is the one in use."""
    from esoi.optimization.measurement_harness.run_command import run_cli
    from esoi.standards.the_standard.scaffold import init_bare
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.intent_registry.config import ConfigError
    from esoi.structure.intent_registry.specify_from_code import newsolution
    sid = newsolution.slug(name)
    component = sid.replace("-", "_")
    if component in sys.modules or importlib.util.find_spec(component):      # its folder is imported by this name, and Python would find the other one
        raise SetupError(f"Python has a module named {component} here, so the comparison needs another name, such as --keep \"{name} compared\"")
    try:
        config = config_module.load(None)
    except ConfigError:
        init_bare(Path.cwd())
        config = config_module.load(None)
    folder = config.evaluation / component
    if folder.exists():
        raise SetupError(f"{folder.relative_to(config.root)} is there already. To run it again: esoi run --stale")
    outside = [w.target for w in ways if not (module_of(w, config))]
    if outside:
        raise SetupError(f"{', '.join(outside)} is outside this project ({config.root}), so it can't be kept here")
    if len({newsolution.slug(w.name) for w in ways}) < len(ways):
        raise SetupError("Two of the functions have one name, so they can't be kept as two ways: rename one")
    options = (f", empty={labels.empty:g}" if labels.empty is not None else "") + (f", given={labels.given!r}" if labels.given else "")
    folder.mkdir(parents=True)
    score = folder / "score.py"
    score.write_text(SCORE.format(title=newsolution.declarations.title(sid), cases=Path(os.path.relpath(labels.path.resolve(), folder.resolve())).as_posix(), expected=labels.expected, options=options,
                                  ways="\n".join(f'register("{sid}", "{newsolution.slug(w.name)}", "{module_of(w, config)}:{w.name}")' for w in ways)), encoding="utf-8")
    wrote = [str(score.relative_to(config.root)), *newsolution.create_kept(config, sid, score.relative_to(config.root).as_posix(), [newsolution.slug(w.name) for w in ways])]
    settings = config.root / "esoi.toml"
    text = settings.read_text(encoding="utf-8").rstrip("\n")
    if not config.code_paths:   # what the results measure: a change of it makes them stale
        files = sorted({f"{module_of(w, config).replace('.', '/')}.py" for w in ways})
        text = text.replace("records.template_version", f"code_paths = [{', '.join(json.dumps(f) for f in files)}]\nrecords.template_version", 1)
    if labels.empty is not None:
        text += f"\n\n[balance.{component}]\nweights = {{ accuracy = 1 }}      # the score decides, so an empty answer counts for {labels.empty:g}"
    if text != settings.read_text(encoding="utf-8").rstrip("\n"):
        settings.write_text(text + "\n", encoding="utf-8")
        wrote.append("esoi.toml")
    cache = config.root / ".esoi_cache"
    if not cache.exists():      # what it keeps there is this machine's, and stays out of the project's history without a change to its own .gitignore
        cache.mkdir()
        (cache / ".gitignore").write_text("*\n", encoding="utf-8")
    config = config_module.load(None)
    for way in ways:
        said: List[str] = []
        if run_cli([component, "--impl", newsolution.slug(way.name), "--record", "--keep-going"], config, said.append) > 1:
            raise SetupError(f"{sid} is written, and {way.name} could not be measured: {said[-1] if said else 'no reason given'}")
    say(f"\nKept as {sid}, with {ways[0].name} as the one in use. Written: {', '.join(dict.fromkeys(wrote))}")
    say(f"Add examples to {labels.path.name} whenever you like, then measure all of it again and see which is ahead:\n  esoi run --stale\n  esoi leaderboard")
    return 0


def module_of(way: Way, config) -> str:
    """The dotted module of a way's function from the root of the project; empty when it lies outside."""
    where = way.target.rpartition(":")[0]
    if not where.endswith(".py"):
        return where
    try:
        return ".".join(Path(where).resolve().relative_to(config.root.resolve()).with_suffix("").parts)
    except ValueError:
        return ""


def run_cli(functions: List[str], cases: str, expected: str, given: str = "", empty: Optional[float] = None, name: str = "", say: Callable[[str], None] = print) -> int:
    """``esoi compare FILE.py:FUNCTION ... --cases FILE.csv --expected COLUMN``. 0 when the comparison was made, whatever it says; 2 when it could not be."""
    sys.dont_write_bytecode = True      # not even a __pycache__ is left in the person's folder
    if empty is not None and not 0 <= empty < 1:
        raise SetupError(f"--empty is what an empty answer is worth between a wrong one (0) and a right one (1), not {empty:g}")
    labels = Labels(Path(cases), expected, tuple(c.strip() for c in given.split(",") if c.strip()), empty)
    if not labels.path.is_file():
        raise SetupError(f"There is no file {cases} here")
    held = labels.cases()
    ways = [tried(spec, labels, held) for spec in functions]
    say("\n".join(report(ways, labels, held)))
    if name:
        return keep(name, ways, labels, say)
    say("\nNothing was written. To keep this and run it again when an example is added: the same command with --keep NAME")
    return 0
