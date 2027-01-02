"""Which way to use and whether it may be adopted has one answer, whatever is asked: the leaderboard, ``select``, ``select --promote``, ``cascade``, ``next`` and the page of the solution. And the exit code of a
command says the same as its words (docs/reference/exit-codes.md)."""
import json
from typing import NamedTuple

import pytest

from test_run_and_promote_truthfully import shop      # noqa: F401  a new project of its own for each test

BOTH, NEITHER, GREET, PLAIN = "Ada{}", "zoe{}", "bea{}", "cy{}"      # who greets each name as it is expected: `plain` keeps a name as it is typed, `greet` writes it with a capital letter


class Case(NamedTuple):
    names: list             # (who gets it right, how many)
    gate: str               # who gets the one case that must pass right: "", "plain", "greet", "both" or "neither"
    stage: str              # what the metric's stage asks for
    adopt: bool             # whether the other way is to be adopted
    sure: bool = False
    in_use_fails: bool = False      # the way in use may not be used, whatever its result
    barred: tuple = ()              # who may not be adopted


FLOOR = "min-pass-rate=0.9"
SITUATIONS = {
    "ahead and fine": Case([(GREET, 10), (BOTH, 5)], "", "", True, True),
    "ahead, but not by enough to expect the same on other cases": Case([(GREET, 2), (BOTH, 5)], "", "", True),
    "level": Case([(BOTH, 5)], "", "", False),
    "ahead, and its gate failed": Case([(GREET, 10), (BOTH, 5)], "plain", "", False, barred=("greet",)),
    "the way in use failed its gate": Case([(GREET, 2), (BOTH, 5)], "greet", "", True, in_use_fails=True, barred=("plain",)),
    "behind, and the way in use failed its gate": Case([(PLAIN, 3), (BOTH, 5)], "greet", "", True, in_use_fails=True, barred=("plain",)),
    "both failed the gate": Case([(GREET, 10), (BOTH, 5)], "neither", "", False, True, in_use_fails=True, barred=("greet", "plain")),
    "ahead, and below the floor": Case([(GREET, 10), (NEITHER, 5)], "", FLOOR, False, True, in_use_fails=True, barred=("greet", "plain")),
    "only the way in use is below the floor": Case([(GREET, 10), (BOTH, 5)], "", FLOOR, True, True, in_use_fails=True, barred=("plain",)),
}


def case_of(kind, number, gate=False):
    name = kind.format("x" * number)
    right = name if kind == PLAIN else name.capitalize() + ("?" if kind == NEITHER else "")
    return {"id": name, "kind": "greet", "args": {"name": name}, "expect": {"eq": {"text": f"Hello, {right}!"}}, **({"gate": True} if gate else {})}


def measured(project, case):
    """The project with both ways measured on the cases of the situation, `plain` in use."""
    gate = {"plain": PLAIN, "greet": GREET, "both": BOTH, "neither": NEITHER}.get(case.gate)
    cases = [case_of(kind, n) for kind, count in case.names for n in range(count)] + ([case_of(gate, 40, True)] if gate else [])
    project.cases.write_text(json.dumps(cases), encoding="utf-8")
    metrics = project.root / "esoi" / "metrics.csv"
    metrics.write_text(metrics.read_text().replace("sample=full | real=yes | gate=all-pass | tier=1", "sample=full | real=yes | tier=1" + (f" | {case.stage}" if case.stage else ""), 1), encoding="utf-8")
    project.select("plain")
    project.commit()
    codes = [project.esoi("run", "greet_a_person", "--impl", impl, "--record", "--keep-going")[0] for impl in ("plain", "greet")]
    project.commit()
    return codes


@pytest.mark.parametrize("name", SITUATIONS)
def test_every_command_and_page_gives_the_one_answer_and_its_exit_code(shop, name):      # noqa: F811
    case = SITUATIONS[name]
    failed = {impl for impl in case.barred if case.gate}
    assert measured(shop, case) == [int("plain" in failed), int("greet" in failed)]      # a run in which a gate failed fails

    wrong = int(case.adopt and case.sure or case.in_use_fails)      # a lead that may be chance is told, and is never an error
    for command, expected in ((["leaderboard"], 0), (["leaderboard", "--strict"], wrong), (["leaderboard", "--no-drop"], wrong), (["cascade", "greet-a-person"], 0), (["cascade", "greet-a-person", "--strict"], wrong),
                              (["select", "greet-a-person"], 0), (["select", "--promote", "greet-a-person", "--dry-run"], wrong), (["next", "greet-a-person", "--all"], 0),
                              (["run", "--stale", "--all"], int("plain" in failed))):
        code, said = shop.esoi(*command)
        assert code == expected, (command, said)
        if command[0] == "run":
            continue
        switches = "prefers greet: `esoi select --promote greet-a-person` selects it" in said or "prefers greet, by a lead that may be chance: `esoi select --promote greet-a-person` selects it" in said or "greet beats the selected plain" in said or "greet is to replace the selected plain" in said or "greet is ahead of the selected plain, but not by enough to expect the same on other cases\n  solutions.csv" in said
        assert switches == case.adopt, (command, said)
        assert case.sure or "beats" not in said and "better than" not in said, (command, said)      # no word is surer than the comparison
        if case.in_use_fails and not case.adopt:
            assert "plain is in use although" in said.lower(), (command, said)
    code, said = shop.esoi("check", "--write-docs")
    unsure = case.adopt and not case.sure and not case.in_use_fails
    nothing_left = bool(case.gate) and case.in_use_fails and not case.adopt      # the one in use fails what must pass, and so does every other
    assert ("S10 " in said) == (case.adopt and not unsure or nothing_left), said
    assert not nothing_left or "nothing else measured here may replace it" in said and "shown to be better" not in said, said
    assert ("S10 greet-a-person: greet is ahead of the selected plain, but not by enough to expect the same on other cases. More cases would settle it" in shop.esoi("check", "--findings")[1]) == unsure
    page = (shop.root / "esoi" / "README.md").read_text(encoding="utf-8")
    for impl in ("plain", "greet"):
        assert (f"`{impl}` may not be adopted, whatever its result" in page) == (impl in case.barred), page


