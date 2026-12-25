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

import json
import os
import shlex
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.terminal_text import amount, failure
from esoi.runtime.evaluate_a_condition import conditions
from esoi.runtime.assemble_by_name.entry import own_runner
from esoi.runtime.assemble_by_name.needs_by_call import varies_beneath
from esoi.runtime.run_a_solution_flow import belongs_to, kept_values, run_records
from esoi.runtime.run_a_solution_flow.flow_text import CAPS, DEFAULT_MAX_ITERATIONS, GRAMMAR, all_steps, budget_listing, flow_of, flow_problems, outline, with_inputs
from esoi.runtime.run_a_solution_flow.called_solution import RUNNER_OWN, code_digest, is_paid, spec_row
from esoi.runtime.run_a_solution_flow.open_question import answers_to, close_pending, offer_pending
from esoi.structure.intent_registry.assembly_errors import AssemblyError
from esoi.structure.intent_registry.config import Config
from esoi.runtime.implementation_selection.selection_registry import SelectionError

MEASURED_BY_USAGE = ("tokens", "cost")
ASKING = ("waiting-for-person", "limit-reached")    # the outcomes that wait for an answer


class Stop(Exception):
    """Ends the walk with an outcome that is data (not a failure of the program)."""

    def __init__(self, outcome: str, why: str) -> None:
        super().__init__(why)
        self.outcome, self.why = outcome, why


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
        self.approvals: List[str] = []    # the answers a person gave to a question of the flow, which end with the run they were given in
        earlier = prior.get("approvals") if self.finished_before() else []
        self.answers: Dict[str, Any] = {key: answer for key, answer in (prior.get("answers") or {}).items() if earlier is not None and key not in earlier}   # what a person (or the caller's model arm) answered at a pause or ask-model step, keyed by the step and what was asked (``belongs_to.asked``)
        self.pause: Dict[str, Any] = {}
        self.unkept: Dict[str, Dict[str, str]] = {}    # step -> why its output can't be kept, for one that may differ or change something the next time
        self.last_solution = ""
        self.max_iterations = 0

    def record_more(self) -> Dict[str, Any]:
        return {"inputs": dict(self.flow.get("inputs") or {}), "values": kept_values.plain(self.values)}

    def put(self, name: str, value: Any) -> None:
        """Hold a value under a name, or under one part of an object (``self.energy``): the object is copied with that part replaced, so its other parts, and
        every other name and kept output that holds the earlier object, stay as they were."""
        whole, *parts = name.split(".")
        if not parts:
            self.values[whole] = value
            return
        held = self.values.get(whole, {})
        copies = [held]
        for part in parts[:-1]:
            copies.append(copies[-1].get(part, {}) if isinstance(copies[-1], dict) else copies[-1])
        for depth, holder in enumerate(copies):
            if not isinstance(holder, dict):
                raise Stop("failed", f"{name}: {'.'.join([whole] + parts[:depth])} is not an object with parts (it is {type(holder).__name__})")
        for holder, part in zip(reversed(copies), reversed(parts)):
            value = {**holder, part: value}
        self.values[whole] = value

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
                    self.put(name, self.expr(expression, f"{sid}.{name}")[0])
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
                    self.put(s.get("as", "item"), item)
                    self.index.append(position)
                    self.walk(s.get("do", []))
                    self.index.pop()
                self.loops_open.pop()
                self.finished_loops.add(sid)
                self.steps.append({"id": sid, "kind": "for_each", "ran": True, "count": len(list(items))})
            elif "repeat_until" in s:
                answer = ""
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
                        question = f"the rule `{s['repeat_until']}` was not met after {amount(n, 'iteration')}: go on (up to twice the limit) or stop here?"
                        offered = {"continue": f"go on, up to {2 * base} iterations", "stop": "accept where it stands and go on past the loop"}
                        key = self.question_key(slot, question, None, offered)
                        answer = answer or str(self.answers.get(key, "")).strip().lower()
                        self.approvals += [key] if answer else []
                        if answer == "continue" and limit == base:   # the owner said go on: up to twice the limit
                            limit *= 2
                            continue
                        if answer in ("stop", "accept") or (answer == "continue" and limit > base):   # the owner accepted where it stands (or went on as far as allowed): the flow goes past the loop
                            self.loops.append({"step": sid, "stopping_rule": s["repeat_until"], "iterations": n, "stopped": "accepted by the owner"})
                            self.loops_open.pop()
                            self.finished_loops.add(sid)
                            break
                        self.loops.append({"step": sid, "stopping_rule": s["repeat_until"], "iterations": n, "stopped": "limit-reached", "limit": limit, "then": "stop and ask the owner"})
                        self.pause = {"step": slot, "key": key, "question": question, "shown": None, "choices": [{"id": one, "label": label} for one, label in offered.items()]}
                        raise Stop("limit-reached", f"{sid}: the rule `{s['repeat_until']}` was not met after {amount(limit, 'iteration')}; the owner is asked: `esoi run-flow {self.intent} --answer {slot}=continue|stop --apply`")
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

    def known_so_far(self) -> Any:
        """Everything this run rests on at this point, which an answer belongs to when nothing is shown."""
        return [json.dumps(self.flow.get("steps")), self.values]

    def question_key(self, slot: str, question: str, shown: Any, choices: Dict[str, str], role: str = "") -> str:
        """What an answer is kept under (``belongs_to.asked``)."""
        try:
            return f"{slot}:{run_records.digest(belongs_to.asked(role, question, shown, choices, self.known_so_far()))}"
        except belongs_to.NotShowable as error:
            raise Stop("failed", f"{slot}: {error}") from None

    def judge(self, s: Dict[str, Any], prompt: str = "", data: Any = None) -> None:
        """A judgment step. ``pause``: stop with the outcome ``waiting-for-person`` until a person answers (`esoi run-flow INTENT --answer STEP=ANSWER --apply`), then bind the answer to ``as`` and go on.
        ``ask_model``: hand the prompt and the data to the caller's arm (``ESOI_ASK_MODEL=module:function``, called as ``function(prompt, data)``; refused unless approved when it declares PAID);
        with no arm, or a refused one, it is a pause with the same data and question. An answer is kept for the question and what was shown with it, so a resumed run does not ask again and a changed question does."""
        sid = s.get("id", "?")
        slot = sid + "".join(f"@{i}" for i in self.index)
        name = s.get("as", sid)
        question = s.get("pause") or s.get("question") or f"{sid}: a judgment is needed"
        shown = self.value_of(s["show"], f"{sid}.show") if "show" in s else (self.value_of(s["data"], f"{sid}.data") if "data" in s else data)
        if "ask_model" in s:
            prompt = prompt or str(self.value_of(s["ask_model"], f"{sid}.ask_model"))
        choices = [{"id": c["id"], "label": c.get("label", c["id"])} for c in s.get("choices", [])]
        key = self.question_key(slot, f"{question} {prompt}", shown, {c["id"]: c["label"] for c in choices}, s.get("role", ""))
        if key in self.answers:
            self.put(name, kept_values.decode(self.answers[key]))
            self.approvals += [key] if "pause" in s else []
            self.steps.append({"id": slot, "kind": "pause" if "pause" in s else "ask_model", "ran": False, "skipped": "answered"})
            return
        if "ask_model" in s:
            data = shown
            answered, note = self.ask_arm(prompt, data, sid)
            if note is None:
                self.answers[key] = kept_values.encode(answered)
                self.put(name, answered)
                self.steps.append({"id": slot, "kind": "ask_model", "ran": True})
                return
            question = f"{question} ({note})"
        self.pause = {"step": slot, "key": key, "question": question, "shown": None if shown is None else kept_values.plain(shown), "prompt": prompt, "choices": choices, "role": s.get("role", "")}
        raise Stop("waiting-for-person", f"{slot}: {question}")

    def ask_arm(self, prompt: str, data: Any, sid: str = "ask") -> Tuple[Any, Optional[str]]:
        """``(answer, None)`` from the caller's model arm, or ``(None, why it did not answer)``: no arm named, not loadable, or PAID and not approved."""
        import importlib
        from esoi.optimization.when_metrics_are_run.paid_gating import declares_paid
        spec = os.environ.get("ESOI_ASK_MODEL", "").strip()
        if not spec:
            return None, "no model arm is set (ESOI_ASK_MODEL=module:function), so a person answers"
        module, _, name = spec.partition(":")
        try:
            fn = getattr(importlib.import_module(module), name)
            if not self.paid_ok and declares_paid(Path(importlib.import_module(module).__file__)):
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
            raise Stop("budget-out", f"{sid}: the next call would pass the cap of {amount(int(self.caps['calls']), 'call')}")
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

    def note_unkept(self, slot: str, row: Dict[str, Any]) -> None:
        if "not_kept" in row and row.get("varies"):
            self.unkept[slot] = {"not_kept": row["not_kept"]}

    def finished_before(self) -> bool:
        """Whether the recorded run came to its end, so that this one is a new run and not the same one going on."""
        return self.prior.get("outcome") in ("done", "accepted")

    def code_of(self, solution_id: str, runner: Any) -> str:
        """What identifies the code behind a solution called by its id; for one without code, its specification's files."""
        try:
            if where := belongs_to.scope_of(solution_id, runner):
                return belongs_to.code_beneath(solution_id, where)
        except (AssemblyError, SelectionError):    # code that can't be loaded: the call itself says so
            pass
        return code_digest(self.config, solution_id)

    def varies(self, solution_id: str, runner: Any) -> bool:
        where = belongs_to.scope_of(solution_id, runner)
        return bool(where) and varies_beneath(solution_id, where)

    def call(self, s: Dict[str, Any]) -> None:
        sid, solution = s.get("id", "?"), s["call"]
        self.last_solution = solution
        slot = sid + "".join(f"@{i}" for i in self.index)   # the step id and the iteration indexes: every iteration is kept
        for loop in self.loops_open:
            self.loop_calls.setdefault(loop, set()).add(sid)
        value = self.value_of(s["input"], f"{sid}.input") if "input" in s else None
        runner = self.project_runner() or own_runner()
        key = run_records.digest([solution, kept_values.identity(value)])
        code = self.code_of(solution, runner)
        before = (self.prior.get("outputs") or {}).get(slot) or {}
        holds, output = belongs_to.read_back(before, code, self.finished_before()) if before.get("input_hash") == key and kept_values.can_keep(value) else (False, None)
        if holds:
            self.outputs[slot] = before
            self.put(s.get("as", sid), output)
            self.steps.append({"id": slot, "kind": "call", "ran": False, "skipped": "input and code unchanged", "input_hash": key})
            return
        self.current = [sid]
        if is_paid(self.config, solution) and not self.paid_ok:
            raise Stop("paid-refused", f"{sid}: {solution} is declared PAID = True; run it with --paid-ok only when the spend is approved")
        self.spend_check(sid, key, s.get("estimate") or {}, before.get("spent") or {})
        started, asked = time.time(), kept_values.identity(value)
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
                raise Stop("failed", f"{sid}: {solution} declares no interface in this project ({self.config.root}, package {self.config.package or 'none'}), so `esoi.run` cannot call it (a solution is called only where its code declares it with @solution). "
                           "The condition evaluator is part of the flow runner: write conditions as `if`, `repeat_until` and `bind` steps instead of calling it") from error
            run_records.mark_where(solution, f"flow {self.intent} step {slot}", error, value, self.config.root)
            raise Stop("failed", f"{sid}: {solution} failed: {type(error).__name__}: {error}") from error
        run_records.resolve_failures(solution, self.config.root)
        if kept_values.identity(value) != asked:
            raise Stop("failed", f"{sid}: {belongs_to.CHANGED_INPUT.format(solution)}")
        took = time.time() - started
        usage = result.get("usage") if isinstance(result, dict) else None
        spent_here = {"calls": 1, "seconds": took, "tokens": float((usage or {}).get("tokens", 0) or 0), "cost": float((usage or {}).get("cost", 0) or 0)}
        for cap, amount in spent_here.items():
            self.spent[cap] += amount
        self.outputs[slot] = {"input_hash": key, "code": code, **belongs_to.written_down(result), "spent": spent_here, **({"varies": True} if self.varies(solution, runner) else {})}
        self.note_unkept(slot, self.outputs[slot])
        self.put(s.get("as", sid), result)
        self.steps.append({"id": slot, "kind": "call", "ran": True, "input_hash": key, "output_hash": self.outputs[slot].get("output_hash", ""), **self.unkept.get(slot, {})})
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


