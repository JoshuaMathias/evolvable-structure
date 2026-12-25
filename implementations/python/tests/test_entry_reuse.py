"""After a change the entry check runs again only the examples the change can reach, and what it reports never differs from a run with no cache."""
import sys
from dataclasses import replace

import pytest

from esoi.structure.intent_registry import config
from esoi.structure.structure_check import check
from esoi.structure.structure_check.rules import entry_reuse

from test_entry_rules import project, rewrite  # noqa: F401  (the fixture and the specification editor)

TRACED = pytest.mark.skipif(not hasattr(sys, "monitoring"), reason="before Python 3.12 nothing is traced, and every example runs each time")
WORDS = '''"""The words of a greeting."""
import functools
from pathlib import Path


def shout(text):
    return text


@functools.lru_cache
def mark():
    return "!"


def note():
    return (Path(__file__).parent / "note.md").read_text().strip()


def greeting(name):
    if note() != "kept":
        raise ValueError("the note is gone")
    return shout("Hello, " + name + mark())
'''


@pytest.fixture
def words(project):   # noqa: F811
    """The example project, its greeting made by a second module through a call, a remembered answer, a late import and a document."""
    package = project / "demo"
    (package / "words.py").write_text(WORDS)
    (package / "note.md").write_text("kept\n")
    (package / "late.py").write_text('"""Imported inside a function."""\n\n\ndef same(text):\n    return text\n')
    (package / "aside.py").write_text('"""Nothing uses this."""\n\n\ndef unused():\n    return 1\n')
    greet = package / "greet.py"
    text = greet.read_text()
    assert '    return f"Hello, {name}!"' in text
    greet.write_text(text.replace('    return f"Hello, {name}!"', '    from demo.late import same\n    return same(greeting(name))').replace("\nfrom ", "\nfrom demo.words import greeting\nfrom ", 1))
    check.write_docs(config.load(project), say=lambda text: None)
    return project


def cached(root):
    return check.check_reusing(config.load(root), reuse=True)[:3]


def plain(root):
    return check.check_report(replace(config.load(root), cache=False))


def edit(root, name, old, new):
    path = root / name
    text = path.read_text()
    assert old in text, (name, old)
    path.write_text(text.replace(old, new, 1))


FAULTS = {
    "a function's body breaks": lambda root: edit(root, "demo/words.py", "    return text\n", "    raise RuntimeError('broken')\n"),
    "a function is removed": lambda root: edit(root, "demo/words.py", "def shout(text):\n    return text\n", ""),
    "the imported function is renamed": lambda root: edit(root, "demo/words.py", "def greeting(", "def welcome("),
    "a function that remembers breaks": lambda root: edit(root, "demo/words.py", '    return "!"', "    raise RuntimeError('broken')"),
    "a module imported inside a function breaks": lambda root: edit(root, "demo/late.py", "    return text\n", "    raise RuntimeError('broken')\n"),
    "a module fails while it loads": lambda root: edit(root, "demo/late.py", "\n\ndef same", "\nraise RuntimeError('broken')\n\n\ndef same"),
    "a module does not parse": lambda root: edit(root, "demo/words.py", "def greeting(name):", "def greeting(name:"),
    "a document that is read changes": lambda root: (root / "demo" / "note.md").write_text("other\n"),
    "a document that is read is removed": lambda root: (root / "demo" / "note.md").unlink(),
    "the example no longer fits": lambda root: edit(root, "demo/greet.py", 'example="Ada"', "example=3"),
    "a wrong implementation is selected": lambda root: rewrite(root / "esoi" / "solutions.csv", lambda r: r["solution_id"] == "greet-a-person" and r.update(selected="nobody")),
    "the README promises something else": lambda root: edit(root, "README.md", "'Hello, Ada!'", "'Hi, Ada!'"),
    "a generated page is outdated": lambda root: (root / "esoi" / "COMPONENTS.md").write_text("stale\n"),
}


@pytest.mark.parametrize("fault", FAULTS)
def test_the_cached_check_finds_what_a_check_without_cache_finds(words, fault):
    before = cached(words)
    assert before == plain(words)
    files = {path: path.read_bytes() for path in words.rglob("*") if path.is_file() and ".esoi_cache" not in path.parts and "__pycache__" not in path.parts}
    FAULTS[fault](words)
    after = cached(words)
    assert after == plain(words)
    assert after != before, "the fault is not one the check reports"
    assert cached(words) == after
    for path, content in files.items():
        if not path.is_file() or path.read_bytes() != content:
            path.write_bytes(content)
    assert cached(words) == before


def asked(monkeypatch):
    """The ids each entry check of this process was told to run; None stands for all of them."""
    seen = []
    decided = entry_reuse.planned

    def planned(*given):
        plan = decided(*given)
        seen.append(None if plan.wanted is None else set(plan.wanted))
        return plan
    monkeypatch.setattr(entry_reuse, "planned", planned)
    return seen


@TRACED
def test_a_change_runs_again_only_what_it_can_reach(words, monkeypatch):
    cached(words)
    seen = asked(monkeypatch)
    edit(words, "demo/aside.py", "return 1", "return 2")
    cached(words)
    assert seen == [set(), set()]    # no id and not the README: nothing they rest on says something else
    seen.clear()
    edit(words, "demo/late.py", "    return text\n", "    text = str(text)\n    return text\n")
    cached(words)
    assert all(one is None or one & {"greet-a-person", "README.md"} for one in seen)


@TRACED
def test_a_specification_a_library_or_a_configuration_change_runs_every_example_again(words, monkeypatch):
    cached(words)
    seen = asked(monkeypatch)
    rewrite(words / "esoi" / "problems.csv", lambda r: r.update(name=r.get("name", "") + " again"))
    cached(words)
    assert seen == [None, None]
    seen.clear()
    monkeypatch.setattr(entry_reuse, "installed_packages", lambda: "another set")
    edit(words, "demo/aside.py", "return 1", "return 2")
    cached(words)
    assert seen == [None, None]


@TRACED
def test_a_failure_is_kept_only_when_it_came_twice(words, monkeypatch):
    FAULTS["a function's body breaks"](words)
    cached(words)
    seen = asked(monkeypatch)
    for value, again in ((2, True), (3, False)):    # the first change runs the failing id again and finds the same; the second keeps it
        edit(words, "demo/aside.py", f"return {value - 1}", f"return {value}")
        cached(words)
        assert ("greet-a-person" in seen[0]) is again
        seen.clear()


def test_full_runs_every_example_and_works_every_fact_out_again(words, monkeypatch):
    cached(words)
    seen = asked(monkeypatch)
    full = check.check_reusing(config.load(words), reuse=True, full=True)[:3]
    assert seen == [None, None] and full == plain(words)
