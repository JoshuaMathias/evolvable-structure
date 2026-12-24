"""One entry check shares an entry call between a composite and its part (rule S37): the part runs once, outside a check nothing is shared, and workers give the rows of one process."""
import json
import os
import shutil
import subprocess
import sys
import typing
from pathlib import Path

import pytest

from esoi import solution
from esoi.runtime.assemble_by_name import entry_check
from esoi.runtime.assemble_by_name.assemble import Assembler
from esoi.runtime.assemble_by_name.assembly_config import AssemblyConfig
from esoi.runtime.assemble_by_name.build_parts import SHARED
from esoi.runtime.assemble_by_name.entry import runner
from esoi.runtime.assemble_by_name.lazy_need import Lazy

CALLS: list = []


@solution("shared-leaf", scope="sharetest", kind="event", entry="go", example="x")
class Leaf(typing.Protocol):
    def go(self, text: str) -> str: ...


@solution("shared-composite", scope="sharetest", kind="event", entry="go", example="x")
class Composite(typing.Protocol):
    def go(self, text: str) -> str: ...


class Counting:
    def go(self, text):
        CALLS.append(text)
        return f"leaf:{text}" if not isinstance(text, Unhashable) else "unhashable"


class Raising:
    def go(self, text):
        CALLS.append(text)
        raise ValueError("the part is broken")


class Through:
    def __init__(self, leaf: Lazy[Leaf]):
        self.leaf = leaf

    def go(self, text):
        return self.leaf.go(text)


class Unhashable:
    __hash__ = None


@pytest.fixture()
def one(tmp_path: Path, monkeypatch):
    """The runner of a two-solution package whose composite reaches the leaf through a lazy need, inside an entry check."""
    monkeypatch.setenv("ESOI_IN_ENTRY_CHECK", "1")
    monkeypatch.delenv("ESOI_ENTRY_SHARE", raising=False)
    CALLS.clear()
    parts = Assembler("sharetest", tmp_path)
    parts.register("shared-leaf", "counting", Counting)
    parts.register("shared-composite", "through", Through)
    bound = runner(parts)
    def one(target, input=None, arms=None, **kw):
        return bound(target, input, arms={"shared-leaf": "counting", "shared-composite": "through", **(arms or {})}, **kw)
    one.assembler = parts
    yield one
    SHARED.clear()


def test_a_part_reached_through_a_composite_and_then_alone_runs_once(one):
    assert one("shared-composite", "x", environ={}) == "leaf:x"
    assert one("shared-leaf", "x", environ={}) == "leaf:x"
    assert CALLS == ["x"]
    assert one("shared-leaf", "y", environ={}) == "leaf:y"    # other arguments run
    assert CALLS == ["x", "y"]


def test_the_part_alone_first_is_shared_with_the_composite_after_it(one):
    one("shared-leaf", "x", environ={})
    one("shared-composite", "x", environ={})
    assert CALLS == ["x"]


def test_an_entry_that_raises_gives_the_same_failing_row_to_the_composite_and_the_part(one, monkeypatch):
    one.assembler.register("shared-leaf", "raising", Raising)
    rows: list = []
    arms = {"shared-leaf": "raising"}
    def run_one(target, example, environ):
        return one(target, example, environ=environ, arms=arms)
    run_one.assembler = one.assembler
    monkeypatch.setattr(entry_check, "targets", lambda assembler: [(sid, "solution", "event", "x") for sid in ("shared-composite", "shared-leaf")])
    entry_check.check_each(run_one, rows)
    by_id = {row["id"]: row for row in rows}
    assert by_id["shared-composite"]["outcome"] == by_id["shared-leaf"]["outcome"] == "fail"
    assert by_id["shared-composite"]["detail"] == by_id["shared-leaf"]["detail"] == "ValueError: the part is broken"
    assert CALLS == ["x"]


def test_an_unhashable_argument_is_not_shared(one):
    part = one.assembler.assemble(AssemblyConfig(solutions=("shared-leaf",), selections={"shared-leaf": "counting"}, share_entries=True))["shared-leaf"]
    assert part.go(Unhashable()) == part.go(Unhashable()) == "unhashable"
    assert len(CALLS) == 2


def test_a_mapping_argument_is_shared_by_its_value(one):
    part = one.assembler.assemble(AssemblyConfig(solutions=("shared-leaf",), selections={"shared-leaf": "counting"}, share_entries=True))["shared-leaf"]
    part.go({"a": [1, 2]})
    part.go({"a": [1, 2]})
    assert len(CALLS) == 1


def test_outside_an_entry_check_nothing_is_shared(one, monkeypatch):
    monkeypatch.delenv("ESOI_IN_ENTRY_CHECK")
    one("shared-composite", "x", environ={})
    one("shared-leaf", "x", environ={})
    assert CALLS == ["x", "x"]


def test_the_switch_turns_sharing_off_inside_a_check(one, monkeypatch):
    monkeypatch.setenv("ESOI_ENTRY_SHARE", "0")
    one("shared-composite", "x", environ={})
    one("shared-leaf", "x", environ={})
    assert CALLS == ["x", "x"]


def key(rows):
    return [(r["id"], r["level"], r["kind"], r["outcome"], r["detail"]) for r in rows]


def rows_in_child(root, workers):
    """The rows of ``entry_cli --json`` in its own process (the check blocks the network and programs for the rest of its process)."""
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(one for one in sys.path if one))
    done = subprocess.run([sys.executable, "-m", "esoi.runtime.assemble_by_name.entry_cli", "--json", "--workers", str(workers), str(root)],
                          cwd=root, env=env, capture_output=True, text=True, timeout=300)
    return json.loads(done.stdout.strip().splitlines()[-1])


def test_one_worker_and_several_workers_give_the_same_rows(repo, monkeypatch):
    monkeypatch.setenv("ESOI_IN_ENTRY_CHECK", "1")
    alone = rows_in_child(repo, 1)
    several = entry_check.check_entries(repo, workers=3)
    assert alone and key(alone) == key(several)


def test_a_crashing_worker_gives_fail_rows_and_no_hang(repo, monkeypatch):
    monkeypatch.setenv("ESOI_IN_ENTRY_CHECK", "1")
    monkeypatch.setattr(entry_check.sys, "executable", shutil.which("false"))   # /bin/false on Linux, /usr/bin/false on macOS
    rows = entry_check.check_entries(repo, workers=2)
    assert rows and all(r["outcome"] == "fail" and "worker exited" in r["detail"] for r in rows)