def run_flow_inner(config: Config, intent_id: str, apply: bool = False, budget: Optional[Dict[str, float]] = None, say=print, paid_ok: bool = False, answers: Optional[Dict[str, str]] = None, simulate: bool = False, max_iterations: int = 0,
                   inputs: Optional[Dict[str, Any]] = None, draw: bool = False) -> int:
    flow, error = flow_of(config, intent_id)
    if flow is None:
        say(failure(f"{error}"))
        return 2
    if problems := [] if "function" in flow else flow_problems(flow):
        for line in problems:
            say(failure(f"{line}"))
        say("The grammar (`esoi learn flows` prints it again):\n" + GRAMMAR)
        return 2
    prior = {} if simulate else run_records.flow_record(intent_id, config.root)
    if draw:
        return say_diagram(flow, prior, say)
    problem = with_inputs(flow, inputs or {}, prior)
    if problem and (apply or inputs):
        say(failure(f"{problem}"))
        return 2
    given, problem = answers_to(intent_id, prior.get("pause") or {}, answers or {})
    if problem:
        say(failure(f"{problem}; no answer was saved"))
        return 2
    if not apply:
        if given:
            say("Note: this is a dry run, so the answer is not recorded; add --apply to record it and resume")
        return say_plan(config, intent_id, flow, budget or {}, max_iterations, say)
    if simulate:   # a free stand-in for the model arm; nothing is recorded: a person sees where the cap stops the flow
        os.environ["ESOI_ASK_MODEL"] = "esoi.runtime.run_a_solution_flow.simulated_arm:ask"
        say("Simulated: every model call is answered by a free placeholder, nothing is recorded or spent")
    if given:   # the person's answer to the question that waits: kept, and the run goes on from there
        prior = dict(prior, answers={**(prior.get("answers") or {}), **given})
    run = run_of(config, intent_id, flow, budget or {}, prior, paid_ok)
    run.max_iterations = max_iterations
    if "calls" in run.caps and not simulate and not os.environ.get("ESOI_ASK_MODEL", "").strip() and "ask_model" in json.dumps(flow.get("steps", [])):
        say("No model arm is set, so no model call is made and the cap cannot stop this run; to see the stop use --simulate-calls, or set ESOI_ASK_MODEL")
    outcome, why = "done", ""
    try:
        run.walk(flow.get("steps", []))
    except Stop as stop:
        outcome, why = stop.outcome, str(stop)
    if outcome in ASKING and run.unkept:    # asked now, the answer would bring the finished work about a second time
        outcome, why, run.pause = "failed", would_repeat(run), {}
    left = remaining_calls(flow, run)
    if not simulate:
        write_run(config, run, outcome, why, left)
    say_outcome(config, run, outcome, why, left, simulate, say)
    return 0 if outcome in ("done", "limit-reached", "budget-out", "budget-unmeasurable", "paid-refused", "waiting-for-person") else 2 if outcome == "invalid-answer" else 1


