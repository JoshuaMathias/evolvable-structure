"""A flow written as a function, run with every call recorded: ``esoi run-flow INTENT --apply`` on the ``@flow`` function in the ``flow.py`` of the intent's folder.

    @flow("weekly-plan", budget={"calls": 10})
    def weekly_plan(goals=("write", "rest")):
        week = plan_week(goals)                                             # a solution: its selected implementation runs, and the call is recorded
        for attempt in at_most(3):                                          # a loop with a limit; at the limit the owner is asked
            if ask_person("Is this week right?", show=week, choices=("yes", "no")) == "yes":
                break
            week = plan_week(goals, week)
        return week

The function that runs is what ``flow_steps`` reads the steps from, so what is shown is what happens. A question with no answer yet stops the run; with the answer, the function runs
again from the top and each call already recorded returns its kept output. A kept output belongs to the solution, its input and its code, not to a place in the flow, so a flow can be
edited, and steps moved, without doing finished work again.

The code between the calls runs again each time, so it has to give the same result. What varies, such as the time, a random choice or a file that is read, goes through ``keep``, which
remembers the result until the flow is done. That is checked: when the same flow with the same inputs makes a different call than the recorded run
did, although every output so far was a kept one, the run stops as ``not-repeatable`` and names the step.

Called directly, outside a run, the function is a plain function; ``ask_person`` then says that it needs a run."""
from __future__ import annotations

import functools
import inspect
import time
from contextlib import contextmanager
from typing import Any, Callable, Dict, Iterator, List, Mapping, Optional, Sequence, Set, Tuple, Union

from esoi.terminal_text import amount
from esoi.runtime.implementation_selection import running_system
from esoi.runtime.implementation_selection.declare import Solution
from esoi.runtime.assemble_by_name.needs_by_call import varies_beneath
from esoi.runtime.assemble_by_name.entry import own_runner
from esoi.runtime.run_a_solution_flow import belongs_to, kept_values, run_records
from esoi.runtime.run_a_solution_flow.called_solution import RUNNER_OWN, is_paid, spec_row
from esoi.runtime.run_a_solution_flow.flow_run import MEASURED_BY_USAGE, Run, Stop

Choices = Union[Sequence[str], Mapping[str, str]]


class Ended(BaseException):
    """Ends the function where it stands. It is no ``Exception``, so a flow that handles a failed call doesn't catch it."""

    def __init__(self, stop: Stop):
        super().__init__(str(stop))
        self.stop = stop


def flow(intent_id: str, budget: Optional[Mapping[str, float]] = None) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Mark the function that is the flow of an intent. The defaults of its parameters are its inputs unless a run is given others."""
    def declare(function: Callable[..., Any]) -> Callable[..., Any]:
        function.esoi_flow = {"intent": intent_id, "budget": dict(budget or {})}
        return function
    return declare


def ask_person(question: str, show: Any = None, choices: Choices = (), role: str = "") -> str:
    """The answer of a person: of the intent's owner, or of the person ``role`` names. Without an answer yet, the run stops with the question."""
    return running("ask_person").person(question, show, choices, role)


def ask_model(prompt: str, data: Any = None) -> Any:
    """The answer of the model that ``ESOI_ASK_MODEL`` names; with none, a person is asked."""
    return running("ask_model").model(prompt, data)


