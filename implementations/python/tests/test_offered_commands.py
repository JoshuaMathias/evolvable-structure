"""Every command that ESOI offers about answers, results noted by hand and a day to look is run as it is offered, filled in, on a copy of the project, and does what it is offered for."""
import datetime
import os
import re
import shlex
import shutil

import pytest

from esoi import __main__ as cli
from esoi.optimization.leaderboard import closed_answers, left_open, noted_by_hand, noted_standing, way_in_use
from esoi.optimization.leaderboard.selected_implementation import recorded_override
from esoi.structure.intent_registry import config as config_module, registry
from esoi.understanding.solution_consideration import look_again
from test_noted_by_hand import answer, bread, measured, note  # noqa: F401

SID, MARKET, ASKING = "find-buyers", "tuesday-market", "ask-ten-customers"
FILLED = {"WHAT HAPPENED": "it rained", "YOUR REASON": "it is near", "THE-WAY-YOU-TRIED": MARKET, "--implementation NAME": f"--implementation {MARKET}", "--by NAME": "--by Ana",
          "--why TEXT": "--why near", "THE OTHER": "somebody waits", "WHY IT STAYS": "it still works", "WHY IT CHANGES": "it rains", "NUMBER": "45", "SHARE": "8/10", "--result RESULT": "--result pass",
          f"{SID} NAME": f"{SID} {MARKET}", "WHAT YOU CHANGE SO THAT IT CAN'T HAPPEN AGAIN": "at noon", "WHY IT MAY GO ON, AND WHAT KEEPS IT SAFE": "we asked them", "WHY THEY STILL COUNT": "the same thing", "WHY THEY STILL APPLY": "the same thing",
          "YYYY-MM-DD": "2990-01-02"}
ANSWERS = {"who decides": "me", "must not happen": "somebody falls", "how often": "every week", "same conditions": "no", "it happened with": "no", "separate events with": "yes"}
COMMAND = re.compile(r"`(esoi [^`]+)`|^\s*(?:[A-Z][\w ,]*: )?(esoi .+)$", re.M)
AREA = re.compile(rf"esoi (?:answer|attest|override|select --promote|new metric|new implementation) {SID}\b")
#: What was done before, and the command whose output offers something: each a list of command lines.
PLACES = {
    "an answer that is read": ([], "answer {S} 'how often: every week' --apply"), "an answer that is not read": ([], "answer {S} 'how often: when it rains, from 5.2.2990' --apply"),
    "what must not happen, not read": ([], "answer {S} 'must not happen: nobody is left out' --apply"), "the question again": (["answer {S} 'must not happen: nobody is left out' --apply"], "next {S}"),
    "the first question": ([], "next {S}"), "an open question": ([], "answer {S}"), "a meaning for no answer": ([], "answer {S} 'how often' --meaning once --apply"), "no meaning at all": (["answer {S} 'how often: when it rains' --apply"], "answer {S} 'how often' --meaning 'when it rains' --apply"),
    "go and try": (["ready"], "next {S}"), "only once": (["ready", "answer {S} 'how often: once' --apply"], "next {S}"), "only once, and noted": (["ready", "answer {S} 'how often: once' --apply", "attest {S} {M} --result pass --nothing-crossed"], "next {S}"),
    "a day that has come": (["ready", "answer {S} 'how often: 2020-01-02' --apply"], "next {S}"), "a note": (["ready"], "attest {S} {M} --result 8/10 --reason near"), "a note with a name": (["ready"], "attest {S} {M} --result 8/10 --reason near --by Ana"),
    "a harm that is a no": (["ready"], "attest {S} {M} --result 8/10 --crossed 'no one'"), "a harm": (["ready"], "attest {S} {M} --result 8/10 --crossed 'one fell'"),
    "a wrong first kind": (["ready", "attest {S} {M} --result pass"], "attest {S} {M} --result 45"), "a wrong kind of the other way": (["ready", "attest {S} {A} --result pass"], "attest {S} {M} --result 45"),
    "which way is better": (["ready", "specs set metric-{S} purpose 'Loaves without a buyer' --by person"], "attest {S} {M} --result 8/10"),
    "a direction that was said": ([], "new metric {S} --lower-is-better --apply"), "two sizes": (["ready", "five", "attest {S} {M} --result 3/10 --each-separate"], "select --promote {S}"),
    "did it happen": (["ready", "five"], "select --promote {S}"), "it happened": (["ready", "five", "answer {S} 'it happened with {M}: yes' --apply"], "select --promote {S}"),
    "what happened, not read": (["ready", "five", "answer {S} 'it happened with {M}: No: one was laughed at' --apply"], "select --promote {S}"),
    "same conditions, not read": (["ready", "answer {S} 'must not happen: nothing' --apply", "five", "answer {S} 'same conditions: they were in two towns' --apply"], "next {S}"),
    "a choice without a day": (["ready"], "override {S} --implementation {M} --why near --by Ana --apply"), "a choice that closes a day": (["ready", "answer {S} --look 2990-02-05 --apply"], "override {S} --implementation {M} --why near --by Ana --apply"),
    "a choice with a day that is over": (["ready"], "override {S} --implementation {M} --why near --look 2020-01-02 --by Ana --apply"),
    "the day of a choice has come": (["ready", "override {S} --implementation {M} --why near --look 2990-01-02 --by Ana --apply", "a year passes"], "next {S}"),
    "a harm by the way in use": (["ready", "override {S} --implementation {M} --why near --by Ana --apply", "attest {S} {M} --result 8/10 --crossed 'one fell'"], "check"),
    "words that are no result": (["ready"], "attest {S} {M} --result 'it was ok, 10 min late'"), "words that are no result, the next day": (["ready", "attest {S} {M} --result 'it was ok, 10 min late'"], "next {S}"),
    "words that are no result, and a harm": (["ready"], "attest {S} {M} --result 'so so' --crossed 'one fell'"), "words about one of the ways": (["ready", "answer {S} 'how it went with one of the ways on 2020-01-02: 8/10' --apply"], "next {S}"),
    "a number that can be two": (["ready"], "attest {S} {M} --result €1.200 --reason 'at noon'"), "a number that can be two, the next day": (["ready", "attest {S} {M} --result €1.200"], "next {S}"),
    "which way is better, the next day": (["ready", "specs set metric-{S} purpose 'Loaves without a buyer' --by person", "attest {S} {M} --result 8/10"], "next {S}"),
    "a metric that is said otherwise": (["ready", "attest {S} {M} --result 8/10 --nothing-crossed", "specs set metric-{S} purpose 'Share of neighbours who buy' --by person"], "next {S}"),
}


