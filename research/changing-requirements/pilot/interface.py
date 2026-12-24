"""Do programs that an AI builds with ESOI keep working through changes nobody foresaw, beside those of the same AI without it? Every implementation is ONE function with this signature:

    built(kind: str, args: dict) -> dict

``args`` names a ``project`` of ``projects.json`` and, for ``changed``, which ``run`` of it. The answer holds one row for each step (the start and five changes): how many hidden checks there were
(``of``), which ``failed`` (``new`` and ``earlier``), the lines of existing code that were rewritten and the lines there are.

Building takes a model, so it is done apart by ``build_with_subagents.js``: a fresh agent for every step, which sees the folder and the change and nothing of the checks. ``check_programs.py`` then asks
the programs, and ``keep_built.py`` keeps what it found in ``built.json``. An implementation module in ``impls/`` reads that, so a run costs nothing. ``reference`` programs, written by hand, show that the
checks can be met.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable, Dict, List

HERE = Path(__file__).resolve().parent


class NotBuilt(LookupError):
    """This program was not built this way yet."""


def held() -> Dict[str, Dict[str, Any]]:
    path = HERE / "built.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def whole(rows: List[Dict[str, Any]]) -> int:
    """At how many steps every check held, those of earlier steps too."""
    return sum(not row["failed"]["new"] and not row["failed"]["earlier"] for row in rows)


def reader(arm: str) -> Callable[[str, Dict[str, Any]], Dict[str, Any]]:
    def built(kind: str, args: Dict[str, Any]) -> Dict[str, Any]:
        of, name = ("reference", args["project"]) if kind == "checks" else (arm, f"{args['project']}-{args['run']}")
        rows = held().get(of, {}).get(name)
        if not rows:
            raise NotBuilt(f"{of} {name}: not built yet; see build_with_subagents.js")
        return {"rows": rows}
    return built