def would_repeat(run: Run) -> str:
    slot, found = next(iter(run.unkept.items()))
    return (f"{slot} ran, and what it returned can't be kept: {found['not_kept']}. The flow has a question after it, and going on from there would run {slot} again. "
            "If running it twice does no harm, say so with keep=\"always\" on the solution")


def say_diagram(flow: Dict[str, Any], prior: Dict[str, Any], say) -> int:
    from esoi.runtime.run_a_solution_flow.flow_steps import diagram
    shown = {st.get("id") for st in all_steps(flow["steps"])}
    say(diagram(flow["steps"], sorted({st["id"].split("@")[0] for st in prior.get("steps") or []} - shown) if "function" in flow else None))
    return 0


def say_plan(config: Config, intent_id: str, flow: Dict[str, Any], budget: Dict[str, float], max_iterations: int, say) -> int:
    """What a run would do and what it may cost; nothing is run or written."""
    say(f"Would run the flow of {intent_id} (add --apply to run it):")
    for line in outline(flow.get("steps", [])):
        say("  " + line)
    caps = {**(flow.get("budget") or {}), **budget}
    say("  Budget: " + (", ".join(f"{k} {v:g}" for k, v in caps.items()) if caps else "none"))
    say("What the calls cost against the cap (nothing is run or written):")
    for line in budget_listing(flow.get("steps", []), caps.get("calls"), config=config, loops=max_iterations):
        say(line)
    return 0


