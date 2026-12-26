"""A person at a terminal answers ``esoi next`` where it asks, in a pseudo-terminal, from ``esoi init`` until there is something to do. An AI agent, a pipe and every other flag get what they got before."""
from __future__ import annotations

import os
import re
import select
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

import esoi
from esoi.optimization.keep_metric_record import answer_in_place, next_step

pty = pytest.importorskip("pty")      # Windows has none
PERSON = {"PATH": os.environ.get("PATH", ""), "TERM": "xterm", "LANG": "C.UTF-8", "PYTHONIOENCODING": "utf-8", "PYTHONPATH": str(Path(esoi.__file__).parents[1])}
ANSWERS = ("I want to sleep better", "Sleep well", "I wake up rested", "Work goes round in my head", "Write down what is on my mind", "Walk after dinner", "Ask for fewer late shifts", "",
           "2, because I can start tonight", "Nights I fall asleep at once", "Somebody is woken")
OPTIONS = ANSWERS[4:7]


def at_a_terminal(folder: Path, *args: str, typed=(), **environ: str):
    """``(exit code, what the terminal got)``. Each text is typed once the prompt waits for it."""
    pid, terminal = pty.fork()
    if not pid:
        os.chdir(folder)
        signal.signal(signal.SIGINT, signal.SIG_DFL)      # a test run in the background ignores it, and so would its children
        os.execve(sys.executable, [sys.executable, "-m", "esoi", *args], {**PERSON, "HOME": str(folder), **environ})
    typed, out, end = list(typed), b"", time.time() + 120
    while time.time() < end:
        if select.select([terminal], [], [], 0.05)[0]:
            try:
                got = os.read(terminal, 65536)
            except OSError:      # it ended
                break
            if not got:
                break
            out += got
        elif re.search("[\r\n](›|>) $".encode(), re.sub(rb"\x1b\[[0-9;?]*[A-Za-z]|[\x01\x02]", b"", out)):
            text = typed.pop(0) if typed else b"\x04"
            os.write(terminal, text if isinstance(text, bytes) else text.encode() + b"\r")
            out += b"\n"
    else:
        os.kill(pid, signal.SIGKILL)
    return os.waitstatus_to_exitcode(os.waitpid(pid, 0)[1]), out.decode("utf-8")


def words(shown: str) -> str:
    return re.sub(r"[›>] \r(?=[›>] )|\r", "", re.sub(r"\x1b\[[0-9;?]*[A-Za-z]|[\x01\x02]", "", shown))      # GNU readline draws the prompt twice


@pytest.fixture
def project(tmp_path):
    assert at_a_terminal(tmp_path, "init")[0] == 0
    return tmp_path


def test_a_person_alone_gathers_chooses_and_does_in_eight_questions(project):
    code, shown = at_a_terminal(project, "next", typed=ANSWERS)
    said = words(shown)
    assert code == 0 and "Traceback" not in said and "✗" not in said
    asked = re.findall(r"^\? .+", said, re.M)
    assert len(asked) == 8, asked      # it was 12, and no choice was among them
    order = [said.index(part) for part in ("What gets in the way", "What could you do about it?", "Next, out of 3 options", "better than the best other thing", "How will you tell that it works?", "What must not happen", "To do now")]
    assert order == sorted(order) and said.count(answer_in_place.HINT) == 1
    assert all(f"✓ You could do        {one}\n" in said for one in OPTIONS) and "✓ To do               Walk after dinner\n✓ Because             I can start tonight\n" in said
    done = said[said.index("To do now"):]
    assert re.search(r"What to do +Walk after dinner", done) and re.search(r"Must not happen +Somebody is woken", done) and re.search(r"It works when +Nights I fall asleep", done) and "Solution it applies" not in done
    assert "Understood: a way that causes this is stopped until somebody decides, whatever its number." in " ".join(said.split())
    typed_later = [line for line in said.splitlines() if "--apply" in line]      # a question that is answered here needs no command, but what was worked out from one can be said otherwise
    assert "YOUR ANSWER" not in said and all(re.match(r'    esoi answer \S+ "(must not happen|how often): …" --apply', line) for line in typed_later) and said.endswith("  esoi next\n")
    held = "".join(p.read_text(encoding="utf-8") for p in (project / "esoi").glob("*.csv"))
    assert all(answer in held for answer in (*ANSWERS[1:4], ANSWERS[5], "I can start tonight", *ANSWERS[9:]))


