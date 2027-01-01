"""The owner's page of a session, as its two sides use it: the owner only edits a file, the AI only runs commands. What can go wrong for the owner, each tried here:

words lost (a save while a command writes, an answer that doesn't fit, several lines, Windows line ends, a comment that was deleted), asked twice, an answer carried out twice, a changed answer that
stands beside the earlier one, an answer in the wrong place, an AI's words taken for the owner's, the AI's own writing reported as the owner's, half a sentence taken while they still write, and a page that
an editor replaces while it is read.
"""
from __future__ import annotations

import csv
import datetime
import json
import re

import pytest

from esoi.__main__ import main
from esoi.ui.share_a_session import needs, owner_page

TODAY = datetime.date.today().isoformat()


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


def decided(capsys, title="Sell on Sundays too", *more):
    return esoi(capsys, "session", "decide", title, "--page", "work.md", "--now", "We sell on Saturdays.", "--change", "A second day.", "--answer", "Yes, from May.", "--why", "Sundays are busier.", *more)


def test_only_what_the_owner_changed_ends_the_wait(page, capsys, monkeypatch, at_once):
    first = waits(capsys)
    assert "+Help me sleep." in first      # what they wrote before the first wait is told too
    begun(capsys)
    assert decided(capsys)[0] == 0 and esoi(capsys, "session", "set", "working", "--page", "work.md")[0] == 0
    left = while_waiting(monkeypatch, *[lambda: None] * 20, lambda: page.write_text(page.read_text(encoding="utf-8").replace("Yes, from May.", "No, my knees."), encoding="utf-8"))
    said = waits(capsys)
    assert not left and "@@ ## 2. Sell on Sundays too\n" in said and not re.search("^ .*Yes, from May", said, re.M)
    assert [line for line in said.splitlines() if line.startswith(("+", "-"))] == ["-Answer:  Yes, from May.", "+Answer:  No, my knees."]


def test_an_edit_that_is_unread_stays_unread_while_the_ai_writes(page, capsys, at_once):
    waits(capsys)
    page.write_text(page.read_text(encoding="utf-8") + "And no pills.\n", encoding="utf-8")
    begun(capsys)
    decided(capsys)
    esoi(capsys, "session", "set", "Working", "--page", "work.md")
    said = waits(capsys)
    assert [line for line in said.splitlines() if line.startswith(("+", "-"))] == ["+And no pills."]
    typing(page, 1, "Work goes round")
    answers(capsys)      # told on the command line, so not a second time
    page.write_text(page.read_text(encoding="utf-8").replace("no pills", "no pills at all"), encoding="utf-8")
    said = waits(capsys)
    assert "no pills at all" in said and "Work goes round" not in said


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


def test_while_the_page_says_draft_the_ai_waits(page, tmp_path, capsys, monkeypatch, at_once):
    begun(capsys)
    waits(capsys)
    text = page.read_text(encoding="utf-8")
    draft = "Status: Draft\n\n" + text.replace("Answer:", "Answer: My pho")
    page.write_text(draft, encoding="utf-8")
    assert esoi(capsys, "session", "answers", "--person", "ana", "--page", "work.md")[0] == 2 and decided(capsys)[0] == 2
    assert page.read_text(encoding="utf-8") == draft and not rows(tmp_path / "esoi" / "problems.csv")      # half a sentence is nobody's answer
    assert "finish the step in hand" in waits(capsys)
    ready = draft.replace("Draft", "Ready").replace("My pho", "My phone")
    left = while_waiting(monkeypatch, *[lambda: None] * 20, lambda: page.write_text(ready, encoding="utf-8"))
    said = waits(capsys, "60")      # set on purpose, so it doesn't take the whole time
    assert not left and "+Status: Ready" in said and "+Answer: My phone" in said


def test_the_status_line_is_the_owners_first(page, capsys, at_once):
    def set_to(status):
        return esoi(capsys, "session", "set", status, "--page", "work.md")
    assert set_to("Working")[0] == 0 and page.read_text(encoding="utf-8").startswith("Status: Working\n\n# Prompt\n")
    assert all(set_to(status)[0] == 2 for status in ("Complete according to human", "Draft", "Ready", "Finished"))
    assert set_to("complete according to AI")[0] == 0
    waits(capsys)
    page.write_text(page.read_text(encoding="utf-8").replace("according to AI", "according to human"), encoding="utf-8")
    assert set_to("Working")[0] == 2 and "The owner accepts the work" in waits(capsys) and set_to("Working")[0] == 2
    page.write_text(page.read_text(encoding="utf-8").replace("Complete according to human", "Redy"), encoding="utf-8")
    assert "says none of: Draft, Ready" in waits(capsys)
    assert owner_page.status_of("\ufeff\n**Status:** ready.\n") == "Ready" and owner_page.status_of("# Prompt\nStatus: Draft\n") == "" and owner_page.status_of("Tax status: Draft") == ""


