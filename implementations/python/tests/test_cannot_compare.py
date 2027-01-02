"""A result whose commit this clone doesn't hold: it reads as unknown, never as unchanged, unless the fingerprint of the code in its row settles it. And what counts of a package's ``__init__``, and a drop of the
selected implementation's score."""
import csv
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evaluation" / "components"))

from esoi.optimization.leaderboard import board_report, results_log, score_drop
from esoi.optimization.measurement_harness import rerun_stale
from esoi.optimization.measurement_harness.record_result import record_result
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import attest, code_fingerprint, package_init, source_digest, stale_reasons, staleness
from esoi.structure.intent_registry import config as config_module
from esoi.structure.intent_registry import registry
from esoi.structure.structure_check import check
from shared_fixtures import staleness_fixture

HISTORY = ("fetch-depth: 0", "git fetch --unshallow")


def git(root, *args):
    return subprocess.run(["git", "-c", "user.email=a@example.com", "-c", "user.name=a", *args], cwd=root, check=True, capture_output=True, text=True).stdout.strip()


def commit(root, text="change"):
    git(root, "add", "-A")
    git(root, "commit", "-q", "-m", text)
    return git(root, "rev-parse", "--short", "HEAD")


def built(tmp_path, rule="", step="touch-a-doc"):
    root = tmp_path / "repo"
    shutil.copytree(staleness_fixture.build(step).root, root)
    if rule:
        (root / "esoi.toml").write_text((root / "esoi.toml").read_text() + f'staleness_rule = "{rule}"\n')
        commit(root, "rule")
    return root, config_module.load(root / "esoi.toml")


def row_of(cfg, component="gamma_eval"):
    record_result(dict(component=component, impl="live", cases=4, passed=4, dev="4/4", heldout="0/0", model_calls=0, tokens_in=0, tokens_out=0, seconds=0, sample=""), cfg)
    return results_log.latest_results(cfg.results_path)[component]["live"]


def shallow(root, tmp_path, name="shallow"):
    subprocess.run(["git", "clone", "-q", "--depth", "1", f"file://{root}", str(tmp_path / name)], check=True)
    return config_module.load(tmp_path / name / "esoi.toml")


def old_row(row):
    return {k: v for k, v in row.items() if k != "code_fingerprint"}


@pytest.mark.parametrize("rule", ["", "component_paths", "repo_wide"])
def test_a_shallow_clone_never_calls_a_result_current_that_it_cannot_compare(tmp_path, rule):
    root, cfg = built(tmp_path, rule)
    row = row_of(cfg)
    commit(root, "result")
    cfg = shallow(root, tmp_path)
    why = stale_reasons.stale_reason(cfg, "gamma_eval", old_row(row))
    assert "can't be compared" in why and all(words in why for words in HISTORY)
    assert stale_reasons.stale_reason(cfg, "gamma_eval", row) == ""             # the same code: its stored fingerprint settles it
    (cfg.root / "pkg" / "gamma.py").write_text("def run():\n    return 0\n")
    assert "isn't what it was" in stale_reasons.stale_reason(cfg, "gamma_eval", row)


def test_a_result_of_a_squashed_commit_is_unknown_until_it_is_run_again_and_then_never_again(tmp_path):
    root, cfg = built(tmp_path)
    row = dict(old_row(row_of(cfg)), git_sha="abcdef1")
    assert "squash" in stale_reasons.stale_reason(cfg, "gamma_eval", row) and "fetch-depth" not in stale_reasons.stale_reason(cfg, "gamma_eval", row)
    again = dict(row_of(cfg), git_sha="abcdef2")                                # run again, and squashed once more
    assert stale_reasons.stale_reason(cfg, "gamma_eval", again) == ""
    assert "'scaffold' is not the name of a commit" in stale_reasons.stale_reason(cfg, "gamma_eval", dict(row, git_sha="scaffold"))


