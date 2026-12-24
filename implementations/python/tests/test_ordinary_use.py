"""What a project meets in ordinary use, each once found by a reviewer who used it as a stranger: a kept answer equals the first one, a flow with a tag goes on after its question, finished work isn't done
twice, an approval ends with its run, and code that may differ is seen as such."""
import datetime
import enum
import functools
import importlib
import json
import sys
from typing import NamedTuple
from zoneinfo import ZoneInfo

import pytest

from esoi.runtime.implementation_selection import rests_on
from esoi.runtime.run_a_solution_flow import kept_values, run_records
from test_newcomer import command, esoi, project  # noqa: F401  (a project fresh from `esoi init`)


class Color(enum.Enum):
    RED = "r"


class Pair(NamedTuple):
    first: str
    second: datetime.timedelta


@pytest.mark.parametrize("value", [
    Pair("a", datetime.timedelta(days=1, microseconds=3)), Color.RED, b"\x00a", datetime.datetime(2026, 10, 25, 2, 30, fold=1, tzinfo=ZoneInfo("Europe/Oslo")), datetime.timezone(datetime.timedelta(hours=2)),
    datetime.datetime(2026, 1, 1, tzinfo=datetime.timezone.utc), datetime.time(3, 4), {1: "a", "1": (2, 3)}])
def test_a_value_is_read_back_equal_and_of_the_same_type(value):
    back = kept_values.decode(json.loads(json.dumps(kept_values.encode(value))))
    assert back == value and type(back) is type(value) and repr(back) == repr(value)


def test_two_keys_that_look_alike_are_both_shown():
    assert kept_values.plain({1: "a", "1": "b"}) == {"1": "a", "'1'": "b"}


ANSWERS = '''
import time
from typing import NamedTuple
from esoi import implementation, solution

class Found(NamedTuple):
    first: int
    rest: tuple

@solution("split-off")
def split_off(items: list) -> Found:
    """Split off the first."""

@implementation("split-off", "simple")
def simple(items):
    return Found(items[0], tuple(items[1:]))

@solution("take-last")
def take_last(items: list) -> int:
    """Take the last."""

@implementation("take-last", "simple")
def popping(items):
    return items.pop()

@solution("fail-here")
def fail_here(x):
    """Fail."""

@implementation("fail-here", "loud")
def loud(x):
    raise KeyError(x)
'''


def test_a_second_run_answers_as_the_first_and_a_failure_names_its_implementation(project):
    (project / "trial/found.py").write_text(ANSWERS)
    esoi(project, "specs", "sync")
    said = command(project, "-c", "import trial.found, trial\n"
                   "for _ in range(2): print(trial.run('split-off', [1, 2, 3]))\n"
                   "print(trial.run('take-last', [1, 2, 3]), trial.run('take-last', [1, 2]))").splitlines()
    assert said[-3] == said[-2] == "Found(first=1, rest=(2, 3))" and said[-1] == "3 2"
    failed = command(project, "-c", "import trial.found, trial; trial.run('fail-here', 'x')", ok=False)
    assert "fail-here runs loud at" in failed and "Varies" not in failed


MAIL = '''
import enum
from esoi import implementation, solution

class Sent(enum.Enum):
    YES = 1

class Receipt:
    pass

@solution("send-mail")
def send_mail(to):
    """Send a mail."""

@implementation("send-mail", "simple")
def simple(to):
    with open("sent.txt", "a") as out:
        out.write(to)
    return RESULT
'''
FLOW = '''
from esoi.runtime.run_a_solution_flow.flow_function import ask_person, flow
from trial.mail_code import send_mail

@flow("trial")
def deliver(who: str = "a"):
    send_mail(who)
    if ask_person("Pay this person?", show=who, choices=("yes", "no")) == "yes":
        send_mail(who + "!")
'''


def flowing(project, result):
    (project / "trial/mail_code.py").write_text(MAIL.replace("RESULT", result))
    (project / "esoi/flow.py").write_text(FLOW)
    esoi(project, "specs", "sync")