def lines_of(words, project):
    for one in words:
        text = one.format(S=SID, M=MARKET, A=ASKING)
        if text == "ready":
            for key, said in (("who", "me"), ("never", "somebody falls"), ("often", "every day")):
                answer(project, key, said)
        elif text == "five":
            for n in range(5):
                note(project, MARKET, "9/10", "--reason", f"day {n}")
                note(project, ASKING, "2/10", "--reason", f"day {n}")
        elif text == "a year passes":
            for path in (project.root / "esoi").glob("*.csv"):
                path.write_text(path.read_text(encoding="utf-8").replace("2990-01-02", "2020-01-02").replace(datetime.date.today().isoformat(), "2019-01-01"), encoding="utf-8")
        else:
            code, said = project(*shlex.split(text))
            assert code == 0, (text, said)


def offered(said):
    return list(dict.fromkeys(found.strip() for pair in COMMAND.findall(said) for found in pair if AREA.match(found.strip())))


def filled(command):
    for question, text in {**ANSWERS, "": "me"}.items():
        if f'"{question}' in command:
            command = command.replace("YOUR ANSWER", text)
    for blank, text in FILLED.items():
        command = command.replace(blank, text)
    return command


def asked(said):
    """Each question that is asked in what was printed, without what stands before it."""
    return [one for line in said.splitlines() for one in re.findall(r"[A-Z“][^.?]*\?(?= |$)", line)]


def comes_back(said, asks):
    """The questions of ``said`` that are still asked after an offered command ran."""
    again = [asks] if asks.startswith(("next", "select")) else ["next {S}", "select --promote {S}"]
    for one in again:
        cli.main(shlex.split(one.format(S=SID, M=MARKET, A=ASKING)))
    return again


