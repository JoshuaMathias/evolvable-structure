"""``esoi cascade NAME --tier N`` says whether a tier is passed, so it can be the goal somebody works toward."""
import pytest

from esoi import __main__ as cli
from esoi.structure.intent_registry import tables
from shared_fixtures.measured_example import under_git

STAGES = "one [sample=sample:1 | real=no | gate=all-pass | tier=3] > whole [sample=full | real=no | min-pass-rate=0.9 | tier=4]"


@pytest.fixture
def asked(repo, monkeypatch, capsys):
    path = repo / "esoi" / "metrics.csv"
    path = path if path.exists() else next(p for p in repo.rglob("metrics.csv") if "greeting-pass-rate" in p.read_text(encoding="utf-8"))
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["metric_id"] == "greeting-pass-rate":
            r["cascading_conditionals"] = STAGES
    tables.write_csv(path, cols, rows)
    under_git(repo)
    monkeypatch.chdir(repo)

    def ask(words):
        capsys.readouterr()
        code = cli.main(words.split())
        return code, capsys.readouterr().out
    return ask


def test_a_tier_not_passed_says_what_is_missing_and_the_next_command(asked):
    code, said = asked("cascade greet-a-person --tier 4")
    assert code == 1 and "Not passed yet" in said and "measure-diverse-perspectives" in said
    assert "Next: esoi run greet_a_person --impl live --sample 1 --record" in said


def test_a_tier_is_passed_only_with_every_tier_before_it(asked):
    code, said = asked("cascade greet-a-person --tier 4 --impl live")   # the example holds a full result of live, and none of its first tier
    assert code == 1 and "Not passed yet" in said
    assert asked("run greet_a_person --impl live --sample 1 --record")[0] == 0
    assert asked("cascade greet-a-person --tier 3")[0] == 0
    code, said = asked("cascade greeting-pass-rate --tier 4")   # the metric's own id is as good
    assert code == 0 and "Passed by live" in said
    assert asked("cascade greet-a-person --tier 4 --impl shout")[0] == 1


@pytest.mark.parametrize("words, told", [("greet-a-person --tier 5", "its tiers: 3, 4"), ("greet-a-person --tier best", "is not a tier"),
                                         ("nobody --tier 4", "No solution"), ("greet-a-person --tier 4 --impl nobody", "is not a recorded implementation")])
def test_a_question_that_cannot_be_answered_ends_with_2(asked, words, told):
    code, said = asked("cascade " + words)
    assert code == 2 and told in said


def test_a_way_to_measure_names_the_metrics_that_use_it(asked):
    path = next(p for p in __import__("pathlib").Path.cwd().rglob("metrics.csv") if "greeting-pass-rate" in p.read_text(encoding="utf-8"))
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["metric_id"] == "greeting-pass-rate":
            r["cascading_conditionals"] = STAGES.replace("tier=4", "tier=4 | applies=measure-purpose-met")
    tables.write_csv(path, cols, rows)
    code, said = asked("cascade measure-purpose-met --tier 4")
    assert code == 2 and "`esoi cascade greeting-pass-rate --tier 4`" in said


AUDIENCE = {"solution_id": "ask-the-audience", "name": "Ask the audience", "selected": "ask-the-audience:hundred", "implementations": "ask-the-audience:hundred;ask-the-audience:schools"}


@pytest.fixture
def library(asked, tmp_path_factory):
    """Another project holds the audience; this one adopts the solution and names it at its tier 4. Answers ``choose(name)``: the audience that project selects."""
    from pathlib import Path
    other, here = tmp_path_factory.mktemp("audience"), Path.cwd()
    (other / "esoi").mkdir()
    (other / "esoi.toml").write_text('package = "audience"\n')

    def choose(name):
        tables.write_csv(other / "esoi" / "solutions.csv", list(AUDIENCE), [{**AUDIENCE, "selected": f"ask-the-audience:{name}"}])
    choose("hundred")
    (here / "esoi.toml").write_text((here / "esoi.toml").read_text() + f'\n[adopts.audience]\nrepo = "{other}"\n')
    path = here / "esoi" / "solutions.csv"
    cols, rows = tables.read_header(path), tables.read_csv(path)
    cols += [] if "adopts" in cols else ["adopts"]
    tables.write_csv(path, cols, [*rows, {"solution_id": "ask-the-audience", "name": "Ask the audience", "adopts": "@audience/ask-the-audience"}])
    apply_way(here, "ask-the-audience")
    return choose


def apply_way(here, solution_id):
    path = next(p for p in here.rglob("metrics.csv") if "greeting-pass-rate" in p.read_text(encoding="utf-8"))
    rows, cols = tables.read_csv(path), tables.read_header(path)
    for r in rows:
        if r["metric_id"] == "greeting-pass-rate":
            r["cascading_conditionals"] = STAGES.replace("tier=4", f"tier=4 | applies={solution_id}")
    tables.write_csv(path, cols, rows)


def test_a_tier_passed_with_one_audience_counts_as_not_run_once_the_other_project_chooses_another(asked, library):
    assert asked("run greet_a_person --impl live --sample 1 --record")[0] == 0
    assert asked("run greet_a_person --impl live --record")[0] == 0
    assert asked("cascade greet-a-person --tier 4 --impl live")[0] == 0
    library("schools")
    code, said = asked("cascade greet-a-person --tier 4 --impl live")
    assert code == 1 and "it was measured with hundred, and ask-the-audience now uses schools" in said
    assert asked("cascade greet-a-person --tier 3 --impl live")[0] == 0      # the cheaper tier asked nobody, so it stands
    assert asked("run greet_a_person --impl live --record")[0] == 0
    assert asked("cascade greet-a-person --tier 4 --impl live")[0] == 0


def test_a_stage_that_applies_an_unknown_solution_is_told(asked, library):
    from pathlib import Path
    assert "no solution of this project or of ESOI" not in asked("check --findings")[1]
    apply_way(Path.cwd(), "ask-nobody")
    assert "applies ask-nobody, which is no solution of this project or of ESOI" in asked("check --findings")[1]
