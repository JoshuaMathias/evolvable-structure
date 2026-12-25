"""What one file says is worked out once for each content, and what git says about a commit equals what a plain ``git diff`` says."""
import subprocess
from types import SimpleNamespace

import pytest

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import git_changes
from esoi.structure.intent_registry import intents, kept_facts


def fact(path, calls, also=None):
    def work_out():
        calls.append(path.read_text())
        return path.read_text().upper()
    return kept_facts.of_file("upper", path, work_out, [__file__], also)


def test_a_fact_is_worked_out_once_for_each_content(tmp_path):
    path, calls = tmp_path / "a.txt", []
    path.write_text("one")
    for _ in range(2):
        with kept_facts.keeping(tmp_path):
            assert fact(path, calls) == "ONE"
    assert calls == ["one"]
    path.write_text("two")
    with kept_facts.keeping(tmp_path):
        assert fact(path, calls) == "TWO" and fact(path, calls, also="more") == "TWO"
    path.write_text("one")    # the first content again: it is still known
    with kept_facts.keeping(tmp_path):
        assert fact(path, calls) == "ONE"
    assert calls == ["one", "two", "two"]
    with kept_facts.keeping(tmp_path, read=False):
        assert fact(path, calls) == "ONE"
    assert len(calls) == 4


def test_nothing_is_kept_outside_a_block_or_when_it_is_off(tmp_path):
    path, calls = tmp_path / "a.txt", []
    path.write_text("one")
    fact(path, calls)
    with kept_facts.keeping(tmp_path, enabled=False):
        fact(path, calls)
    assert len(calls) == 2 and not (tmp_path / ".esoi_cache").exists()


@pytest.mark.parametrize("broken", ["no database", "a folder", "a folder that is a file"])
def test_a_broken_store_only_costs_time(tmp_path, broken):
    path, calls = tmp_path / "a.txt", []
    path.write_text("one")
    if broken == "a folder that is a file":
        (tmp_path / ".esoi_cache").write_text("x")
    else:
        (tmp_path / ".esoi_cache").mkdir()
        store = tmp_path / ".esoi_cache" / kept_facts.FILE
        store.mkdir() if broken == "a folder" else store.write_text("this is no database, and long enough to be read as one" * 40)
    for _ in range(2):
        with kept_facts.keeping(tmp_path):
            assert fact(path, calls) == "ONE"
    assert len(calls) == (1 if broken == "no database" else 2)


def test_a_renewed_answer_takes_the_place_of_the_older_one(tmp_path):
    def ask(now):
        with kept_facts.keeping(tmp_path):
            return kept_facts.kept("state", "x", lambda: ["made", now], [__file__], renewed=lambda held: held if held[1] == now else ["renewed", now])
    assert [ask(1), ask(1), ask(2), ask(2)] == [["made", 1], ["made", 1], ["renewed", 2], ["renewed", 2]]


def git(root, *words):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *words], cwd=root, check=True, capture_output=True, text=True).stdout.strip()


def test_changed_since_equals_a_plain_git_diff_after_every_step(tmp_path):
    root = tmp_path / "work"
    (root / "code").mkdir(parents=True)
    git(root, "init", "-q")
    state = SimpleNamespace(root=root, cache=True)
    commits = []

    def put(name, text):
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / name).write_text(text)

    def commit():
        git(root, "add", "-A")
        git(root, "commit", "-q", "--allow-empty", "-m", "step")
        commits.append(git(root, "rev-parse", "--short", "HEAD"))

    def same():
        for paths in ((), ("code",), ("code", ":(exclude)code/b.py")):
            with intents.one_state(state):
                for one in commits:
                    plain = git(root, "diff", "--name-only", "--no-renames", one, "--", *paths).splitlines()
                    assert git_changes.changed_since(root, one, paths) == plain, (one, paths)
                assert git_changes.changed_since(root, "0" * 40, paths) is None
    steps = [lambda: put("code/a.py", "1\n"), lambda: put("code/b.py", "1\n"), lambda: put("code/a.py", "2\n"), lambda: put("code/a.py", "1\n"), lambda: (root / "code/b.py").unlink(),
             lambda: put("code/b.py", "1\n"), lambda: (root / "code/a.py").chmod(0o755), lambda: (root / "code/a.py").rename(root / "code/c.py"), lambda: put("other.txt", "x\n")]
    put("code/start.py", "0\n")
    commit()
    for step in steps:
        step()
        same()    # not committed yet
        commit()
        same()
    git(root, "reset", "-q", "--hard", commits[2])    # HEAD goes back: what is kept names a commit that is no longer above it
    same()
