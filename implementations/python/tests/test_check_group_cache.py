"""A rule group's findings are reused while nothing it reads has changed, and the cached check never differs from the full one."""
import json
import subprocess

import pytest

from esoi.structure.intent_registry import config, tables
from esoi.structure.structure_check import check, rules
from esoi.structure.structure_check.rules import group_cache

from test_entry_rules import project, rewrite  # noqa: F401  (the fixture and the specification editor)


def run(root, reuse, full=False):
    """The three result lists and the reuse count of one check of the repository."""
    return check.check_reusing(config.load(root), reuse=reuse, full=full)


def same_as_full(root):
    """The cached check and the full check give the same problems, advisory and information; returns how many groups were reused."""
    cached = run(root, True)
    full = run(root, False)
    assert cached[:3] == full[:3]
    return cached[3][0]


def commit(root, message="change"):
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@example.org"]
    subprocess.run(["git", "add", "-A"], cwd=root, check=True, capture_output=True)
    subprocess.run([*git, "commit", "-q", "-m", message], cwd=root, check=True, capture_output=True)


def first_problem_name(path):
    return rewrite(path, lambda row: None)


def test_every_builtin_group_declares_what_it_reads_or_runs_always():
    for group in rules.BUILTIN:
        assert group.reads is None or set(group.reads) <= set(group_cache.KINDS), group.summaries
    always = {group_cache.group_name(g) for g in rules.BUILTIN if g.reads is None}
    assert always == {"S35", "S47", "S53", "S70", "S74", "S76"}   # hierarchy, foundation and adoption read outside the repository, two read today's date, and one reads the tag table


def test_a_second_run_with_no_change_reuses_every_cacheable_group(project):
    first = run(project, True)
    second = run(project, True)
    assert first[:3] == second[:3] == run(project, False)[:3]
    cacheable = sum(g.reads is not None for g in rules.BUILTIN)
    assert second[3][0] == cacheable and first[3][0] == 0


