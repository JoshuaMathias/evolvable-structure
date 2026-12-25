"""Which solutions say how they stay changeable: the approach their implementation applies, followed to the root approach every such approach is a narrower kind of.

The approaches to staying changeable (philosophy, design, data, code, documentation and more) are solutions under ``structure/provide_evolvable_approaches/evolvability``, and each specializes
``ROOT``. An implementation applies one: it is among its dependencies (``uses_solution_ids``). It lets the implementation change without effort or risk for whoever depends on it. A solution that
specializes another has the approach of the one it specializes, and an adopted one that of the solution it adopts. The way to ``ROOT`` passes through this repository (a plain id), the libraries
of ``[adopts.<library>]`` and the installed package (``@esoi/<id>``). A project that still names an approach in ``specializes`` is read as before, with a hint to move it
(``esoi migrate approaches``).

Naming an approach changes nothing by itself. An approach that is a function (its ``interface_name``) is carried out where the solution's code uses that
function, which is read from the code: ``@solution("id")`` on the interface for code, a call of ``evolve_data_model`` for stored data. So the list says for each
solution whether an approach is carried out in code or only named, and a solution made of several materials can carry out several. For one that is only named,
``esoi evolvability ID`` puts the approach's questions. For one whose Python code declares its interface it shows the answers instead, which
the code already gives (``answers_in_code``): nobody writes them.

This is tracked and never required: ``esoi evolvability`` lists it, ``esoi check`` counts it in one information line, and nothing fails. Standard library only.
"""
from __future__ import annotations

import ast
import json
from dataclasses import dataclass
from typing import Callable, Dict, Iterator, List, Mapping, Optional, Tuple, Union

from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.parsed_source import decorator_calls, first_string, nodes_of, tree_of
from esoi.structure.intent_registry.registry import Registry
from esoi.structure.intent_registry.tables import general_of, ids, is_approach, nearest_first
from esoi.structure.intent_registry.template_sync.interface import recorded_version
from esoi.structure.intent_registry.specify_from_code.parts import owners_of
from esoi.structure.library_adoption.inheritance import ROOT
from esoi.structure.library_adoption.resolve import MAX_CHAIN_DEPTH, Libraries, Library, parse


@dataclass(frozen=True)
class Trace:
    """The way of one solution: each solution it specializes or applies, in order, whether it reaches ``ROOT``, and why it broke when it did."""
    solution_id: str
    links: Tuple[str, ...] = ()
    reached: bool = False
    error: str = ""
    named: Tuple[str, ...] = ()   # everything it specializes or applies, on any way
    approach: str = ""            # the first of those that is an approach, by its plain id


def trace(libraries: Libraries, rows: Dict[str, Dict[str, str]], solution_id: str) -> Trace:
    """Follow the approaches applied and the solution specialized (or, for an adopted row, ``adopts``) from one solution until ``ROOT``. ``links`` is the shortest way to ``ROOT``, or the
    first way there is when none leads to it, and ``named`` is everything passed on any way. A break is an error only while no other way reaches ``ROOT``."""
    if solution_id not in rows:
        return Trace(solution_id, error=f"no solution {solution_id} here")
    waiting: List[Way] = [Way(libraries, None, rows[solution_id], (), (("", solution_id),))]
    met, named, reached, ended = {("", solution_id)}, [], None, []   # type: set, List[str], Optional[Way], List[Trace]
    approach = ""
    while waiting:
        way = waiting.pop(0)
        if way.row.get("solution_id") == ROOT:
            reached = reached or way
            continue
        cells = general_of(way.row) or ids(way.row.get("adopts") or "")
        if not cells:
            ended.append(Trace(solution_id, way.links))
        for cell in cells:
            following = step(way, cell, rows)
            if isinstance(following, str):
                ended.append(Trace(solution_id, way.links + (cell,), error=following))
                continue
            named += [cell] if cell not in named else []
            approach = approach or (following.row.get("solution_id", "") if is_approach(following.row) else "")
            if following.keys[-1] not in met:
                met.add(following.keys[-1])
                waiting.append(following)
    if reached:
        return Trace(solution_id, reached.links, True, named=tuple(named), approach=approach)
    first = next((one for one in ended if one.error), ended[0])
    return Trace(solution_id, first.links, error=first.error, named=tuple(named), approach=approach)


@dataclass(frozen=True)
class Way:
    """How far one way up has come: the libraries and the library its row lives in, the row, the cells followed and the solutions passed."""
    home: Libraries
    library: Optional[Library]
    row: Dict[str, str]
    links: Tuple[str, ...]
    keys: Tuple[Tuple[str, str], ...]