def test_every_command_says_it_and_strict_fails(tmp_path, repo, monkeypatch):
    monkeypatch.setattr(sys, "path", list(sys.path))   # the clone's folder must not stay on it for the next test
    cfg = config_module.load(repo)
    git(repo, "init", "-q")
    first = commit(repo, "first")
    text = cfg.results_path.read_text().replace("scaffold", first)
    cfg.results_path.write_text(text)
    commit(repo, "results")
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import stale_reason

    def board(config, **asked):
        lines = []
        return board_report.board(config, registry.load(config), stale=stale_reason, attested=attest.note, say=lines.append, **asked), "\n".join(lines)
    assert board(cfg, strict=True)[0] == 0
    here = shallow(repo, tmp_path)
    failed, said = board(here, strict=True)
    assert failed == 1 and "live is selected, but it can't be compared" in said and HISTORY[0] in said
    assert board(here)[0] == 0
    lines = []
    rerun_stale.rerun_stale(here, lines.append, plan=True, run_all=True)
    assert "greet_a_person/live: would run" in lines and any("can't be compared" in line for line in lines)
    lines = []
    staleness.explain_cli(here, "greet_a_person", lines.append)
    assert all("can't be compared" in line for line in lines)
    told = check.information_lines([f"S20 x: {stale_reason(here, 'greet_a_person', results_log.latest_results(here.results_path)['greet_a_person']['live'])}"], False)
    assert len(told) == 1 and "can't be compared" in told[0]


def test_code_in_another_repository_that_is_not_here_or_not_known_is_not_called_unchanged(tmp_path):
    root, cfg = built(tmp_path)
    beside = tmp_path / "sibling"
    (beside / "pkg").mkdir(parents=True)
    (beside / "pkg" / "a.py").write_text("A = 1\n")
    git(beside, "init", "-q")
    commit(beside)
    cfg.code_paths = [*cfg.code_paths, "../sibling/pkg"]
    row = row_of(cfg)
    assert stale_reasons.external_reason(cfg, row) == ""
    gone = dict(row, code_shas="../sibling/pkg@abcdef1")
    assert stale_reasons.external_reason(cfg, gone) == ""                        # the folder's own id in the row settles it
    assert "can't be compared" in stale_reasons.external_reason(cfg, old_row(gone))
    beside.rename(tmp_path / "elsewhere")
    assert "check that repository out" in stale_reasons.external_reason(cfg, row)


def test_an_attested_result_keeps_the_fingerprint_of_the_code_it_was_attested_for(tmp_path):
    root, cfg = built(tmp_path)
    row_of(cfg)
    commit(root, "result")
    (root / "pkg" / "gamma.py").write_text("from pkg import SCALE\nfrom pkg.util import helper\n\n\ndef run():\n    return SCALE * helper()\n")
    commit(root, "same product")
    path = attest.path_of(cfg)
    path.write_text("date,component,impl,from_sha,through_sha,author,reason,files\n2026-01-01,other_eval,live,a,b,x,why,f\n")
    attest.attest(cfg, "gamma_eval", "live", "the same product", say=lambda *_: None)
    assert [r["code_fingerprint"] != "" for r in csv.DictReader(path.open())] == [False, True]
    commit(root, "attested")
    here = shallow(root, tmp_path)
    assert stale_reasons.stale_reason(here, "gamma_eval", results_log.latest_results(here.results_path)["gamma_eval"]["live"]) == ""


def test_the_stored_digest_leaves_out_prose_and_layout_and_keeps_what_the_code_says():
    def digest(text):
        return code_fingerprint.code_text(text.encode())
    assert digest('"""One."""\ndef f(a):\n    return a+1  # why\n') == digest('def f(a):\n\n    """Two."""\n    return a + 1\n')
    assert digest("def f(a):\n    return a + 1\n") != digest("def f(a):\n    return a - 1\n")
    assert "type_params" not in source_digest.plain(__import__("ast").parse("def f(): return None"))


