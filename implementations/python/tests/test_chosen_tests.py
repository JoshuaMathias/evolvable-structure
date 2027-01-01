"""Whoever starts all tests of a project gets the ones that matter now: what was seen to run the change first, a spread over the rest after it."""
import subprocess
import sys

import pytest

from esoi.structure.intent_registry.review_the_impact_of_a_change import chosen_tests
from esoi.structure.intent_registry.review_the_impact_of_a_change.chosen_tests import Seen, choose

SEEN = {"t/test_a.py::one": Seen(1, {"low.py::f", "shared.py::s"}), "t/test_a.py::two": Seen(50, {"low.py::f", "low.py::g"}),
        "t/test_b.py::one": Seen(1, {"other.py::h", "shared.py::s"}), "t/test_b.py::two": Seen(1, {"other.py::h"}), "t/test_c.py::slow": Seen(900, {"low.py::f"})}


def test_the_tests_that_ran_the_change_come_first_and_the_cheapest_of_them():
    found = choose(list(SEEN), SEEN, ["low.py"], 5)
    assert "t/test_a.py::one" in found.tests and "t/test_a.py::two" not in found.tests and "t/test_c.py::slow" not in found.tests
    assert "t/test_a.py::two" in choose(list(SEEN), SEEN, ["low.py"], 60).tests      # it alone runs low.py::g


def test_what_failed_the_last_time_and_a_changed_test_always_run():
    seen = {**SEEN, "t/test_c.py::slow": Seen(900, {"low.py::f"}, passed=False)}
    assert {"t/test_c.py::slow", "t/test_b.py::one", "t/test_b.py::two"} <= set(choose(list(seen), seen, ["t/test_b.py"], 5).tests)


def test_a_test_nobody_has_seen_takes_its_turn_and_a_change_no_test_ran_is_named():
    found = choose([*SEEN, "t/test_new.py::x"], SEEN, ["lonely.py"], 20)
    assert "t/test_new.py::x" in found.tests and found.unreached == ["lonely.py"]


def test_a_change_that_everything_runs_leaves_time_for_tests_nobody_has_seen():
    seen = {f"t/test_a.py::{n}": Seen(1, {"low.py::f"}) for n in range(200)}
    found = choose([*seen, *(f"t/test_new.py::{n}" for n in range(200))], seen, ["low.py"], 100)
    assert found.changed >= 60 and found.unseen >= 10 and len(found.tests) <= 105


def test_many_changed_test_files_stay_within_the_time():
    seen = {f"t/test_{f}.py::{n}": Seen(1, {"low.py::f"}) for f in "abcd" for n in range(100)}
    found = choose(list(seen), seen, [f"t/test_{f}.py" for f in "abcd"], 100)
    assert len(found.tests) <= 100 and {t.partition("::")[0] for t in found.tests} == {f"t/test_{f}.py" for f in "abcd"}


def test_what_is_kept_is_read_again_and_a_broken_store_is_no_knowledge(tmp_path):
    chosen_tests.save(tmp_path, SEEN)
    assert chosen_tests.load(tmp_path) == SEEN
    (tmp_path / chosen_tests.STORE).write_text("{")
    assert chosen_tests.load(tmp_path) == {}


@pytest.fixture
def project(tmp_path):
    """Two modules, each with a quick test and a slow one, in a project that allows one second of tests."""
    (tmp_path / "esoi.toml").write_text("[tests]\nseconds = 1\n")
    (tmp_path / ".gitignore").write_text(".esoi_cache/\n__pycache__/\n")
    for name in ("low", "other"):
        (tmp_path / f"{name}.py").write_text("def f():\n    return 1\n")
        (tmp_path / f"test_{name}.py").write_text(f"import time\nimport {name}\n\n\ndef test_quick():\n    assert {name}.f()\n\n\ndef test_slow():\n    time.sleep(0.8)\n    assert {name}.f()\n")
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.org"]
    for words in (["init", "-q"], ["add", "-A"], ["commit", "-q", "-m", "start"]):
        subprocess.run([*git, *words], cwd=tmp_path, check=True, capture_output=True)

    def run(*words):
        done = subprocess.run([sys.executable, "-m", "pytest", "-v", "-p", "no:cacheprovider", *words], cwd=tmp_path, capture_output=True, text=True)
        return done.stdout + done.stderr
    return run


@pytest.mark.skipif(sys.version_info < (3, 12), reason="what a test runs is noted from Python 3.12 on")
def test_starting_everything_runs_the_choice_and_says_so(project, tmp_path):
    assert "4 passed" in project("--all-tests")
    (tmp_path / "low.py").write_text("def f():\n    return 2\n")
    said = project()
    assert "ESOI ran 3 of 4 tests" in said and "test_low.py::test_slow PASSED" in said and "test_other.py::test_slow" not in said and "--all-tests" in said
    assert "2 passed" in project("test_other.py") and "1 passed" in project("test_low.py::test_slow")      # what is named runs as asked
    (tmp_path / "esoi.toml").write_text("[tests]\nchoose = false\nseconds = 1\n")
    assert "4 passed" in project()


def test_many_quick_tests_are_all_run_once_some_were_seen():
    quick = {f"t/test_q.py::{n}": Seen(0.001, {"low.py::f"}) for n in range(30)}
    everything = [*quick, *(f"t/test_r.py::{n}" for n in range(5000))]
    assert chosen_tests.expected_seconds(everything, {}) > chosen_tests.SECONDS > chosen_tests.expected_seconds(everything, quick)
