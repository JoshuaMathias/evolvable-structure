"""The facts structure quality reads from each module are kept between runs: a changed module is parsed again and an unchanged one is not, a cache
written by other parsing code is ignored, a missing, broken or unwritable cache changes nothing but the time, and the specification signature the staleness
rules key on sees every edit."""
import json
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from esoi.structure.structure_quality import project
fact_cache = project
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import ownership_index

PARSED_BY = project.parse_module
CACHE = Path(fact_cache.CACHE_DIR) / fact_cache.CACHE_FILE


@pytest.fixture
def repo(tmp_path, monkeypatch):
    (tmp_path / "pkg").mkdir()
    (tmp_path / "pkg" / "a.py").write_text("import os\n\n\ndef one(x):\n    return x + 1\n")
    (tmp_path / "pkg" / "b.py").write_text("from pkg import a\n\n\ndef two(y):\n    if y:\n        return a.one(y)\n    return 0\n")
    monkeypatch.setattr(project, "listed", lambda root: ["pkg/a.py", "pkg/b.py"])
    return tmp_path


def fresh_process(monkeypatch, counter):
    """A new process: nothing parsed yet, and a count of the files parsed from now on."""
    project.FACTS.clear()

    def counting(root, path, text):
        counter.append(path)
        return PARSED_BY(root, path, text)
    monkeypatch.setattr(project, "parse_module", counting)


def shape(loaded):
    return {p: (m.lines, m.functions, m.imports, sorted(m.names), m.tokens) for p, m in loaded.modules.items()}


def test_a_changed_module_is_parsed_again_and_an_unchanged_one_is_not(repo, monkeypatch):
    parsed = []
    fresh_process(monkeypatch, parsed)
    first = project.load(repo)
    assert sorted(parsed) == ["pkg/a.py", "pkg/b.py"] and (repo / CACHE).is_file()
    parsed.clear()
    fresh_process(monkeypatch, parsed)
    second = project.load(repo)
    assert parsed == [] and shape(second) == shape(first)   # same answers, nothing parsed
    (repo / "pkg" / "a.py").write_text("import os\n\n\ndef one(x):\n    return x + 2\n\n\ndef three():\n    return 3\n")
    parsed.clear()
    fresh_process(monkeypatch, parsed)
    third = project.load(repo)
    assert parsed == ["pkg/a.py"]
    assert [f[0] for f in third.modules["pkg/a.py"].functions] == ["one", "three"] and shape(third)["pkg/b.py"] == shape(first)["pkg/b.py"]


def test_the_syntax_tree_is_still_there_for_the_metrics_that_walk_it(repo, monkeypatch):
    parsed = []
    fresh_process(monkeypatch, parsed)
    project.load(repo)
    fresh_process(monkeypatch, parsed)
    warm = project.load(repo)
    assert warm.modules["pkg/b.py"].tree is not None and any(n.__class__.__name__ == "FunctionDef" for n in warm.modules["pkg/b.py"].walk())


def test_a_cache_written_by_other_parsing_code_is_ignored(repo, monkeypatch):
    parsed = []
    fresh_process(monkeypatch, parsed)
    expected = shape(project.load(repo))
    data = json.loads((repo / CACHE).read_text())
    assert data["parser"] == fact_cache.parser_digest(project.PARSER_FILES)
    for entry in data["files"].values():
        entry["facts"]["lines"] = 9999   # a fact the current code would never derive
    data["parser"] = "digest of an older parser"
    (repo / CACHE).write_text(json.dumps(data))
    parsed.clear()
    fresh_process(monkeypatch, parsed)
    again = project.load(repo)
    assert sorted(parsed) == ["pkg/a.py", "pkg/b.py"] and shape(again) == expected
    data["version"] = fact_cache.VERSION + 1   # a newer format is ignored the same way
    data["parser"] = fact_cache.parser_digest(project.PARSER_FILES)
    (repo / CACHE).write_text(json.dumps(data))
    parsed.clear()
    fresh_process(monkeypatch, parsed)
    assert shape(project.load(repo)) == expected and len(parsed) == 2


def test_a_deleted_broken_or_unwritable_cache_does_not_break_the_load(repo, monkeypatch):
    parsed = []
    fresh_process(monkeypatch, parsed)
    expected = shape(project.load(repo))
    (repo / CACHE).unlink()
    fresh_process(monkeypatch, parsed)
    assert shape(project.load(repo)) == expected and (repo / CACHE).is_file()
    for broken in ("", "not json", "[1, 2]", json.dumps({"version": 1, "parser": "x", "files": 3}), json.dumps({"files": {"pkg/a.py": 5}})):
        (repo / CACHE).write_text(broken)
        fresh_process(monkeypatch, parsed)
        assert shape(project.load(repo)) == expected
    (repo / CACHE).unlink()
    (repo / CACHE.parent / ".gitignore").unlink()   # the cache's own, which keeps it out of git
    (repo / CACHE.parent).rmdir()
    (repo / fact_cache.CACHE_DIR).write_text("a file where the folder should be")   # the cache cannot be created
    fresh_process(monkeypatch, parsed)
    assert shape(project.load(repo)) == expected
    (repo / fact_cache.CACHE_DIR).unlink()
    (repo / fact_cache.CACHE_DIR).mkdir()
    (repo / fact_cache.CACHE_DIR).chmod(0o500)   # the folder cannot be written
    try:
        fresh_process(monkeypatch, parsed)
        assert shape(project.load(repo)) == expected
    finally:
        (repo / fact_cache.CACHE_DIR).chmod(0o700)
    assert not [p for p in (repo / fact_cache.CACHE_DIR).iterdir() if p.name.endswith(".tmp")]   # no half-written file is left behind


def test_files_removed_from_the_project_leave_the_cache(repo, monkeypatch):
    parsed = []
    fresh_process(monkeypatch, parsed)
    project.load(repo)
    monkeypatch.setattr(project, "listed", lambda root: ["pkg/a.py"])
    fresh_process(monkeypatch, parsed)
    project.load(repo)
    assert list(json.loads((repo / CACHE).read_text())["files"]) == ["pkg/a.py"]


def test_the_record_signature_sees_an_edit_a_new_file_and_a_removed_file(tmp_path, monkeypatch):
    monkeypatch.setattr(ownership_index, "spec_folders", lambda config: [("", tmp_path)])
    empty = ownership_index.signature(None)
    assert empty == ()
    (tmp_path / "solutions.csv").write_text("solution_id\na\n")
    (tmp_path / "metrics.csv").mkdir()   # not a file: not a specification
    one = ownership_index.signature(None)
    assert [Path(p).name for p, _, _ in one] == ["solutions.csv"]
    (tmp_path / "solutions.csv").write_text("solution_id\na\nb\n")
    two = ownership_index.signature(None)
    assert two != one
    (tmp_path / "components.csv").write_text("component_id\nc\n")
    assert [Path(p).name for p, _, _ in ownership_index.signature(None)] == ["components.csv", "solutions.csv"]
    (tmp_path / "solutions.csv").unlink()
    assert [Path(p).name for p, _, _ in ownership_index.signature(None)] == ["components.csv"]