PACKAGE = {
    "pkg/__init__.py": "from .words import by_words\nfrom .other import more\nLIMIT = 3\n\n\ndef near(a):\n    return inner(a) < LIMIT\n\n\ndef inner(a):\n    return a\n\n\ndef unused():\n    return 1\n",
    "pkg/words.py": "def by_words(a):\n    return a\n", "pkg/other.py": "def more():\n    return 1\n"}


@pytest.mark.parametrize("uses, changed, counts", [
    ("import pkg\n\n\ndef run():\n    return pkg.near(1)\n", ("def inner(a):\n    return a", "def inner(a):\n    return -a"), True),
    ("import pkg as p\n\n\ndef run():\n    return p.near(1)\n", ("LIMIT = 3", "LIMIT = 4"), True),
    ("from pkg import near\n", ("LIMIT = 3", "LIMIT = 4"), True),
    ("from pkg import *\n", ("return 1", "return 2"), True),
    ("import pkg\n\n\ndef run():\n    return vars(pkg)\n", ("return 1", "return 2"), True),
    ("from pkg import near\n", ("return 1", "return 2"), False),
    ("from pkg import near\n", ("import more", "import more, less"), False),
    ("from pkg import near\n", ("LIMIT = 3", "LIMIT = 3   # at most"), False),
    ("from pkg import by_words\n", ("LIMIT = 3", "LIMIT = 4"), False),
    ("from pkg.words import by_words\n", ("LIMIT = 3", "LIMIT = 4"), False),
])
def test_a_change_in_a_package_init_counts_for_what_the_arm_uses_of_it(tmp_path, uses, changed, counts):
    root, cfg = built(tmp_path)
    for name, text in PACKAGE.items():
        (root / name).write_text(text)
    (root / "pkg" / "gamma.py").write_text(uses)
    sha = commit(root, "package")
    (root / "pkg" / "__init__.py").write_text(PACKAGE["pkg/__init__.py"].replace(*changed))
    assert PACKAGE["pkg/__init__.py"] != (root / "pkg" / "__init__.py").read_text()
    commit(root)
    found = staleness.explain(cfg, "gamma_eval", "live", sha)
    assert any("pkg/__init__.py" in line for line in found["counts"]) is counts, found


def test_a_name_an_init_only_hands_on_leads_to_the_module_that_defines_it(tmp_path):
    root, cfg = built(tmp_path)
    for name, text in PACKAGE.items():
        (root / name).write_text(text)
    (root / "pkg" / "gamma.py").write_text("from pkg import by_words\n")
    sha = commit(root, "package")
    (root / "pkg" / "words.py").write_text("def by_words(a):\n    return -a\n")
    (root / "pkg" / "other.py").write_text("def more():\n    return 2\n")
    commit(root)
    counts = staleness.explain(cfg, "gamma_eval", "live", sha)["counts"]
    assert len(counts) == 1 and counts[0].startswith("pkg/words.py")


def test_a_name_answered_by_getattr_counts_the_function_that_answers():
    parts = package_init.parts_of(b"TABLE = {'a': 1}\n\n\ndef __getattr__(name):\n    return TABLE[name]\n\n\ndef other():\n    return 2\n", None)
    assert [part["binds"] for part in package_init.reached(parts, ["a"])] == [["TABLE"], ["__getattr__"]]


def result(passed, sha, cases=16, **more):
    return dict(dict(component="c", impl="a", date="2026-12-01", cases=str(cases), passed=str(passed), git_sha=sha, cases_sha="x", sample="", balanced="", scorer_fingerprint="v1:s"), **more)


