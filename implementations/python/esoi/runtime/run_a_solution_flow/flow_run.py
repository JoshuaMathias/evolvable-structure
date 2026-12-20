"""Run a solution flow: an intent's flow, written as data in ``flow.json`` in its folder, run step by step; ``esoi run-flow INTENT`` (a dry run unless ``--apply``; a dry run never calls anything).

The flow is data, not a template field (a template field is the author's to approve): ``{"inputs": {...}, "budget": {"calls": N, "tokens": N, "cost": N, "seconds": N}, "steps": [...]}``.
A step is one of: ``{"id", "call": SOLUTION_ID, "input": EXPR, "as": NAME, "estimate": {"tokens": N, "cost": N, "seconds": N}}`` (a call through ``esoi.run``), ``{"id", "bind": {NAME: EXPR}}``
(named values from expressions), ``{"id", "if": EXPR, "then": [...], "else": [...]}``, ``{"id", "for_each": EXPR, "as": NAME, "do": [...]}`` and ``{"id", "repeat_until": EXPR, "max": N, "do": [...]}``.
Every expression is evaluated by ``conditions.evaluate`` over the named values bound so far.

What is checked, exactly. BEFORE a call: the ``calls`` cap (one more call than the cap stops the run); the ``seconds`` cap, against the seconds already spent plus the step's ``estimate``
(else the seconds the same step took last time); the ``tokens`` and ``cost`` caps, against what is already spent plus the step's ``estimate`` (else what the same step reported last time). A cap that
is passed stops the run with the outcome ``budget-out`` (what was done, what remains, what was spent) before the call is made. AFTER a call: ``tokens`` and ``cost`` are added from the ``usage`` the
result reports; a call whose result reports no usage while a ``tokens`` or ``cost`` cap is set stops the run with the outcome ``budget-unmeasurable``, because the cap cannot be kept; nothing
is ignored silently. A call to a solution whose selected implementation declares ``PAID = True`` is refused (the outcome ``paid-refused``) unless the run was given ``--paid-ok``. A
``repeat until`` that reaches its maximum ends with ``limit-reached`` (data, not an exception); a failed call is a failure record and the outcome ``failed``.

Each call's output is kept by its step id and the iteration indexes of the loops around it, and by the code digest of the solution's selected implementation: every iteration of a ``for each`` and a
``repeat until`` is kept, a rerun skips (and does not re-pay) every iteration whose input and code are unchanged, and a change of implementation makes the call run again. The run is recorded in
``.esoi_cache/flow_runs/<intent>.json``."""
from __future__ import annotations

import shlex

import hashlib
import json
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.structure.intent_registry import intents

from esoi.runtime.evaluate_a_condition import conditions

from esoi.runtime.run_a_solution_flow import run_records
from esoi.structure.intent_registry.config import Config

DEFAULT_MAX_ITERATIONS = 5
CAPS = ("calls", "tokens", "cost", "seconds")
MEASURED_BY_USAGE = ("tokens", "cost")
RUNNER_OWN = ("evaluate-a-condition",)   # solutions the runner itself carries out (`if`, `repeat_until`, `bind`): a flow does not call them, so a call is refused, not paused


GRAMMAR = """A flow is data: flow.json in an intent's folder, {"inputs": {NAME: VALUE}, "budget": {"calls": N}, "steps": [STEP, ...]}. Every step has an "id" and exactly one of these keys:
  bind        {"id": "b", "bind": {"total": "n + 1"}}                                                  set names from expressions
  if          {"id": "i", "if": "n > 2", "then": [STEP], "else": [STEP]}                                a condition; "else" is optional
  for_each    {"id": "f", "for_each": "items", "as": "item", "do": [STEP]}                              once per item of a list
  repeat_until {"id": "r", "repeat_until": "n > 5", "max": 3, "do": [STEP]}                             repeat the steps until the condition holds, at most "max" times, then stop and ask the owner
  pause       {"id": "p", "pause": "Keep it?", "show": "item", "choices": [{"id": "yes"}, {"id": "no"}], "role": "owner"}   wait for a person: `esoi run-flow INTENT --answer STEP=ANSWER --apply`; "role" (optional) is who is asked: "owner" (the intent's first owner, the default) or a person's key, and the question is an open act for them in `esoi pending --person KEY`
  ask_model   {"id": "a", "ask_model": "'Group these'", "data": "items"}                               ESOI_ASK_MODEL=module:function answers, else a person does
  call        {"id": "c", "call": "solution-id", "input": "{'name': who}", "as": "out"}                  call a solution of the project (or a library solution: a model or a person applies it)
`esoi flow new INTENT [--template loop|converge]` writes a valid starter (loop: a bind, a repeat_until with a max, an if). A number written as a string in the inputs ("1") is read as the number 1.
A model for the ask_model steps (Claude Code subscription, no API key): `ESOI_ASK_MODEL=esoi.ask_model_claude:ask`; for free words mapped to a candidate: `ESOI_CLASSIFIER=esoi.ask_model_claude:classify`. Each answer counts as one call and times out at 120 seconds; `ESOI_CLAUDE_BIN` and `ESOI_CLAUDE_MODEL` name the CLI and model.
An expression is a string in a small safe language (names, numbers, strings, comparisons, and, or, not, + - * /, [..], {..}); a bare string such as 'text' needs its own quotes."""