def test_a_result_of_older_code_is_told_and_promotes_nothing(shop):      # noqa: F811
    measured(shop, SITUATIONS["ahead and fine"])
    shop.code.write_text(shop.code.read_text().replace('return f"Hello, {\' \'.join(words)}!"', 'return "Hello, " + " ".join(words) + "!"'), encoding="utf-8")
    shop.commit()
    for command in (["leaderboard"], ["select", "greet-a-person"], ["cascade", "greet-a-person"], ["next", "greet-a-person", "--all"], ["select", "--promote", "--dry-run"]):
        code, said = shop.esoi(*command)
        assert "selects it" not in said and "beats the selected" not in said and code == int("--dry-run" in command), (command, said)
    assert shop.esoi("leaderboard", "--strict")[0] == 1
    code, said = shop.esoi("run", "--stale")      # free and over in seconds: simply run, and what it found is said
    assert code == 0 and "greet_a_person/greet: run and recorded: 15/15" in said and "greet_a_person/plain: run and recorded: 5/15" in said and "Ran 2 results in" in said
    shop.commit()
    assert "`esoi select --promote greet-a-person` selects it" in shop.esoi("leaderboard")[1]


def test_what_is_slow_is_not_run_unasked_and_what_it_takes_is_said(shop):      # noqa: F811
    measured(shop, SITUATIONS["level"])
    rows = shop.log.read_text().splitlines()
    seconds = rows[0].split(",").index("seconds")
    slow = [",".join([*(cells := row.split(","))[:seconds], "45", *cells[seconds + 1:]]) for row in rows[1:]]
    shop.log.write_text("\n".join([rows[0], *slow]) + "\n")
    cases = json.loads(shop.cases.read_text())
    shop.cases.write_text(json.dumps([*cases, case_of(BOTH, 9)]), encoding="utf-8")
    shop.commit()
    before = shop.log.read_text()
    code, said = shop.esoi("run", "--stale")
    assert code == 0 and shop.log.read_text() == before
    assert "2 results not re-run. To run them: `esoi run --stale --all`, which takes about 90 seconds, and no money" in said


def test_uncommitted_code_is_run_and_not_recorded(shop):      # noqa: F811
    measured(shop, SITUATIONS["level"])
    shop.code.write_text(shop.code.read_text().replace('return f"Hello, {name}!"', 'return "Hello, " + name + "!"'), encoding="utf-8")
    before = shop.log.read_text()
    code, said = shop.esoi("run", "--stale")
    assert code == 0 and "greet_a_person/plain: run, not recorded (its code has changes that are not committed): 5/5" in said and shop.log.read_text() == before


def test_the_exit_code_says_what_the_words_say(shop):      # noqa: F811
    """1: looked, and something is wrong; 2: could not begin. The words of each stand beside its code, as docs/reference/exit-codes.md has them."""
    measured(shop, SITUATIONS["level"])
    for command, code, words in ((["run", "greet_a_person", "--impl", "greet"], 0, "5/5 passed"), (["run", "nowhere", "--impl", "greet"], 2, "no component nowhere here"), (["run", "--stale", "--al"], 2, "--al"), (["run", "greet_a_person", "--impl", "nobody"], 2, "nobody"),
                                 (["select", "nothing-like-it"], 2, "nothing-like-it"), (["select", "--promote", "nothing-like-it"], 2, "nothing-like-it"), (["cascade", "nothing-like-it"], 2, "nothing-like-it"), (["spec", "show", "nothing-like-it"], 2, "nothing-like-it"),
                                 (["specs", "show", "nothing-like-it"], 2, "nothing-like-it"), (["consider"], 2, "--solution ID"), (["consider", "nothing-like-it"], 0, '"prompts": []'), (["sheet-sync", "check"], 2, "needs a sheet id"),
                                 (["leaderboad"], 2, "leaderboad"), (["run", "--stale", "--plan"], 0, ""), (["check"], 0, "Structure check: ok"), (["hygiene"], 0, "clean")):
        found, said = shop.esoi(*command)
        assert found == code and words in said, (command, found, said)
    shop.code.write_text(shop.code.read_text().replace("    words = [", "    raise ValueError('no words')\n    words = ["), encoding="utf-8")
    code, said = shop.esoi("run", "greet_a_person", "--impl", "greet", "--keep-going")
    assert code == 1 and "no words" in said      # every case raised, so nothing was measured