def run_of(config: Config, intent_id: str, flow: Dict[str, Any], budget: Dict[str, float], prior: Dict[str, Any], paid_ok: bool) -> Run:
    """The run for the way the flow is written: a function, or data."""
    if "function" not in flow:
        return Run(config, intent_id, flow, budget, prior, paid_ok)
    from esoi.runtime.run_a_solution_flow.flow_function import FunctionRun
    return FunctionRun(config, intent_id, flow, budget, prior, paid_ok)


def write_run(config: Config, run: Run, outcome: str, why: str, left: List[str]) -> None:
    """Record the run, its failure when it has one, and that an earlier question is behind it."""
    if outcome == "failed" and run.last_solution and "declares no interface" not in why:   # a failed step is a failure record too, so `esoi next` returns the recovery act
        run_records.mark_where(run.last_solution, f"flow {run.intent} step {'/'.join(run.current) or '?'}", RuntimeError(why or "the step failed"), None, config.root)
    record = {"intent": run.intent, "when": run_records.now(), "outcome": outcome, "why": why, "steps": run.steps, "conditions": run.conditions, "loops": run.loops, "spent": run.spent, "caps": run.caps,
              "outputs": {**(run.prior.get("outputs") or {}), **run.outputs}, "done": [s["id"] for s in run.steps if s.get("kind") == "call"], "remaining": left if outcome != "done" else [],
              "answers": run.answers, "approvals": run.approvals, "pause": run.pause if outcome in ASKING else {}, **run.record_more()}
    run_records.write_flow_record(run.intent, record, config.root)
    if outcome not in ASKING:
        close_pending(config, run.intent)