def all_steps(steps: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Every step of a flow, nested ones too, in order."""
    out: List[Dict[str, Any]] = []
    for st in steps or []:
        out.append(st)
        for part in ("then", "else", "do"):
            if isinstance(st.get(part), list):
                out += all_steps(st[part])
    return out


def budget_listing(steps: List[Dict[str, Any]], cap: Optional[float], depth: str = "", config: Optional[Config] = None, loops: int = 0) -> List[str]:
    """What each step costs against the ``calls`` cap, and where a run with that cap would stop: nothing is run or written. Only a model call (an ask_model step with a model arm set, or a call to code) counts; a
    pause, and an ask_model step with no arm, is a person answering and costs 0 calls. A loop body is counted once and said to repeat."""
    import os
    lines: List[str] = []
    counter = [0]
    arm = bool(os.environ.get("ESOI_ASK_MODEL", "").strip())

    def visit(sts: List[Dict[str, Any]], note: str) -> None:
        for st in sts:
            sid = st.get("id", "?")
            has_code = True
            if "call" in st and config is not None:   # a call to a solution with no code declared is applied by a person (or the model arm), not run
                try:
                    from esoi.runtime.implementation_selection import selection_cascade, selection_registry
                    has_code = bool(selection_cascade.names(st["call"], dict(os.environ, **{selection_registry.ROOT_ENV: str(config.root)}))) or bool(project_runner_for(config))
                except Exception:
                    has_code = False
            if "pause" in st or ("ask_model" in st and not arm) or ("call" in st and not has_code and not arm):
                lines.append(f"  step {sid}: person answers (0 calls)" + ("" if "pause" in st else "; no model arm is set (ESOI_ASK_MODEL), so a person answers") + note)
            elif "call" in st or "ask_model" in st:
                times = loops if (loops and "inside a loop" in note) else 1   # --max-iterations: a loop body is counted that many times
                for _ in range(times):
                    counter[0] += 1
                    stops = cap is not None and counter[0] > cap
                    lines.append(f"  step {sid}: {'call ' + st['call'] if 'call' in st else 'model call'}: model call {counter[0]} of the cap{note}" + (f"  <- a run with calls={cap:g} stops BEFORE this step (budget-out)" if stops and counter[0] == int(cap) + 1 else ""))
            for part in ("then", "else", "do"):
                if isinstance(st.get(part), list):
                    visit(st[part], note + (" (inside a loop: repeats per item or iteration)" if part == "do" and not note else note))
    visit(steps, "")
    counted = sorted({("ask_model" if "ask_model" in st else "call") for st in all_steps(steps) if ("call" in st and any("model call" in l and f"step {st.get('id', '?')}:" in l for l in lines)) or ("ask_model" in st and any("model call" in l and f"step {st.get('id', '?')}:" in l for l in lines))})
    not_counted = sorted({("pause" if "pause" in st else "ask_model (no model arm)" if "ask_model" in st else "call (no code, applied by a person)") for st in all_steps(steps) if any(f"step {st.get('id', '?')}: person answers" in l for l in lines)})
    lines.insert(0, f"  counted against the calls cap: {', '.join(counted) or 'nothing'}; not counted: {', '.join(not_counted) or 'nothing'}")
    if counter[0] == 0:
        lines.append("  total: 0 model calls" + ("; no model calls are made here, so no cap can stop the run: a person answers every judgment" if cap is not None else "") + f" (set ESOI_ASK_MODEL, or run with --simulate-calls to see a cap stop)")
    else:
        lines.append(f"  total: {counter[0]} model call(s) when every loop body runs once" + (f"; with calls={cap:g} the run {'completes' if counter[0] <= cap else 'stops at call ' + str(int(cap) + 1)}" if cap is not None else ""))
    return lines


def offer_pending(config: Config, intent_id: str, pause: Dict[str, Any], outcome: str) -> Optional[Dict[str, str]]:
    """Write the paused question to the interaction store as an open act for the intent's owner (the first one listed), with the exact command for each answer."""
    try:
        from esoi.structure.intent_registry import intents as intents_module
        from esoi.structure.intent_registry.place_intent import owners_of
        from esoi.structure.intent_registry.record_the_latest_interaction import interactions
        found = next((i for i in intents_module.discover(config) if i.intent_id == intent_id), None)
        owners = owners_of(found) if found else []
        role = str(pause.get("role") or "owner")
        person = (owners[0] if owners else "owner") if role == "owner" else role   # "owner" is the intent's first owner; any other role is the person key it names
        choices = [{"id": c["id"], "label": c.get("label", c["id"]), "command": f"esoi run-flow {intent_id} --answer {pause['step']}={c['id']} --apply"} for c in pause.get("choices", [])] or \
                  [{"id": "TEXT", "label": "your answer in words", "command": f"esoi run-flow {intent_id} --answer {pause['step']}=TEXT --apply"}]
        act = {"kind": outcome, "question": pause["question"], "choices": choices, "holder": {"type": "person", "name": person},
               "text": f"{pause['question']} Answer with: " + "; ".join(f"{c['id']}: `{c['command']}`" for c in choices)}
        entry = interactions.offer(config, person, intent_id, act)
        return {"id": entry["id"], "person": person}
    except Exception:
        return None


def close_pending(config: Config, intent_id: str) -> None:
    """The flow went past its question: the open act written for the intent's owner is answered."""
    try:
        from esoi.structure.intent_registry import intents as intents_module
        from esoi.structure.intent_registry.place_intent import owners_of
        from esoi.structure.intent_registry.record_the_latest_interaction import interactions
        found = next((i for i in intents_module.discover(config) if i.intent_id == intent_id), None)
        person = (owners_of(found) or ["owner"])[0] if found else "owner"
        store = interactions.store_for(config)
        record = store.load(person)
        changed = False
        for a in record.get("acts", []):
            if a.get("scope") == intent_id and a.get("status") in ("open", "deferred") and a.get("act", {}).get("kind") in ("waiting-for-person", "limit-reached"):
                a.update(status="answered", answered=interactions.now(), answer="the flow went on")
                changed = True
        if changed:
            record["revision"] += 1
            store.save(person, record)
    except Exception:
        pass


def project_runner_for(config: Config):
    """The project's own `run` when its package exposes one (what a flow call reaches first)."""
    import importlib
    import sys
    package = getattr(config, "package", "") or ""
    if not package or package == "esoi":
        return None
    if str(config.root) not in sys.path:
        sys.path.insert(0, str(config.root))
    try:
        return getattr(importlib.import_module(package), "run", None)
    except ImportError:
        return None


def flow_problems(flow: Any) -> List[str]:
    """Plain messages, each naming the step and field, for a flow.json that cannot run; empty when it can."""
    if not isinstance(flow, dict):
        return ["flow.json must be one JSON object with a \"steps\" list"]
    out: List[str] = []
    if not isinstance(flow.get("steps"), list):
        return ["flow.json: \"steps\" must be a list of steps"]
    kinds = ("bind", "if", "for_each", "repeat_until", "pause", "ask_model", "call")

    def walk(steps: Any, where: str) -> None:
        if not isinstance(steps, list):
            out.append(f"{where} must be a list of steps")
            return
        for n, st in enumerate(steps):
            sid = st.get("id", f"#{n + 1}") if isinstance(st, dict) else f"#{n + 1}"
            here = f"step {sid}"
            if not isinstance(st, dict):
                out.append(f"{here}: a step is an object like {{\"id\": \"b\", \"bind\": {{...}}}}, not {type(st).__name__}")
                continue
            found = [k for k in kinds if k in st]
            if len(found) != 1:
                out.append(f"{here}: needs exactly one of {', '.join(kinds)} (it has {', '.join(found) or 'none'})")
                continue
            k = found[0]
            allowed = {"bind": {"id", "bind"}, "if": {"id", "if", "then", "else"}, "for_each": {"id", "for_each", "as", "do"}, "repeat_until": {"id", "repeat_until", "max", "do"},
                       "pause": {"id", "pause", "show", "choices", "as", "role", "question"}, "ask_model": {"id", "ask_model", "data", "question", "as"}, "call": {"id", "call", "input", "as", "estimate"}}[k]
            if unknown := sorted(set(st) - allowed):
                out.append(f"step {sid}: a {k} step has no key {', '.join(repr(u) for u in unknown)}; the keys it has are {', '.join(sorted(allowed))}")
            if k == "pause" and "role" in st and not isinstance(st["role"], str):
                out.append(f"step {sid}: \"role\" must be a person's key or \"owner\", not {type(st['role']).__name__}")
            if k == "bind" and not isinstance(st["bind"], dict):
                out.append(f"{here}: \"bind\" must be an object of name: expression, not {type(st['bind']).__name__}")
            if k in ("if", "for_each", "repeat_until", "ask_model", "call") and not isinstance(st[k], str):
                out.append(f"{here}: \"{k}\" must be a string, {'a condition' if k in ('if', 'repeat_until') else 'an expression or an id'}, not {type(st[k]).__name__}")
            if k == "if":
                for part in ("then", "else"):
                    if part in st:
                        walk(st[part], f"{here}: \"{part}\"")
                if "then" not in st:
                    out.append(f"{here}: \"if\" needs a \"then\" list")
            if k in ("for_each", "repeat_until"):
                if "do" not in st:
                    out.append(f"{here}: \"{k}\" needs a \"do\" list")
                else:
                    walk(st["do"], f"{here}: \"do\"")
            if k == "for_each" and not isinstance(st.get("as", "item"), str):
                out.append(f"{here}: \"as\" must be a name")
            if k == "repeat_until" and "max" in st and not isinstance(st["max"], int):
                out.append(f"{here}: \"max\" must be a whole number")
    walk(flow["steps"], "flow.json")
    return out


class Stop(Exception):
    """Ends the walk with an outcome that is data (not a failure of the program)."""

    def __init__(self, outcome: str, why: str) -> None:
        super().__init__(why)
        self.outcome, self.why = outcome, why


def selected_artifacts(config: Config, solution_id: str) -> List[Path]:
    """The files of the selected implementation of a solution, from the specifications (the project's, else this library's)."""
    from esoi.structure.intent_registry import config as config_module, registry as registry_module
    from esoi.structure.intent_registry.tables import ids
    loaded, root = registry_module.load(config), Path(config.root)
    if not any(r.get("solution_id") == solution_id for r in loaded.every_solution()):   # a solution of this library: its specifications and files are beside its code
        try:
            import esoi
            found = config_module.load(Path(esoi.__file__).resolve().parent)
            lib = found[0] if isinstance(found, tuple) else found
            loaded, root = registry_module.load(lib), Path(lib.root)
        except Exception:
            return []
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), None)
    if row is None:
        return []
    chosen = (row.get("selected") or "").strip()
    out: List[Path] = []
    for imp in loaded.implementations:
        if imp.get("solution_id") == solution_id and (not chosen or imp.get("implementation_id", "").split(":", 1)[-1] == chosen):
            out += [root / a.split("::")[0].strip() for a in ids(imp.get("artifacts", ""))]
    return [p for p in out if p.is_file()]


