"""``esoi compare``: two functions of a person's own on their own table of examples, without a project and without a trace; and what ``--keep`` writes, which runs again when an example is added."""
import datetime
import os
import random
import re
import shlex
import subprocess
import sys
from pathlib import Path

import pytest

CODE = '''"""Two ways to read a size."""


def by_word(text):
    if text == "broken":
        raise ValueError("can't read it")
    return {"small": "S", "medium": "M", "large": "L", "tiny": "S"}.get(text)


def by_letter(text):
    return text[:1].upper() if text[:1] in "sml" else ""


def by_two(text, unit):
    return text[:1].upper() + unit
'''
EXAMPLES = "text,size\nsmall,S\nmedium,M\nlarge,L\ntiny,S\nmiddling,M\nnone,\nsofa,\n"


class Folder:
    def __init__(self, root):
        self.root = root
        (root / "sizes.py").write_text(CODE, encoding="utf-8")
        (root / "examples.csv").write_text(EXAMPLES, encoding="utf-8")

    def esoi(self, *args):
        env = {k: v for k, v in os.environ.items() if k not in ("ESOI_ROOT", "PYTHONDONTWRITEBYTECODE")}
        done = subprocess.run([sys.executable, "-m", "esoi", *args], cwd=self.root, capture_output=True, text=True, env=env)
        assert "Traceback" not in done.stderr, done.stderr
        return done.returncode, done.stdout + done.stderr

    def compare(self, *more, functions=("sizes.py:by_word", "sizes.py:by_letter")):
        return self.esoi("compare", *functions, "--cases", "examples.csv", "--expected", "size", *more)

    def commit(self):
        for args in (["init", "-q"], ["add", "."], ["-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-qm", "work"]):
            subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)


@pytest.fixture
def folder(tmp_path):
    return Folder(tmp_path)


def test_it_counts_right_wrong_and_empty_shows_every_difference_and_leaves_no_trace(folder):
    code, said = folder.compare()
    assert code == 0, said
    lines = [line.split() for line in said.splitlines()]
    assert ["right", "wrong", "empty"] in lines and ["by_word", "6", "0", "1"] in lines and ["by_letter", "5", "1", "1"] in lines, said
    assert "In 2 the size is empty: there, an empty answer is the right one" in said
    assert "They answer 3 of 7 differently" in said and all(word in said for word in ("tiny", "middling", "sofa")) and "medium " not in said.split("differently:")[1]
    assert "by_word does better on 2, by_letter on 1. by_word is ahead, but not by enough to expect the same on other cases" in said and "beat" not in said
    assert "--keep NAME" in said.splitlines()[-1]
    assert sorted(p.name for p in folder.root.rglob("*")) == ["examples.csv", "sizes.py"]      # not even bytecode