def test_a_drafted_decision_is_whole_numbered_and_added_once(page, capsys):
    begun(capsys)
    assert decided(capsys)[0] == 0
    held = page.read_text(encoding="utf-8")
    assert held.endswith(f"## 2. Sell on Sundays too\n\nNow:     We sell on Saturdays.\nChange:  A second day.\nAnswer:  Yes, from May.\nWhy:     Sundays are busier.\nBy:      AI, {TODAY}\n")
    assert decided(capsys)[0] == 2 and page.read_text(encoding="utf-8") == held
    assert "Answer, Why" in esoi(capsys, "session", "decide", "More", "--page", "work.md", "--now", "a", "--change", "b")[1]
    answers(capsys)
    assert page.read_text(encoding="utf-8") == held      # its answer is no answer to `esoi next`


def test_the_page_as_plain_data_for_another_surface(page, capsys):
    begun(capsys)
    decided(capsys)
    typing(page, 1, "My phone,\nmostly")
    data = owner_page.as_data("Status: Ready\n" + page.read_text(encoding="utf-8") + "On rye too?\n")
    assert data["status"] == "Ready" and data["prompt"] == "Help me sleep."
    (question,), (decision,) = data["questions"], data["decisions"]
    assert question["id"].startswith("a-") and question["number"] == 1 and question["answer"] == "My phone,\nmostly"
    assert decision == {"number": 2, "title": "Sell on Sundays too", "now": "We sell on Saturdays.", "change": "A second day.", "answer": "Yes, from May.", "why": "Sundays are busier.", "by": f"AI, {TODAY}", "added": "On rye too?"}


# ---- what needs the owner ---------------------------------------------------------------------------------------------------------------------------------------------------------------------

def states(path):
    return {d["number"]: d["state"] for d in needs.of_page(str(path))}


def test_whatever_no_command_wrote_is_the_owners_word(page, capsys, at_once):
    for n in range(1, 6):
        assert decided(capsys, f"Day {n}", "--needs-you", "your ok, it costs money. If you say nothing, we stay closed.", *["--blocks", "the order", "--sure", "0.6"] * (n == 1))[0] == 0
    text = page.read_text(encoding="utf-8")
    assert "Needs you: your ok, it costs money. If you say nothing, we stay closed.\nBlocks:  the order\nBy:      AI, " + TODAY + " (0.6 sure)\n" in text and set(states(page).values()) == {"blocked", "only_you"}
    parts = text.split("## ")
    parts[1] = parts[1].replace("Yes, from May.", "No, my knees.")      # over the drafted answer, and "By:" still names the AI
    parts[2] = parts[2].replace("Why: ", "fine by me\nWhy: ")      # among the drafted fields, without a label
    parts[3] = parts[3].replace("By: ", "Ana here : go\nBy: ")
    parts[4] = parts[4].rstrip("\n") + "\nsure?\n\n\n"
    page.write_text("## ".join(parts), encoding="utf-8")
    assert states(page) == {1: "answered", 2: "answered", 3: "answered", 4: "only_you", 5: "only_you"}
    waits(capsys)      # also once the AI has read them
    assert states(page) == {1: "answered", 2: "answered", 3: "answered", 4: "only_you", 5: "only_you"}
    listed = esoi(capsys, "next", "work.md")[1]
    assert "Blocked until you answer" not in listed and "**Day 4:** your ok, it costs money" in listed and f"[work 4]({page.resolve()}:" in listed and "Day 2" not in listed
    page.write_text("Status: Complete according to human\n" + page.read_text(encoding="utf-8"), encoding="utf-8")
    assert esoi(capsys, "next", "work.md")[1].strip() == "Nothing waits for you."      # work that its owner accepted asks nothing more


