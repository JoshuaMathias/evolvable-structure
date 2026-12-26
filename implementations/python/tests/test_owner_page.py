"""The owner's page of a session, as its two sides use it: the owner only edits a file, the AI only runs commands. What can go wrong for the owner, each tried here:

words lost (a save while a command writes, an answer that doesn't fit, several lines, Windows line ends, a comment that was deleted), asked twice, an answer carried out twice, a changed answer that
stands beside the earlier one, an answer in the wrong place, an AI's words taken for the owner's, the AI's own writing reported as the owner's, half a sentence taken while they still write, and a page that
an editor replaces while it is read.
"""
from __future__ import annotations

import csv
import json
import re

import pytest

from esoi.__main__ import main
from esoi.ui.share_a_session import owner_page


@pytest.fixture
def page(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("AI_AGENT", "1")      # an AI runs every command
    main(["init", "."])
    path = tmp_path / "work.md"
    path.write_text("# Prompt\nHelp me sleep.\n", encoding="utf-8")
    capsys.readouterr()
    return path


def esoi(capsys, *words):
    code = main(list(words))
    said = capsys.readouterr()
    return code, said.out + said.err


def answers(capsys):
    code, said = esoi(capsys, "session", "answers", "--person", "ana", "--page", "work.md")
    assert code == 0, said
    return said


def asked(capsys):
    esoi(capsys, "next", "--person", "ana")
    answers(capsys)


def typing(path, number, text):
    """The owner types behind "Answer:" of a question, in place of what stands there."""
    page = path.read_text(encoding="utf-8")
    head, rest = page[:(at := page.index(f"\n## {number}. "))], page[at:]
    path.write_text(head + re.sub(r"^Answer:.*?(?=^By:)", lambda m: f"Answer: {text}\n", rest, count=1, flags=re.M | re.S), encoding="utf-8")


def rows(path):
    return list(csv.DictReader(path.open(encoding="utf-8", newline=""))) if path.is_file() else []


def begun(capsys):
    esoi(capsys, "intent", "add", "Sleep", "--vision", "I wake up rested", "--apply")
    asked(capsys)


def test_an_answer_typed_on_the_page_is_carried_out_once_and_not_asked_again(page, tmp_path, capsys):
    asked(capsys)
    typing(page, 1, "I want to sleep better")
    said = answers(capsys)
    assert "Carried out: esoi next --prompt 'I want to sleep better' --person ana" in said
    assert "top of mind" not in esoi(capsys, "next", "--person", "ana")[1]
    begun(capsys)
    typing(page, 2, "Work goes round in my head")
    said = answers(capsys)
    assert "esoi/problems.csv (prob-work-goes-round-in-my-head)" in said
    before = page.read_text(encoding="utf-8")
    assert "Answer to" not in answers(capsys) and page.read_text(encoding="utf-8") == before and before.startswith("# Prompt\nHelp me sleep.\n")
    asked(capsys)
    problem, = rows(tmp_path / "esoi" / "problems.csv")
    assert problem["description"] == "Work goes round in my head" and "description" in problem["human_written_fields"]      # theirs, though an AI ran the command
    assert page.read_text(encoding="utf-8").count("What gets in the way") == 1 and "## 3. How is it once this goes well?" in page.read_text(encoding="utf-8")


def test_a_changed_answer_takes_the_place_of_the_earlier_one_which_stays_in_its_history(page, tmp_path, capsys):
    begun(capsys)
    typing(page, 1, "Work goes round in my head")
    answers(capsys)
    typing(page, 1, "My shifts change every week")
    assert "In place of: Work goes round in my head" in answers(capsys)
    problem, = rows(tmp_path / "esoi" / "problems.csv")
    assert problem["description"] == problem["name"] == "My shifts change every week"
    act = json.loads((tmp_path / "esoi" / "interactions" / "ana.json").read_text(encoding="utf-8"))["acts"][0]
    assert act["answer"] == "My shifts change every week" and [e["answer"] for e in act["earlier"]] == ["Work goes round in my head"]
    typing(page, 1, "")
    assert "taken off the page" in answers(capsys) and "taken off" not in answers(capsys)      # said once, and not filled in again
    assert "My shifts" not in page.read_text(encoding="utf-8")


def test_choices_and_results_go_through_the_same_questions_as_at_a_terminal(page, tmp_path, capsys):
    begun(capsys)
    esoi(capsys, "answer", "sleep", "--option", "Write it down", "--option", "Walk after dinner", "--apply")
    asked(capsys)
    assert "Choices: 1 Write it down; 2 Walk after dinner" in page.read_text(encoding="utf-8")
    typing(page, 2, "7")
    said, kept = answers(capsys), page.read_text(encoding="utf-8")
    assert "Not taken: 7 is not an option" in said and re.search(r"^Answer: 7\nBy:$", kept, re.M)
    typing(page, 2, "2, because I can start tonight")
    assert "--choose 'Walk after dinner' --because 'I can start tonight'" in answers(capsys)
    typing(page, 2, "1")
    answers(capsys)
    assert "Write it down" in esoi(capsys, "next", "--person", "ana")[1]
    esoi(capsys, "answer", "sleep", "--does-it", "Write things down", "--apply")
    asked(capsys)
    typing(page, 3, "2, it kept me up")
    answers(capsys)
    typing(page, 3, "1")
    answers(capsys)
    result, = rows(tmp_path / "evaluation" / "components" / "results.csv")
    assert result["said"] == "pass"


def test_what_does_not_stand_behind_answer_is_named_and_left(page, tmp_path, capsys):
    begun(capsys)
    text = page.read_text(encoding="utf-8") + "\nMy phone, I think.\n"
    page.write_text(text, encoding="utf-8")
    assert 'don\'t stand behind "Answer:", so they are not taken as the answer: My phone, I think.' in answers(capsys)
    assert page.read_text(encoding="utf-8").strip() == text.strip() and not rows(tmp_path / "esoi" / "problems.csv")
    page.write_text(text.replace("By:", "By: Claude").replace("Answer:", "Answer: The phone"), encoding="utf-8")
    assert "an AI wrote it" in answers(capsys) and not rows(tmp_path / "esoi" / "problems.csv")


def test_several_lines_windows_line_ends_and_a_deleted_comment_lose_nothing(page, tmp_path, capsys):
    begun(capsys)
    text = page.read_text(encoding="utf-8")
    page.write_bytes(re.sub(r"<!-- esoi .* -->\n", "", text).replace("Answer:", "Answer:\nMy phone keeps me up,\nand the café below").replace("\n", "\r\n").encode("utf-8"))
    answers(capsys)
    problem, = rows(tmp_path / "esoi" / "problems.csv")
    assert problem["description"] == "My phone keeps me up, and the café below"
    held = page.read_bytes().decode("utf-8")
    assert "Answer:\r\nMy phone keeps me up,\r\nand the café below\r\nBy:      ana\r\n" in held and held.count("## ") == 1 and "\n" not in held.replace("\r\n", "")


def test_what_is_saved_while_a_command_writes_is_kept(tmp_path):
    path = tmp_path / "work.md"
    path.write_text("one\n", encoding="utf-8")
    saves = iter(["one\ntwo\n"])

    def change(page):
        for text in saves:      # the owner saves right now
            path.write_text(text, encoding="utf-8")
        return page + "from the AI\n"
    assert owner_page.write(str(path), change) and path.read_text(encoding="utf-8") == "one\ntwo\nfrom the AI\n"
    assert [p.name for p in tmp_path.iterdir()] == ["work.md"]


def test_the_same_kind_of_step_asks_its_new_question_also_when_the_earlier_one_was_answered_elsewhere(page, capsys):
    begun(capsys)
    for kind, text in (("problem", "Work"), ("ideal", "Rested")):
        esoi(capsys, "specs", "add", "sleep", kind, text, "--apply")
        asked(capsys)
    held = page.read_text(encoding="utf-8")
    assert "How is it once this goes well?" in held and "What is one way to get there?" in held


# ---- waiting for the owner, the status and drafted decisions --------------------------------------------------------------------------------------------------------------------------------

@pytest.fixture
def at_once(monkeypatch):
    monkeypatch.setattr(owner_page, "EACH", 0.01)
    monkeypatch.setattr(owner_page, "SAID_ON_PURPOSE", 0.05)


def waits(capsys, quiet="0.1"):
    code, said = esoi(capsys, "session", "wait", "--page", "work.md", "--quiet", quiet)
    assert code == 0, said
    return said


def while_waiting(monkeypatch, *steps):
    """Each step is done at one look of the command at the page."""
    left, sleep = list(steps), owner_page.time.sleep

    def look(seconds):
        if seconds == owner_page.EACH and left:
            left.pop(0)()
        sleep(seconds)
    monkeypatch.setattr(owner_page.time, "sleep", look)
    return left


def test_the_wait_goes_on_while_they_still_save_and_while_the_page_is_missing(page, capsys, monkeypatch, at_once):
    waits(capsys)
    saves = [lambda n=n: page.write_text(f"# Prompt\nHelp me {'slee' + 'p' * n}\n", encoding="utf-8") for n in range(5)]
    other = page.with_name("elsewhere.tmp")
    left = while_waiting(monkeypatch, *saves, lambda: page.rename(other), *[lambda: None] * 5, lambda: page.write_text("", encoding="utf-8"), lambda: other.replace(page), lambda: page.write_text("# Prompt\nDone\n", encoding="utf-8"))
    said = waits(capsys)
    assert not left and "+Done" in said and "-Help me sleep." in said and "slee\n" not in said


def test_a_page_that_was_moved_is_named_and_what_was_read_goes_with_it(page, tmp_path, capsys, monkeypatch, at_once):
    waits(capsys)
    monkeypatch.setattr(owner_page, "GONE", 0.05)
    (tmp_path / "plans").mkdir()
    page.rename(tmp_path / "plans" / "work.md")
    code, said = esoi(capsys, "session", "wait", "--page", "work.md")
    assert code == 2 and str(tmp_path / "plans" / "work.md") in said
    (tmp_path / "plans" / "work.md").write_text("# Prompt\nHelp me sleep.\nSoon.\n", encoding="utf-8")
    said = esoi(capsys, "session", "wait", "--page", "plans/work.md", "--quiet", "0")[1]
    assert "+Soon." in said and "+Help me" not in said
    assert esoi(capsys, "session", "wait", "--page", "no-such.md")[0] == 2
