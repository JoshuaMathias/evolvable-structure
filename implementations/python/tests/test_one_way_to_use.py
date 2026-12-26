"""Every place that names a way to use says the same one, every choice that a question offers is taken, every question can be passed over, and every offered command reaches the program as it was meant."""
import json
import re
import shlex
import shutil
import subprocess
import sys

import pytest

from esoi import __main__ as cli
from esoi import terminal_text
from esoi.optimization.keep_metric_record import next_step
from esoi.optimization.leaderboard import left_open, noted_by_hand, noted_standing, way_in_use
from esoi.structure.intent_registry import config as config_module, registry
from test_answer_in_place import ANSWERS, at_a_terminal, project, words  # noqa: F401
from test_noted_by_hand import answer, bread, measured, note  # noqa: F401
from test_what_was_typed_is_kept import asked

SID, MARKET, ASKING = "find-buyers", "tuesday-market", "ask-ten-customers"
TITLE = {MARKET: "Tuesday market", ASKING: "Ask ten customers"}


def ready(project, metric, better="--higher-is-better"):  # noqa: F811
    measured(project, metric, better)
    for key, said in (("who", "me"), ("never", "nothing"), ("often", "every day"), ("alike", "Whether the ways were tried under the same conditions: yes")):
        assert project("answer", SID, said if key == "alike" else f"{noted_by_hand.ASKED[key]}: {said}", "--apply")[0] == 0 or key == "alike"
    return project


def tried(project, first, second):  # noqa: F811
    for n, (one, other) in enumerate(zip(first, second), 1):
        note(project, MARKET, str(one), "--on", f"2026-01-{2 * n:02d}", "--nothing-crossed")
        note(project, ASKING, str(other), "--on", f"2026-01-{2 * n + 1:02d}", "--nothing-crossed")
    project("answer", SID, "same conditions: yes", "--apply")


def choose(project, way, *more):  # noqa: F811
    code, said = project("override", SID, "--implementation", way, "--why", "it is near", "--by", "Ana", "--apply", *more)
    assert code == 0, said


def applied(project):  # noqa: F811
    code, said = project("apply", SID, "--to", "bread", "--apply")
    assert code == 0, said


LESS, MORE = ("Minutes late", "--lower-is-better"), ("Loaves sold", "--higher-is-better")
HIGH, LOW = (14, 11, 16, 12, 15), (6, 7, 5, 9, 6)
#: The metric, the results of the way in use and of the other one, what happens afterwards, and whether the other one is proposed and open to decide.
CASES = {"less is better": (LESS, HIGH, LOW, "", True), "more is better": (MORE, LOW, HIGH, "", True), "the one in use is ahead": (LESS, LOW, HIGH, "", False), "a tie": (LESS, HIGH, HIGH, "", False),
         "the other crossed a line": (LESS, HIGH, LOW, "crossed", False), "a choice that was lifted": (LESS, HIGH, LOW, "lifted", True), "kept, knowing it": (LESS, HIGH, LOW, "kept", False)}


@pytest.mark.parametrize("case", CASES)
def test_every_place_names_the_same_way_and_an_open_decision_comes_first(bread, case):  # noqa: F811
    metric, mine, other, then, undecided = CASES[case]
    ready(bread, *metric)
    applied(bread)
    choose(bread, MARKET)
    tried(bread, mine, other)
    if then == "crossed":
        note(bread, ASKING, "5", "--crossed", "one fell")
    if then == "lifted":
        choose(bread, MARKET, "--agreed-by", "Ben")
        assert "only propose" in bread("override", SID, "--lift", "--why", "a new road", "--by", "Ana", "--apply")[1]
    if then == "kept":
        choose(bread, MARKET, "--agreed-by", "Ben")
    assert bread("check", "--write-docs")[0] in (0, 1)
    proposes = f"{ASKING} is proposed"
    act = json.loads(bread("next", "--json")[1])["act"]
    for shown in (bread("next")[1], bread("next", "bread")[1], bread("next", SID)[1]):
        assert ("The results propose" in shown) == undecided, shown
        if undecided:
            commands = re.findall(r"^ +(esoi override .+)$", shown, re.M)
            assert [shlex.split(c)[4] for c in commands] == [ASKING, MARKET], shown
        else:
            assert "Tuesday market" in shown and "Ask ten customers" not in shown.split("AFTERWARDS")[0].replace("Ask ten customers crossed", ""), shown
    assert (act.get("asks") == way_in_use.ASKS) == undecided
    readme, specs = ((bread.root / "esoi" / page).read_text(encoding="utf-8") for page in ("README.md", "SPECS.md"))
    for page in (readme, specs):
        assert ("still to be decided, because the results propose Ask ten customers" in page) == undecided
    assert re.search(r"Way in use:\*\* \*\*\[Tuesday market\]", readme)
    held = then == "kept"      # the results still speak for the other way, and say who chose against them
    for shown in (bread("leaderboard")[1], bread("select", SID)[1]):
        assert f"{SID}: {MARKET} (" in shown and (proposes in shown) == (undecided or held), shown
    promote = bread("select", "--promote", SID)[1]
    assert (f"proposed: {ASKING} in place of {MARKET}" in promote) == (undecided or held) and ("Ana chose" in promote) == (then != "lifted" and (undecided or held)), promote