def keep(function: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
    """The result of any function whose answer varies, such as the time, a random choice or a file that is read: it runs once, and the flow has the same result each time it goes on, until
    it is done. The next run of the flow asks again. Outside a run it is a plain call."""
    recorder = running_system.RECORDER.get()
    return function(*args, **kwargs) if recorder is None else recorder.varying(function, args, kwargs)


def call(solution_id: str, value: Any = None) -> Any:
    """Call a solution by its id, for one with no function to call: a solution whose interface is a class, or one without code, which a model or a person applies from its specification."""
    return running("call").by_id(solution_id, value)


def at_most(limit: int) -> Iterator[int]:
    """The attempts of a loop that ends by itself with ``break``. When none of them does, the owner is asked: go on, or accept where it stands."""
    recorder = running_system.RECORDER.get()
    if recorder is None:
        yield from range(limit)
        raise RuntimeError(f"the loop did not end within {limit} attempts")
    yield from recorder.attempts(limit)


def running(what: str) -> "FunctionRun":
    recorder = running_system.RECORDER.get()
    if recorder is None:
        raise RuntimeError(f"{what} needs a run that can stop and go on later: `esoi run-flow INTENT --apply`")
    return recorder


@contextmanager
def recording(recorder: Optional["FunctionRun"]) -> Iterator[None]:
    token = running_system.RECORDER.set(recorder)
    try:
        yield
    finally:
        running_system.RECORDER.reset(token)


def unrecorded(method: Callable[..., Any]) -> Callable[..., Any]:
    """What the run itself calls while it handles a step, such as the solutions that find a tag's settings, is no step of the flow."""
    @functools.wraps(method)
    def quietly(*args: Any, **kwargs: Any) -> Any:
        with recording(None):
            return method(*args, **kwargs)
    return quietly


class FunctionRun(Run):
    """One run of a flow function. Budgets, the model arm and the outcomes are those of ``Run``."""

    def __init__(self, config: Any, intent_id: str, flow: Dict[str, Any], budget: Dict[str, float], prior: Dict[str, Any], paid_ok: bool = False) -> None:
        super().__init__(config, intent_id, flow, budget, prior, paid_ok)
        self.function = flow["function"]
        self.values = dict(flow["inputs"])    # as given: a function takes the types its parameters say
        self.counts: Dict[str, int] = {}
        self.same: Dict[str, int] = {}
        self.trail: List[str] = []
        self.known: List[Any] = []    # what the run has learned so far, call by call and answer by answer
        self.own_code = belongs_to.own_code(self.function)
        self.identity = run_records.digest([flow["code"], kept_values.identity(self.own_code), kept_values.encode(self.values)])
        self.expected: List[str] = list(prior.get("trail") or []) if prior.get("identity") == self.identity else []
        self.ending = False

    def walk(self, steps: List[Dict[str, Any]]) -> None:
        try:
            with recording(self):
                result = self.function(**self.values)
        except Ended as ended:
            self.finished_loops = {s for s in self.loops_known() if s not in self.loops_around(self.current)}
            raise ended.stop from ended.stop.__cause__
        except Exception as error:
            raise Stop("failed", f"{'/'.join(self.current) or self.function.__name__}: {type(error).__name__}: {error}") from error
        self.values = {"result": result}

    def end(self, outcome: str, why: str) -> Ended:
        self.ending = True
        return Ended(Stop(outcome, why))

    # where a call stands in the flow

    def step(self, fallback: str) -> str:
        """The id of the step that is being run, found by the line of the flow that made the call; a call the code doesn't show is named by what it calls."""
        frame = inspect.currentframe()
        found = fallback
        while frame is not None:
            sid = self.flow["lines"].get((frame.f_code.co_filename, frame.f_lineno, fallback))
            if sid:
                found = sid
                break
            frame = frame.f_back
        times = self.counts[found] = self.counts.get(found, 0) + 1
        self.current = [found]
        return found if times == 1 else f"{found}@{times - 1}"

    def loops_known(self) -> Set[str]:
        return {sid for loops in self.flow["around"].values() for sid in loops}

    def loops_around(self, steps: List[str]) -> Set[str]:
        return {loop for step in steps for loop in self.flow["around"].get(step.split("@")[0], ())}

    def key_of(self, *what: Any) -> str:
        """The identity of a call: what is called and with what; the n-th time the same is asked in one run is the n-th of its kind."""
        same = run_records.digest(kept_values.identity(list(what)))
        times = self.same[same] = self.same.get(same, 0) + 1
        return f"{same}:{times}"

    def follow(self, slot: str, key: str) -> None:
        """Compare this call with the recorded run, as long as every output so far was a kept one."""
        at = len(self.trail)
        self.trail.append(key)
        if at < len(self.expected) and self.expected[at] != key:
            raise self.end("not-repeatable", f"{slot}: the same flow with the same inputs made another call here than in the recorded run, so the code between the calls does not give the "
                                             "same result each time; call what varies (the time, a random choice, a file that is read) through `keep(function, ...)`, which remembers its result")

    # the calls

    @unrecorded
    def of_solution(self, solution: Solution, args: Tuple[Any, ...], kwargs: Dict[str, Any], using: Optional[str], run: Callable[[], Any]) -> Any:
        try:
            bound = inspect.signature(solution.interface).bind(*args, **kwargs)
            bound.apply_defaults()
            given: Any = dict(bound.arguments)
        except TypeError:
            given = [list(args), kwargs]
        scope = solution.reached()
        code = belongs_to.code_beneath(solution.solution_id, scope, using)
        return self.kept_or_run(solution.solution_id, given, code, run, lambda: varies_beneath(solution.solution_id, scope, using))

    @unrecorded
    def varying(self, function: Callable[..., Any], args: Tuple[Any, ...], kwargs: Dict[str, Any]) -> Any:
        name = getattr(function, "__name__", type(function).__name__)
        slot, key = self.step(name), self.key_of("keep", getattr(function, "__module__", ""), name, list(args), kwargs)
        self.follow(slot, key)
        before = (self.prior.get("outputs") or {}).get(key) or {}
        if "output" in before and not self.finished_before():
            self.outputs[key] = before
            self.steps.append({"id": slot, "kind": "keep", "ran": False, "skipped": "kept until the flow is done", "input_hash": key})
            self.known.append(before["output"])
            return kept_values.decode(before["output"])
        self.expected = []
        result = function(*args, **kwargs)
        try:
            self.outputs[key] = {"solution": "", "output": kept_values.encode(result)}
        except kept_values.NotKept as error:
            raise self.end("failed", f"{slot}: {error}; `keep` can only remember what can be written down") from None
        self.known.append(self.outputs[key]["output"])
        self.steps.append({"id": slot, "kind": "keep", "ran": True, "input_hash": key})
        return result

    @unrecorded
    def by_id(self, solution_id: str, value: Any) -> Any:
        runner = self.project_runner() or own_runner()
        before = (dict(self.counts), dict(self.same), list(self.trail), list(self.expected), list(self.steps), dict(self.spent))
        try:
            return self.kept_or_run(solution_id, value, self.code_of(solution_id, runner), lambda: runner(solution_id, value), lambda: self.varies(solution_id, runner))
        except Exception as error:
            row = spec_row(self.config, solution_id) if solution_id not in RUNNER_OWN else None
            if row is None or not (getattr(error, "code", "") == "no-entry" or "neither a solution nor an intent" in str(error)):
                raise
            run_records.resolve_failures(solution_id, self.config.root)    # it has no code, so nothing was called: a model or a person applies it
            self.counts, self.same, self.trail, self.expected, self.steps, self.spent = before
            return self.model(f"Apply the solution {solution_id}: {row.get('purpose', '')} Approach: {row.get('approach', '')} Inputs: {row.get('inputs', '')} Outputs: {row.get('outputs', '')}",
                              value, f"apply {row.get('name') or solution_id} ({solution_id}) to the data shown", solution_id)

    def kept_or_run(self, solution_id: str, given: Any, code: str, run: Callable[[], Any], varies: Callable[[], bool]) -> Any:
        slot, key = self.step(solution_id), self.key_of(solution_id, given)
        self.last_solution = solution_id
        self.follow(slot, key)
        before = (self.prior.get("outputs") or {}).get(key) or {}
        holds, output = belongs_to.read_back(before, code, self.finished_before()) if kept_values.can_keep(given) else (False, None)
        if holds:
            self.outputs[key] = before
            self.steps.append({"id": slot, "kind": "call", "ran": False, "skipped": "kept until the flow is done" if before.get("varies") else "input and code unchanged", "input_hash": key})
            self.known.append(before.get("output_hash"))
            return output
        self.expected = []    # from here on an output may differ, and so may every call after it
        if is_paid(self.config, solution_id) and not self.paid_ok:
            raise self.end("paid-refused", f"{slot}: {solution_id} is declared PAID = True; run it with --paid-ok only when the spend is approved")
        self.allow(slot, before.get("spent") or self.last_spent(solution_id))
        started, asked = time.time(), kept_values.identity(given)
        try:
            result = run()    # what the solution calls beneath is its own affair, not a step of this flow
        except Exception as error:
            self.spend(slot, started, None)
            self.steps.append({"id": slot, "kind": "call", "ran": True, "failed": f"{type(error).__name__}: {error}", "input_hash": key})
            run_records.mark_where(solution_id, f"flow {self.intent} step {slot}", error, given, self.config.root)
            raise
        run_records.resolve_failures(solution_id, self.config.root)
        if kept_values.identity(given) != asked:
            raise self.end("failed", f"{slot}: {belongs_to.CHANGED_INPUT.format(solution_id)}")
        usage = result.get("usage") if isinstance(result, dict) else None
        spent = self.spend(slot, started, usage)
        row = {"solution": solution_id, "code": code, "spent": spent}
        if varies():    # known only now: running it loaded what it calls
            row["varies"] = True
        row.update(belongs_to.written_down(result))
        self.outputs[key] = row
        self.note_unkept(slot, row)
        self.known.append(row.get("output_hash") or result)    # one that can't be written down stays as it is, and a question that shows nothing is then refused
        self.steps.append({"id": slot, "kind": "call", "ran": True, "input_hash": key, "output_hash": row.get("output_hash", ""), **self.unkept.get(slot, {})})
        if usage is None and any(c in self.caps for c in MEASURED_BY_USAGE):
            raise self.end("budget-unmeasurable", f"{slot}: the result of {solution_id} reports no usage, so the {'/'.join(c for c in MEASURED_BY_USAGE if c in self.caps)} cap cannot be kept")
        return result

    def allow(self, slot: str, last: Dict[str, float]) -> None:
        try:
            self.spend_check(slot, "", {}, last)
        except Stop as stop:
            raise self.end(stop.outcome, str(stop)) from None

    def last_spent(self, solution_id: str) -> Dict[str, float]:
        """What the solution's latest recorded call spent, as the estimate of the next one."""
        rows = [r for r in {**(self.prior.get("outputs") or {}), **self.outputs}.values() if r.get("solution") == solution_id]
        return rows[-1].get("spent") or {} if rows else {}

    def spend(self, slot: str, started: float, usage: Optional[Dict[str, Any]]) -> Dict[str, float]:
        here = {"calls": 1, "seconds": time.time() - started, "tokens": float((usage or {}).get("tokens", 0) or 0), "cost": float((usage or {}).get("cost", 0) or 0)}
        for cap, amount in here.items():
            self.spent[cap] += amount
        return here

    # the questions

    def known_so_far(self) -> Any:
        return [self.own_code, self.values, self.known]

    def question_of(self, kind: str, slot: str, question: str, show: Any, labels: Mapping[str, str], role: str = "") -> str:
        """The key an answer is kept under (``belongs_to.asked``)."""
        try:
            return self.key_of(kind, belongs_to.asked(role, question, show, labels, self.known_so_far()))
        except belongs_to.NotShowable as error:
            raise self.end("failed", f"{slot}: {error}") from None

    @unrecorded
    def person(self, question: str, show: Any, choices: Choices, role: str) -> str:
        if isinstance(choices, str):
            raise TypeError(f"choices takes a list, such as choices=({choices!r},), or a dictionary of each choice and its label")
        labels = dict(choices) if isinstance(choices, Mapping) else {c: c for c in choices}
        slot = self.step("ask_person")
        key = self.question_of("ask_person", slot, question, show, labels, role)
        self.follow(slot, key)
        if key in self.answers:
            answer = self.answers[key]
            self.approvals.append(key)
            if labels and str(answer) not in labels:
                del self.answers[key]
                raise self.end("invalid-answer", f"{slot}: {answer!r} is not one of the choices: {', '.join(labels)} (`esoi run-flow {self.intent} --answer {slot}=CHOICE --apply`)")
            self.steps.append({"id": slot, "kind": "pause", "ran": False, "skipped": "answered"})
            self.known.append(answer)
            return answer
        raise self.wait("waiting-for-person", slot, key, question, show, labels, role)

    def wait(self, outcome: str, slot: str, key: str, question: str, show: Any, labels: Mapping[str, str], role: str = "", why: str = "") -> Ended:
        self.pause = {"step": slot, "key": key, "question": question, "shown": None if show is None else kept_values.plain(show), "choices": [{"id": c, "label": label} for c, label in labels.items()], "role": role}
        return self.end(outcome, why or f"{slot}: {question}")

    @unrecorded
    def model(self, prompt: str, data: Any, question: str = "", solution_id: str = "") -> Any:
        slot = self.step(solution_id or "ask_model")
        key = self.question_of("ask_model", slot, prompt, data, {})
        self.follow(slot, key)
        if key in self.answers:
            self.steps.append({"id": slot, "kind": "ask_model", "ran": False, "skipped": "answered"})
            self.known.append(self.answers[key])
            return kept_values.decode(self.answers[key])
        try:
            answer, note = self.ask_arm(prompt, data, slot)
        except Stop as stop:
            raise self.end(stop.outcome, str(stop)) from None
        if note is not None:
            raise self.wait("waiting-for-person", slot, key, f"{question or prompt} ({note})", data, {})
        self.expected = []
        self.answers[key] = kept_values.encode(answer)
        self.known.append(self.answers[key])
        self.steps.append({"id": slot, "kind": "ask_model", "ran": True})
        return answer

    def attempts(self, limit: int) -> Iterator[int]:
        slot, base = self.step("at_most"), int(self.max_iterations or limit)
        limit, n, answer = base, 0, ""
        row = {"step": slot, "stopping_rule": self.flow["rules"].get(slot.split("@")[0], "break"), "iterations": 0, "stopped": "rule-met"}
        self.loops.append(row)
        try:
            while True:
                if n >= limit:
                    if not answer:
                        question = f"the rule `{row['stopping_rule']}` was not met after {amount(n, 'iteration')}: go on (up to twice the limit) or stop here?"
                        offered = {"continue": f"go on, up to {2 * base} iterations", "stop": "accept where it stands and go on past the loop"}
                        key = self.question_of("at_most", slot, question, None, offered)
                        answer = str(self.answers.get(key, "")).strip().lower()
                        self.approvals += [key] if answer else []
                    if answer == "continue" and limit == base:
                        limit = 2 * base
                    elif answer:    # accepted where it stands, or gone on as far as allowed
                        row["stopped"] = "accepted by the owner"
                        return
                    else:
                        row.update(stopped="limit-reached", limit=limit, then="stop and ask the owner")
                        self.current = [slot]
                        raise self.wait("limit-reached", slot, key, question, None, offered,
                                        why=f"{slot}: the rule `{row['stopping_rule']}` was not met after {amount(limit, 'iteration')}; the owner is asked: `esoi run-flow {self.intent} --answer {slot}=continue|stop --apply`")
                yield n
                n += 1
                row["iterations"] = n
        except GeneratorExit:    # the flow left the loop: by its own rule, or because the run ended inside it
            row["iterations"] = n + 1
            if self.ending:
                row["stopped"] = "the run ended inside it"
            raise

    def record_more(self) -> Dict[str, Any]:
        """What a function run records beside what every flow run does."""
        return {"identity": self.identity, "trail": self.trail, "inputs": kept_values.encode(dict(self.flow["inputs"])), "values": kept_values.plain(self.values)}
