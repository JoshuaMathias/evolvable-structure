"""A flow written as a function: read from its code, run with its calls recorded, stopped and continued (its outcomes are the cases of ``run_a_solution_flow``)."""
import dataclasses
import datetime
import decimal
import uuid

import pytest

from esoi import implementation, solution
from esoi.runtime.implementation_selection import running_system
from esoi.runtime.run_a_solution_flow import flow_run, kept_values
from esoi.runtime.run_a_solution_flow.flow_function import ask_person, at_most, call, flow, keep
from esoi.runtime.run_a_solution_flow.flow_steps import Reader, diagram
from esoi.structure.intent_registry import add_intent, config as config_module


@solution("ff-plan")
def plan(goals): ...


@implementation("ff-plan", "simple")
def simple(goals):
    return list(goals)


@dataclasses.dataclass(frozen=True)
class Week:
    days: tuple
    names: frozenset = frozenset()


def approved(week):
    if not week:
        return False
    return ask_person("Right?", show=week) == "yes"


def every_form(goals):
    ready = [plan([g]) for g in goals]
    for attempt in at_most(3):
        if approved(ready):
            break
        ready = plan(ready)
    else:
        return None
    if ready and call("some-solution", ready):
        return ready
    return plan(goals)


def without_limit(goals):
    while goals:
        goals = plan(goals)


def shape(steps):
    return [(s["id"], shape(s.get("then", []) + s.get("do", [])), shape(s.get("else", []))) if "if" in s or "do" in s else s["id"] for s in steps]


def test_the_steps_are_read_from_the_code_with_helpers_loops_conditions_and_early_ends():
    assert shape(Reader(every_form).steps) == [
        ("each", ["ff-plan"], []), ("again", [("approved", [("if-1", ["return"], []), "ask-person"], []), ("if-2", ["break"], []), "ff-plan-2"], []), "return",
        ("if-3", ["some-solution"], []), ("if-4", ["return"], []), "ff-plan-3"]


def test_the_diagram_leaves_a_loop_where_the_code_does():
    def short(goals):
        for attempt in at_most(2):
            if ask_person("Done?") == "yes":
                break
            plan(goals)
        call("last")
    lines = diagram(Reader(short).steps, ["seen-only-in-a-run"]).splitlines()
    node = {line.split('"')[1]: line.split()[0].split("[")[0].split("{")[0].split("(")[0] for line in lines if '"' in line}
    assert f"  {node[chr(39).join(['ask_person(', 'Done?', ') == ', 'yes', ''])]} -->|yes| {node['last']}" in lines
    assert f"  {node['ff-plan']} --> {node['repeat, at most 2 times, then ask the owner']}" in lines
    assert "seen-only-in-a-run (observed in a run)" in node


def test_a_loop_without_a_limit_is_refused_in_plain_words():
    assert "has no limit; write `for attempt in at_most(N):`" in Reader(without_limit).problems[0]


@pytest.mark.parametrize("value", [1, "a", None, [1, (2, 3)], {"a": {"b": (1,)}}, {1: "one"}, Week(("mon",), frozenset({"x"})), datetime.datetime(2026, 12, 23, 9), datetime.date(2026, 12, 23), uuid.UUID(int=5), decimal.Decimal("1.10"), {"esoi:kind": "mine"}])
def test_a_kept_value_is_read_back_as_it_was(value):
    import json
    back = kept_values.decode(json.loads(json.dumps(kept_values.encode(value))))
    assert back == value and type(back) is type(value)


def test_what_cannot_be_written_down_says_so():
    with pytest.raises(kept_values.NotKept, match="can't be written down"):
        kept_values.encode(object())


def test_outside_a_run_the_function_is_a_plain_function():
    assert running_system.RECORDER.get() is None
    assert list(zip(at_most(3), "ab")) == [(0, "a"), (1, "b")]
    with pytest.raises(RuntimeError, match="did not end within 2"):
        list(at_most(2))
    with pytest.raises(RuntimeError, match="esoi run-flow"):
        ask_person("Right?")