def spec_row(config: Config, solution_id: str) -> Optional[Dict[str, str]]:
    """The specification row of a solution of the project, else of this library (its approach tells a model or a person what applying it means)."""
    from esoi.structure.intent_registry import config as config_module, registry as registry_module
    for conf in (config, None):
        try:
            if conf is None:
                import esoi
                found = config_module.load(Path(esoi.__file__).resolve().parent)
                conf = found[0] if isinstance(found, tuple) else found
            row = next((r for r in registry_module.load(conf).every_solution() if r.get("solution_id") == solution_id), None)
        except Exception:
            row = None
        if row is not None:
            return row
    return None


def code_digest(config: Config, solution_id: str) -> str:
    """A digest of the code of the solution's selected implementation: a change of it makes a kept call run again."""
    return hashlib.sha256(b"".join(p.read_bytes() for p in selected_artifacts(config, solution_id))).hexdigest()[:12]


def is_paid(config: Config, solution_id: str) -> bool:
    from esoi.optimization.when_metrics_are_run.paid_gating import declares_paid
    return any(declares_paid(p) for p in selected_artifacts(config, solution_id))


def flow_of(config: Config, intent_id: str) -> Tuple[Optional[Dict[str, Any]], str]:
    found = next((i for i in intents.discover(config) if i.intent_id == intent_id), None)
    if found is None:
        return None, f"{intent_id!r} is not an intent here"
    path = found.folder / "flow.json"
    if not path.is_file():
        return None, f"{intent_id} has no flow: write {path.relative_to(config.root)} (see `esoi run-flow --help`)"
    try:
        return json.loads(path.read_text(encoding="utf-8")), ""
    except ValueError as error:
        return None, f"{path.relative_to(config.root)} is not JSON: {error}"