def test_a_decision_that_was_passed_over_stays_beside_the_way_in_use(bread):  # noqa: F811
    ready(bread, *LESS)
    applied(bread)
    choose(bread, MARKET)
    tried(bread, HIGH, LOW)
    left_open.pass_over(config_module.load(bread.root), SID, way_in_use.ASKS)
    shown = bread("next", "bread")[1]
    assert re.search(r"How to do it +Tuesday market", shown) and re.search(r"Still to decide +The results propose Ask ten customers", shown), shown


def test_later_results_that_propose_something_else_open_the_decision_again(bread):  # noqa: F811
    ready(bread, *LESS)
    choose(bread, MARKET)
    tried(bread, HIGH, LOW)
    assert "The results propose" in bread("next")[1]
    choose(bread, ASKING)
    assert "The results propose" not in bread("next")[1]
    for n in range(12):
        note(bread, ASKING, str(40 + n), "--on", f"2026-02-{n + 1:02d}", "--nothing-crossed")
    now = way_in_use.way_in_use(config_module.load(bread.root), registry.load(config_module.load(bread.root)), SID)
    assert now.use == ASKING and (now.open, now.proposed) == ((True, MARKET) if now.proposed else (False, ""))


# ---- what a question offers is taken ---------------------------------------------------------------------------------------------------------------------------------------------------------

STATES = {"no results": (), "numbers": ("14", "11"), "shares": ("8/10", "6/10"), "pass and fail": ("pass", "fail")}
WORDS = {"a count": ("Minutes late", "--lower-is-better"), "a share": ("Share of people asked who buy", "--higher-is-better"), "neither": ("Loaves without a buyer", "")}


@pytest.mark.parametrize("sign", WORDS)
@pytest.mark.parametrize("state", STATES)
def test_every_choice_that_is_offered_is_taken_in_every_state_of_the_metric(bread, state, sign, tmp_path_factory, monkeypatch, capsys):  # noqa: F811
    ready(bread, *WORDS[sign])
    applied(bread)
    choose(bread, MARKET)
    better = ("--lower-is-better",) if sign == "neither" and state in ("numbers", "shares") else ()
    for n, result in enumerate(STATES[state], 1):
        note(bread, MARKET, result, "--on", f"2026-01-0{n}", *better)
    config = config_module.load(bread.root)
    before = len(noted_by_hand.tries(config, SID))
    kind = noted_standing.takes_now(config, registry.load(config), SID)
    assert kind == {"numbers": noted_by_hand.NUMBER, "shares": noted_by_hand.SHARE, "pass and fail": noted_by_hand.SHARE}.get(state, "")

    def each(commands):
        for command in commands:
            copy = tmp_path_factory.mktemp("copy") / "project"
            shutil.copytree(bread.root, copy)
            monkeypatch.chdir(copy)
            assert cli.main(command[1:]) == 0, (command, capsys.readouterr())
            here = config_module.load(copy)
            assert len(noted_by_hand.tries(here, SID)) == before + 1 or left_open.all_of(here, SID) or "done: " in command[3], command
            capsys.readouterr()
        monkeypatch.chdir(bread.root)
    monkeypatch.setenv("ESOI_WRITER", "person")
    act = json.loads(bread("next", "bread", "--json")[1])["act"]
    act.pop("left_today", None)
    step = next_step.act_step(act, "bread", True)
    first = next(ask for ask in step.outcome if ask.blank in ("pass", "NUMBER"))
    assert (first.question.startswith("What was the number?") and not first.choices) == (kind == noted_by_hand.NUMBER), first
    typed = ["14"] if kind == noted_by_hand.NUMBER else [str(n) for n in range(1, len(first.choices) + 1)]
    taken = [first.read(one) for one in typed]
    assert all(taken), (typed, taken)
    each([step.filled({key: said for key, said in one.items() if key}) for one in taken if next_step.NUMBER_NEXT not in one])
    left_open.keep_words(config, SID, MARKET, "2026-01-05", "it was ok, 14 minutes late")
    act = json.loads(bread("next", "bread", "--json")[1])["act"]
    assert act["asks"] == "How it went" and any("It went well" == one["label"] for one in act["choices"]) == (kind != noted_by_hand.NUMBER), act
    each([shlex.split(one["command"].replace("NUMBER", "14")) for one in act["choices"]])
    if kind == noted_by_hand.NUMBER:
        assert next_step.open_result(act)[0].read("14")[next_step.COMMAND]


