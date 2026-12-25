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
ANSWERS = ("I want to sleep better", "Sleep well", "I wake up rested", "Work goes round in my head", "I fall asleep within ten minutes", "Write down what is on my mind", "Nights I fall asleep at once",
           "On paper", "In a note on my phone", "For me", "skip", "Every day")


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


def test_every_question_is_answered_where_it_stands_until_there_is_something_to_do(project):
    code, shown = at_a_terminal(project, "next", typed=ANSWERS)
    said = words(shown)
    assert code == 0 and "Traceback" not in said
    assert said.count(answer_in_place.HINT) == 1 and "Nothing more to write: go and do it" in said
    assert all(re.search(rf"✓ [A-Z][a-z ]+ {re.escape(answer)}\n", said) for answer in ANSWERS)
    assert "YOUR ANSWER" not in said and "--apply" not in said and said.endswith("  esoi next\n")      # a question that is answered here needs no command
    held = "".join(p.read_text(encoding="utf-8") for p in (project / "esoi").glob("*.csv"))
    assert all(answer in held for answer in ANSWERS[1:9])


def test_who_comes_back_is_asked_how_it_went(project):
    at_a_terminal(project, "next", typed=ANSWERS)
    code, shown = at_a_terminal(project, "next", typed=("5", "2", "so so", "it worked, I slept at once", "more"))
    said = words(shown)
    assert code == 0 and said.count(answer_in_place.NOT_UNDERSTOOD) == 2 and "✓ How it went         it worked, I slept at once\n" in said and "✓ What you did        In a note on my phone\n" in said
    assert "Fewer tries so far: On paper" in said and any("I slept at once" in p.read_text(encoding="utf-8") for p in project.rglob("*.csv"))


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
    assert answer_in_place.choice(act, "2") == ["--choose", "2", "--apply"] and answer_in_place.choice(act, "all") == ["--options"]
    assert answer_in_place.done_by(act, "walk") == ["--does-it", "@lib/walk", "--apply"] and answer_in_place.looked_back(act, "wrong: too late") == ["--wrong", "too late", "--apply"]
    assert answer_in_place.example(act) == "3: your own answer. Or drop one: drop B"


def test_what_was_settled_is_said_by_its_name():
    shown = [{"is": "group", "text": "About B: A walk"}, {"is": "question", "text": "What should we call this?", "number": "1", "short": "Name"}, {"is": "answer", "text": "Sleep", "label": "Answer:"},
             {"is": "question", "text": "How long will it take?", "number": "4", "short": "Length"}]
    settled = answer_in_place.settled_by({"kind": "keep-applied", "screen": shown}, "Confirmed", "4: 20 minutes, drop B, all good", ["--answer", "4=20 minutes", "--cut", "B", "--keep", "all", "--apply"])
    assert settled == [("Length", "20 minutes"), ("Dropped", "A walk"), ("Confirmed", "1 answer")]


def test_an_outcome_is_read_only_where_it_says_whether_it_worked():
    assert next_step.how_it_went("It didn’t work, it rained") == {"pass": "fail", "WHAT HAPPENED": "it rained"} and next_step.how_it_went("worked") == {"pass": "pass", "WHAT HAPPENED": "worked"}
    assert next_step.how_it_went("nobody came") == {} == next_step.how_it_went("a bit")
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