def test_one_thing_to_do_is_no_choice(project):
    said = words(at_a_terminal(project, "next", typed=(*ANSWERS[:4], "Walk", "", *ANSWERS[9:]))[1])
    assert "best other thing" not in said and "options" not in said and re.search(r"What to do +Walk", said) and len(re.findall(r"^\? ", said, re.M)) == 7


def test_who_comes_back_is_asked_how_it_went_and_the_others_come_back_after_a_wrong_choice(project):
    at_a_terminal(project, "next", typed=ANSWERS)
    code, shown = at_a_terminal(project, "next", typed=("it didn't work, it rained", "2", "wrong: it always rains here", "3, since I asked already"))
    said = words(shown)
    assert code == 0 and said.count("Kept as what happened: “it didn't work, it rained”") == 1 and "✓ How it went         It didn't go well\n✓ What happened       it didn't work, it rained\n" in said
    assert "Chosen before:" in said and "What will" not in said and "✓ To do               " in said
    assert any("it rained" in p.read_text(encoding="utf-8") for p in project.rglob("*.csv"))


def test_ways_to_try_are_handed_over_in_the_same_table(project):
    run = lambda *args: subprocess.run([sys.executable, "-m", "esoi", *args], cwd=project, env={**PERSON, "HOME": str(project)}, capture_output=True, text=True).stdout  # noqa: E731
    run("intent", "add", "Bread", "--vision", "Everybody eats", "--apply")
    run("new", "solution", "sell", "Sell bread", "--apply")
    for way in ("At the market", "At the door"):
        run("new", "implementation", "sell", way, "--apply")
    run("new", "metric", "sell", "Share of people asked who buy", "--apply")
    for claim in ("Who it is for and who decides: me", "What must not happen: Bread is thrown away", "How often it can be tried: every day"):
        run("knowledge", "add", "--solution", "sell", "--claim", claim, "--source", "person: me", "--apply")
    said = words(at_a_terminal(project, "next", typed=("5", "2", "1", "they bought two"))[1])
    assert re.search(r"To do now\n\n +What to do +Sell bread\n +Ways to try +At the market\n +At the door\n", said), said
    assert re.search(r"Must not happen +Bread is thrown away\n", said) and "Stop if" not in said and "Nobody has chosen" not in said
    assert "✓ What you did        At the door\n" in said and "At the door (1 try so far)" in said


@pytest.mark.parametrize("leave", ["", b"\x04", b"\x03"])
def test_an_empty_line_ctrl_d_and_ctrl_c_leave_and_keep_what_was_answered(project, leave):
    code, shown = at_a_terminal(project, "next", typed=(*ANSWERS[:3], leave))
    assert code == 0 and "Traceback" not in shown and "To go on, any time: esoi next" in words(shown)
    assert "What gets in the way" in subprocess.run([sys.executable, "-m", "esoi", "next"], cwd=project, env={**PERSON, "HOME": str(project)}, capture_output=True, text=True).stdout


def test_an_answer_that_cannot_be_saved_is_one_line_and_the_question_comes_again(project):
    shown = words(at_a_terminal(project, "next", typed=("I want to sleep better", "-x", "I wake up rested", "Sleep well", "I wake up rested", ""))[1])
    assert shown.count("✗ ") == 1 and shown.count("What is a short name for it?") == 2 and "✓ Name                Sleep well" in shown and "usage:" not in shown


def test_nothing_changes_for_an_ai_a_pipe_and_every_other_flag(project):
    for args, environ in ((("next",), {"AI_AGENT": "x"}), (("next", "--once"), {}), (("next", "--all"), {}), (("next", "--json"), {})):
        code, shown = at_a_terminal(project, *args, **environ)
        assert code == 0 and answer_in_place.HINT not in shown and "top of mind" in shown, args
        assert ("\x1b[" in shown) == (not environ and "--json" not in args), args
    piped = subprocess.run([sys.executable, "-m", "esoi", "next"], cwd=project, env={**PERSON, "HOME": str(project)}, capture_output=True, text=True, input="I want to sleep better\n").stdout
    assert piped.startswith("What's top of mind right now?\n\n  esoi next --prompt \"YOUR ANSWER\"\n") and not re.search(r"[◆✓›─\x1b]", piped)


def test_a_plain_terminal_asks_too_without_codes_or_signs(project):
    shown = at_a_terminal(project, "next", typed=(*ANSWERS[:3], ""), NO_COLOR="1")[1]
    assert "\x1b[" not in shown and not re.search(r"[◆✓›─]", shown) and "\n> " in shown.replace("\r", "") and "What gets in the way" in shown


