"""What ``esoi check`` found, in plain words, for a project that people carry out and no program does.

The rules write their lines for a program or an AI: a rule number, an id, a column name. A person who typed five plain-word commands can't act on those, so here each line says what is missing or wrong
without them, and what only concerns how ESOI's own tables fit together is counted and not listed. Nothing is judged again: ``check`` decides what is wrong, and ``--rules`` prints the rules' own lines.
"""
from __future__ import annotations

import re
from typing import Dict, List, Sequence

from esoi.terminal_text import amount
from esoi.structure.structure_check.correcting_steps import FIXES, exact_step, fix_codes

CODE = re.compile(r"^(?:S\d+ )?(?:R\d+ )?")
SAID: Dict[str, str] = {"no solution addresses this problem": "no way to solve this problem is written yet", "no ideal opposes this problem": "how it is once this problem is gone is not written yet",
                        "opposes no problem": "not linked to a problem yet", "addresses no problem": "not linked to a problem yet", "has no ideal": "not linked to an ideal yet (how it is once it goes well)",
                        "has no metric": "nothing says yet how to tell that it works", "measures no solution": "not linked to what it measures yet", "command is empty": "no command is written yet"}
EMPTY = {"problem_ids": "not linked to a problem yet", "ideal_ids": SAID["has no ideal"], "metric_ids": SAID["has no metric"], "selected": "no way of doing it is chosen yet"}
NAMELESS = re.compile(r"^S46 (\S+): .*, which is a handle, not a name;")
CHANGES_NOTHING = re.compile(r": (still empty: |not linked to |no way to solve this problem is written yet$|how it is once this problem is gone is not written yet$|no command is written yet$)")   # nobody would do anything else once these are filled in
MORE = "`esoi check --findings --rules` lists them"


def of_line(line: str) -> str:
    """One finding without its rule number, its column names as words."""
    said = CODE.sub("", line)
    who, colon, rest = said.partition(": ")
    if not colon:
        return said
    if rest in SAID:
        return f"{who}: {SAID[rest]}"
    if found := re.match(r"template fields? not filled: ([\w, ]+)", rest):
        return f"{who}: still empty: {found.group(1).replace('_', ' ')}"
    if found := re.match(r"`(\w+)` is empty \(", rest):
        return f"{who}: {EMPTY.get(found.group(1), found.group(1).replace('_', ' ') + ' is empty')}"
    if rest == "no specifications" or rest.startswith("holds 0 rows"):
        return f"{who}: nothing is written in it yet"
    if "has no row in the results log" in rest:
        return f"{who}: no result is noted yet"
    return said


def once(lines: Sequence[str]) -> List[str]:
    return list(dict.fromkeys(of_line(line) for line in lines))


def that_matter(waiting: Sequence[str]) -> List[str]:
    """What is still to write and would change what somebody does: how to tell that it works, a way that is chosen, a result. A box of a form that stayed empty is listed with ``--findings`` alone."""
    return [line for line in once(waiting) if not CHANGES_NOTHING.search(line)]


def wrong(bad: Sequence[str]) -> List[str]:
    """What is wrong, then for each kind of it the step that puts it right."""
    out = once(bad)
    for code in fix_codes(list(bad)):
        if code in FIXES:
            exact = exact_step(next(line for line in bad if line.startswith(code + " ")))
            out.append(f"to put it right: {FIXES[code][1]}." + (f"\n  {exact}" if exact else ""))
    return out


def report(bad: Sequence[str], waiting: Sequence[str], pages: Sequence[str], advisory: Sequence[str], listed: bool, next_words: Sequence[str], set_aside: int = 0) -> List[str]:
    """The lines ``esoi check`` prints before its last one; ``listed`` is ``--findings``."""
    out = wrong(bad)
    if waiting:
        lines = once(waiting) if listed else that_matter(waiting)
        out += [f"To write: {len(lines)} (not wrong, only not written yet):", *(f"  {line}" for line in lines)] if lines else []
        out += [("Next: " if n == 0 else "  ") + line for n, line in enumerate(next_words)]
    if pages:
        out.append(f"Pages: {amount(len(pages), 'page')} older than your last change; `esoi check --write-docs` writes them again")
    older = [of_line(line) for line in advisory if " noted by hand; " in line]
    out += older
    nameless = [found.group(1) for line in advisory if (found := NAMELESS.match(line))]
    if listed and nameless:
        out += ["For later, not needed now:"] + [f"  {ident}: has no name of its own yet, so its id is shown" for ident in nameless]
    rest = len(advisory) - len(older) - (len(nameless) if listed else 0)
    if rest:
        out.append(f"For later: {amount(rest, 'note')} about how the specifications fit together, none needed now; " + (MORE if listed else "`esoi check --findings` says more"))
    if set_aside:
        out.append(f"{amount(set_aside, 'finding')} overridden by an owner, with the reason kept")
    return out
