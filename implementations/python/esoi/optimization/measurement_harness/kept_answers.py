"""What an implementation answered in each case, kept so that a changed scorer can score the same answers again without running the implementation.

The answers are kept beside the other outputs that can be used again (``runtime.reuse_outputs``, in ``.esoi_cache``, which is not committed), the newest run of each case. Only an answer that JSON holds
exactly is kept. A scorer that calls a model itself costs money, so it is asked again only with ``--rescore``."""
from __future__ import annotations

import functools
import inspect
import json
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Tuple

from esoi.optimization.measurement_harness.run_errors import RunError
from esoi.optimization.measurement_harness.seen_inputs import watching
from esoi.optimization.when_metrics_are_run.interface import run_log
from esoi.runtime.reuse_outputs import reuse
from esoi.structure.intent_registry.config import Config
from esoi.terminal_text import amount

MOST = 200_000   # characters of one case's answers: more is not kept
SPENDS = ("the network", "another program", "another package, anthropic", "another package, openai", "another package, claude")   # how ``settings.varying`` begins about code that may call a model


class NotKept(Exception):
    """The scorer asks something that the kept run did not answer."""


def exact(value: Any) -> str:
    """The value as JSON, or '' when reading it back would give something else (a tuple, an object, a key that is no text)."""
    try:
        text = json.dumps(value, ensure_ascii=False)
        return text if same(json.loads(text), value) else ""
    except (TypeError, ValueError, RecursionError):
        return ""


def same(a: Any, b: Any) -> bool:
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(map(same, a, b))
    return a == b


@dataclass
class Answers:
    """The calls of one case, and whether the scorer reached outside the implementation for a model or a program."""
    said: List[List[str]] = field(default_factory=list)
    whole: bool = True
    spends: str = ""   # what the scorer itself used that may cost money


def listening(fn: Callable, meter: Any) -> Tuple[Callable, Answers, List[int]]:
    """``(the function, what it answers, [the model calls it made])``: the scorer calls it as before. Something with more to it than being called is handed on as it is, and nothing is kept."""
    heard, calls = Answers(), [0]
    if not (inspect.isfunction(fn) or inspect.ismethod(fn)) or getattr(fn, "__dict__", None):
        heard.whole = False
        return fn, heard, calls

    size = [0]

    @functools.wraps(fn)
    def told(*args: Any, **options: Any) -> Any:
        asked, before = exact([list(args), options]) if heard.whole else "", meter.calls
        done = False
        try:
            with watching():       # what it reads and reaches is its own, not the scorer's
                answer = fn(*args, **options)
            done = True
        finally:
            calls[0] += meter.calls - before
            heard.whole = heard.whole and done
        said = exact(answer) if asked and heard.whole else ""
        size[0] += len(asked) + len(said)
        heard.whole = heard.whole and bool(asked and said) and size[0] <= MOST
        if heard.whole:
            heard.said.append([asked, said])
        return answer
    return told, heard, calls


def folder(config: Config) -> str:
    return str(config.root / ".esoi_cache")


def keep(config: Config, component: str, impl: str, case_id: str, run_id: str, heard: Answers) -> None:
    """Keep the answers of a case that ran, when all of them can be kept."""
    if not config.cache or not heard.whole or not heard.said:
        return
    try:
        reuse.record(f"answers of {component}", case_id, impl, run_id, {"said": heard.said, "spends": heard.spends}, directory=folder(config))
    except OSError:   # a folder that can't be written: the case is run again when its scorer changes
        return


def kept(config: Config, component: str, impl: str, case_id: str, run_id: str) -> Optional[Dict[str, Any]]:
    return reuse.lookup(f"answers of {component}", case_id, impl, run_id, directory=folder(config))["outputs"] if config.cache else None


def replay(said: List[List[str]]) -> Callable:
    """The implementation as it answered then: each call gets the next kept answer to the same question."""
    left = [list(one) for one in said]

    def answer(*args: Any, **options: Any) -> Any:
        asked = exact([list(args), options])
        at = next((i for i, (question, _) in enumerate(left) if question == asked), None)
        if at is None:
            raise NotKept("the changed scorer asks something else than the one before")
        return json.loads(left.pop(at)[1])
    return answer


@dataclass(frozen=True)
class Again:
    """A case to score again: the row it had, with what its run cost, and the answers."""
    row: Dict[str, Any]
    said: List[List[str]]
    noted: Dict[str, Any] = field(default_factory=dict)   # what the case read then, which still holds
    costly: bool = False                                  # running the implementation again may cost money, and nobody asked for it
    spends: str = ""


def scored_again(scorer: Callable, case: Dict[str, Any], again: Again) -> Dict[str, Any]:
    """The case's row by the scorer as it is now, with the calls, tokens and seconds of the run that gave the answers. Raises ``NotKept``."""
    row = dict(scorer(replay(again.said), case))
    spent = {key: again.row.get(key) or 0 for key in ("calls", "tokens_in", "tokens_out", "seconds", "cost")}
    return {**row, **spent, "id": case["id"], "area": case.get("area")}


def scorer_spends(score: Any, live: bool) -> str:
    """Why the scorer of today may call a model, from its own ``PAID = True`` or its code, or ''. Another program counts only in a ``live`` run: any other run refuses to start a model's command (``OfflineGuard``)."""
    from esoi.runtime.implementation_selection.settings import varying
    if getattr(score, "PAID", False) is True:
        return "score.py declares PAID = True"
    try:
        why = varying(score.score_case)
    except Exception:   # code that can't be read says nothing here
        return ""
    return f"score.py uses {why}" if spends_money(why, live) else ""


def spends_money(why: str, live: bool) -> bool:
    return why.startswith(SPENDS) and (live or not why.startswith("another program"))


class NotRescored(RunError):
    """The scorer changed, and scoring again may cost money, which a person decides."""


def to_score_again(run: Any, older: Dict[str, Dict[str, Any]], score: Any, spends: bool, asked: bool) -> Tuple[Dict[str, Again], str]:
    """``(the cases to score again from their kept answers, what to say)`` among the ``older`` ones, which another scorer scored and which hold otherwise. The rest is run again. When the scorer, or running
    the implementation, may cost money, a person has to ask for it (``NotRescored``). ``run`` is the ``Target``."""
    if not older:
        return {}, ""
    held = {cid: found for cid, row in older.items() if (found := kept(run.config, run.component, run.impl, cid, row["run_id"]))}
    again = {cid: Again(older[cid], one["said"], older[cid].get("noted") or {}, spends and not asked, one["spends"]) for cid, one in held.items()}
    missing = len(older) - len(held)
    judge = scorer_spends(score, spends) or next((f"it used {one['spends']} before" for one in held.values() if spends_money(one["spends"], spends)), "")
    changed = f"The scorer of {run.component} changed since {amount(len(older), 'case')} of {run.impl} {'was' if len(older) == 1 else 'were'} scored"
    parts = ([f"{amount(len(held), 'kept answer')} scored again without running {run.impl}"] if held else []) + (
        [f"{amount(missing, 'case')} run again, because the answers are not kept here (they come from another machine or an older esoi, or are no plain data)"] if missing else [])
    does = " and ".join(parts)
    if not asked and (judge or (missing and spends)):
        why = f"the scorer may call a model: {judge}" if judge else f"running {run.impl} may cost money"
        raise NotRescored(f"{changed}. Nothing was run, because {why}. Add --rescore to get: {does}")
    return again, f"{changed}: {does}"
