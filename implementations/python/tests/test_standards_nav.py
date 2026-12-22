"""Navigating standards by risk tag and checking a commit's added lines against them."""
import subprocess

from esoi.understanding.spec_search import standards_check
from esoi.understanding.spec_search import standards_nav as nav

STANDARD = """# Thin routes

**Tags:** logic-in-entry-layer, low-quality-code
**Paths:** app/routes/**/*.py
**Rule:** A route delegates; helpers live in services.
**Check:** undecorated-def => Move this helper out of the route module.
**Check:** regex:\\bexpensive\\( => Costly call on every request.
**Check:** needs-test:tests/** => Ship a test with a route change.
"""

ROUTE = """router = object()


def helper():
    return 1


@router.get("/x")
def handler():
    expensive("q")
    expensive("q")  # standards-waive: thin one query text only
"""


def repo(tmp_path):
    (tmp_path / "docs/standards").mkdir(parents=True)
    (tmp_path / "docs/standards/thin.md").write_text(STANDARD)
    (tmp_path / "docs/standards/untagged.md").write_text("# Old standard\n\nNo header lines.\n")
    (tmp_path / "app/routes").mkdir(parents=True)
    (tmp_path / "app/routes/x.py").write_text(ROUTE)
    for cmd in (["init", "-q"], ["config", "user.email", "a@b.c"], ["config", "user.name", "t"], ["add", "-A"]):
        subprocess.run(["git", "-C", str(tmp_path), *cmd], check=True)
    return tmp_path


def test_only_tagged_standards_whose_paths_match_are_shown(tmp_path):
    root = repo(tmp_path)
    shown = nav.for_file(root / "app/routes/x.py")
    assert "A route delegates" in shown and "Old standard" not in shown
    assert nav.for_file(root / "README.md") == ""


def test_a_commit_is_checked_on_added_lines_and_waivers_need_a_reason(tmp_path):
    root = repo(tmp_path)
    found = {(f.standard, f.line) for f in standards_check.check_staged(root)}
    assert ("thin", 4) in found            # the undecorated helper
    assert ("thin", 10) in found           # the unwaived costly call
    assert ("thin", 11) not in found       # waived with a reason
    assert any(f.line == 0 for f in standards_check.check_staged(root))   # no test staged


def test_existing_code_is_not_flagged(tmp_path):
    root = repo(tmp_path)
    subprocess.run(["git", "-C", str(root), "-c", "user.email=a@b.c", "-c", "user.name=t", "commit", "-qm", "base"], check=True)
    (root / "README.md").write_text("changed\n")
    subprocess.run(["git", "-C", str(root), "add", "README.md"], check=True)
    assert standards_check.check_staged(root) == []


def test_rules_without_a_check_are_listed_for_the_staged_files(tmp_path):
    root = repo(tmp_path)
    (root / "docs/standards/manual.md").write_text(
        "# Manual\n\n**Tags:** low-quality-code\n**Paths:** app/routes/**/*.py\n**Rule:** Log a warning when you fall back.\n")
    text = standards_check.advisory(root)
    assert "Log a warning when you fall back" in text and "A route delegates" not in text


def test_the_hook_is_written_where_git_looks_and_never_overwrites_another(tmp_path):
    root = repo(tmp_path)
    path = standards_check.install_hook(root)
    assert path.name == "pre-commit" and "check-staged" in path.read_text()
    assert standards_check.install_hook(root) == path
    assert standards_check.install_hook(root, "/opt/py env/bin/python3") == path
    assert "'/opt/py env/bin/python3'" in path.read_text().split("for py in", 1)[1].split(";", 1)[0]
    path.write_text("#!/bin/sh\necho other\n")
    try:
        standards_check.install_hook(root)
    except FileExistsError:
        return
    raise AssertionError("another hook was overwritten")


def test_a_described_task_finds_standards_by_tag_keywords_and_a_vague_task_finds_none(tmp_path):
    root = repo(tmp_path)
    (root / "docs/standards/tags.csv").write_text(
        "tag,mitigates,meaning,keywords\nlogic-in-entry-layer,p1,Risk of logic in a route because it was written there,route;handler;ranking\n"
        "low-quality-code,p1,Risk of a change that breaks structure because a rule was missed,quality\n")
    assert "A route delegates" in nav.for_task(root, "add a route that does ranking of results")
    assert nav.for_task(root, "fix the typo in an email") == ""


def test_lint_enforces_the_standard_for_writing_standards(tmp_path):
    root = repo(tmp_path)
    assert any("not a row of tags.csv" in p for p in nav.lint(root))
    (root / "docs/standards/tags.csv").write_text(
        "tag,mitigates,meaning,keywords\nlogic-in-entry-layer,p1,A thing,route\nlow-quality-code,p1,Risk of x because y,quality\n")
    assert any("starts 'Risk of" in p for p in nav.lint(root))


LAYER = """# Own logic only

**Tags:** low-quality-code
**Paths:** app/**/*.py
**Rule:** Keep only what needs this project here.
**Check:** general-logic:app.storage, app.models => A library can hold this.
"""
RANKS = "def best(rows):\n    return sorted(rows, key=lambda r: r['score'])\n"


def staged_general(tmp_path, files, before=()):
    (tmp_path / "docs/standards").mkdir(parents=True)
    (tmp_path / "docs/standards/own.md").write_text(LAYER)
    (tmp_path / "app").mkdir()
    git = lambda *cmd: subprocess.run(["git", "-C", str(tmp_path), "-c", "user.email=a@b.c", "-c", "user.name=t", *cmd], check=True, capture_output=True)
    git("init", "-q")
    for name, text in before:
        (tmp_path / "app" / name).write_text(text)
    git("add", "-A")
    git("commit", "-qm", "base")
    for name, text in files:
        (tmp_path / "app" / name).write_text(text)
    git("add", "-A")
    return [(f.file, f.line) for f in standards_check.check_staged(tmp_path)]


def test_a_new_module_that_uses_nothing_of_the_projects_own_is_general_logic(tmp_path):
    rules = "import math\n\n\ndef due(age):\n    return age > 30\n"
    storing = "from app.storage import rows\n\n\ndef due(age):\n    return rows(age)\n"
    shapes = "class Row:\n    pass\n"
    assert staged_general(tmp_path, [("rules.py", rules), ("storing.py", storing), ("shapes.py", shapes)]) == [("app/rules.py", 4)]


def test_an_added_function_that_ranks_without_the_projects_own_names_is_general_logic(tmp_path):
    base = "from app.models import Row\n\n\ndef plain(x):\n    return x\n"
    own = "\n\ndef newest(rows):\n    return sorted([Row(r) for r in rows], key=str)\n"
    assert staged_general(tmp_path, [("mixed.py", base + own + "\n\n" + RANKS)], [("mixed.py", base)]) == [("app/mixed.py", 12)]


def test_old_general_logic_is_not_flagged_and_a_reasoned_waiver_holds(tmp_path):
    waived = RANKS.replace("(rows):", "(rows):  # standards-waive: own the order the screen draws")
    assert staged_general(tmp_path, [("old.py", RANKS + "\nLIMIT = 3\n"), ("new.py", waived)], [("old.py", RANKS)]) == []


def test_the_whole_tree_reads_old_code_and_gives_the_share_that_meets_the_standard(tmp_path):
    staged_general(tmp_path, [("shapes.py", "class Row:\n    pass\n")], [("old.py", RANKS)])
    text = standards_check.check_tree(tmp_path, "own")
    assert "app/old.py:1" in text and text.endswith("1 finding(s) in 1 of 2 files; share of files with none: 0.500")