def test_what_can_be_typed_at_a_screen_and_nothing_is_guessed():
    act = {"kind": "keep-applied", "screen": [{"is": "command", "text": "esoi answer", "label": "Change 3 and drop B:"}], "candidates": [{"name": "Walk", "solution": "@lib/walk"}]}
    assert answer_in_place.checked(act, "All good") == ["--keep", "all", "--apply"]
    assert answer_in_place.checked(act, "2: at noon, or later; drop b, all good") == ["--answer", "2=at noon, or later", "--cut", "B", "--keep", "all", "--apply"]
    assert answer_in_place.checked(act, "I am not sure about the second") == [] and answer_in_place.looked_back(act, "it was nice") == []
    for text, words_ in (("2, because it is near", ["2", "--because", "it is near"]), ("2 because it is near", ["2", "--because", "it is near"]), ("2: near", ["2", "--because", "near"]), ("2.", ["2"]), ("1, 3", ["1, 3"]),
                         ("2 glasses of water", ["2 glasses of water"]), ("Something else, because I can", ["Something else, because I can"])):
        assert answer_in_place.choice(act, text) == ["--choose", *words_, "--apply"], text
    assert answer_in_place.choice(act, "2") == ["--choose", "2", "--apply"] and answer_in_place.choice(act, "all") == ["--options"]
    assert answer_in_place.done_by(act, "walk") == ["--does-it", "@lib/walk", "--apply"] and answer_in_place.looked_back(act, "wrong: too late") == ["--wrong", "too late", "--apply"]
    assert answer_in_place.example(act) == "3: your own answer. Or drop one: drop B"


def test_what_was_settled_is_said_by_its_name():
    shown = [{"is": "group", "text": "About B: A walk"}, {"is": "question", "text": "What should we call this?", "number": "1", "short": "Name"}, {"is": "answer", "text": "Sleep", "label": "Answer:"},
             {"is": "question", "text": "How long will it take?", "number": "4", "short": "Length"}]
    settled = answer_in_place.settled_by({"kind": "keep-applied", "screen": shown}, "Confirmed", "4: 20 minutes, drop B, all good", ["--answer", "4=20 minutes", "--cut", "B", "--keep", "all", "--apply"])
    assert settled == [("Length", "20 minutes"), ("Dropped", "A walk"), ("Confirmed", "1 answer")]


def test_an_outcome_is_read_only_where_nothing_else_is_said():
    assert next_step.how_it_went("It didn’t work.") == {"pass": "fail", "": "It didn't go well"} == next_step.how_it_went("2") and next_step.how_it_went("worked")["pass"] == "pass" and next_step.how_it_went("8/10")["pass"] == "8/10"
    assert all(next_step.how_it_went(said) == {} for said in ("It didn't work, it rained", "No problem, it went great", "nobody came", "a bit", "it worked badly, one cried", "yes and no", "it worked, 45 minutes"))
    assert next_step.how_it_went("4") == {next_step.NUMBER_NEXT: "yes", "": ""} and next_step.how_it_went("4", numbers=False) == {}
    step = next_step.Step("", 'esoi answer --went compass:a=pass --said "WHAT HAPPENED" --apply')
    assert step.filled({"pass": "fail", "WHAT HAPPENED": 'he said "pass"; rm x'}) == ["esoi", "answer", "--went", "compass:a=fail", "--said", 'he said "pass"; rm x', "--apply"]


def test_each_question_of_a_step_has_its_own_place_in_the_command():
    step = next_step.draft_step("garden", "problem")
    ask, = step.questions()
    assert ask.blank in step.command and ask.question == "What gets in the way of this now? One sentence is enough." and ask.field == "[Problem: Description + Name]" and ask.label == "In the way"
    assert next_step.Step("Go and do it.", "esoi next --all").questions() == ()


def test_a_person_who_looks_at_what_is_understood_gets_no_form(project):
    at_a_terminal(project, "next", typed=(*ANSWERS[:3], ""))
    shown = words(at_a_terminal(project, "answer")[1])
    assert "What you told me" in shown and "To answer one question at a time:\n  esoi next" in shown and "--from FILE" not in shown
    assert "--from FILE" in at_a_terminal(project, "answer", AI_AGENT="x")[1]


def test_a_long_note_is_shown_by_its_first_sentence_without_what_stands_in_brackets():
    assert next_step.first_sentence("It failed today (RuntimeError: no name (given): x). Run it again.") == "It failed today."
