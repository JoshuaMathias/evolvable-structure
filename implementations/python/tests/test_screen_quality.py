"""Measure screen quality with no model: the scale, reading a reply, and which change needs a new rating."""
import json
import subprocess

import pytest

from esoi import named_scale
from esoi.optimization.leaderboard import rating_scale
from esoi.optimization.provide_measuring_solutions.measuring.screen_quality import interface as measure, records
from esoi.understanding.spec_search import standards_check

BRIEF = measure.Brief("Someone renewing a card.", "They confirm an address.", "They pressed Renew.")
FRAMES = [measure.Frame("phone", "a.png")]


def reply(understood=0.75, arranged=0.75, worded=0.75):
    return json.dumps({"says": {"what_it_is": "a form"}, "cannot_explain": ["Locus"], "repeated": [], "mend": ["Rename Locus"],
                       **{a: {"level": v, "reason": "because"} for a, v in zip(("Understood", "Arranged", "Worded"), (understood, arranged, worded))}})


def test_the_scale_builds_on_content_quality_and_defines_every_level_for_every_question():
    assert named_scale("screen-quality").builds_on == "content-quality"
    assert rating_scale.problem("screen-quality") == ""


def test_one_weak_answer_refuses_whatever_the_others_hold():
    assert measure.read(reply()).passed
    assert not measure.read(reply(understood=1, arranged=1, worded=0.5)).passed


def test_a_reply_that_cannot_be_read_and_a_brief_that_lacks_a_part_are_never_a_low_rating():
    with pytest.raises(ValueError):
        measure.read("I like it")
    with pytest.raises(ValueError, match="opened_by"):
        measure.rate(measure.Brief("a", "b", ""), FRAMES, lambda p, f: reply())
    assert measure.LookFirstThenRate().measure({"person": "a"}, [])["rated"] is False


def test_the_prompt_shows_the_brief_and_looks_before_it_rates():
    text = measure.prompt(BRIEF, FRAMES)
    assert "They pressed Renew." in text and text.index("cannot_explain") < text.index('"Understood": {')


@pytest.fixture
def repo(tmp_path):
    def run(*args):
        subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=a", "-c", "user.email=a@example.com", *args], check=True, capture_output=True)
    run("init", "-q")
    files = {"screens/settings.json": json.dumps({"draws": "<", "redraws": 2}), "screens/card.json": json.dumps({"person": "p", "purpose": "u", "opened_by": "o", "files": ["src/Card.tsx", "words.json#card"]}),
             "src/Card.tsx": "const a = 1\n<Card>\n", "src/Other.tsx": "<Other>\n", "words.json": json.dumps({"card": {"t": "Hi"}, "else": "x"}),
             "docs/standards/rated.md": "# Rated\n\n**Tags:** design\n**Paths:** src/**/*.tsx; words.json\n**Rule:** Rate it.\n**Check:** rated:screens => Rate the screen.\n",
             "docs/standards/tags.csv": "tag,mitigates,meaning,keywords\ndesign,p,m,k\n"}
    for name, text in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(text)
    run("add", "."); run("commit", "-qm", "a")
    return tmp_path, run


def rated(root, passed=True):
    folder = records.load(root, "screens")
    records.keep(folder, folder.screens[0], {"passed": passed, "mend": ["Move it"]}, {})


def staged(root, run, name, text):
    (root / name).write_text(text)
    run("add", "-A")
    return [str(f) for f in standards_check.check_staged(root)]


def test_a_changed_screen_needs_a_rating_of_what_it_now_is(repo):
    root, run = repo
    assert "never been rated" in staged(root, run, "src/Card.tsx", "const a = 1\n<Card big>\n")[0]
    rated(root)
    assert staged(root, run, "src/Card.tsx", "const a = 1\n<Card big>\n") == []
    assert "before this change" in staged(root, run, "src/Card.tsx", "const a = 1\n<Card small>\n")[0]
    rated(root, passed=False)
    assert "Move it" in staged(root, run, "src/Card.tsx", "const a = 1\n<Card small>\n")[0]


def test_a_change_of_logic_or_of_other_words_asks_for_nothing(repo):
    root, run = repo
    assert staged(root, run, "src/Card.tsx", "const a = 2\n<Card>\n") == []
    assert staged(root, run, "words.json", json.dumps({"card": {"t": "Hi"}, "else": "y"})) == []
    assert "never been rated" in staged(root, run, "words.json", json.dumps({"card": {"t": "Hello"}, "else": "y"}))[0]


def test_a_new_design_has_to_be_covered_and_a_small_change_to_an_old_one_does_not(repo):
    root, run = repo
    assert staged(root, run, "src/Other.tsx", "<Other>\n<More>\n") == []
    assert "redraws 2 lines" in staged(root, run, "src/Other.tsx", "<Other>\n<More>\n<Yet>\n")[0]
    run("checkout", "-q", "HEAD", "--", "src/Other.tsx")
    assert "is new and draws" in staged(root, run, "src/New.tsx", "<New>\n")[0]
    assert staged(root, run, "src/New.tsx", "<New> // standards-waive: rated moved from another file\n") == []


def test_a_rating_left_out_of_the_commit_does_not_count(repo):
    root, run = repo
    (root / "src/Card.tsx").write_text("<Card big>\n")
    rated(root)
    run("add", "src/Card.tsx")
    assert "never been rated" in str(standards_check.check_staged(root)[0])


def test_a_release_reads_everything_since_the_last_one(repo):
    root, run = repo
    (root / "src/Card.tsx").write_text("<Card big>\n")
    run("commit", "-qam", "b")
    assert len(records.between(root, "screens", ["src/**/*.tsx"], "HEAD~1", "HEAD")) == 1
    assert records.between(root, "screens", ["src/**/*.tsx"], "HEAD", "HEAD") == []


def test_what_is_on_disk_is_checked_before_anyone_reports_it_done(repo):
    root, _ = repo
    (root / "src/Card.tsx").write_text("<Card big>\n")
    (root / "src/Other.tsx").write_text("<Other>\n<More>\n<Yet>\n")
    (root / "src/New.tsx").write_text("<New>\n")
    asked = [root / "src/Card.tsx", root / "src/New.tsx"]
    assert len(standards_check.unrated_on_disk(asked)) == 2      # Other changed too, and it is not this author's
    rated(root)
    (root / "src/New.tsx").write_text("<New> // standards-waive: rated drawn by another screen\n")
    assert standards_check.unrated_on_disk(asked) == []


def test_an_unrated_screen_warns_and_is_listed_and_blocks_nothing(repo):
    root, run = repo
    (root / "src/Card.tsx").write_text("<Card big>\n")
    run("add", "-A")
    found = standards_check.check_staged(root)
    assert found and standards_check.blocking(found) == [] and standards_check.report(found).startswith("WARNING")
    assert [s for s, _ in records.outstanding(root, "screens", ["src/**/*.tsx"])] == ["screen card"]
    rated(root)
    assert records.outstanding(root, "screens", ["src/**/*.tsx"]) == []