def outline(steps: List[Dict[str, Any]], depth: int = 0) -> List[str]:
    """The steps a run would take, one line each, nested."""
    pad, lines = "  " * depth, []
    for s in steps:
        sid = s.get("id", "?")
        if "call" in s:
            lines.append(f"{pad}{sid}: call {s['call']} with {s.get('input', 'nothing')} (only if its input changed since the recorded run), bind {s.get('as', '-')}")
        elif "pause" in s or "ask_model" in s:
            lines.append(f"{pad}{sid}: {'pause for a person' if 'pause' in s else 'ask the model arm (a person if none)'}: {s.get('pause') or s.get('question') or str(s.get('ask_model', '')).strip(chr(39) + chr(34))}")
        elif "bind" in s:
            lines.append(f"{pad}{sid}: bind " + ", ".join(f"{k} = {v}" for k, v in s["bind"].items()))
        elif "if" in s:
            lines += [f"{pad}{sid}: if {s['if']}", f"{pad}  then:"] + outline(s.get("then", []), depth + 2) + ([f"{pad}  else:"] + outline(s["else"], depth + 2) if s.get("else") else [])
        elif "for_each" in s:
            lines += [f"{pad}{sid}: for each {s.get('as', 'item')} in {s['for_each']}"] + outline(s.get("do", []), depth + 1)
        elif "repeat_until" in s:
            lines += [f"{pad}{sid}: repeat until {s['repeat_until']} (at most {s.get('max', DEFAULT_MAX_ITERATIONS)} times; at the limit: stop and ask the owner)"] + outline(s.get("do", []), depth + 1)
    return lines