@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    monkeypatch.delenv("ESOI_ASK_MODEL", raising=False)
    (tmp_path / "esoi.toml").write_text("records.template_version = 16\n", encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    add_intent.run_cli(cfg, "My life", "I live well.", "key-ann", None, True, say=lambda t: None)
    return cfg


def run(cfg, text="", **given):
    if text:
        (cfg.root / "esoi" / "flow.py").write_text("from esoi.runtime.run_a_solution_flow.flow_function import ask_model, ask_person, at_most, call, flow, keep\n" + text, encoding="utf-8")
    lines = []
    code = flow_run.run_flow(cfg, "my-life", say=lambda line: lines.append(str(line)), **given)
    return code, "\n".join(lines)


def test_code_between_the_calls_that_does_not_repeat_stops_the_run_and_names_the_step(project):
    flow_text = """
import uuid
@flow("my-life")
def f():
    ask_person(f"Question {uuid.uuid4()}?")
    ask_person("Second?")
"""
    run(project, flow_text, apply=True)
    code, text = run(project, flow_text + "\n", apply=True, answers={"ask-person": "a"})   # the flow was edited: its new course is its own
    assert "waiting-for-person" in text
    code, text = run(project, apply=True)
    assert "outcome not-repeatable (ask-person: the same flow with the same inputs made another call" in text


def test_inputs_are_given_kept_while_the_run_waits_and_checked(project):
    text = '@flow("my-life")\ndef f(name, times=1):\n    return ask_person(f"{name} {times}?")\n'
    assert run(project, text, apply=True) == (2, "esoi: the flow needs name: `--input name=VALUE` (JSON, or plain text)")
    assert "Ann 2?" in run(project, apply=True, inputs={"name": "Ann", "times": 2})[1]
    assert "outcome done" in run(project, apply=True, answers={"ask-person": "yes"})[1]
    assert "has no input nme" in run(project, apply=True, inputs={"nme": "x"})[1]


def test_one_intent_has_one_flow(project):
    (project.root / "esoi" / "flow.json").write_text('{"steps": []}', encoding="utf-8")
    code, text = run(project, '@flow("my-life")\ndef f():\n    return 1\n')
    assert code == 2 and "has two flows" in text


def test_the_flow_decorator_keeps_the_function_as_it_is():
    marked = flow("x", budget={"calls": 2})(simple)
    assert marked is simple and simple.esoi_flow == {"intent": "x", "budget": {"calls": 2}}


def test_what_varies_is_kept_until_the_flow_is_done_and_asked_again_by_the_next_run(project):
    text = 'import uuid\n@flow("my-life")\ndef f():\n    code = keep(uuid.uuid4).hex\n    ask_person("Go on?", show=code)\n    return code\n'
    first = run(project, text, apply=True)[1]
    assert "waiting-for-person" in first, first
    from esoi.runtime.run_a_solution_flow import run_records
    shown = run_records.flow_record("my-life", project.root)["pause"]["shown"]
    assert "outcome done" in run(project, apply=True, answers={"ask-person": "yes"})[1]
    assert run_records.flow_record("my-life", project.root)["values"]["result"] == shown
    run(project, apply=True)
    assert run_records.flow_record("my-life", project.root)["pause"]["shown"] != shown
    assert "uuid4: run uuid.uuid4 once" in run(project)[1]


def test_outside_a_run_keep_is_a_plain_call():
    assert keep(max, 1, 2) == 2


def test_something_open_is_known_by_its_type_and_not_written_down(tmp_path):
    with open(tmp_path / "x", "w") as one, open(tmp_path / "y", "w") as other:
        assert kept_values.identity([one]) == kept_values.identity([other]) and not kept_values.can_keep([one])
    assert kept_values.identity({"a": (1, 2)}) == kept_values.encode({"a": (1, 2)})