def step(way: Way, cell: str, rows: Dict[str, Dict[str, str]]) -> Union[Way, str]:
    """The way one cell further up, or why it can't be followed."""
    if len(way.links) >= MAX_CHAIN_DEPTH:
        return f"more than {MAX_CHAIN_DEPTH} links"
    home, library, wanted = way.home, way.library, cell
    if cell.startswith("@"):
        named = parse(cell)
        if named is None:
            return f"{cell!r} is not written @library/solution_id"
        home = home.of(library) if library is not None else home
        library, wanted = home.get(named[0]), named[1]
        if library.error:
            return library.error
    key = (library.name if library else "", wanted)
    if key in way.keys:
        return f"a cycle: {cell} is reached twice"
    row = library.solution(wanted) if library else rows.get(wanted)
    if row is None:
        return f"no solution {wanted}" + (f" in the library {library.name}" if library else " here")
    return Way(home, library, row, way.links + (cell,), way.keys + (key,))


def traces(config: Config, registry: Registry) -> List[Trace]:
    """The chain of every solution the repository specifies, in the order of its specifications."""
    libraries = Libraries(config)
    rows: Dict[str, Dict[str, str]] = {}
    for row in registry.every_solution():
        rows.setdefault(row.get("solution_id", ""), row)
    return [trace(libraries, rows, sid) for sid in rows if sid]


def code_of(config: Config) -> Iterator[Tuple[str, ast.Module]]:
    """The project's Python files that are not tests, each with its path from the root."""
    for path in sorted(p for folder in config.python_path or ["."] for p in (config.root / folder).rglob("*.py") if not set(p.parts) & {"tests", "vendor", ".git", ".venv"}):
        tree = tree_of(path)
        if tree is not None:
            yield path.relative_to(config.root).as_posix() if path.is_relative_to(config.root) else "", tree


def answers_in_code(config: Config, registry: Registry, solution_id: str) -> Dict[str, str]:
    """What the code answers to the approach for Python, by parameter of the root approach, for a solution whose interface is declared with ``@solution``. It is read each time and written nowhere."""
    stable, ways = "", []   # type: str, List[str]
    for relative, tree in code_of(config):
        for node in nodes_of(tree):
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                if any(first_string(call) == solution_id for call in decorator_calls(node, "solution")):
                    stable = stable or f"{node.name} in {relative}"
                ways += [str(call.args[1].value) for call in decorator_calls(node, "implementation")
                         if first_string(call) == solution_id and len(call.args) > 1 and isinstance(call.args[1], ast.Constant)]
    if not stable:
        return {}
    command = next((str(m.get("command") or "").strip() for m in registry.metrics if solution_id in ids(str(m.get("solution_ids") or "")) and str(m.get("command") or "").strip()), "")
    return {"stable_part": stable, "changeable_part": ", ".join(dict.fromkeys(ways)) or "no implementation is declared yet", "binding": f"calls of {stable.split(' in ')[0]}, which runs the implementation selected",
            "change_path": "a rival is declared beside the one in use, measured, and selected once the metric shows it better",
            "evidence": command or "none yet: the solution's metric has no command"}


def carried_out(config: Config, registry: Registry) -> Dict[str, List[str]]:
    """``{solution id: [approach ids]}`` for each approach a solution's own code carries out by using the approach's function."""
    functions = {row["interface_name"].strip(): row["solution_id"] for row in approaches(Libraries(config)) if (row.get("interface_name") or "").strip()}
    decorators = {name: sid for name, sid in functions.items() if sid.endswith("-code")}
    out: Dict[str, List[str]] = {}

    def add(solution_id: str, approach: str) -> None:
        if approach != solution_id and approach not in out.setdefault(solution_id, []):
            out[solution_id].append(approach)

    for relative, tree in code_of(config):
        for node in nodes_of(tree):
            if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                for call in decorator_calls(node, *decorators):
                    if first_string(call):
                        add(first_string(call), decorators[getattr(call.func, "id", getattr(call.func, "attr", ""))])
            elif isinstance(node, ast.Call):
                approach = functions.get(getattr(node.func, "id", getattr(node.func, "attr", "")))
                if approach and approach not in decorators.values():
                    owners = owners_of(relative, tree, registry)
                    if len(owners) == 1:    # code that could belong to any of several shows nothing about one of them
                        add(owners[0], approach)
    return out


def information(config: Config, registry: Registry) -> str:
    """The one line ``esoi check`` prints; empty until a solution of the repository names an approach, so a project that does not use this reads nothing."""
    found = traces(config, registry)
    named = sum(t.reached for t in found)
    built = len(set(carried_out(config, registry)) & {t.solution_id for t in found}) if named else 0
    if not named:
        return ""
    return (f"Info: evolvability: {named} of {len(found)} solutions name the approach that keeps them changeable (among their implementation's dependencies), and {built} carry one out in code; tracked, never required"
            + ("; `esoi evolvability` lists the rest" if named < len(found) else "")) + hint(registry)


def hint(registry: Registry) -> str:
    """What a project written before version 16 of the template is told: nothing breaks, and one command moves the approaches to where they are applied."""
    from esoi.structure.library_adoption.inheritance import applies_as_parent
    old = [r.get("solution_id", "") for r in registry.every_solution() if applies_as_parent(r)]
    return (f"\ninfo: evolvability: {amount(len(old), 'solution')} with an approach in `specializes` ({', '.join(old[:3])}{', ...' if len(old) > 3 else ''}), although the implementation applies it. This works as "
            "before and brings no inheritance; `esoi migrate approaches` moves each to the implementation's dependencies (`--dry-run` shows what it would do; `--keep ID` for one that is itself an approach)") if old else ""