def test_the_ais_page_says_how_many_wait_and_the_rest_of_it_stays(page):
    status = "# work\n\n## To review\nThe oven.\n\n## Now\n- Doing now: baking\n"
    assert needs.pointed(status, str(page)) == status      # nothing was asked yet
    page.write_text("Serves: My bakery\n# Questions and answers\n\n## 1. Rye\n\nAnswer:  Yes.\nNeeds you: your ok by 2027-01-09\nBy:      AI\n", encoding="utf-8")
    told = needs.pointed(status, str(page))
    assert "Serves: My bakery\n\n## To review\n**Needs you: 1 (first by Jan 9), in work.md**\n\nThe oven.\n\n## Now\n- Doing now: baking\n" in told and needs.pointed(told, str(page)) == told
    page.write_text(page.read_text(encoding="utf-8") + "ok\n", encoding="utf-8")
    assert "**Needs you: nothing**" in needs.pointed(told, str(page))


def test_the_page_is_put_in_groups_and_no_word_moves_out_of_its_decision(page, capsys):
    for title, more in (("Flour", ()), ("Sundays", ("--needs-you", "your ok")), ("Oven", ("--needs-you", "your ok", "--blocks", "the baking"))):
        decided(capsys, title, *more)
    before = page.read_text(encoding="utf-8")
    assert "Left as it is" in esoi(capsys, "session", "status", "work.md")[1]      # saved a moment ago: they may be writing
    esoi(capsys, "session", "status", "work.md", "--quiet", "0")
    after = page.read_text(encoding="utf-8")
    assert needs.held(after) == needs.held(before) and after.index("# Blocked until you answer") < after.index("## 3. Oven") < after.index("# Only you can decide") < after.index("## 2. Sundays") < after.index("## 1. Flour")
    assert "Already sorted" in esoi(capsys, "session", "status", "work.md", "--quiet", "0")[1] and page.read_text(encoding="utf-8") == after
    assert esoi(capsys, "session", "reply", "3", "--page", "work.md", "--answer", "yes, on two crates")[0] == 0 and states(page)[3] == "answered"
    assert esoi(capsys, "session", "reply", "3", "--page", "work.md", "--answer", "no")[0] == 2 and "yes, on two crates" in page.read_text(encoding="utf-8")      # never over another answer
    assert esoi(capsys, "next", "gone.md")[0] == 2


def test_several_pages_make_one_list_and_a_person_may_put_the_date_first(page, tmp_path, capsys):
    for name, title, more in (("bread", "Oven", "Blocks: the baking\n"), ("garden", "Seeds", "")):
        by = "March 9, 2027" if name == "bread" else "March 2, 2027"
        (tmp_path / f"{name}.md").write_text(f"# Questions and answers\n\n## 1. {title}\n\nAnswer:  Yes.\nNeeds you: your ok by {by}\n{more}By:      AI, 2027-02-01\n", encoding="utf-8")
    listed = esoi(capsys, "next", "garden.md", "bread.md")[1]
    assert listed.index("1. **Oven") < listed.index("2. **Seeds")
    (tmp_path / "esoi.toml").write_text((tmp_path / "esoi.toml").read_text(encoding="utf-8") + '\n[session]\norder = ["due"]\n', encoding="utf-8")
    listed = esoi(capsys, "next", "garden.md", "bread.md")[1]
    assert listed.index("1. **Seeds") < listed.index("2. **Oven")


def test_what_still_waits_is_done_only_with_words_for_it(page, capsys):
    decided(capsys, "Sundays", "--needs-you", "your sign-in")
    assert esoi(capsys, "session", "done", "1", "--page", "work.md")[0] == 2 and states(page) == {1: "only_you"}
    assert esoi(capsys, "session", "done", "1", "--page", "work.md", "--why", "you signed in at noon")[0] == 0 and states(page) == {1: "done"}


def test_dates_near_a_new_year_and_dates_that_are_none():
    day, made = needs.day, datetime.date(2026, 12, 26)
    assert day("by January 3", made, made) == datetime.date(2027, 1, 3) and day("by Dec 20", made, made) == datetime.date(2026, 12, 20) and day("3. March 2027", None, made) == datetime.date(2027, 3, 3)
    assert day("before the Monday call", made, made) == datetime.date(2026, 12, 28) and day("before the Monday call", None, made) is None
    assert day("Mary 20, February 30, we may 3 times", made, made) is None