def say_outcome(config: Config, run: Run, outcome: str, why: str, left: List[str], simulate: bool, say) -> None:
    """What the run did, and what to do next."""
    say(f"Flow of {run.intent}: outcome {outcome}" + (f" ({why})" if why else "") + (" [simulated]" if simulate else ""))
    for s in run.steps:
        say(f"  {s['id']}: " + (("ran" if s.get("ran") else f"kept: {s.get('skipped', '')} (the earlier output is reused)") if s["kind"] in ("call", "keep") else s["kind"])
            + (f"; a later run does it again, since its output can't be kept ({s['not_kept']})" if "not_kept" in s else ""))
    for c in run.conditions:
        say(f"  Condition {c['step']}: {c['expression']} -> {c['result']} (read {', '.join(c['names_read'])}), branch {c['branch']}")
    for lp in run.loops:
        say(f"  Loop {lp['step']}: {lp['stopped']} after {amount(lp['iterations'], 'iteration')}" + (f", then: {lp['then']}" if lp.get("then") else ""))
    if outcome in ASKING:
        say_question(config, run, outcome, simulate, say)
    if outcome == "budget-out":   # the way on from a stopped run: a higher cap, or the owner accepts where it stands
        need = int(run.spent.get("calls", 0)) + max(len(left), 1)
        say(f"  Next: raise the cap: `esoi run-flow {run.intent} --budget calls={need} --apply`, or accept where it stands: `esoi accept {run.intent} --why TEXT --by NAME --apply`"
            + ("  (simulated: nothing was recorded, so accept applies to a real run)" if simulate else ""))
    spent = ", ".join(f"{k} {v:.1f}" if k == "seconds" else f"{k} {v:g}" for k, v in run.spent.items() if v or k in ("calls", "seconds"))
    say(f"  Spent: {spent}" + (f"; remaining calls: {', '.join(left)}" if left and outcome != "done" else ""))


def say_question(config: Config, run: Run, outcome: str, simulate: bool, say) -> None:
    """The question the run waits with, all that is shown with it, and how to answer. It is also an open act for the person it names, so `esoi pending --person KEY` lists it."""
    offered = None if simulate else offer_pending(config, run.intent, run.pause, outcome)
    if offered:
        say(f"  Open act {offered['id']} for {offered['person']}: `esoi pending --person {shlex.quote(offered['person'])}` lists it")
    say(f"  Question: {run.pause['question']}")
    if run.pause.get("shown") is not None:
        say(f"  Shown: {json.dumps(run.pause['shown'], ensure_ascii=False)}")    # all of it: an answer covers all of it
    for c in run.pause["choices"] or [{"id": "TEXT", "label": "your answer"}]:
        say(f"  Answer {c['id']}: `esoi run-flow {run.intent} --answer {run.pause['step']}={c['id']} --apply`" + (f" ({c['label']})" if c["label"] != c["id"] else ""))


def run_flow(config: Config, intent_id: str, apply: bool = False, budget: Optional[Dict[str, float]] = None, say=print, paid_ok: bool = False, answers: Optional[Dict[str, str]] = None,
             simulate: bool = False, max_iterations: int = 0, inputs: Optional[Dict[str, Any]] = None, draw: bool = False) -> int:
    """Run (or show) the flow of an intent; a simulated run puts a free placeholder in place of the model arm for its own duration only."""
    before = os.environ.get("ESOI_ASK_MODEL")
    try:
        return run_flow_inner(config, intent_id, apply, budget, say, paid_ok, answers, simulate, max_iterations, inputs, draw)
    finally:
        if simulate:
            if before is None:
                os.environ.pop("ESOI_ASK_MODEL", None)
            else:
                os.environ["ESOI_ASK_MODEL"] = before