# ---- every question can be passed over -------------------------------------------------------------------------------------------------------------------------------------------------------

NUMBERED = (*ANSWERS[:8], "Minutes until I sleep", ANSWERS[9])
KEPT = "it was ok, 10 min late"
#: What was typed in earlier rounds, by the question that is open after them.
ROUNDS = {"what gets in the way": [ANSWERS[:2]], "what could be done": [ANSWERS[:3]], "which one": [ANSWERS[:7]], "which one, unclear": [(*ANSWERS[:7], "1 or 2")], "how to tell": [ANSWERS[:8]], "must not happen": [ANSWERS[:9]],
          "must not happen, unclear": [(*ANSWERS[:9], "nothing, just me")], "how it went": [ANSWERS], "what that means": [ANSWERS, (KEPT,)], "the right choice": [ANSWERS, ("2, it rained",)], "the number": [NUMBERED], "the number, after words": [NUMBERED, (KEPT,)]}


@pytest.mark.parametrize("how", ["skip", ""])
@pytest.mark.parametrize("open_now", ROUNDS)
def test_a_question_that_is_passed_over_does_not_come_back_the_same_day(project, open_now, how):  # noqa: F811
    for typed in ROUNDS[open_now]:
        at_a_terminal(project, "next", typed=typed)
    question = asked(at_a_terminal(project, "next")[1])[0]
    shown = asked(at_a_terminal(project, "next", typed=(how,))[1])
    assert shown[0] == question and question not in shown[1:], shown      # what only closed the terminal passed over nothing
    assert question not in asked(at_a_terminal(project, "next")[1]), question


# ---- offered commands and the shell ----------------------------------------------------------------------------------------------------------------------------------------------------------

HARD = ["$1.200", "it's $5", 'she said "no"', "back\\slash", "wow!", "all * of it", "a & b", "(two) of 3", "`date`", "~/bread", "#1", "a;b", "x=1", "-3", "€5", "", "two\\\\", "!!"]


@pytest.mark.parametrize("shell", ["sh", "zsh", "bash"])
def test_what_a_person_said_reaches_the_program_unchanged_through_a_shell(shell):
    if not shutil.which(shell):
        pytest.skip(f"no {shell} here")
    show = f"{shlex.quote(sys.executable)} -c 'import json, sys; print(json.dumps(sys.argv[1:]))' "
    line = show + " ".join(f"{terminal_text.word(one)} {terminal_text.quoted(one)}" for one in HARD)
    assert json.loads(subprocess.run([shell, "-c", line], capture_output=True, text=True, check=True).stdout) == [one for text in HARD for one in (text, text)]


@pytest.mark.parametrize("result", ["$1.200", "it's $5 & (more) !*", 'a "b" \\ c'])
def test_an_offered_command_holds_the_words_as_they_were_typed(bread, result):  # noqa: F811
    ready(bread, "Loaves without a buyer", "")
    said = bread("attest", SID, MARKET, "--result", result, "--by", "Ana O'Neil")[1]
    commands = re.findall(r"^ +(esoi attest .+)$", said, re.M)
    assert commands and all("Ana O'Neil" in shlex.split(one) for one in commands), said
    for command in commands:
        for shell in filter(shutil.which, ("sh", "zsh")):
            ran = subprocess.run([shell, "-c", f"esoi() {{ {shlex.quote(sys.executable)} -c 'import json, sys; print(json.dumps(sys.argv[1:]))' \"$@\"; }}; {command}"], capture_output=True, text=True, check=True)
            assert json.loads(ran.stdout) == shlex.split(command)[1:]
    if result == "$1.200":
        assert [shlex.split(one)[5] for one in commands] == ["$1200", "$1.2"]


@pytest.mark.parametrize("words", ["it's $5 zebra", 'say "no"!', "a \\ c"])
def test_words_of_a_person_are_quoted_in_what_find_and_a_stopped_way_offer(bread, words):  # noqa: F811
    assert shlex.split(noted_by_hand.changed_way(SID, words)[1])[4] == f"{words}, {noted_by_hand.CHANGED}"
    found = bread("find", words)[1]
    assert f"solution {terminal_text.quoted(words)}" in found and f"--vision {terminal_text.quoted(words)}" in found, found