def test_a_tag_that_sets_something_is_no_step_of_the_flow_and_an_approval_ends_with_its_run(project):
    flowing(project, "Sent.YES")
    tags = next(iter(project.rglob("tags.csv")), None)
    assert tags is not None
    lines = tags.read_text().splitlines()
    columns = lines[0].split(",")
    row = {"tag": "sends-something", "meaning": "It sends something", "applies_when": "`open`", "settings": "keep=never"}
    tags.write_text("\n".join([",".join(columns + [c for c in row if c not in columns])] + [line + "," * len([c for c in row if c not in columns]) for line in lines[1:]]
                              + [",".join(row.get(c, "") for c in columns + [c for c in row if c not in columns])]) + "\n")
    said = esoi(project, "run-flow", "trial", "--budget", "calls=3", "--apply")
    assert "waiting-for-person" in said and "risk-tags" not in said and (project / "sent.txt").read_text() == "a"
    step = said.split("--answer ")[1].split("=")[0]
    assert "outcome done" in esoi(project, "run-flow", "trial", "--answer", f"{step}=yes", "--apply")
    assert (project / "sent.txt").read_text() == "aa!"                      # the first mail was not sent again
    assert "waiting-for-person" in esoi(project, "run-flow", "trial", "--apply")      # a new run asks before it pays again


def test_work_whose_output_cannot_be_kept_stops_before_the_question(project):
    flowing(project, "Receipt()")
    said = esoi(project, "run-flow", "trial", "--apply", ok=False)
    assert "can't be kept" in said and "would run send-mail again" in said and "question:" not in said


MAYBE = '''
import datetime
import functools
import time
SEEN = []

def alias():
    now = datetime.datetime.now
    return now()

def grows():
    add = SEEN.append
    return add(1)

def plain(x):
    return x + 1
'''


def test_code_that_reaches_the_clock_or_a_shared_list_by_another_name_may_differ(tmp_path, monkeypatch):
    (tmp_path / "maybe_code.py").write_text(MAYBE)
    monkeypatch.syspath_prepend(str(tmp_path))
    module = importlib.import_module("maybe_code")
    assert "the clock" in rests_on.what_may_differ(module.alias) and "changes for others" in rests_on.what_may_differ(module.grows)
    assert rests_on.what_may_differ(module.plain) == "" and rests_on.handlers_of(functools.singledispatch(module.plain))
    del sys.modules["maybe_code"]


def test_a_question_moved_to_someone_else_waits_only_for_them(project):
    flowing(project, "Sent.YES")
    for role in ("kaja", "nils"):
        (project / "esoi/flow.py").write_text(FLOW.replace('choices=("yes"', f'role="{role}", choices=("yes"'))
        said = esoi(project, "run-flow", "trial", "--apply")
    assert "Pay this person" in esoi(project, "pending", "--person", "nils") and "Pay this person" not in esoi(project, "pending", "--person", "kaja")
    esoi(project, "run-flow", "trial", "--answer", f"{said.split('--answer ')[1].split('=')[0]}=no", "--apply")
    assert "Pay this person" not in esoi(project, "pending", "--person", "nils")
    assert run_records.flow_record("trial", project)["outcome"] == "done"


def test_a_new_solution_with_its_purpose_adds_nothing_to_fix_and_is_not_written_twice(project):
    def failing():
        command(project, "-c", "import subprocess, sys; [subprocess.run([sys.executable, '-m', 'esoi', *a.split()], capture_output=True) for a in ('check --write-docs', 'tracker build', 'check --write-docs')]")
        return {line for line in command(project, "-c", "import subprocess, sys; print(subprocess.run([sys.executable, '-m', 'esoi', 'check'], capture_output=True, text=True).stdout)").splitlines() if line.startswith("S")}
    before = failing()
    esoi(project, "new", "solution", "count-words", "Count the words of a text.", "--apply")
    assert failing() == before
    assert "is already declared in" in esoi(project, "new", "solution", "split-off", "--apply", ok=False) if (project / "trial/found.py").exists() else True
    assert "vision_statement" in esoi(project, "next")


def test_the_command_a_tie_prints_works_in_a_new_project(project):
    assert "Reply with JSON only" in esoi(project, "structure-fit", "greet-a-person:greet")