def does_what_it_is_offered_for(project, command, before):
    """What the command changed, read from the project and not from what it printed."""
    config, words = config_module.load(project.root), shlex.split(command)[1:]
    tries, kind = noted_by_hand.tries(config, SID), words[0]
    value = {word: words[n + 1] for n, word in enumerate(words[:-1]) if word.startswith("--")}
    if "--look" in words and kind == "answer":
        return str(noted_by_hand.day_to_look(config, SID)) == value["--look"]
    if kind == "answer":
        if words[2] == "me":      # the open question, which is who decides
            words[2] = "who decides: me"
        question = noted_by_hand.question_of(words[2].rstrip(":") + (": x" if "--meaning" in words else ""))
        said = [one for _, one, _ in noted_by_hand.said_about(config, SID, question[0])]
        if question[0] == "went":
            return said and left_open.nobody_knows(said[-1])
        if value.get("--meaning") in ("skip", "nothing"):
            return not noted_by_hand.answers(config, SID).get("never")
        return said and (question[0] == "who" or closed_answers.read(question[0], said[-1]).meaning) and (value["--meaning"] in said[-1] if "--meaning" in words else said[-1] == question[2])
    if kind == "attest" and "--undo" in words:
        return len(tries) == len(before) - 1
    if kind == "attest" and "--result" not in words:
        return noted_standing.comparison(config, SID).main.held
    if kind == "attest":
        same = [t for t in tries if t.impl == words[2] and t.said == value["--result"] and (not value.get("--crossed") or t.crossed == value["--crossed"]) and t.kept == ("--nothing-crossed" in words) and t.each == ("--each-separate" in words)
                and (t.direction == ("lower" if "--lower-is-better" in words else "higher") or not any(w.endswith("-is-better") for w in words))]
        replaces = "--instead" in words or "--each-separate" in words or any(t.impl == words[2] and t.date == value.get("--on") and t.said == value["--result"] for t in before)      # it says an earlier note again
        waits = [one for one in left_open.all_of(config, SID) if one.way == words[2] and one.words.startswith(value["--result"]) and not tries]      # a first number, of which nobody said yet whether more of it is better
        return bool(waits) or same and len(tries) == len(before) + (not replaces)
    if kind == "override":
        held = recorded_override(config, SID)
        if "--lift" in words:
            return held is None
        if "--implementation" not in words:      # one is stopped
            way, _, why = value["--ruled-out"].partition(": ")
            return way_in_use.way_in_use(config, registry.load(config), SID).ended == {way: why}
        return noted_standing.selected_name(registry.load(config), SID) == value["--implementation"] and held["why"] == value["--why"] and str(noted_by_hand.day_to_look(config, SID) or "") == value.get("--look", "") and not [
            one for one in look_again.passed(config) if one.what.startswith(SID)]
    if words[1:3] == ["metric", SID]:
        metric, = noted_standing.metrics_of(registry.load(config), SID)
        return closed_answers.better(noted_by_hand.words_of(metric)) == ("lower" if "--lower-is-better" in words else "higher")
    if words[1] == "implementation":
        return sum(i.get("solution_id") == SID for i in registry.load(config).implementations) == 3
    return kind == "select"


@pytest.mark.parametrize("place", PLACES)
def test_each_offered_command_does_what_it_is_offered_for(bread, place, monkeypatch, tmp_path_factory, capsys):  # noqa: F811
    earlier, asks = PLACES[place]
    lines_of(earlier, measured(bread, "Share of people asked who buy"))
    said = bread(*shlex.split(asks.format(S=SID, M=MARKET, A=ASKING)))[1]
    commands, before = offered(said), noted_by_hand.tries(config_module.load(bread.root), SID)
    assert commands, said
    for n, command in enumerate(commands):
        copy = tmp_path_factory.mktemp("copy") / "project"
        shutil.copytree(bread.root, copy)
        monkeypatch.chdir(copy)
        ready = filled(command)
        assert not re.search(r"\b(?!RMS)[A-Z]{4,}\b", ready.replace("YYYY", "")), f"nobody says what to fill in: {command}"
        capsys.readouterr()
        code = cli.main(shlex.split(ready)[1:])
        printed = capsys.readouterr()
        here = type("Here", (), {"root": copy})
        assert code == 0 and does_what_it_is_offered_for(here, ready, before), (command, ready, printed.out + printed.err)
        # A choice is a person's without an answer to what is asked, and a changed way leaves the one that crossed a line in use until somebody chooses the other.
        if "--undo" not in ready and shlex.split(ready)[1] not in ("select", "new") and ("esoi override" not in ready or not re.search("Did this happen|With which result", said)):
            comes_back(said, asks)
            after = capsys.readouterr().out
            assert not [one for one in asked(said) if one in after], (ready, after)
    monkeypatch.chdir(bread.root)
    assert os.getcwd()