def test_the_cli_says_when_groups_were_reused_and_full_runs_them_all(project):
    lines = []
    check.run_cli(config.load(project), False, False, say=lines.append)
    check.run_cli(config.load(project), False, False, say=lines.append)
    again = []
    check.run_cli(config.load(project), False, False, say=again.append)
    assert not any(line.startswith("info: ") and "rule groups unchanged" in line for line in lines[:len(lines) // 2])
    assert any("rule groups unchanged since the last check; `esoi check --full`" in line for line in again)
    full = []
    check.run_cli(config.load(project), False, False, say=full.append, full=True)
    assert not any("rule groups unchanged" in line for line in full)
    assert [l for l in again if "rule groups unchanged" not in l] == full


def test_a_changed_module_leaves_the_specs_only_group_alone_and_a_changed_record_reruns_every_group_that_reads_records(project):
    run(project, True)
    path = project / "demo" / "greet.py"
    path.write_text(path.read_text() + "\nEXTRA = 1\n")
    assert same_as_full(project) >= 1   # the wording group reads specifications and configuration only
    rewrite(project / "esoi" / "problems.csv", lambda r: r.update(name=r.get("name", "") + " again"))
    assert same_as_full(project) == 0   # every group that is not always run reads the specifications


@pytest.mark.parametrize("change", ["spec_prose", "add_and_remove_spec", "python_body", "unowned_python_file", "doc_page", "stale_generated_page",
                                    "results_row", "rating", "waiver", "configuration", "commit_and_dirty_tree"])
def test_the_cached_check_equals_the_full_check_after(project, change):
    root = project
    subprocess.run(["git", "init", "-q"], cwd=root, check=True, capture_output=True)
    commit(root, "start")
    same_as_full(root)
    if change == "spec_prose":
        rewrite(root / "esoi" / "solutions.csv", lambda r: r.update(name=r.get("name", "") + " reworded"))
    elif change == "add_and_remove_spec":
        path = root / "esoi" / "problems.csv"
        rows, cols = tables.read_csv(path), tables.read_header(path)
        tables.write_csv(path, cols, rows + [{**{c: "" for c in cols}, "problem_id": "extra-problem", "name": "Extra"}])
        same_as_full(root)
        tables.write_csv(path, cols, rows)
    elif change == "python_body":
        path = root / "demo" / "greet.py"
        path.write_text(path.read_text() + "\n\ndef added():\n    return 1\n")
    elif change == "unowned_python_file":
        (root / "scripts").mkdir(exist_ok=True)
        (root / "scripts" / "stray.py").write_text('"""Owned by nothing."""\n')
    elif change == "doc_page":
        readme = root / "README.md"
        readme.write_text((readme.read_text() if readme.exists() else "") + "\nA new line.\n")
    elif change == "stale_generated_page":
        page = root / "esoi" / "COMPONENTS.md"
        page.write_text(page.read_text() + "\nstale\n")
    elif change == "results_row":
        path = config.load(root).results_path
        rows, cols = tables.read_csv(path), tables.read_header(path)
        if rows:
            tables.write_csv(path, cols, rows + [dict(rows[-1], date="2026-01-01")])
        else:
            path.write_text(path.read_text() + "x\n")
    elif change == "rating":
        ratings = root / "evaluation" / "components" / "tier_one_ratings.csv"
        ratings.parent.mkdir(parents=True, exist_ok=True)
        ratings.write_text("date,metric_id,impl,score,answers\n2026-01-01,m,a,1,x\n")
    elif change == "waiver":
        waivers = root / "esoi" / "waivers.csv"
        tables.write_csv(waivers, ["rule", "path", "reason"], [dict(rule="S4", path="demo/big.py", reason="Grouped by subject.")])
        same_as_full(root)
        tables.write_csv(waivers, ["rule", "path", "reason"], [])
    elif change == "configuration":
        toml = root / "esoi.toml"
        toml.write_text('disable = ["S3"]\n' + toml.read_text())
    elif change == "commit_and_dirty_tree":
        path = root / "demo" / "greet.py"
        path.write_text(path.read_text() + "\nONE = 1\n")
        commit(root)
        same_as_full(root)
        path.write_text(path.read_text() + "\nTWO = 2\n")
    same_as_full(root)


def test_a_corrupt_or_unwritable_store_only_means_a_full_check(project):
    first = run(project, True)
    store = project / ".esoi_cache" / group_cache.STORE
    store.write_text("{not json")
    again = run(project, True)
    assert again[:3] == first[:3] and again[3][0] == 0
    store.write_text(json.dumps({"version": group_cache.VERSION, "groups": {"x": 1, "S1": None}}))
    assert run(project, True)[:3] == first[:3]
    store.unlink()
    (project / ".esoi_cache" / group_cache.STORE).mkdir()   # a directory where the file goes: the write fails and is skipped
    assert run(project, True)[:3] == first[:3]


def test_full_ignores_the_store_and_refreshes_it(project):
    run(project, True)
    forced = run(project, True, full=True)
    assert forced[3][0] == 0
    assert run(project, True)[3][0] == sum(g.reads is not None for g in rules.BUILTIN)


def test_a_waiver_a_group_used_is_still_counted_used_when_the_group_is_replayed(project):
    waivers = project / "esoi" / "waivers.csv"
    path = project / "demo" / "greet.py"
    path.write_text(path.read_text() + "\n" * 3 + "# padding\n" * 5)
    tables.write_csv(waivers, ["rule", "path", "reason"], [dict(rule="S4", path="demo/greet.py", reason="Grouped by subject.")])
    first = run(project, True)
    second = run(project, True)
    assert first[:3] == second[:3] == run(project, False)[:3]
    assert not any(line.startswith("S9") for line in second[0]) or any(line.startswith("S9") for line in first[0])