def test_a_clear_difference_is_said_as_sure(folder):
    (folder.root / "sizes.py").write_text("def by_word(text): return 'S'\ndef by_letter(text): return 'M'\n", encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,size\n" + "".join(f"tiny{n},S\n" for n in range(8)), encoding="utf-8")
    code, said = folder.compare()
    assert code == 0 and "fewer than 1 of 100 such files would show at least this difference. So by_word is better on examples like these" in said and "not by enough" not in said and "by_letter never gives an expected answer" in said, said
    (folder.root / "examples.csv").write_text("text,size\n" + "tiny,S\n" * 8, encoding="utf-8")      # one example, eight times: no more sure than one
    code, said = folder.compare()
    assert code == 0 and "8 examples in examples.csv\n7 lines there repeat an earlier one (tiny (2), tiny (3), tiny (4) and others). Every line is counted." in said and "Who is ahead depends on" in said and "So by_word" not in said, said


def test_numbers_that_are_near_are_shown_and_a_few_exact_hits_dont_make_a_way_the_better_one(folder):
    (folder.root / "sizes.py").write_text("def by_word(text): return 110 * int(text) + 1\ndef by_letter(text): return 100 * int(text)\n", encoding="utf-8")
    write = lambda grams: (folder.root / "examples.csv").write_text("text,size\n" + "".join(f"{n},{grams(n)}\n" for n in range(1, 21)), encoding="utf-8")      # noqa: E731
    write(lambda n: 110 * n)
    code, said = folder.compare()
    assert code == 0 and "size holds numbers" in said and "by_word 1, by_letter 105" in said and "written as" not in said, said
    write(lambda n: 100 * n if n <= 8 else 110 * n)
    code, said = folder.compare()
    assert code == 0 and "by_letter gives the exact number more often" in said and "by_word comes nearer on average" in said and "is better on examples like these" not in said, said
    write(lambda n: n % 2)      # a yes and a no written as numbers are no amount
    assert "holds numbers" not in folder.compare()[1]


PAID = """import sys
def ask(name, answer):
    with open("calls.log", "a") as log:
        log.write(name + "\\n")
    sys.audit("socket.connect", None, ("203.0.113.7", 443))      # as a client of a paid model does
    return answer
def by_word(text): return ask("by_word", {"small": "S", "tiny": "S", "medium": "M"}.get(text))
def by_letter(text): return ask("by_letter", text[:1].upper())
"""


def test_functions_that_cost_money_are_asked_once_and_kept_apart_from_the_free_ones(folder):
    (folder.root / "sizes.py").write_text(PAID, encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,size\nsmall,S\nmedium,M\nlarge,L\n", encoding="utf-8")
    calls = lambda: len((folder.root / "calls.log").read_text().split())      # noqa: E731
    code, said = folder.compare()
    assert code == 0 and calls() == 6 and "by_word and by_letter used the network" in said and "COLUMN" in said and "once more for each example" in said, said
    code, said = folder.compare("--keep", "size from text")
    assert code == 0 and calls() == 12, said      # once for what is shown and kept, and not twice
    assert "may cost money" in said and "--stale --include size_from_text/by-word" in said and 'paid_arms = ["size_from_text/by-word", "size_from_text/by-letter"]' in (folder.root / "esoi.toml").read_text()
    assert folder.esoi("run", "--stale")[0] == 0 and calls() == 12
    with open(folder.root / "examples.csv", "a", encoding="utf-8") as file:
        file.write("tiny,S\n")
    folder.esoi("run", "--stale")
    assert calls() == 12
    said = folder.esoi("run", "--stale", "--include", "size_from_text/by-word", "--include", "size_from_text/by-letter")[1]
    assert calls() == 14, said      # the new example for both, and nothing else


def test_a_budget_holds_for_a_function_that_counts_nothing_itself(folder):
    (folder.root / "sizes.py").write_text(PAID, encoding="utf-8")
    assert folder.compare("--keep", "size from text")[0] == 0
    calls = lambda: len((folder.root / "calls.log").read_text().split())      # noqa: E731
    before = calls()
    code, said = folder.esoi("run", "size_from_text", "--impl", "by-word", "--fresh", "--keep-going", "to see all", "--force", "run-past-unsolved-failures: to see the budget", "--max-calls", "2")
    assert calls() - before == 2 and code != 0 and "budget 2" in said and "counts as one" in said, said
    code, said = folder.esoi("run", "size_from_text", "--impl", "by-word", "--fresh", "--keep-going", "to see all", "--force", "run-past-unsolved-failures: to see what is said")
    assert calls() - before == 9 and "7 model calls" in said and "cost unknown" in said and "cost $0" not in said, said


def test_answers_that_are_there_already_are_compared_without_a_call(folder):
    (folder.root / "examples.csv").write_text("text,size,first,second\nsmall,S,S,S\nmedium,M,M,m\nlarge,L,L,\n", encoding="utf-8")
    code, said = folder.compare(functions=("first", "second"))
    lines = [line.split() for line in said.splitlines()]
    assert code == 0 and ["first", "3", "0", "0"] in lines and ["second", "1", "1", "1"] in lines and "only written otherwise" in said and "nothing was called" in said, said
    assert sorted(p.name for p in folder.root.iterdir()) == ["examples.csv", "sizes.py"]
    code, said = folder.compare("--keep", "sizes", functions=("first", "second"))
    assert code == 2 and "need no keeping" in said and not (folder.root / "esoi").exists()
    code, said = folder.compare(functions=("sizes.py:by_word", "second"))      # one way that is called beside answers that are there
    assert code == 0 and ["by_word", "3", "0", "0"] in [line.split() for line in said.splitlines()], said
    assert folder.compare(functions=("first", "third"))[0] == 2 and folder.compare(functions=("first", "first"))[0] == 2


def test_the_recipe_for_games_between_two_versions_works_as_the_guide_has_it(folder):
    guide = (Path(__file__).parents[3] / "docs/how-to/apply-with-tools.md").read_text(encoding="utf-8").split("## When two versions play each other")[1]
    games = [("material", "position", "1-0"), ("position", "material", "1-0"), ("position", "material", "0-1"), ("material", "position", "1/2-1/2")]
    (folder.root / "games.csv").write_text("game,white,black,result\n" + "".join(f"{n},{','.join(game)}\n" for n, game in enumerate(games, 1)), encoding="utf-8")
    (folder.root / "turn.py").write_text(re.search(r"```python\n(.*?)```", guide, re.S).group(1), encoding="utf-8")
    subprocess.run([sys.executable, "turn.py"], cwd=folder.root, check=True)
    words = re.search(r"```bash\nesoi (.*?) +#", guide).group(1).split()
    code, said = folder.esoi(*words)
    assert code == 0 and ["material", "2", "1", "1", "0.625"] in [line.split() for line in said.splitlines()] and "material does better on 2, position on 1" in said, said


def test_a_table_without_what_the_function_takes_is_told_so_and_no_command_that_fails_is_given(folder):
    (folder.root / "games.csv").write_text("game,white,black,result\n1,a,b,1-0\n", encoding="utf-8")
    code, said = folder.esoi("compare", "sizes.py:by_word", "--cases", "games.csv", "--expected", "result")
    assert code == 2 and "by_word() takes text" in said and "--input COLUMN." in said and "When two versions play each other" in said and "game,white,black" not in said, said


def test_half_points_are_not_silently_counted_as_wrong(folder):
    (folder.root / "examples.csv").write_text("id,first,second,wanted\n1,1,0,1\n2,0.5,0.5,1\n3,0,1,1\n4,1,0,1\n", encoding="utf-8")
    words = ("compare", "first", "second", "--cases", "examples.csv", "--expected", "wanted")
    said = folder.esoi(*words)[1]
    assert "first gives 1 answer between 0 and 1, such as 0.5, counted here as wrong" in said and "add --empty 0.5" in said, said


@pytest.mark.parametrize("cases, differ", [(36, 2), (36, 6), (60, 36), (400, 4), (12, 3), (900, 500)])
def test_what_so_many_examples_are_said_to_show_they_show_eight_times_in_ten(cases, differ):
    """Checked with the very test that names a winner, on tables drawn with such a lead. With few differences the normal approximation once said 12 in 100 where it took 24."""
    from esoi.optimization.leaderboard import stats
    from esoi.optimization.measurement_harness.labelled_answer_check import compare_functions
    from esoi.optimization.measurement_harness.labelled_answer_check.labelled_cases import RIGHT, WRONG
    draw, labels = random.Random(1), type("Labels", (), {"worth": staticmethod(lambda outcome: float(outcome == RIGHT)), "together": ""})
    pairs = [(RIGHT, WRONG) if at % 2 else (WRONG, RIGHT) for at in range(differ)] + [(RIGHT, RIGHT)] * (cases - differ)
    said = compare_functions.can_show(*(compare_functions.Way(name, name, [], [pair[at] for pair in pairs], [], worths=tuple(labels.worth(pair[at]) for pair in pairs)) for at, name in enumerate(("one", "two"))), labels)

    def named(many, lead):
        apart = max(differ / cases, lead)
        weights = ((apart + lead) / 2, (apart - lead) / 2, 1 - apart)
        return sum(stats.sign_flip(tuple(draw.choices((1, -1, 0), weights, k=many)))[0] < stats.spending_alpha(stats.ALPHA, 1) for _ in range(500)) / 500
    least = re.search(r"only a lead of (\d+) in 100", said)
    assert least is None or named(cases, int(least[1]) / 100) > 0.74, said      # and one in 100 less is not shown as often
    assert least is None or int(least[1]) == 1 or named(cases, (int(least[1]) - 1) / 100) < 0.86, said
    if needed := re.search(r"it takes about ([\d,]+)", said):
        assert 0.74 < named(int(needed[1].replace(",", "")), 0.1) < 0.9, said
        assert ("differ more often than here" in said) == (differ / cases < 0.1), said


SEARCH = """def ordered(text): return ["Ridge Path", "Lake Loop", "Old Mill"] if text != "nothing" else []
def turned(text): return ("Old Mill", "Lake Loop", "Ridge Path")
"""


def test_a_search_is_right_when_the_right_one_is_among_the_first(folder):
    (folder.root / "sizes.py").write_text(SEARCH, encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,meant\nridge,Ridge Path\nlake,Lake Loop\nmill,Old Mill\nnothing,Old Mill\n", encoding="utf-8")
    ask = lambda *more: folder.esoi("compare", "sizes.py:ordered", "sizes.py:turned", "--cases", "examples.csv", "--expected", "meant", *more)      # noqa: E731
    assert "ordered and turned give back a list" in ask()[1] and "--among-first 3" in ask()[1]
    code, said = ask("--among-first", "2")
    lines = [line.split() for line in said.splitlines()]
    assert code == 0 and ["ordered", "2", "1", "1"] in lines and ["turned", "3", "1", "0"] in lines and "is among the first 2 of a list" in said, said
    assert ask("--among-first", "1", "--keep", "find a trail")[0] == 0
    assert "among_first=1" in (folder.root / "evaluation/components/find_a_trail/score.py").read_text(encoding="utf-8")
    results = (folder.root / "evaluation/components/results.csv").read_text(encoding="utf-8")
    assert "ordered,4,1," in results and "turned,4,2," in results, results
    assert ask("--among-first", "-1")[0] == 2
    assert "among the first: --among-first 3" in ask("--input", "meant")[1]


RULES = """def first(text): return text != "missed"
def second(text): return True
"""
ROWS = "text,bad\nhigh,True\nmissed,True\nfine,False\ngood,False\n"


@pytest.fixture
def rules(folder):
    (folder.root / "sizes.py").write_text(RULES, encoding="utf-8")
    (folder.root / "examples.csv").write_text(ROWS, encoding="utf-8")
    folder.ask = lambda *more: folder.esoi("compare", "sizes.py:first", "sizes.py:second", "--cases", "examples.csv", "--expected", "bad", *more)
    return folder


def test_a_right_answer_that_may_never_be_missed_comes_before_the_count(rules):
    said = rules.ask()[1]
    assert "Both kinds count the same here" in said and "--never-miss" in said, said
    code, said = rules.ask("--never-miss", "True", "--keep", "bad value")
    assert code == 0 and "first may not be adopted, whatever its result: it is not right at missed" in said and "Only second gets every example right that has to be" in said, said
    with open(rules.root / "examples.csv", "a", encoding="utf-8") as file:      # a new one needs no mark of its own
        file.write("also missed,True\n")
    rules.commit()
    code, said = rules.esoi("run", "--stale")
    assert code == 1 and "GATE FAILED: missed, by bad_value/first" in said, said
    rules.esoi("check", "--write-docs")
    assert "`first`: not right where bad is False: 2; not right where bad is True: 1." in (rules.root / "esoi/README.md").read_text(encoding="utf-8")
    assert rules.ask("--never-miss", "Maybe")[0] == 2


def test_a_decision_for_a_way_that_misses_what_must_be_right_says_so_and_check_does_too(rules):
    rules.ask("--never-miss", "True", "--keep", "bad value")
    with open(rules.root / "examples.csv", "a", encoding="utf-8") as file:
        file.write("odd,True\n")
    (rules.root / "sizes.py").write_text('def first(text): return text not in ("missed", "odd")\ndef second(text): return text != "odd"\n', encoding="utf-8")
    rules.commit()
    rules.esoi("run", "--stale", "--all")
    rules.commit()
    code, said = rules.esoi("check")      # neither is good enough, which is the worst case and not a quiet one
    assert code == 1 and "S10 bad-value: first is in use and failed gate cases missed, odd, and nothing else measured here may replace it" in said, said
    code, said = rules.esoi("override", "bad-value", "--implementation", "second", "--why", "misses fewer", "--by", "Ada", "--apply")
    assert code == 0 and "Beware: second failed gate case odd" in said, said
    assert "although it failed gate case odd" in (rules.root / "esoi/solutions.csv").read_text(encoding="utf-8")
    assert rules.esoi("check")[0] == 0 and "Ada chose it knowing that: misses fewer" in rules.esoi("check", "--findings")[1]
    (rules.root / "sizes.py").write_text('def first(text): return text != "missed"\ndef second(text): return text + "" != "odd"\n', encoding="utf-8")
    said = rules.esoi("override", "bad-value", "--implementation", "first", "--why", "simpler", "--by", "Ada", "--apply")[1]
    assert "nobody can show later what was chosen: commit them too" in said, said
    said = rules.esoi("why", "bad-value")[1]
    assert "Before that: Second, because: misses fewer" in said and "decided on these results: " in said and "[decided" not in said, said


def test_a_result_says_when_its_commit_does_not_hold_its_cases(rules):
    rules.ask("--keep", "bad value")
    rules.commit()
    with open(rules.root / "examples.csv", "a", encoding="utf-8") as file:
        file.write("new,True\n")
    said = rules.esoi("run", "--stale", "--all")[1]
    assert "the cases have changes that are not in commit" in said and "examples.csv" in said, said
    assert "the cases have changes that are not in commit" in (rules.root / "evaluation/components/results.csv").read_text(encoding="utf-8").splitlines()[-1]
    rules.commit()
    with open(rules.root / "examples.csv", "a", encoding="utf-8") as file:
        file.write("newer,True\n")
    rules.commit()
    assert "not in commit" not in rules.esoi("run", "--stale", "--all")[1]


def test_a_mark_on_a_case_does_not_change_the_case(rules):
    from esoi.optimization.promote_the_winner import changed_cases
    from esoi.structure.intent_registry import config as config_module
    rules.ask("--keep", "bad value")
    lines = ROWS.splitlines()
    (rules.root / "examples.csv").write_text("\n".join([lines[0] + ",gate", *(line + (",yes" if "True" in line else ",") for line in lines[1:])]) + "\n", encoding="utf-8")
    rules.commit()
    rules.esoi("run", "--stale", "--all")
    said = rules.esoi("select", "--promote", "--dry-run")[1]
    assert "changed high" not in said and "taken out or changed" not in said, said


def test_the_guide_to_scores_works_as_it_stands_and_notices_a_new_line(folder):
    guide = (Path(__file__).parents[3] / "docs/how-to/apply-with-tools.md").read_text(encoding="utf-8").split("## When a case is more than right or wrong")[1].split("\n## ")[0]
    code = lambda kind: re.findall(rf"```{kind}\n(.*?)```", guide, re.S)      # noqa: E731
    (folder.root / "forecast.py").write_text("def last_week(depth): return float(depth) + 1\ndef four_weeks(depth): return float(depth) + 6\n", encoding="utf-8")
    (folder.root / "depths.csv").write_text("depth,came\n" + "".join(f"{n},{n}\n" for n in range(3, 11)), encoding="utf-8")
    assert folder.esoi(*shlex.split(code("bash")[0].strip())[1:])[0] == 0
    with open(folder.root / "evaluation/components/forecast_the_depth/score.py", "a", encoding="utf-8") as file:
        file.write("\n\n" + code("python")[0])
    with open(folder.root / "esoi.toml", "a", encoding="utf-8") as file:
        file.write("\n" + code("toml")[0])
    folder.commit()
    first, second = ([*shlex.split(line)[1:]] for line in code("bash")[1].strip().splitlines())
    folder.esoi(*first)
    board = folder.esoi(*second)[1]
    assert "score 0.9 (8/8 passed)" in board and "score 0.4 (0/8 passed)" in board and "sets no limit" not in board and "average error in mm=6.0" in board, board
    with open(folder.root / "depths.csv", "a", encoding="utf-8") as file:
        file.write("20,20\n")
    assert "recorded on other cases" in folder.esoi("run", "--stale", "--plan")[1]


def test_an_example_left_beside_cases_from_elsewhere_hides_no_change_of_them(folder):
    assert folder.compare("--keep", "size from text")[0] == 0
    place = folder.root / "evaluation/components/size_from_text"
    (place / "score.py").write_text((place / "score.py").read_text(encoding="utf-8").replace("CASES = ", "TABLE = ").replace("__file__, CASES", "__file__, TABLE").replace("load_cases, score_case", "read, score_case")
                                    + "\n\ndef load_cases():\n    return read()\n", encoding="utf-8")
    (place / "cases.json").write_text("[]", encoding="utf-8")
    folder.commit()
    folder.esoi("run", "--stale", "--all")
    with open(folder.root / "examples.csv", "a", encoding="utf-8") as file:
        file.write("petite,S\n")
    assert "recorded on other cases" in folder.esoi("run", "--stale", "--plan")[1]


def test_code_beside_the_project_that_changes_makes_its_results_old(folder):
    (folder.root / "examples.csv").write_text("text,size\nsmall,S\nlarge,L\n", encoding="utf-8")
    assert folder.compare("--keep", "size from text")[0] == 0
    beside = folder.root.parent / f"{folder.root.name}-beside"
    beside.mkdir()
    (beside / "their_rules.py").write_text("def rule(text): return text[:1].upper()\n", encoding="utf-8")
    (folder.root / "sizes.py").write_text("from their_rules import rule\ndef by_word(text): return rule(text)\ndef by_letter(text): return rule(text)\n", encoding="utf-8")
    settings = folder.root / "esoi.toml"
    settings.write_text(f'python_path = ["../{beside.name}"]\n' + settings.read_text(encoding="utf-8"), encoding="utf-8")
    folder.commit()
    folder.esoi("run", "--stale", "--all")
    assert folder.esoi("run", "--stale", "--plan")[1].count("current") == 2
    (beside / "their_rules.py").write_text("def rule(text): return 'S'\n", encoding="utf-8")
    said = folder.esoi("run", "--stale", "--plan")[1]
    assert said.count("stale") >= 2 and "their_rules.py" in said, said


def test_cases_that_belong_together_count_as_one_for_how_sure_it_is(folder):
    """Ten hours of one day that all favour one way are one day, and say nothing yet; ten days do."""
    (folder.root / "sizes.py").write_text("def first(text): return 'no'\ndef second(text): return 'yes'\n", encoding="utf-8")
    ask = lambda *more: folder.esoi("compare", "sizes.py:first", "sizes.py:second", "--cases", "examples.csv", "--expected", "good", *more)      # noqa: E731
    write = lambda day: (folder.root / "examples.csv").write_text("text,day,good\n" + "".join(f"{n},{day(n)},yes\n" for n in range(10)), encoding="utf-8")      # noqa: E731
    write(lambda n: "Monday")
    assert "So second is better" in ask("--input", "text")[1]
    said = ask("--together", "day")[1]
    assert "1 group." in said and "about 100 of 100 such files" in said and "not by enough" in said and "reliably show" not in said, said
    write(lambda n: f"day {n}")
    assert "So second is better" in ask("--together", "day", "--keep", "good or not")[1]
    write(lambda n: "Monday" if n < 9 else "")      # the last stands for itself
    folder.commit()
    folder.esoi("run", "--stale", "--all")
    board = folder.esoi("leaderboard")[1]
    assert "p=0.5, 2 of 2 groups of cases that belong together (10 cases, 1 of them in no group and counted as one each) disagree" in board, board
    assert ask("--together", "week")[0] == 2


def test_a_lead_that_comes_from_one_text_sent_three_times_is_no_lead(folder):
    """Three customers sent one text, which one way gets right, and the other way is right on one other text: one text each, so neither is ahead, wherever it is said."""
    (folder.root / "kinds.py").write_text("def one(message): return 'w' if 'can' in message else 'y'\ndef two(message): return 'x' if 'can' in message else 'q' if message == 'lid' else 'y'\n", encoding="utf-8")
    rows = ["t1,the can broke,x", "t1,the can broke. Hello,x", "t1,the can broke. Bye,x", "t2,lid,y", *(f"s{n // 2},word {n},y" for n in range(16)), ",last,y"]
    (folder.root / "examples.csv").write_text("text,message,kind\n" + "\n".join(rows) + "\n", encoding="utf-8")
    ask = lambda *more: folder.esoi("compare", "kinds.py:one", "kinds.py:two", "--cases", "examples.csv", "--expected", "kind", *more)[1]      # noqa: E731
    assert 'with --together "text" they count as one' in ask() and "two is ahead" in ask()
    said = ask("--together", "text", "--keep", "kind of message")
    assert "when each text counts once, they are level: one does better on 1, two on 1. So these examples don't say which is better." in said, said
    assert "two is ahead" not in said and "Several lines have the same" not in said, said
    board = folder.esoi("leaderboard")[1]
    assert "TIE: two is ahead when every case counts, and when those that belong together count once, neither is ahead, so one stays" in board and "1 to 1" in board, board
    assert "1 of them in no group and counted as one each" in board, board
    assert "How sure: not at all yet. `two` is ahead of `one` when every case counts, and isn't when" in (folder.root / "esoi" / "README.md").read_text(encoding="utf-8")


def test_the_way_in_use_of_a_kept_comparison_is_called_by_its_name(folder):
    """``esoi.resolve`` gives the function in use, and follows when another is adopted; ``esoi.run``, which reaches ESOI's own solutions, says so."""
    (folder.root / "signs.py").write_text("def first(text): return 'no'\ndef second(text): return 'yes'\n", encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,good\n" + "".join(f"{n},no\n" for n in range(3)), encoding="utf-8")
    said = folder.esoi("compare", "signs.py:first", "signs.py:second", "--cases", "examples.csv", "--expected", "good", "--keep", "good or not")[1]
    assert 'good_or_not = resolve("good-or-not")' in said, said
    (folder.root / "use.py").write_text("import esoi\nprint(esoi.resolve('good-or-not')('a'), esoi.resolve('good-or-not', using='second')('a'))\n"
                                        "try:\n    esoi.run('good-or-not', 'a')\nexcept Exception as error:\n    print(error)\n", encoding="utf-8")
    call = lambda **more: subprocess.run([sys.executable, "use.py"], cwd=folder.root, capture_output=True, text=True, env={**os.environ, **more})      # noqa: E731
    assert call().stdout.startswith("no yes\n") and "esoi.resolve('good-or-not')(...)" in call().stdout, call()
    assert call(ESOI_SELECT_GOOD_OR_NOT="second").stdout.startswith("yes yes\n"), call(ESOI_SELECT_GOOD_OR_NOT="second")


def test_an_average_of_how_far_off_says_which_lines_it_leaves_out(folder):
    """A way that answers only the easy receipts is not called nearer without a word on those it left empty."""
    (folder.root / "paid.py").write_text("def every(text): return float(text) + (30 if int(text) % 5 == 0 else 0)\ndef some(text): return None if int(text) % 3 == 0 else float(text) + int(text) % 2\n", encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,amount\n" + "".join(f"{n},{n}\n" for n in range(1, 31)), encoding="utf-8")
    ask = lambda *more: folder.esoi("compare", "paid.py:every", "paid.py:some", "--cases", "examples.csv", "--expected", "amount", *more)[1]      # noqa: E731
    said = ask()
    assert "only over the lines where all of them give a number: some gives no number on 10 of 30." in said, said
    assert "Where both give a number, some comes nearer on average" in said and "so that average alone doesn't make it better" in said and "depends on whether near counts" not in said, said
    assert "--empty 0.667 where it costs three times as much" in said and "counts as a wrong one here" not in ask("--empty", "0.5")
    assert "use --empty" in str(folder.esoi("compare", "paid.py:every", "paid.py:some", "--cases", "examples.csv", "--expected", "amount", "--worse", "wrong=empty:3"))


PARTS = """import re
from typing import NamedTuple
def by_pattern(typed):
    found = re.match(r"(.+) (\\d+\\w?)$", typed)
    return {"street": found[1], "number": found[2]} if found else None
class Split(NamedTuple):
    street: str
    number: str
def by_words(typed):
    words = typed.split()
    number = next(word for word in words if word[0].isdigit())
    return Split(" ".join(word for word in words if word != number), number.rstrip("c"))
def as_pair(typed):
    return tuple(by_words(typed))
"""


def test_an_answer_of_several_columns_is_compared_part_by_part(folder):
    (folder.root / "sizes.py").write_text(PARTS, encoding="utf-8")
    (folder.root / "examples.csv").write_text("typed,street,number\n" + "".join(f"{n}a Mill Lane,Mill Lane,{n}a\n" for n in range(9)) + "Mill Lane 4c,Mill Lane,4c\n", encoding="utf-8")
    ask = lambda first, *more, expected="street,number": folder.esoi("compare", first, "sizes.py:by_words", "--cases", "examples.csv", "--expected", expected, *more)      # noqa: E731
    code, said = ask("sizes.py:by_pattern")
    lines = [line.split() for line in said.splitlines()]
    assert code == 0 and ["by_pattern", "1", "0", "9"] in lines and ["by_words", "9", "1", "0"] in lines and ["right", "in", "street", "number"] in lines and ["by_words", "10", "9"] in lines and "Mill Lane | 4c" in said, said
    assert "give the same answer to every one" in ask("sizes.py:as_pair")[1]
    assert ask("sizes.py:by_pattern", expected="street,house")[0] == 2
    code, said = ask("sizes.py:by_pattern", "--keep", "split an address")
    assert code == 0 and "with by_words as the one in use, because it is better" in said and "if that is by_pattern, change it there" in said, said
    assert "number wrong" in (folder.root / "evaluation/components/runs.csv").read_text(encoding="utf-8")
    folder.commit()
    (folder.root / "sizes.py").write_text(PARTS.replace('rstrip("c")', 'rstrip("abc")'), encoding="utf-8")
    folder.commit()
    code, said = folder.esoi("run", "--stale", "--all")
    assert code == 1 and "DROPPED: split_an_address/by-words" in said and "from 9/10 to 0/10" in said, said


def test_who_is_kept_as_the_one_in_use_when_none_is_shown_better(folder):
    assert "with by_word as the one in use, because it was named first" in folder.compare("--keep", "size from text")[1]


SOUNDS = """def loud(level): return {"1": "speech", "2": "speech", "3": "music"}[level]
def calm(level): return {"1": "music", "2": "speech", "3": "music"}[level]
"""


def sounds(folder):
    (folder.root / "sounds.py").write_text(SOUNDS, encoding="utf-8")
    kinds = ["silence", "speech", "music"]
    (folder.root / "examples.csv").write_text("id,level,holds\n" + "".join(f"r{n},{n % 3 + 1},{kinds[n % 3]}\n" for n in range(24)), encoding="utf-8")
    return lambda *more: folder.esoi("compare", "sounds.py:loud", "sounds.py:calm", "--cases", "examples.csv", "--expected", "holds", "--input", "level", *more)


def test_what_was_taken_for_what_is_shown_and_can_count_more(folder):
    ask = sounds(folder)
    code, said = ask()
    lines = [" ".join(line.split()) for line in said.splitlines()]
    assert code == 0 and any(line.endswith("silence taken for speech 8 0") for line in lines) and "silence taken for music 0 8" in lines and "--never-miss" not in said and '--worse "silence=' in said, said
    code, said = ask("--worse", "silence=speech:10", "--keep", "what it holds")
    assert code == 0 and "silence taken for speech 0, any other mistake 0.9 and an error 0" in said and "So calm is better" in said and "with calm as the one in use" in said, said
    board = folder.esoi("leaderboard")[1]
    assert "score 0.9667 (16/24 passed)" in board or "score 0.967 (16/24 passed)" in board, board
    for wrong in ("silence=speech", "silence:10", "silence=speech:much", "silense=speech:10", "silence=speach:10"):
        assert ask("--worse", wrong)[0] == 2, wrong


def test_a_way_added_to_a_kept_comparison_is_named_measured_adopted_and_passes_the_check(folder):
    ask = sounds(folder)
    assert ask("--keep", "what it holds")[0] == 0
    with open(folder.root / "sounds.py", "a", encoding="utf-8") as file:
        file.write("def both(level): return {'1': 'silence', '2': 'speech', '3': 'music'}[level]\n")
    score = folder.root / "evaluation/components/what_it_holds/score.py"
    score.write_text(score.read_text(encoding="utf-8") + 'register("what-it-holds", "both", "sounds.py:both")\n', encoding="utf-8")
    folder.commit()
    assert "Not measured yet, so not compared: both" in folder.esoi("leaderboard")[1]
    assert "S30 what-it-holds:both" in folder.esoi("check", "--findings")[1]
    code, said = folder.esoi("run", "--stale")
    assert code == 0 and "what-it-holds: both is new in" in said and "what_it_holds/both: run and recorded" in said and "test it on some that you hadn't looked at" in said, said
    folder.commit()
    assert folder.esoi("select", "--promote", "what-it-holds")[0] == 0
    code, said = folder.esoi("check")
    assert code == 0, said
    assert "what-it-holds:both" in (folder.root / "esoi/implementations.csv").read_text(encoding="utf-8")


def test_a_new_way_that_reaches_another_machine_is_not_asked_unless_it_is_named(folder):
    ask = sounds(folder)
    assert ask("--keep", "what it holds")[0] == 0
    (folder.root / "paid.py").write_text("import socket\ndef asks(level):\n    with open('calls.log', 'a') as log:\n        log.write('x')\n    socket.create_connection(('203.0.113.7', 443), timeout=0.2)\n    return 'music'\n", encoding="utf-8")
    score = folder.root / "evaluation/components/what_it_holds/score.py"
    score.write_text(score.read_text(encoding="utf-8") + 'register("what-it-holds", "asks", "paid.py:asks")\n', encoding="utf-8")
    folder.commit()
    said = folder.esoi("run", "--stale")[1]
    assert "what_it_holds/asks: run and recorded" not in said and "--include what_it_holds/asks" in said, said


def test_a_mistake_that_costs_more_and_a_right_answer_nobody_knows(folder):
    (folder.root / "sizes.py").write_text("def early(days): return 'yes' if int(days) > 3 else 'no'\ndef late(days): return 'yes' if int(days) > 8 else 'no'\n", encoding="utf-8")
    (folder.root / "examples.csv").write_text("days,broke\n" + "".join(f"{n},{'yes' if n > 6 else 'no'}\n" for n in range(1, 12)) + "40,\n", encoding="utf-8")
    ask = lambda *more: folder.esoi("compare", "sizes.py:early", "sizes.py:late", "--cases", "examples.csv", "--expected", "broke", *more)      # noqa: E731
    said = ask()[1]
    assert '--worse "yes=no:4"' in said and "--never-miss" in said and "add --skip-empty" in said and "after looking at these examples" in said, said
    code, said = ask("--worse", "yes=no:4", "--skip-empty", "--keep", "bring it in")
    assert code == 0 and "Both kinds count the same" not in said and "11 examples" in said and "Counted in usual mistakes: early 3, late 8." in said, said
    folder.commit()
    folder.esoi("run", "--stale", "--all")
    assert "(8/11 passed)" in folder.esoi("leaderboard")[1]


def test_a_name_python_already_uses_is_refused_before_anything_is_written(folder):
    for name in ("sizes", "json"):
        code, said = folder.compare("--keep", name)
        assert code == 2 and f"--keep \"{name} compared\"" in said, said
    assert sorted(p.name for p in folder.root.rglob("*")) == ["examples.csv", "sizes.py"]


def test_kept_an_example_that_must_be_right_fails_the_run(folder):
    (folder.root / "examples.csv").write_text("text,size,gate\ntiny,S,\nmiddling,M,yes\nlarge,L,\n", encoding="utf-8")
    code, said = folder.compare("--keep", "size from text")
    assert code == 0 and "Kept as size-from-text" in said, said
    code, said = folder.esoi("run", "--stale", "--all")
    assert code == 1 and "middling" in said and "GATE FAILED" in said, said
    code, said = folder.esoi("leaderboard", "--strict")
    assert code == 1 and "GATE FAILED: middling" in said, said


def test_what_an_empty_answer_is_worth_decides_and_is_shown(folder):
    (folder.root / "examples.csv").write_text("text,size\nsofa,X\nstool,X\nmiddling,M\n", encoding="utf-8")
    code, said = folder.compare("--empty", "0.6")
    assert code == 0 and "score" in said and "0.600" in said and "0.333" in said and "an empty one 0.6" in said and "by_word is ahead" in said
    assert folder.compare("--empty", "2")[0] == 2


def test_an_error_in_a_function_is_counted_as_one_and_is_shown(folder):
    (folder.root / "examples.csv").write_text("text,size\nbroken,B\nsmall,S\n", encoding="utf-8")
    code, said = folder.compare()
    assert code == 0 and "ValueError: can't read it" in said and ["by_word", "1", "0", "0", "1"] in [line.split() for line in said.splitlines()]


@pytest.mark.parametrize("functions, more, words", [
    (("sizes.py:by_word", "sizes.py:nothing"), (), "sizes.py has no function nothing"),
    (("nowhere.py:by_word",), (), "no file nowhere.py"),
    (("by_word",), (), "is neither FILE.py:FUNCTION"),
    (("sizes.py:by_word",), ("--expected", "colour"), "has no column 'colour'; it has text, size"),
    (("sizes.py:by_word",), ("--cases", "nowhere.csv"), "no file nowhere.csv"),
    (("sizes.py:by_two",), (), "each thing it takes needs a column of its own"),
])
def test_what_is_missing_is_named_and_the_command_ends_with_2(folder, functions, more, words):
    code, said = folder.compare(*more, functions=functions)
    assert code == 2 and words in said, said


def test_the_columns_can_be_named_and_a_line_with_too_many_cells_is_refused(folder):
    (folder.root / "examples.csv").write_text("name,measure,size\nsmall,cm,Scm\nlarge,in,Lin\n", encoding="utf-8")
    code, said = folder.compare("--input", "name,measure", functions=("sizes.py:by_two",))
    assert code == 0 and ["by_two", "2", "0", "0"] in [line.split() for line in said.splitlines()], said
    (folder.root / "examples.csv").write_text("text,size\nsmall, rather,S\n", encoding="utf-8")
    code, said = folder.compare()
    assert code == 2 and "examples.csv, line 2" in said and "more cells than the header" in said


@pytest.mark.parametrize("empty", [(), ("--empty", "0.5")])
def test_kept_it_is_measured_again_when_an_example_is_added(folder, empty):
    folder.commit()
    code, said = folder.compare(*empty, "--keep", "size from text")
    assert code == 0 and "Kept as size-from-text, with by_word as the one in use" in said, said
    new = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=folder.root, capture_output=True, text=True).stdout.split()
    named = said.partition("Written: ")[2].partition("; and .esoi_cache/")[0].split(", ")
    assert sorted(named) == sorted(f for f in new if "__pycache__" not in f), said      # every file that git sees is named
    scorer = folder.root / "evaluation" / "components" / "size_from_text" / "score.py"
    assert len(scorer.read_text().splitlines()) == 7
    folder.commit()
    assert not subprocess.run(["git", "ls-files", ".esoi_cache"], cwd=folder.root, capture_output=True, text=True).stdout
    code, said = folder.esoi("leaderboard")
    assert code == 0 and "by-word is ahead of by-letter, but not by enough to expect the same on other cases" in said and "your own code calls it, and ESOI measures it" in said, said
    assert ("score 0.9" in said) == bool(empty)      # the number that decides is the number shown
    with open(folder.root / "examples.csv", "a", encoding="utf-8") as examples:
        examples.write("" .join(f"{word},{word[0].upper()}\n" for word in ("shorty", "mid", "lengthy")))
    code, said = folder.esoi("run", "--stale")
    assert code == 0 and "size_from_text/by-word: run and recorded" in said and "Ran 2 results in" in said, said
    assert "8/10" in said and "6/10" in said and "6/7" in said
    code, said = folder.esoi("select", "--promote", "size-from-text")
    assert code == 0 and "Your own code calls the function: change it there to the one of by-letter" in said, said
    assert folder.esoi("check")[0] == 0
    code, said = folder.compare("--keep", "size from text")
    assert code == 2 and "is there already" in said


def counts(said):
    """What the table says of each way: its cells by its name."""
    return {cells[0]: cells[1:] for line in said.partition("wrong where ")[0].splitlines() if (cells := line.split()) and all(c.isdigit() for c in cells[1:]) and cells[1:]}


def put(folder, **files):
    for name, text in files.items():
        path = folder.root / name.replace("__", "/").replace("_dot_", ".")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")


SAYS = "import helper\n\n\ndef f(text):\n    from helper import SAID\n    return helper.SAID if SAID == helper.SAID else 'mixed'\n"


def test_two_files_of_one_name_are_two_functions_with_what_lies_beside_each(folder):
    put(folder, old__ways_dot_py=SAYS, old__helper_dot_py="SAID = 'S'\n", new__ways_dot_v2_dot_py=SAYS, new__ways_dot_py=SAYS, new__helper_dot_py="SAID = 'M'\n",
        std__select_dot_py="def f(text):\n    return 'L'\n", std__json_dot_py="def f(text):\n    return ''\n", examples_dot_csv="text,size\na,S\nb,M\nc,M\n")
    code, said = folder.compare(functions=("old/ways.py:f", "new/ways.py:f"))
    assert code == 0 and counts(said) == {"old/ways.py:f": ["1", "2", "0"], "new/ways.py:f": ["2", "1", "0"]}, said
    assert "old/ways.py:f does better on 1, new/ways.py:f on 2" in said
    code, said = folder.compare(functions=("old/ways.py:f", "new/ways.v2.py:f", "std/json.py:f", "std/select.py:f"))
    assert code == 0 and counts(said)["new/ways.v2.py:f"] == ["2", "1", "0"] and counts(said)["std/select.py:f"] == ["0", "3", "0"] and counts(said)["std/json.py:f"] == ["0", "0", "3"], said


def test_kept_two_files_of_one_name_stay_apart_and_what_lies_beside_them_counts(folder):
    put(folder, old__ways_dot_py=SAYS, old__helper_dot_py="SAID = 'S'\n", new__ways_dot_v2_dot_py=SAYS, new__helper_dot_py="SAID = 'M'\n", examples_dot_csv="text,size\na,S\nb,M\nc,M\n")
    code, said = folder.compare("--keep", "both versions", functions=("old/ways.py:f", "new/ways.v2.py:f"))
    assert code == 0 and "Kept as both-versions" in said, said
    written = (folder.root / "evaluation/components/both_versions/score.py").read_text(encoding="utf-8")
    assert '"old/ways.py:f"' in written and '"new/ways.v2.py:f"' in written
    said = folder.esoi("leaderboard")[1]
    assert "1/3" in said and "2/3" in said and "is ahead" in said, said
    put(folder, new__helper_dot_py="SAID = 'S'\n")      # imported by the function, and named nowhere
    code, said = folder.esoi("run", "--stale")
    assert code == 0 and "1/3, 2/3 before" in said, said
    (folder.root / "examples.csv").unlink()
    code, said = folder.esoi("run", "--stale", "--all")      # `esoi` asserts that there is no traceback
    assert code == 1 and "There is no file" in said, said


@pytest.mark.parametrize("other", ["sizes.py:by_word", "./sizes.py:by_word", "sizes:by_word", "sizes.py:again", "copy/uses.py:by_word"])
def test_one_function_under_two_names_is_said_to_be_one(folder, other):
    (folder.root / "sizes.py").write_text(CODE + "\n\nagain = by_word\n", encoding="utf-8")
    put(folder, copy__uses_dot_py="import sys\nfrom pathlib import Path\nsys.path.insert(0, str(Path(__file__).parents[1]))\nfrom sizes import by_word\n")
    code, said = folder.compare(functions=("sizes.py:by_word", other))
    assert code == 2 and "are the same function" in said, said


@pytest.mark.parametrize("answer, cell, outcome", [
    (True, "TRUE", "right"), (True, "true", "right"), (False, "False", "right"), (False, "TRUE", "wrong"), ("TRUE", "True", "right"), (True, "1", "wrong"), (1, "TRUE", "wrong"),
    (1, "1.0", "right"), (1.0, "1", "right"), (1, " 1 ", "right"), (0.1 + 0.2, "0.3", "right"), (1, "1.01", "wrong"), (10**17 + 1, str(10**17), "wrong"), (7, "007", "wrong"), ("007", "007", "right"), ("1.10", "1.1", "wrong"),
    (1000, "1e3", "right"), (1, "nan", "wrong"), (float("inf"), "inf", "right"), (None, "", "right"), ("", "  ", "right"), (float("nan"), "", "right"), ("  ", "", "right"), (None, "A", "empty"), (0, "", "wrong"), (False, "", "wrong"),
    (4155550123.0, "4155550122", "wrong"), (4155550122.0, "4155550122", "right"), (4155550122.3, "4155550122", "wrong"), (1234567890.13, "1234567890.12", "wrong"), ((0.1 + 0.2) * 10, "3", "right"),
    (1.5000000000000002e20, "1.5e20", "right"), (float("inf"), "3", "wrong"),
    (" A\n", "A ", "right"), ("a", "A", "wrong"), ("Cafe\u0301", "Caf\u00e9", "right"), (["A"], "A", "wrong"), ("None", "", "wrong"),
])
def test_how_an_answer_is_compared_with_a_cell(answer, cell, outcome):
    from esoi.optimization.measurement_harness.labelled_answer_check.labelled_cases import judge
    assert judge(answer, cell) == outcome


@pytest.mark.parametrize("answer, cell, only", [
    ("-1%", "1%", False), ("A-", "A+", False), ("15", "1,5", False), ("1:30", "130", False), ("<5", "5", False), ("$5", "€5", False),
    ("\u22121%", "-1%", True), ("well known", "Well-known", True), ("Covid-19", "COVID 19", True), ("yes.", "Yes", True), ("1 500", "1500", True), ("7", "007", True), ("8.0", "8", True)])
def test_a_wrong_answer_is_only_written_otherwise_when_it_means_the_same(answer, cell, only):
    from esoi.optimization.measurement_harness.labelled_answer_check.labelled_cases import almost
    assert almost(answer, cell) is only


WAYS = '''import enum
import random
import sys


class Size(enum.Enum):
    S = "S"


def right(text): return {"tiny": "S", "mid": "M", "big": "L"}[text]
def yes(text): return True
def small(text): return right(text).lower()
def in_list(text): return [right(text)]
def as_enum(text): return Size.S
def as_bytes(text): return right(text).encode()
def nothing(text): return None
def other(text): return "X"
def another(text): return "Y"
def ends(text): sys.exit(3)
def ends_once(text): return sys.exit(0) if text == "mid" else right(text)
def raises(text): raise ValueError("no " + text)
def two(text, unit): return text
def waits(text): yield right(text)
async def later(text): return right(text)
def guesses(text): return random.choice("SML")
def peeks(text, size): return size
'''


@pytest.fixture
def ways(folder):
    put(folder, ways_dot_py=WAYS, examples_dot_csv="text,size\ntiny,S\nmid,M\nbig,L\n")
    return lambda *names, more=(): folder.compare(*more, functions=[f"ways.py:{n}" for n in names])


@pytest.mark.parametrize("name, words", [("yes", "size is S (a text) and yes answers True (a truth value)"), ("small", "size is S and small answers s"), ("in_list", "(Python's list)"),
                                         ("as_enum", "(Python's Size)"), ("as_bytes", "(Python's bytes)")])
def test_answers_that_could_never_be_right_are_not_compared(ways, name, words):
    code, said = ways("right", name)
    assert code == 0 and f"right and {name} can't be compared: {name} never writes an answer as size does" in said and words in said and "does better" not in said and "of 100" not in said, said


def test_when_nothing_is_right_that_comes_first_and_nobody_is_called_as_good(ways):
    for names in (("other", "another"), ("small", "yes"), ("nothing", "other"), ("other",)):
        code, said = ways(*names)
        assert code == 0 and "equally well" not in said and "does better" not in said and "of 100" not in said, said
        assert said.split("\n\n")[1].startswith("No answer of ") and all(f"{name} answers" in said.split("\n\n")[1] for name in names), said


@pytest.mark.parametrize("name, words", [("ends", "it ends the program (exit code 3)"), ("raises", "The first, at tiny: ValueError: no tiny"), ("waits", "gives back generator"), ("later", "gives back coroutine"),
                                         ("two", "two() takes text, unit, and examples.csv has text"), ("peeks", "peeks() takes text, size")])
def test_a_function_that_gives_no_answer_at_all_is_not_compared(ways, name, words):
    code, said = ways("right", name)
    assert code == 2 and words in said and "wrong" not in said, said


def test_an_error_is_no_wrong_answer_and_other_inputs_are_refused(ways):
    code, said = ways("right", "ends_once")
    assert code == 0 and counts(said) == {"right": ["3", "0", "0", "0"], "ends_once": ["2", "0", "0", "1"]} and "The first, at mid: RuntimeError: it ends the program" in said, said
    code, said = ways("two", more=("--input", "text"))
    assert code == 2 and "two() takes 2 inputs (text, unit), and --input gives 1 (text)" in said
    code, said = ways("right", more=("--input", "text,size"))
    assert code == 2 and "holds the right answers" in said


def test_functions_made_by_one_line_are_not_one_function(folder):
    put(folder, made_dot_py="def make(word):\n    return lambda text: word\n\n\na, b = make('S'), make('M')\nc, d = [lambda text, word=word: word for word in 'SM']\n", examples_dot_csv="text,the \"size\"\ntiny,S\nmid,S\n")
    for one, other in ("ab", "cd"):
        code, said = folder.esoi("compare", f"made.py:{one}", f"made.py:{other}", "--cases", "examples.csv", "--expected", 'the "size"', "--keep", f"{one} or {other}")
        assert code == 0 and counts(said) == {one: ["2", "0", "0"], other: ["0", "2", "0"]}, said


def test_an_answer_that_varies_and_equal_answers_are_said(ways, folder):
    assert "guesses uses random numbers" in ways("right", "guesses")[1]
    put(folder, ways_dot_py=WAYS + "\n\ndef same(text): return right(text)\n")
    code, said = ways("right", "same")
    assert code == 0 and "give the same answer to every one of these examples, so the examples don't tell them apart" in said


@pytest.mark.parametrize("text, code, words", [
    ("text;size\ntiny;S\nmid;M\n", 0, "2      0      0"), ("text\tsize\ntiny\tS\nmid\tM\n", 0, "2      0      0"), (" text , size \ntiny, S\nmid,M\n", 0, "2      0      0"), ("text|size\ntiny|S\n", 2, "a comma, a semicolon and a tab can be read"),
    ("text,size,size\ntiny,S,M\n", 2, "two columns called size"), ("text,size\ntiny\nmid,M\n", 2, "a line without a cell for size: tiny"), ("text,size\ntiny,\nmid, \n", 2, "is empty in every line"), ("text,size\n", 2, "has no examples"), ("", 2, "has no column"),
    ("text,size,gate\ntiny,S,X\nmid,M,\n", 2, "examples.csv, example tiny: gate is 'X'. Write yes or no there"), ("text,size,heldout\ntiny,S,TRUE\nmid,M,maybe\n", 2, "example mid: heldout is 'maybe'"),
    ("text,size,gate\ntiny,M, TRUE \nmid,M,No\n", 0, "it is not right at tiny, which has to be right (marked gate"),
    ("text,size\ntiny,S\ntiny,S\nmid,M\n", 0, "1 line there repeats an earlier one (tiny (2)). Every line is counted."), ("text,size\ntiny,S\ntiny,M\nmid,M\n", 0, "tiny is there with two right answers, S and M"),
])
def test_what_a_table_may_look_like(ways, folder, text, code, words):
    put(folder, examples_dot_csv=text)
    found, said = ways("right")
    assert found == code and words in said, said


def test_a_table_of_another_encoding_is_refused(ways, folder):
    (folder.root / "examples.csv").write_bytes("text,size\r\ntiny,S\r\n".encode("utf-16"))
    code, said = ways("right")
    assert code == 2 and "it is not UTF-8 text" in said


def test_among_several_functions_a_lead_is_corrected_as_the_leaderboard_corrects_it(folder):
    """One account of one comparison: `compare` says the chance of the pair, the leaderboard that and what it is among all, and neither is surer than the other."""
    put(folder, ways_dot_py="def one(n): return 'x' if int(n) > 7 else 'y'\ndef two(n): return 'x'\ndef three(n): return 'x' if int(n) > 5 else 'y'\n",
        examples_dot_csv="n,size\n" + "".join(f"{n},x\n" for n in range(1, 11)))
    code, said = folder.compare("--keep", "which way", functions=("ways.py:one", "ways.py:two", "ways.py:three"))
    assert code == 0 and "about 2 of 100 such files would show at least this difference. With 3 functions compared, one leads this much more often than that." in said and "is better on examples like these" not in said, said
    assert "p=0.0312, 7 of 10 cases disagree; p=0.0156 before the correction for 2 rivals; a first look needs p below 0.0304" in folder.esoi("leaderboard")[1]
    code, said = folder.esoi("check")
    assert code == 0 and "Structure check: ok" in said, said
    assert folder.esoi("leaderboard", "--strict")[0] == 0 and folder.esoi("cascade", "--strict")[0] == 0 and folder.esoi("select", "--promote", "--dry-run")[0] == 0
    assert "two is ahead of the selected one, but not by enough to expect the same on other cases" in folder.esoi("check", "--findings")[1]


ONE_SIDED = "def good(text):\n    return text\n\n\ndef bad(text):\n    return 'x'\n"


def one_sided(folder, extra=""):
    (folder.root / "select.py").write_text(ONE_SIDED, encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,size\n" + "".join(f"t{n},t{n}\n" for n in range(9)) + extra, encoding="utf-8")


def kept_with_the_worse_in_use(folder):
    """A project where the worse of two ways runs, as after a better one was added to it."""
    code, said = folder.compare("--keep", "letters", functions=("select.py:bad", "select.py:good"))
    assert code == 0 and "with good as the one in use, because it is better" in said, said
    assert folder.esoi("specs", "set", "letters", "selected", "bad", "--by", "person")[0] == 0
    folder.esoi("readmes")


def test_the_page_shows_the_comparison_at_once_and_what_was_adopted_without_a_further_command(folder):
    one_sided(folder)
    kept_with_the_worse_in_use(folder)      # and a file called as a module of Python is no obstacle

    def page():
        return (folder.root / "esoi" / "README.md").read_text(encoding="utf-8")
    assert page().startswith("# The intent of this project\n") and "Nothing is written" not in page() and "[](" not in page()
    assert "| 1 | `good` | 100% (9 of 9 cases) | free |  |" in page() and "| 2 | `bad` | 0% (0 of 9 cases) | n/a | selected |" in page()
    assert "the lead of `good` is large enough to expect it on other cases like these" in page()
    code, said = folder.esoi("select", "--promote")
    assert code == 0 and "Promoted" in said, said
    assert "| 1 | `good` | 100% (9 of 9 cases) | free | selected |" in page() and "`good` was promoted 20" in page()


def test_before_a_commit_the_check_and_the_promotion_say_the_same(folder):
    one_sided(folder)
    folder.commit()
    kept_with_the_worse_in_use(folder)
    code, said = folder.esoi("check", "--findings")
    assert code == 0 and "S10 letters: good beats the selected bad. A result does not count yet (" in said and "Commit the code, then `esoi run --stale`, then `esoi select --promote`" in said, said
    assert "Not promoted: a result does not count (" in folder.esoi("select", "--promote")[1]
    folder.commit()
    assert folder.esoi("run", "--stale")[0] == 0
    code, said = folder.esoi("check")
    assert code == 1 and "S10 letters: good beats the selected bad. Adopt the winner, or say why bad stays: `esoi override letters --implementation bad" in said, said


def test_a_line_of_empty_cells_a_failed_gate_and_what_a_first_look_needs_are_said(folder):
    (folder.root / "sizes.py").write_text(ONE_SIDED, encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,size,gate\na;b,a;b,yes\n,,\n" + "".join(f"t{n},t{n},\n" for n in range(5)) + ",,\n", encoding="utf-8")
    code, said = folder.compare("--input", "text", "--keep", "letters", functions=("sizes.py:bad", "sizes.py:good"))
    assert code == 0 and "2 lines there have only empty cells and are left out: line 3, 9." in said, said
    assert "bad may not be adopted, whatever its result: it is not right at a,b, which has to be right (marked gate in examples.csv)." in said      # the sign between the gate cases of a result
    assert "about 3 of 100 such files" in said and "good is ahead, but not by enough to expect the same on other cases" in said, said      # 6 to 0 is p=0.031, and the leaderboard asks 0.0304 of a first look
    assert "GATE FAILED: a,b" in folder.esoi("leaderboard")[1]


def test_an_error_at_one_example_leaves_the_others_their_score(folder):
    (folder.root / "sizes.py").write_text("def guess(text):\n    return 'S'\n\n\ndef careful(text):\n    return {'a': 'S', 'b': 'M', 'c': None}[text]\n", encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,size\na,S\nb,M\nc,L\nd,L\n", encoding="utf-8")
    code, said = folder.compare("--empty", "0.8", "--keep", "letters", functions=("sizes.py:guess", "sizes.py:careful"))
    assert code == 0 and "0.250" in said and "0.700" in said, said
    board = folder.esoi("leaderboard")[1]
    assert "score 0.7 (2/4 passed)" in board and "! careful is ahead of the selected guess, but not by enough to expect the same on other cases" in board, board


def test_a_decision_with_a_name_and_a_reason_answers_the_finding_until_the_results_change(folder):
    one_sided(folder)
    folder.commit()
    kept_with_the_worse_in_use(folder)
    folder.commit()
    folder.esoi("run", "--stale")
    said_by_all = [("check",), ("leaderboard", "--strict"), ("select", "--promote", "--dry-run")]
    assert [folder.esoi(*c)[0] for c in said_by_all] == [1, 1, 1]
    stay = ("override", "letters", "--implementation", "bad", "--why", "The staff can read it", "--by", "Ana", "--apply")
    assert folder.esoi(*stay)[0] == 0
    assert [folder.esoi(*c)[0] for c in said_by_all] == [0, 0, 0]
    assert "good beats the selected bad. Ana chose bad on 20" in (said := folder.esoi("check", "--findings")[1]) and "(“The staff can read it”). This comes back when the results change" in said, said
    solutions, knowledge = folder.root / "esoi/solutions.csv", folder.root / "esoi/knowledge.csv"
    written, noted = solutions.read_text(), knowledge.read_text()
    assert "decided on these results: good 9/9 on cases " in written and ", bad 0/9 on cases " in written, written

    solutions.write_text(re.sub("; decided on these results: [^\";\\n]*", "", written))      # as an earlier version wrote it: the days say whether the results are later
    assert folder.esoi("check")[0] == 0
    knowledge.write_text(noted.replace(datetime.date.today().isoformat(), "2026-01-01"))
    code, said = folder.esoi("check")
    assert code == 1 and "and the results have changed since: bad 0/9, good 9/9. To stay with bad on these results: `esoi override letters --implementation bad" in said, said
    knowledge.write_text(noted)
    solutions.write_text(re.sub("decided on these results: [^\";\\n]*", "decided before there was any result", written))
    assert [folder.esoi(*c)[0] for c in said_by_all] == [1, 1, 1]
    assert folder.esoi(*stay)[0] == 0 and solutions.read_text() == written and folder.esoi("check")[0] == 0      # the same words again, on the results there are now


def test_the_cache_is_left_out_of_git_without_a_change_to_the_gitignore_of_the_project(folder):
    (folder.root / ".gitignore").write_text("mine/\n", encoding="utf-8")
    assert folder.esoi("init")[0] == 0
    folder.esoi("check")
    folder.commit()
    assert (folder.root / ".esoi_cache").is_dir() and (folder.root / ".gitignore").read_text() == "mine/\n"
    assert not subprocess.run(["git", "ls-files", ".esoi_cache"], cwd=folder.root, capture_output=True, text=True).stdout


def test_four_jobs_of_which_two_pairs_look_the_same_are_four_jobs(folder):
    """A shop's book of 24 jobs: with every line the two ways are level, and with the pairs taken for one line each they are not, so nobody is said to be ahead."""
    jobs = [("tyre", 20, "fixed")] * 2 + [("chain", 15, "fixed")] * 2 + [(f"job{n}", n, "fixed" if n < 8 else "hourly") for n in range(20)]
    (folder.root / "price.py").write_text("def fixed(kind, minutes): return 'fixed'\ndef hourly(kind, minutes): return 'hourly'\n", encoding="utf-8")

    def book(ids):
        (folder.root / "book.csv").write_text(("id," if ids else "") + "kind,minutes,better\n" + "".join((f"{at}," if ids else "") + f"{kind},{minutes},{better}\n" for at, (kind, minutes, better) in enumerate(jobs)), encoding="utf-8")
        return folder.esoi("compare", "price.py:fixed", "price.py:hourly", "--cases", "book.csv", "--expected", "better", *(["--keep", "prices"] if ids else []))
    code, said = book(False)
    assert code == 0 and "24 examples" in said and "fixed does better on 12, hourly on 12." in said and "With every line, they are level. With each of them once (10 to 12), hourly is ahead, but" in said, said
    assert "a column called id" in said and "take the copies out" in said and "Right means the same answer as in the column better of book.csv." in said
    code, said = folder.esoi("compare", "price.py:fixed", "price.py:hourly", "--cases", "book.csv", "--expected", "better", "--keep", "prices")
    assert code == 2 and "Not kept yet: 2 lines there repeat an earlier one" in said and not (folder.root / "esoi.toml").exists(), said
    code, said = book(True)
    assert code == 0 and "They come out level" in said and "repeat" not in said and "12/24" in folder.esoi("leaderboard")[1], said


def test_many_small_leads_against_a_few_large_ones_are_weighed_by_their_size(folder):
    """28 lines: one function wins 20 of them by 0.2 and the other 3 by 1. Counted by who won it would be sure, and by what each is worth it is not; the leaderboard says the same."""
    (folder.root / "sizes.py").write_text("def often_right(text): return 'M' if text.startswith('large') else 'S'\ndef careful(text): return '' if text.startswith('small') else 'S'\n", encoding="utf-8")
    (folder.root / "examples.csv").write_text("text,size\n" + "".join(f"{kind}{n},S\n" for kind, times in (("small", 20), ("large", 3), ("same", 5)) for n in range(times)), encoding="utf-8")
    both = ("sizes.py:often_right", "sizes.py:careful")
    code, said = folder.compare("--empty", "0.8", "--keep", "sizing", functions=both)
    assert code == 0 and "often_right does better on 20, careful on 3. often_right is ahead, but not by enough" in said and "about 71 of 100 such files" in said, said
    assert "p=0.705" in folder.esoi("leaderboard")[1]
    code, said = folder.compare("--empty", "0.99", functions=both)      # 20 times 0.01 against 3 times 1: the other one leads now
    assert "Where careful does better it is by more: it has 0.993 on average, and the other 0.893. careful is ahead, but not by enough" in said, said


def test_a_wrong_yes_and_a_wrong_no_are_told_apart_and_so_is_what_both_get_wrong(folder):
    (folder.root / "shop.py").write_text("def always(typed, listed): return 'yes'\ndef never(typed, listed): return 'no' if typed != 'odd' else 'maybe'\n", encoding="utf-8")
    (folder.root / "examples.csv").write_text("typed,in the catalogue,known\n" + "".join(f"a{n},x,{known}\n" for n, known in enumerate(["yes"] * 3 + ["no"] * 2)) + "odd,x,no\n", encoding="utf-8")
    asked = ("compare", "shop.py:always", "shop.py:never", "--cases", "examples.csv", "--expected", "known")
    code, said = folder.esoi(*asked)
    offered = re.search(r"--input .*", said)[0]
    assert code == 2 and offered == '--input "typed,in the catalogue"', said
    code, said = folder.esoi(*asked, *shlex.split(offered))
    rows = [line.split() for line in said.splitlines()]
    assert code == 0 and ["wrong", "where", "known", "is", "no", "yes"] in rows and ["always", "3", "0"] in rows and ["never", "1", "3"] in rows, said
    assert "Both are wrong on the same line." in said