class Run:
    def __init__(self, config: Config, intent_id: str, flow: Dict[str, Any], budget: Dict[str, float], prior: Dict[str, Any], paid_ok: bool = False) -> None:
        self.config, self.intent, self.flow, self.prior, self.paid_ok = config, intent_id, flow, prior, paid_ok
        self.index: List[int] = []          # the iteration indexes of the loops around the step being run
        self.loops_open: List[str] = []     # the loop steps around it
        self.loop_calls: Dict[str, set] = {}  # loop id -> the call step ids inside it
        self.finished_loops: set = set()
        self.current: List[str] = []
        def number(v: Any) -> Any:   # an input written as "1" in the JSON is the number 1 when it looks like one, so a condition can compare it
            if isinstance(v, str):
                try:
                    return int(v)
                except ValueError:
                    try:
                        return float(v)
                    except ValueError:
                        return v
            return v
        self.values: Dict[str, Any] = {k: number(v) for k, v in dict(flow.get("inputs", {})).items()}
        caps = {k: v for k, v in (flow.get("budget") or {}).items() if k in CAPS}
        for key, value in budget.items():
            caps[key] = value   # the cap named for this run (--budget) replaces the flow's own, lower or higher: whoever runs it decides
        self.caps, self.spent = caps, {k: 0.0 for k in CAPS}
        self.steps: List[Dict[str, Any]] = []
        self.conditions: List[Dict[str, Any]] = []
        self.loops: List[Dict[str, Any]] = []
        self.outputs: Dict[str, Any] = {}
        self.todo: List[str] = []
        self.answers: Dict[str, Any] = dict(prior.get("answers") or {})   # what a person (or the caller's model arm) answered at a pause or ask-model step, keyed by step and iteration
        self.pause: Dict[str, Any] = {}
        self.last_solution = ""
        self.max_iterations = 0

    def expr(self, expression: str, where: str) -> Any:
        try:
            got = conditions.evaluate(expression, self.values)
        except TypeError as error:   # text compared with a number, and the like: a plain message naming the step and what the names hold
            held = ", ".join(f"{n} = {self.values[n]!r}" for n in self.values if n in expression)
            raise Stop("failed", f"{where}: the condition `{expression}` mixes kinds of value ({error}); {held or 'the names hold'}: write a number without quotes in the inputs, or compare text with text")
        if got["findings"]:
            raise Stop("failed", f"{where}: {'; '.join(got['findings'])}")
        return got["result"], got["names_read"]

    def walk(self, steps: List[Dict[str, Any]]) -> None:
        for s in steps:
            sid = s.get("id", "?")
            if "bind" in s:
                for name, expression in s["bind"].items():
                    self.values[name] = self.expr(expression, f"{sid}.{name}")[0]
                self.steps.append({"id": sid, "kind": "bind", "ran": True})
            elif "if" in s:
                result, names = self.expr(s["if"], sid)
                branch = "then" if result else "else"
                self.conditions.append({"step": sid, "expression": s["if"], "names_read": names, "result": bool(result), "branch": branch})
                self.walk(s.get(branch, []))
            elif "for_each" in s:
                items = self.expr(s["for_each"], sid)[0]
                self.loops_open.append(sid)
                for position, item in enumerate(list(items)):
                    self.values[s.get("as", "item")] = item
                    self.index.append(position)
                    self.walk(s.get("do", []))
                    self.index.pop()
                self.loops_open.pop()
                self.finished_loops.add(sid)
                self.steps.append({"id": sid, "kind": "for_each", "ran": True, "count": len(list(items))})
            elif "repeat_until" in s:
                base = int(self.max_iterations or s.get("max", DEFAULT_MAX_ITERATIONS))   # --max-iterations replaces the step's own max for this run
                limit, n = base, 0
                self.loops_open.append(sid)
                while True:
                    if self.expr(s["repeat_until"], sid)[0]:
                        self.loops.append({"step": sid, "stopping_rule": s["repeat_until"], "iterations": n, "stopped": "rule-met"})
                        self.loops_open.pop()
                        self.finished_loops.add(sid)
                        break
                    if n >= limit:
                        slot = sid + "".join(f"@{i}" for i in self.index)
                        answer = str(self.answers.get(slot, "")).strip().lower()
                        if answer == "continue" and limit == base:   # the owner said go on: up to twice the limit
                            limit *= 2
                            continue
                        if answer in ("stop", "accept") or (answer == "continue" and limit > base):   # the owner accepted where it stands (or went on as far as allowed): the flow goes past the loop
                            self.loops.append({"step": sid, "stopping_rule": s["repeat_until"], "iterations": n, "stopped": "accepted by the owner"})
                            self.loops_open.pop()
                            self.finished_loops.add(sid)
                            break
                        self.loops.append({"step": sid, "stopping_rule": s["repeat_until"], "iterations": n, "stopped": "limit-reached", "limit": limit, "then": "stop and ask the owner"})
                        self.pause = {"step": slot, "question": f"the rule `{s['repeat_until']}` was not met after {n} iteration(s): go on (up to twice the limit) or stop here?", "shown": None,
                                      "choices": [{"id": "continue", "label": f"go on, up to {2 * base} iterations"}, {"id": "stop", "label": "accept where it stands and go on past the loop"}]}
                        raise Stop("limit-reached", f"{sid}: the rule `{s['repeat_until']}` was not met after {limit} iteration(s); the owner is asked: `esoi run-flow {self.intent} --answer {slot}=continue|stop --apply`")
                    self.index.append(n)
                    self.walk(s.get("do", []))
                    self.index.pop()
                    n += 1
            elif "call" in s:
                self.call(s)
            elif "pause" in s or "ask_model" in s:
                self.judge(s)
            else:
                raise Stop("failed", f"{sid}: a step is a call, bind, if, for_each, repeat_until, pause or ask_model")

    def judge(self, s: Dict[str, Any], prompt: str = "", data: Any = None) -> None:
        """A judgment step. ``pause``: stop with the outcome ``waiting-for-person`` until a person answers (`esoi run-flow INTENT --answer STEP=ANSWER --apply`), then bind the answer to ``as`` and go on.
        ``ask_model``: hand the prompt and the data to the caller's arm (``ESOI_ASK_MODEL=module:function``, called as ``function(prompt, data)``; refused unless approved when it declares PAID);
        with no arm, or a refused one, it is a pause with the same data and question. An answer is kept per step and iteration, so a resumed run does not ask again."""
        sid = s.get("id", "?")
        slot = sid + "".join(f"@{i}" for i in self.index)
        name = s.get("as", sid)
        offered = [c["id"] for c in s.get("choices", []) if isinstance(c, dict) and "id" in c]
        if slot in self.answers and offered and str(self.answers[slot]) not in offered and "pause" in s:   # an answer must be one of the choices the pause offers
            bad = self.answers.pop(slot)
            raise Stop("invalid-answer", f"{slot}: {bad!r} is not one of the choices: {', '.join(offered)} (`esoi run-flow {self.intent} --answer {slot}=CHOICE --apply`)")
        if slot in self.answers:
            self.values[name] = self.answers[slot]
            self.steps.append({"id": slot, "kind": "pause" if "pause" in s else "ask_model", "ran": False, "skipped": "answered"})
            return
        question = s.get("pause") or s.get("question") or f"{sid}: a judgment is needed"
        shown = self.value_of(s["show"], f"{sid}.show") if "show" in s else (self.value_of(s["data"], f"{sid}.data") if "data" in s else data)
        if "ask_model" in s:
            prompt = prompt or str(self.value_of(s["ask_model"], f"{sid}.ask_model"))
            data = shown
            answered, note = self.ask_arm(prompt, data, sid)
            if note is None:
                self.answers[slot] = answered
                self.values[name] = answered
                self.steps.append({"id": slot, "kind": "ask_model", "ran": True})
                return
            question = f"{question} ({note})"
        choices = [{"id": c["id"], "label": c.get("label", c["id"])} for c in s.get("choices", [])]
        self.pause = {"step": slot, "question": question, "shown": shown, "prompt": prompt, "choices": choices, "role": s.get("role", "")}
        raise Stop("waiting-for-person", f"{slot}: {question}")

    def ask_arm(self, prompt: str, data: Any, sid: str = "ask") -> Tuple[Any, Optional[str]]:
        """``(answer, None)`` from the caller's model arm, or ``(None, why it did not answer)``: no arm named, not loadable, or PAID and not approved."""
        import importlib
        import os
        spec = os.environ.get("ESOI_ASK_MODEL", "").strip()
        if not spec:
            return None, "no model arm is set (ESOI_ASK_MODEL=module:function), so a person answers"
        module, _, name = spec.partition(":")
        try:
            fn = getattr(importlib.import_module(module), name)
            if not self.paid_ok and __import__("esoi.optimization.when_metrics_are_run.paid_gating", fromlist=["x"]).declares_paid(Path(importlib.import_module(module).__file__)):
                return None, f"the arm {spec} is declared PAID = True and the run was not given --paid-ok, so a person answers"
        except (ImportError, AttributeError) as error:
            return None, f"the arm {spec} cannot be loaded ({error}), so a person answers"
        self.spend_check(sid, "", {}, {})   # a model call counts against the calls cap like any call: the run stops before the one that would pass it
        self.spent["calls"] += 1
        return fn(prompt, data), None

    def value_of(self, spec: Any, where: str) -> Any:
        """The value of a step's ``input``: a string is an expression; an object has each of its values evaluated the same way; a list each of its items; a number, a boolean or null is itself."""
        if isinstance(spec, str):
            return self.expr(spec, where)[0]
        if isinstance(spec, dict):
            return {str(k): self.value_of(v, f"{where}.{k}") for k, v in spec.items()}
        if isinstance(spec, list):
            return [self.value_of(v, f"{where}[{i}]") for i, v in enumerate(spec)]
        if spec is None or isinstance(spec, (int, float, bool)):
            return spec
        raise Stop("failed", f"{where}: an input is an expression (a string), an object or list of them, or a plain number, boolean or null; not {type(spec).__name__}")

    def spend_check(self, sid: str, key: str, estimate: Dict[str, float], last: Dict[str, float]) -> None:
        """Before a call: the caps against what is spent plus the estimate (the step's own, else what it reported last time)."""
        if "calls" in self.caps and self.spent["calls"] + 1 > self.caps["calls"]:
            raise Stop("budget-out", f"{sid}: the next call would pass the cap of {self.caps['calls']:g} call(s)")
        for cap in ("seconds", "tokens", "cost"):
            if cap in self.caps:
                need = float(estimate.get(cap, last.get(cap, 0)) or 0)
                if self.spent[cap] + need > self.caps[cap]:
                    raise Stop("budget-out", f"{sid}: {cap} {self.spent[cap]:g} spent and about {need:g} more would pass the cap of {self.caps[cap]:g}")

    def project_runner(self):
        """The project's own ``run`` (its package exposes ``run = entry.runner(<its Assembler>)``), imported with the project root on the path: a flow calls the solutions declared in the project, not only esoi's own."""
        import importlib
        import sys
        package = getattr(self.config, "package", "") or ""
        if not package or package == "esoi":
            return None
        root = str(self.config.root)
        if root not in sys.path:
            sys.path.insert(0, root)
        try:
            return getattr(importlib.import_module(package), "run", None)
        except ImportError:
            return None   # the call then says the solution has no interface, naming the project and its package

    def call(self, s: Dict[str, Any]) -> None:
        sid, solution = s.get("id", "?"), s["call"]
        self.last_solution = solution
        slot = sid + "".join(f"@{i}" for i in self.index)   # the step id and the iteration indexes: every iteration is kept
        for loop in self.loops_open:
            self.loop_calls.setdefault(loop, set()).add(sid)
        value = self.value_of(s["input"], f"{sid}.input") if "input" in s else None
        key = run_records.digest([solution, value, code_digest(self.config, solution)])   # the input and the code of the selected implementation
        before = (self.prior.get("outputs") or {}).get(slot)
        if before and before.get("input_hash") == key:
            self.outputs[slot] = before
            self.values[s.get("as", sid)] = before["output"]
            self.steps.append({"id": slot, "kind": "call", "ran": False, "skipped": "input and code unchanged", "input_hash": key})
            return
        self.current = [sid]
        if is_paid(self.config, solution) and not self.paid_ok:
            raise Stop("paid-refused", f"{sid}: {solution} is declared PAID = True; run it with --paid-ok only when the spend is approved")
        self.spend_check(sid, key, s.get("estimate") or {}, (before or {}).get("spent") or {})
        import esoi
        runner = self.project_runner() or esoi.run
        started = time.time()
        try:
            result = runner(solution, value)
        except Exception as error:   # a failed call is a record and an outcome, and `esoi next` returns the recovery
            if getattr(error, "code", "") == "no-entry" or "neither a solution nor an intent" in str(error):   # no code to call: a library solution is applied by a model or a person from its specification
                row = spec_row(self.config, solution) if solution not in RUNNER_OWN else None
                if row is not None:
                    self.judge({"id": sid, "pause": f"apply {row.get('name') or solution} ({solution}) to the data shown", "as": s.get("as", sid), "ask_model": json.dumps(
                        f"Apply the solution {solution}: {row.get('purpose', '')} Approach: {row.get('approach', '')} Inputs: {row.get('inputs', '')} Outputs: {row.get('outputs', '')}"), "data": s.get("input", "None")})
                    return
            if getattr(error, "code", "") == "no-entry":   # not a failure of a run: the solution has no interface to call
                raise Stop("failed", f"{sid}: {solution} declares no interface in this project ({self.config.root}, package {self.config.package or "none"}), so `esoi.run` cannot call it (a solution is called only where its code declares it with @solution). "
                           "The condition evaluator is part of the flow runner: write conditions as `if`, `repeat_until` and `bind` steps instead of calling it") from error
            run_records.mark_where(solution, f"flow {self.intent} step {slot}", error, value, self.config.root)
            raise Stop("failed", f"{sid}: {solution} failed: {type(error).__name__}: {error}") from error
        run_records.resolve_failures(solution, self.config.root)
        took = time.time() - started
        usage = result.get("usage") if isinstance(result, dict) else None
        spent_here = {"calls": 1, "seconds": took, "tokens": float((usage or {}).get("tokens", 0) or 0), "cost": float((usage or {}).get("cost", 0) or 0)}
        for cap, amount in spent_here.items():
            self.spent[cap] += amount
        self.outputs[slot] = {"input_hash": key, "output": result, "output_hash": run_records.digest(result), "spent": spent_here}
        self.values[s.get("as", sid)] = result
        self.steps.append({"id": slot, "kind": "call", "ran": True, "input_hash": key, "output_hash": self.outputs[slot]["output_hash"]})
        if usage is None and any(c in self.caps for c in MEASURED_BY_USAGE):   # the cap cannot be kept when the result says nothing about its spend
            raise Stop("budget-unmeasurable", f"{sid}: the result of {solution} reports no usage, so the {'/'.join(c for c in MEASURED_BY_USAGE if c in self.caps)} cap cannot be kept")