def test_a_drop_is_told_from_what_to_what_and_since_when_and_fails_only_beyond_chance():
    small = score_drop.dropped({"a": [result(12, "s1"), result(11, "s2")]}, "a")
    assert "dropped from 12/16 to 11/16" in small.text() and "since s1" in small.text() and "too little to expect the same on other cases" in small.text() and not small.beyond_chance
    assert score_drop.dropped({"a": [result(16, "s1"), result(3, "s2")]}, "a").beyond_chance
    assert score_drop.dropped({"a": [result(12, "s1"), result(11, "s2"), result(11, "s2")]}, "a").before["git_sha"] == "s1"      # measuring it twice doesn't hide it
    assert score_drop.dropped({"a": [result(11, "s1"), result(12, "s2")]}, "a") is None
    for later in ((11, 11), (10, 11), (9, 10, 11)):      # measured again, or made good only in part: still lower than it was
        assert score_drop.dropped({"a": [result(12, "s1"), *(result(n, f"t{at}") for at, n in enumerate(later))]}, "a").before["git_sha"] == "s1"
    assert score_drop.dropped({"a": [result(12, "s1"), result(9, "s2"), result(12, "s3")]}, "a") is None      # made good
    slowly = score_drop.dropped({"a": [result(40 - 2 * n, f"s{n}", cases=40) for n in range(9)]}, "a")      # no step is beyond chance, and all of them together are
    assert slowly.before["git_sha"] == "s0" and slowly.beyond_chance
    assert score_drop.dropped({"a": [result(12, "s1", cases_sha="y"), result(11, "s2")]}, "a") is None                         # other cases: no drop
    scored = score_drop.dropped({"a": [result(12, "s1", balanced="0.8"), result(12, "s2", balanced="0.7")]}, "a")
    assert "from 0.8 to 0.7" in scored.text() and "no test is possible" in scored.text() and not scored.beyond_chance


def test_the_leaderboard_shows_the_drop_and_only_no_drop_fails_on_one_within_chance(repo):
    cfg = config_module.load(repo)
    rows = list(csv.DictReader(cfg.results_path.open()))
    live = next(r for r in rows if r["impl"] == "live")
    live.update(cases="16", passed="12")
    other = next(r for r in rows if r["impl"] == "shout")
    other.update(cases="16", passed="5")
    rows.append(dict(live, passed="11", git_sha="later"))
    with cfg.results_path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    def board(**asked):
        lines = []
        return board_report.board(cfg, registry.load(cfg), say=lines.append, **asked), "\n".join(lines)
    assert "WIN" in board()[1] and "live dropped from 12/16 to 11/16" in board()[1]
    assert (board()[0], board(strict=True)[0], board(no_drop=True)[0]) == (0, 0, 1)
    from esoi.optimization.leaderboard import decided
    solution = next(r for r in registry.load(cfg).solutions if r.get("selected") == "live" or "live" in (r.get("implementations") or ""))
    found = score_drop.dropped({"live": rows}, "live") or score_drop.Drop(rows[-1], live, None)
    knew = {**solution, "selected_by": "override: fine; " + decided.ON + "live 11/16" + (f" on cases {found.now['cases_sha']}" if found.now.get("cases_sha") else "")}
    with pytest.MonkeyPatch.context() as patch:
        patch.setattr("esoi.optimization.leaderboard.selected_implementation.standing_override", lambda *asked: {"id": "live", "by": "Ada", "why": "fine", "on": ""})
        assert score_drop.accepted(cfg, knew, found).startswith("Ada chose") and not score_drop.accepted(cfg, {**knew, "selected_by": ""}, found)


def test_a_dropped_decimal_comma_is_wrong_and_another_way_to_write_it_is_not():
    from esoi.optimization.measurement_harness.labelled_answer_check.labelled_cases import almost, kind_of
    assert [almost(answer, cell) for answer, cell in (("21", "2,1"), ("2.1", "2,1"), ("1234", "1,234"), ("1234567", "1,234,567"), ("7", "007"), ("-1", "1"))] == [False, True, True, True, True, False]
    assert kind_of("2,1") == kind_of("21") == "a number" and kind_of("1,2,3") == "a text"
