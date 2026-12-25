"""A flow as it is written: where its file is, what it may hold, whether it holds together, and how it reads before it runs. Nothing here runs a step."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.runtime.run_a_solution_flow import kept_values
from esoi.runtime.run_a_solution_flow.called_solution import project_runner_for
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config

DEFAULT_MAX_ITERATIONS = 5
CAPS = ("calls", "tokens", "cost", "seconds")


GRAMMAR = """A flow is a function in flow.py of an intent's folder, or data in flow.json; keep one of them. `esoi flow new INTENT [--template loop|converge]` writes a starter.

As a function, it calls solutions and asks, in plain Python:
  @flow("weekly-plan", budget={"calls": 10})                                    the intent it is the flow of, and its caps; the defaults of the parameters are its inputs (`--input NAME=VALUE`)
  def weekly_plan(goals=("write", "rest")):
      week = plan_week(goals)                                                   call a solution: the selected implementation runs, and its output is kept
      for attempt in at_most(3):                                                a loop with a limit; at the limit the owner is asked. End it with `break`
          if ask_person("Is this right?", show=week, choices=("yes", "no")) == "yes":     the run stops and waits for the answer: `esoi run-flow INTENT --answer STEP=ANSWER --apply`
              break
          week = plan_week(goals, week)
      return week
  ask_model("Group these", items) asks the model of ESOI_ASK_MODEL, else a person; call("solution-id", value) calls a solution that has no function to call;
  keep(function, ...) runs any function whose answer varies (the time, a random choice, a file that is read) once, and remembers its result until the flow is done.
  Import them: `from esoi.runtime.run_a_solution_flow.flow_function import flow, at_most, ask_person, ask_model, call, keep`.
  The code between the calls runs again on each resumption, so what varies goes through `keep`; a call given or returning something that can't be written down, such as an open connection, is made again.

