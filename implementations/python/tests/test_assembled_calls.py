"""Solutions written as functions that call each other: the needs are read from the calls, and a choice made for a system holds for every call beneath it."""
import json
import sys
import textwrap

import pytest

from esoi.runtime.assemble_by_name.entry import runner
from esoi.runtime.assemble_by_name.interface import Assembler, AssemblyConfig
from esoi.runtime.implementation_selection import declare, selection_registry
from esoi.structure.intent_registry.interface import AssemblyError

SOLUTIONS = '''
from esoi import solution

@solution("week")
def plan_week(goals): ...

@solution("plan", example=["a"])
def plan(goals): ...

@solution("unmet")
def unmet(): ...
'''
ARMS = '''
import functools
from esoi import implementation
from callstoy import solutions as s
from callstoy.solutions import plan_week

@implementation("week", "plain")
def plain(goals, between="+"):
    return between.join(goals)

@implementation("week", "loud")
def loud(goals):
    return "!".join(goals)

@functools.lru_cache(maxsize=None)
def helper():
    return plan_week

@implementation("plan", "calls")
def calls(goals):
    return "plan:" + helper()(goals)

@implementation("plan", "hidden")
def hidden(goals):
    return "hidden:" + getattr(s, "plan" + "_week")(goals)

@implementation("plan", "declared", needs=("week",))
def declared(goals):
    return getattr(s, "plan" + "_week")(goals)

@implementation("plan", "itself")
def itself(goals):
    return s.plan(goals)

@implementation("plan", "lacking")
def lacking(goals):
    return s.unmet()

@implementation("plan", "own-name")
def own_name(goals, plan_week=len):
    return plan_week(goals)
'''


@pytest.fixture
def parts(tmp_path, monkeypatch):
    package = tmp_path / "callstoy"
    package.mkdir()
    (package / "__init__.py").write_text("")
    (package / "solutions.py").write_text(textwrap.dedent(SOLUTIONS))
    (package / "arms.py").write_text(textwrap.dedent(ARMS))
    names = {"week": ("plain", "loud"), "plan": ("calls", "hidden", "declared", "itself", "lacking", "own-name")}
    (package / "esoi_selection.json").write_text(json.dumps({sid: {"default": found[0], "modules": {n: "callstoy.arms" for n in found}} for sid, found in names.items()}))
    monkeypatch.syspath_prepend(str(tmp_path))
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "kept"))
    yield Assembler("callstoy", package, ("callstoy.solutions",))
    for name in [m for m in sys.modules if m.split(".")[0] == "callstoy"]:
        sys.modules.pop(name)
    for key in [k for k in selection_registry.REGISTRY if k[0] == "callstoy"]:
        selection_registry.REGISTRY.pop(key)


def system(parts, **config):
    return parts.assemble(AssemblyConfig(solutions=("plan",), **config))


def test_the_needs_are_read_from_the_calls_also_through_a_cached_helper(parts):
    needs = {name: parts.calls_of(parts.load("plan", name)) for name in ("calls", "hidden", "declared", "own-name")}
    assert needs == {"calls": ["week"], "hidden": [], "declared": ["week"], "own-name": []}


def test_a_choice_and_an_option_hold_for_calls_beneath_and_two_systems_do_not_mix(parts):
    usual, loud, slashed = system(parts), system(parts, selections={"week": "loud"}), system(parts, options={"week": {"between": "/"}})
    assert [one["plan"](["a", "b"]) for one in (usual, loud, slashed, usual)] == ["plan:a+b", "plan:a!b", "plan:a/b", "plan:a+b"]
    assert usual.solutions() == ["week", "plan"]


def test_a_solution_that_needs_itself_and_a_need_nothing_meets_are_refused_before_the_start(parts):
    with pytest.raises(AssemblyError, match="dependency cycle: plan -> plan"):
        system(parts, selections={"plan": "itself"})
    with pytest.raises(AssemblyError, match="plan .lacking. needs unmet"):
        system(parts, selections={"plan": "lacking"})


def test_a_need_the_code_does_not_show_still_runs_this_systems_choice_and_is_reported(parts, caplog):
    assert system(parts, selections={"plan": "hidden", "week": "loud"})["plan"](["a", "b"]) == "hidden:a!b"
    assert "week was built while the system was running" in caplog.text and "needs=('week',)" in caplog.text


def test_run_holds_a_choice_for_what_is_called_beneath_and_a_part_keeps_its_own_name(parts):
    run = runner(parts)
    assert run("plan", ["a", "b"]) == "plan:a+b" and run("plan", ["a", "b"], arms={"week": "loud"}) == "plan:a!b"
    assert system(parts, options={"week": {"between": "/"}})["week"].__name__ == "plain"


def test_a_kept_answer_is_replaced_when_what_is_called_beneath_changes(parts, monkeypatch):
    run = runner(parts)
    assert run("plan", ["a", "b"]) == "plan:a+b"
    chosen = Assembler.pick
    monkeypatch.setattr(Assembler, "pick", lambda self, sid, name, cfg: selection_registry.Choice("loud", "test") if sid == "week" else chosen(self, sid, name, cfg))
    assert run("plan", ["a", "b"]) == "plan:a!b"


def test_outside_a_system_a_call_still_follows_the_cascade(parts):
    parts.prepare()
    parts.load("week", "plain")
    solutions = sys.modules["callstoy.solutions"]
    with declare.override("week", "loud"):
        assert solutions.plan_week(["a", "b"]) == "a!b"
    assert solutions.plan_week(["a", "b"], using="plain") == "a+b"


def test_an_answer_that_rests_on_a_result_that_can_vary_is_never_a_kept_one(parts):
    from esoi.runtime.assemble_by_name import entry
    run = runner(parts)
    assert run("plan", ["a", "b"]) == "plan:a+b" and run("plan", ["a", "b"]) == "plan:a+b" and entry.LAST["reused"]
    selection_registry.REGISTRY[("callstoy", "week")].keep = "never"
    assert run("plan", ["a", "b"]) == "plan:a+b" and not entry.LAST["reused"]
    assert run("plan", ["a", "b"]) == "plan:a+b" and not entry.LAST["reused"]