def remaining_calls(flow: Dict[str, Any], run: "Run") -> List[str]:
    """The call steps not finished: those not reached, and those inside a loop that did not finish (a looped step is not done after its first item)."""
    done_steps = {st["id"].split("@")[0] for st in run.steps if st.get("kind") == "call"}
    out: List[str] = []

    def visit(steps, inside=()):
        for st in steps:
            sid = st.get("id", "?")
            if "call" in st:
                unfinished_loop = any(lp not in run.finished_loops for lp in inside)
                if sid not in done_steps or unfinished_loop:
                    out.append(sid)
            for key in ("then", "else", "do"):
                visit(st.get(key, []), inside + ((sid,) if key == "do" else ()))
    visit(flow.get("steps", []))
    return out


def run_flow_inner(config: Config, intent_id: str, apply: bool = False, budget: Optional[Dict[str, float]] = None, say=print, paid_ok: bool = False, answers: Optional[Dict[str, str]] = None, simulate: bool = False, max_iterations: int = 0) -> int:
    flow, error = flow_of(config, intent_id)
    if flow is None:
        say(f"esoi: {error}")
        return 2
    if problems := flow_problems(flow):
        for line in problems:
            say(f"esoi: {line}")
        say("The grammar (`esoi learn flows` prints it again):\n" + GRAMMAR)
        return 2
    if answers:   # an answer must be one of the choices the paused step offers (when it offers any)
        recorded_pause = (run_records.flow_record(intent_id, config.root) or {}).get("pause") or {}
        for step, value in answers.items():
            ids = [c["id"] for c in recorded_pause.get("choices", [])] if recorded_pause.get("step") == step else []
            if ids and value not in ids:
                say(f"esoi: {value!r} is not an answer to step {step}; the choices are: {', '.join(ids)} (`esoi run-flow {intent_id} --answer {step}=CHOICE --apply`)")
                return 2
        if not apply:
            say("note: this is a dry run, so the answer is not recorded; add --apply to record it and resume")
    if not apply:
        say(f"would run the flow of {intent_id} (add --apply to run it):")
        for line in outline(flow.get("steps", [])):
            say("  " + line)
        caps = {**{k: v for k, v in (flow.get("budget") or {}).items()}, **(budget or {})}
        say("  budget: " + (", ".join(f"{k} {v:g}" for k, v in caps.items()) if caps else "none"))
        say("what the calls cost against the cap (nothing is run or written):")
        for line in budget_listing(flow.get("steps", []), caps.get("calls"), config=config, loops=max_iterations):
            say(line)
        return 0
    if simulate:   # a free stand-in for the model arm; nothing is recorded: a person sees where the cap stops the flow
        import os
        os.environ["ESOI_ASK_MODEL"] = "esoi.runtime.run_a_solution_flow.simulated_arm:ask"
        say("simulated: every model call is answered by a free placeholder, nothing is recorded or spent")
        prior = {}
    else:
        prior = run_records.flow_record(intent_id, config.root)
    if answers:   # a person's answers to the paused steps: kept, and the run goes on from there
        prior = dict(prior, answers={**(prior.get("answers") or {}), **answers})
    run = Run(config, intent_id, flow, budget or {}, prior, paid_ok)
    run.max_iterations = max_iterations
    import os as _os
    if "calls" in run.caps and not simulate and not _os.environ.get("ESOI_ASK_MODEL", "").strip() and "ask_model" in json.dumps(flow.get("steps", [])):
        say("no model arm is set, so no model call is made and the cap cannot stop this run; to see the stop use --simulate-calls, or set ESOI_ASK_MODEL")
    outcome, why = "done", ""
    try:
        run.walk(flow.get("steps", []))
    except Stop as stop:
        outcome, why = stop.outcome, str(stop)
    if outcome == "failed" and run.last_solution and "declares no interface" not in why:   # a failed step is a failure record too, so `esoi next` returns the recovery act
        try:
            run_records.mark_where(run.last_solution, f"flow {intent_id} step {'/'.join(run.current) or '?'}", RuntimeError(why or "the step failed"), None, config.root)
        except Exception:
            pass
    left = remaining_calls(flow, run)
    done = [s["id"] for s in run.steps if s.get("kind") == "call"]
    record = {"intent": intent_id, "when": run_records.now(), "outcome": outcome, "why": why, "steps": run.steps, "conditions": run.conditions, "loops": run.loops,
              "spent": run.spent, "caps": run.caps, "outputs": {**(prior.get("outputs") or {}), **run.outputs}, "done": done,
              "remaining": left if outcome != "done" else [], "values": run.values, "answers": run.answers, "pause": run.pause if outcome in ("waiting-for-person", "limit-reached") else {}}
    if not simulate:
        run_records.write_flow_record(intent_id, record, config.root)
    say(f"flow of {intent_id}: outcome {outcome}" + (f" ({why})" if why else "") + (" [simulated]" if simulate else ""))
    for s in run.steps:
        say(f"  {s['id']}: " + (("ran" if s.get("ran") else f"kept: {s.get('skipped', '')} (the earlier output is reused)") if s["kind"] == "call" else s["kind"]))
    for c in run.conditions:
        say(f"  condition {c['step']}: {c['expression']} -> {c['result']} (read {', '.join(c['names_read'])}), branch {c['branch']}")
    for lp in run.loops:
        say(f"  loop {lp['step']}: {lp['stopped']} after {lp['iterations']} iteration(s)" + (f", then: {lp['then']}" if lp.get("then") else ""))
    if outcome not in ("waiting-for-person", "limit-reached") and not simulate:
        close_pending(config, intent_id)
    if outcome in ("waiting-for-person", "limit-reached") and run.pause and not simulate:   # the question is an open act for the person it names (the intent's owner), so `esoi pending --person KEY` lists it
        offered = offer_pending(config, intent_id, run.pause, outcome)
        if offered:
            say(f"  open act {offered['id']} for {offered['person']}: `esoi pending --person {shlex.quote(offered['person'])}` lists it")
    if outcome in ("waiting-for-person", "limit-reached"):
        say(f"  question: {run.pause['question']}")
        if run.pause.get("shown") is not None:
            say(f"  shown: {json.dumps(run.pause['shown'], ensure_ascii=False)[:600]}")
        for c in run.pause["choices"] or [{"id": "TEXT", "label": "your answer"}]:
            say(f"  answer {c['id']}: `esoi run-flow {intent_id} --answer {run.pause['step']}={c['id']} --apply`" + (f" ({c['label']})" if c["label"] != c["id"] else ""))
    if outcome == "budget-out":   # the way on from a stopped run: a higher cap, or the owner accepts where it stands
        need = int(run.spent.get("calls", 0)) + max(len(left), 1)
        say(f"  next: raise the cap: `esoi run-flow {intent_id} --budget calls={need} --apply`, or accept where it stands: `esoi accept {intent_id} --why TEXT --by NAME --apply`" + ("  (simulated: nothing was recorded, so accept applies to a real run)" if simulate else ""))
    say(f"  spent: " + ", ".join(f"{k} {v:.1f}" if k == "seconds" else f"{k} {v:g}" for k, v in run.spent.items() if v or k in ("calls", "seconds")) + (f"; remaining calls: {', '.join(record['remaining'])}" if record["remaining"] else ""))
    return 0 if outcome in ("done", "limit-reached", "budget-out", "budget-unmeasurable", "paid-refused", "waiting-for-person") else 2 if outcome == "invalid-answer" else 1



def run_flow(config: Config, intent_id: str, apply: bool = False, budget: Optional[Dict[str, float]] = None, say=print, paid_ok: bool = False, answers: Optional[Dict[str, str]] = None,
             simulate: bool = False, max_iterations: int = 0) -> int:
    """Run (or show) the flow of an intent; a simulated run puts a free placeholder in place of the model arm for its own duration only."""
    import os
    before = os.environ.get("ESOI_ASK_MODEL")
    try:
        return run_flow_inner(config, intent_id, apply, budget, say, paid_ok, answers, simulate, max_iterations)
    finally:
        if simulate:
            if before is None:
                os.environ.pop("ESOI_ASK_MODEL", None)
            else:
                os.environ["ESOI_ASK_MODEL"] = before
