"""A Python file whose only change is a docstring or a comment is not changed code (staleness comes only from an implementation's own code)."""
import subprocess
from types import SimpleNamespace

from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import staleness


def git(root, *args):
    subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=root, check=True, capture_output=True)


def repo(tmp_path, name, before):
    git(tmp_path, "init", "-q")
    (tmp_path / name).write_text(before)
    git(tmp_path, "add", name)
    git(tmp_path, "commit", "-qm", "one")
    return SimpleNamespace(root=tmp_path), subprocess.run(["git", "rev-parse", "HEAD"], cwd=tmp_path, capture_output=True, text=True).stdout.strip()


def test_a_docstring_or_comment_change_is_not_a_code_change(tmp_path):
    config, base = repo(tmp_path, "a.py", '"""CURRENT rule."""\n\ndef f(x):\n    """Doc."""\n    return x + 1  # one\n')
    (tmp_path / "a.py").write_text('"""ALTERNATIVE rule."""\n\ndef f(x):\n    """New doc."""\n    return x + 1  # two\n')
    assert staleness.code_changed(config, "a.py", base) is False


def test_a_code_change_counts_and_so_does_a_changed_string_that_is_not_a_docstring(tmp_path):
    config, base = repo(tmp_path, "a.py", '"""Doc."""\nNAME = "one"\n')
    (tmp_path / "a.py").write_text('"""Doc."""\nNAME = "two"\n')
    assert staleness.code_changed(config, "a.py", base) is True


def test_a_file_that_does_not_parse_and_a_non_python_file_compare_as_text(tmp_path):
    config, base = repo(tmp_path, "a.py", "def f(:\n")
    (tmp_path / "a.py").write_text("def f(:  # note\n")
    assert staleness.code_changed(config, "a.py", base) is True
    (tmp_path / "b.md").write_text("x")
    assert staleness.code_changed(config, "b.md", base) is True


def test_changed_files_leaves_out_a_docstring_only_python_file(tmp_path):
    config, base = repo(tmp_path, "a.py", '"""One."""\nX = 1\n')
    (tmp_path / "a.py").write_text('"""Two."""\nX = 1\n')
    assert staleness.code_changed(config, "a.py", base, "") is False