As data, it is flow.json: {"inputs": {NAME: VALUE}, "budget": {"calls": N}, "steps": [STEP, ...]}. Every step has an "id" and exactly one of these keys:
  bind        {"id": "b", "bind": {"total": "n + 1"}}                                                  set names from expressions
  if          {"id": "i", "if": "n > 2", "then": [STEP], "else": [STEP]}                                a condition; "else" is optional
  for_each    {"id": "f", "for_each": "items", "as": "item", "do": [STEP]}                              once per item of a list
  repeat_until {"id": "r", "repeat_until": "n > 5", "max": 3, "do": [STEP]}                             repeat the steps until the condition holds, at most "max" times, then stop and ask the owner
  pause       {"id": "p", "pause": "Keep it?", "show": "item", "choices": [{"id": "yes"}, {"id": "no"}], "role": "owner"}   wait for a person: `esoi run-flow INTENT --answer STEP=ANSWER --apply`; "role" (optional) is who is asked: "owner" (the intent's first owner, the default) or a person's key, and the question is an open act for them in `esoi pending --person KEY`
  ask_model   {"id": "a", "ask_model": "'Group these'", "data": "items"}                               ESOI_ASK_MODEL=module:function answers, else a person does
  call        {"id": "c", "call": "solution-id", "input": "{'name': who}", "as": "out"}                  call a solution of the project (or a library solution: a model or a person applies it)
An object is a name that holds parts: read one with a dot (self.energy) in any expression, and write one by naming it in "as" or "bind" ({"as": "self.energy"}); its other parts stay as they were.
`esoi flow new INTENT --data [--template loop|converge]` writes a valid starter (loop: a bind, a repeat_until with a max, an if). A number written as a string in the inputs ("1") is read as the number 1.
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


def function_of(config: Config, intent_id: str, path: Path) -> Tuple[Optional[Dict[str, Any]], str]:
    """The flow written as a function marked ``@flow`` in ``flow.py``: its steps as read from its code, its inputs, its budget and the function; None when the file has none for this intent."""
    import importlib
    import importlib.util
    import inspect
    import sys
    if not path.is_file() or "@flow" not in path.read_text(encoding="utf-8"):
        return None, ""
    package = (config.root / config.package_dir).resolve() if config.package_dir else None
    name = ".".join((config.package, *path.resolve().relative_to(package).with_suffix("").parts)) if package and path.resolve().is_relative_to(package) else ""
    try:
        if name:
            if str(package.parent) not in sys.path:
                sys.path.insert(0, str(package.parent))
            module = importlib.import_module(name)
        else:
            if str(config.root) not in sys.path:
                sys.path.insert(0, str(config.root))
            name = "esoi_flow_of_" + intent_id.replace("-", "_")
            spec = importlib.util.spec_from_file_location(name, path)
            module = sys.modules[name] = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
    except Exception as error:
        return None, f"{path.relative_to(config.root)} can't be loaded: {type(error).__name__}: {error}"
    found = next((one for one in vars(module).values() if inspect.isfunction(one) and (getattr(one, "esoi_flow", None) or {}).get("intent") == intent_id), None)
    if found is None:
        marked = sorted({one.esoi_flow["intent"] for one in vars(module).values() if inspect.isfunction(one) and getattr(one, "esoi_flow", None)})
        return None, f"{path.relative_to(config.root)} marks its function @flow({marked[0]!r}), and this is the flow of {intent_id!r}: write @flow({intent_id!r})" if marked else ""
    from esoi.runtime.run_a_solution_flow.flow_steps import Reader
    read = Reader(found)
    if read.problems:
        return None, f"{path.relative_to(config.root)}: " + "; ".join(read.problems)
    needed = inspect.signature(found).parameters.values()
    return {"function": found, "inputs": {p.name: p.default for p in needed if p.default is not p.empty}, "required": [p.name for p in needed if p.default is p.empty],
            "budget": found.esoi_flow["budget"], "steps": read.steps, "lines": read.lines, "around": read.around, "rules": read.rules, "code": path.read_text(encoding="utf-8")}, ""


def with_inputs(flow: Dict[str, Any], given: Dict[str, Any], prior: Dict[str, Any]) -> str:
    """Put the inputs of this run into the flow: those given, else those of the run that is being continued, else the flow's own. Returns what is wrong, or an empty string."""
    known = list(flow.get("inputs") or {}) + list(flow.get("required") or [])
    if unknown := sorted(set(given) - set(known)):
        return f"the flow has no input {', '.join(unknown)}; its inputs are: {', '.join(known) or 'none'}"
    held = kept_values.decode(prior.get("inputs") or {}) if prior.get("outcome") not in (None, "done", "accepted") else {}
    flow["inputs"] = {**(flow.get("inputs") or {}), **{k: v for k, v in held.items() if k in known}, **given}
    missing = [name for name in flow.get("required") or [] if name not in flow["inputs"]]
    return f"the flow needs {', '.join(missing)}: `--input {missing[0]}=VALUE` (JSON, or plain text)" if missing else ""


def flow_file(folder: Path) -> Optional[Path]:
    """The file an intent's flow is written in: a function marked ``@flow`` in ``flow.py``, or data in ``flow.json``; None when it has none."""
    code, data = folder / "flow.py", folder / "flow.json"
    if code.is_file() and "@flow" in code.read_text(encoding="utf-8"):
        return code
    return data if data.is_file() else None


def flow_of(config: Config, intent_id: str) -> Tuple[Optional[Dict[str, Any]], str]:
    found = next((i for i in intents.discover(config) if i.intent_id == intent_id), None)
    if found is None:
        return None, intents.unknown(config, intent_id)
    path = found.folder / "flow.json"
    function, problem = function_of(config, intent_id, found.folder / "flow.py")
    if problem or (function and path.is_file()):
        return None, problem or f"{intent_id} has two flows, {path.relative_to(config.root)} and a function in flow.py: keep one"
    if function:
        return function, ""
    if not path.is_file():
        return None, f"{intent_id} has no flow: `esoi flow new {intent_id}` writes a starter in {(found.folder / 'flow.py').relative_to(config.root)}"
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
        elif "keep" in s:
            lines.append(f"{pad}{sid}: run {s['keep']} once and remember its result until the flow is done, bind {s.get('as', '-')}")
        elif "ends" in s:
            lines.append(pad + {"return": "the flow ends" if depth else "end", "raise": "stop with an error", "break": "leave the loop", "continue": "go on with the next round"}[s["ends"]])
        elif "group" in s:
            lines += [f"{pad}{sid}:"] + outline(s["do"], depth + 1)
        elif "bind" in s:
            lines.append(f"{pad}{sid}: bind " + ", ".join(f"{k} = {v}" for k, v in s["bind"].items()))
        elif "if" in s:
            lines += [f"{pad}{sid}: if {s['if']}", f"{pad}  Then:"] + outline(s.get("then", []), depth + 2) + ([f"{pad}  Else:"] + outline(s["else"], depth + 2) if s.get("else") else [])
        elif "for_each" in s:
            lines += [f"{pad}{sid}: for each {s.get('as', 'item')} in {s['for_each']}"] + outline(s.get("do", []), depth + 1)
        elif "repeat_until" in s:
            lines += [f"{pad}{sid}: repeat until {s['repeat_until']} (at most {s.get('max', DEFAULT_MAX_ITERATIONS)} times; at the limit: stop and ask the owner)"] + outline(s.get("do", []), depth + 1)
    return lines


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
                lines.append(f"  Step {sid}: person answers (0 calls)" + ("" if "pause" in st else "; no model arm is set (ESOI_ASK_MODEL), so a person answers") + note)
            elif "call" in st or "ask_model" in st:
                times = loops if (loops and "inside a loop" in note) else 1   # --max-iterations: a loop body is counted that many times
                for _ in range(times):
                    counter[0] += 1
                    stops = cap is not None and counter[0] > cap
                    lines.append(f"  Step {sid}: {'call ' + st['call'] if 'call' in st else 'model call'}: model call {counter[0]} of the cap{note}" + (f"  <- a run with calls={cap:g} stops BEFORE this step (budget-out)" if stops and counter[0] == int(cap) + 1 else ""))
            for part in ("then", "else", "do"):
                if isinstance(st.get(part), list):
                    visit(st[part], " (inside a loop: repeats per item or iteration)" if part == "do" and "group" not in st else note)
    visit(steps, "")
    counted = sorted({("ask_model" if "ask_model" in st else "call") for st in all_steps(steps) if ("call" in st and any("model call" in l and f"Step {st.get('id', '?')}:" in l for l in lines)) or ("ask_model" in st and any("model call" in l and f"Step {st.get('id', '?')}:" in l for l in lines))})
    not_counted = sorted({("pause" if "pause" in st else "ask_model (no model arm)" if "ask_model" in st else "call (no code, applied by a person)") for st in all_steps(steps) if any(f"Step {st.get('id', '?')}: person answers" in l for l in lines)})
    lines.insert(0, f"  Counted against the calls cap: {', '.join(counted) or 'nothing'}; not counted: {', '.join(not_counted) or 'nothing'}")
    if counter[0] == 0:
        lines.append("  Total: 0 model calls" + ("; no model calls are made here, so no cap can stop the run: a person answers every judgment" if cap is not None else "") + f" (set ESOI_ASK_MODEL, or run with --simulate-calls to see a cap stop)")
    else:
        lines.append(f"  Total: {amount(counter[0], 'model call')} when every loop body runs once" + (f"; with calls={cap:g} the run {'completes' if counter[0] <= cap else 'stops at call ' + str(int(cap) + 1)}" if cap is not None else ""))
    return lines