def becoming_approaches(config: Config) -> str:
    """What to say when a project records a version from which a parent is always the general kind, while solutions still name an approach as theirs: they are approaches themselves from then on."""
    from esoi.structure.intent_registry.registry import load
    from esoi.structure.library_adoption.inheritance import applies_as_parent, applies_by_specializing
    if not applies_by_specializing(config):
        return ""
    named = [r.get("solution_id", "") for r in load(config).every_solution() if applies_as_parent(r)]
    return (f"from this version on these count as approaches themselves, because they specialize one: {', '.join(named)}. For any that is only built with it, record {recorded_version(config)[0] or 15} again, "
            "run `esoi migrate approaches`, then record this version") if named else ""


def approaches(libraries: Libraries) -> List[Dict[str, str]]:
    """The approaches the installed package holds, the root first."""
    package = libraries.get("esoi")
    package.solution(ROOT)   # reads the index
    return sorted((r for r in (package.indexed or {}).values() if is_approach(r)), key=lambda r: (r["solution_id"] != ROOT, r["solution_id"]))


def standing(found: Trace, built: List[str], general: Mapping[str, str] = {}) -> str:
    """How far one solution has come: an approach carried out in code, one that is so far only named, none, or a broken chain. ``general`` is what each approach specializes: one carried out in code
    carries out those above it too."""
    if found.error:
        return f"  ({found.error})"
    if built:
        carried = {each for one in built for each in nearest_first(one, lambda at: ids(general.get(at, "")))}
        short = found.approach and found.approach != ROOT and found.approach not in carried
        return f"  [carried out in code: {', '.join(built)}" + (f"; {found.approach} is only named]" if short else "]")
    return "  [named, not carried out in code]" if found.reached else "  (names no approach yet)"


def questions(config: Config, found: Trace) -> List[str]:
    """The questions of the approach a solution names, the narrower approach's first, for whoever builds it to answer."""
    known = {row["solution_id"]: row for row in approaches(Libraries(config))}
    asked = [known[link.rpartition("/")[2]] for link in found.named if link.rpartition("/")[2] in known]
    return [f"  {row['name']} asks: {row['application_question']}" for row in asked if (row.get("application_question") or "").strip()]


def run_cli(config: Config, registry: Registry, solution_id: str = "", as_json: bool = False, say: Callable[[str], None] = print) -> int:
    """``esoi evolvability [ID]``: the approach each solution names, those that name none, and the approaches there are. Always exits 0 except for an unknown id."""
    found = traces(config, registry)
    if solution_id:
        found = [t for t in found if t.solution_id == solution_id]
        if not found:
            say(failure(f"No solution {solution_id} here"))
            return 2
    built = carried_out(config, registry)
    if as_json:
        say(json.dumps([{"solution_id": t.solution_id, "chain": list(t.links), "evolvable": t.reached, "carried_out_in_code": built.get(t.solution_id, []), "error": t.error} for t in found], indent=1, ensure_ascii=False))
        return 0
    general = {row["solution_id"]: row.get("specializes", "") for row in approaches(Libraries(config))}
    for t in (t for t in found if t.reached or solution_id):
        say(" -> ".join((t.solution_id,) + t.links) + standing(t, built.get(t.solution_id, []), general))
    if solution_id:
        for line in questions(config, found[0]) if not built.get(solution_id) else [f"  {name.replace('_', ' ')}: {said}" for name, said in answers_in_code(config, registry, solution_id).items()]:
            say(line)
        return 0
    rest = [t for t in found if not t.reached]
    say(f"{len(found) - len(rest)} of {len(found)} solutions name the approach that keeps them changeable, and {sum(bool(built.get(t.solution_id)) for t in found)} carry one out in code. "
        "This is tracked, never required." + hint(registry).replace("Info: evolvability: ", ""))
    unbuilt = {t.solution_id for t in rest if not t.error} - {i.get("solution_id", "") for i in registry.implementations}
    if unbuilt:
        say(f"Nothing applies an approach yet, because there is no implementation: {', '.join(t.solution_id for t in rest if t.solution_id in unbuilt)}")
    rest = [t for t in rest if t.solution_id not in unbuilt]
    if rest:
        say("Name none yet: " + ", ".join(t.solution_id + (f" ({t.error})" if t.error else "") for t in rest))
        say("Next, for each: add the approach its implementation applies to that implementation's dependencies: `esoi specs set SOLUTION:IMPLEMENTATION uses_solution_ids \"...;APPROACH\"` "
            "(`@esoi/<id>` from another repository). When none fits, that is the sign an approach is missing: write one that specializes the nearest.")
        say("The approaches:")
        for row in approaches(Libraries(config)):
            say(f"  {row['solution_id']}: {row.get('purpose', '')}")
    return 0
