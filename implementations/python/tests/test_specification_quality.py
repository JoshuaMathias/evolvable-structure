"""The specification-quality scale and root metric: any record of the registry is rated at tier 1 and the rating counts while the record is unchanged."""
from pathlib import Path

import pytest

from esoi.optimization.leaderboard import rating_scale, tier_one
from esoi.structure.intent_registry import records, registry, tables
from esoi.understanding.specification_writing import interface

METRIC = interface.METRIC_ID
SPEC = rating_scale.SPECIFICATION_QUALITY_SPEC
SKILL_PAGE = Path(__file__).resolve().parents[3] / "skill" / "evolvable-structure" / "principles" / "specification_quality.md"
IMPLEMENTATION = "greet-a-person:plain"


@pytest.fixture
def spec_cfg(cfg):
    """The scaffolded repository with the root metric and the solution that owns it."""
    folder = cfg.structure
    for name, row in (("solutions.csv", dict(solution_id="specification-writing", name="Specification Writing")),
                      ("metrics.csv", dict(metric_id=METRIC, name="Specification quality", purpose="Ensures each specification states its owner's intent exactly.",
                                           record="r", solution_ids="specification-writing",
                                           cascading_conditionals="idea [kind=idea | scale=specification-quality | tier=1]"))):
        rows, cols = tables.read_csv(folder / name), tables.read_header(folder / name)
        tables.write_csv(folder / name, cols, rows + [{**{c: "" for c in cols}, **row}])
    return cfg


def levels(cfg, level):
    loaded = registry.load(cfg)
    asked = tier_one.asked_for(cfg, loaded, tier_one.metric_row(loaded, METRIC))
    return [(level, f"rated {level} for the test")] * len(asked)


def an_implementation_id(cfg):
    return next(r["implementation_id"] for r in registry.load(cfg).implementations if ":" in r["implementation_id"])


def test_the_scale_parses_and_its_questions_name_this_repositorys_own_records():
    assert rating_scale.problem("specification-quality") == ""
    scale = rating_scale.parse("specification-quality")
    assert len(scale.questions) == 3 and scale.pass_level == 0.75 and scale.floor_level == 0.75
    assert scale.areas == ("Precision", "Efficiency", "Clarity") and [scale.phrase(v) for v in scale.values] == ["Absent", "Slight", "Partial", "Sound", "Full"]
    assert scale.phrase("n/a") == "Unknown" and [dict(scale.area_levels)[a][0][0] for a in scale.areas] == [0.0, 0.0, 0.0]
    assert [scale.phrase(v, "Precision") for v in scale.values] == ["Wrong", "Mostly off", "Partly off", "Loosely right", "Exact"]
    assert [scale.phrase(v, "Efficiency") for v in scale.values] == ["Hollow", "Thin", "Uneven", "Dense", "Distilled"]
    assert scale.meaning(1, "Efficiency") == "every word carries meaning, and no fewer words could say the same" and scale.meaning(1) == "it has the quality throughout, and nothing remains to improve"
    assert "intent lost in its specification" in scale.questions[1][0].lower()
    assert "exact specification" in scale.questions[2][0].lower()


def test_a_record_of_any_type_can_be_briefed_and_rated(spec_cfg):
    cfg = spec_cfg
    loaded = registry.load(cfg)
    ids = dict(problem=loaded.problems[0]["problem_id"], ideal=loaded.ideals[0]["ideal_id"], solution=loaded.solutions[0]["solution_id"],
               metric=loaded.metrics[0]["metric_id"], implementation=an_implementation_id(cfg))
    for entity, record_id in ids.items():
        assert record_id in interface.brief(cfg, record_id) and f"Rated record ({entity})" in interface.brief(cfg, record_id)
        row = interface.rate(cfg, record_id, levels(cfg, 0.75))
        assert row["impl"] == record_id and row["score"] == "0.75"
        assert interface.passes(cfg, record_id) == (True, "")


def test_a_rating_passes_at_the_pass_level_and_fails_on_the_floor(spec_cfg):
    cfg = spec_cfg
    problem = registry.load(cfg).problems[0]["problem_id"]
    given = levels(cfg, 0.75)
    interface.rate(cfg, problem, given[:2] + [(0.25, "too general")])
    met, why = interface.passes(cfg, problem)
    assert not met and "floor" in why
    interface.rate(cfg, problem, [(1, "exact"), (0.5, "padded by half"), (1, "clear")])   # only all three together pass: 0.875 on balance
    met, why = interface.passes(cfg, problem)
    assert not met and "floor" in why
    interface.rate(cfg, problem, levels(cfg, 0.75))
    assert interface.passes(cfg, problem)[0]


def test_an_unknown_id_and_a_bare_number_are_refused(spec_cfg):
    cfg = spec_cfg
    problem = registry.load(cfg).problems[0]["problem_id"]
    with pytest.raises(ValueError):
        interface.rate(cfg, "no-such-record", levels(cfg, 0.75))
    with pytest.raises(ValueError):
        interface.brief(cfg, "no-such-record")
    with pytest.raises(rating_scale.ScaleError):
        interface.rate(cfg, problem, 0.75)


def test_a_rating_stops_counting_when_the_record_changes(spec_cfg):
    cfg = spec_cfg
    path = cfg.structure / "problems.csv"
    rows, cols = tables.read_csv(path), tables.read_header(path)
    problem = rows[0]["problem_id"]
    interface.rate(cfg, problem, levels(cfg, 0.75))
    assert interface.passes(cfg, problem)[0]
    rows[0]["description"] = rows[0].get("description", "") + " and it changed"
    tables.write_csv(path, cols, rows)
    met, why = interface.passes(cfg, problem)
    assert not met and "earlier version" in why


def test_the_brief_holds_the_owners_words_the_links_and_the_template_questions(spec_cfg):
    cfg = spec_cfg
    solution = registry.load(cfg).solutions[0]["solution_id"]
    text = interface.brief(cfg, solution, owner_words="I want every greeting to use the person's own name.")
    assert "The owner's own words\nI want every greeting" in text
    assert "The owner's own words\nnone given" in interface.brief(cfg, solution)
    assert "the reason quotes the words in the rated record that hold it at its level" in text
    assert "Linked problem" in text or "Linked ideal" in text
    for row in records.load_template()["solution"]:
        if row["group"] == "specify":
            assert row["question"] in text
    assert "Questions (weight):" in text and "Levels (each describes" in text


def test_the_skill_page_carries_every_area_phrase_level_and_question_verbatim():
    if not SKILL_PAGE.exists():
        pytest.skip("skill/evolvable-structure/principles/specification_quality.md is not written yet")
    page = SKILL_PAGE.read_text()
    scale = rating_scale.parse("specification-quality")
    for area in scale.areas:
        assert area in page
    for value in [*scale.values, "n/a"]:
        assert scale.phrase(value) in page
    for area, own in scale.area_levels:
        for value, meaning in own:
            assert meaning in page and scale.phrase(value, area) in page
    for question, _ in scale.questions:
        assert question.removeprefix("How likely would the specification ") in page


def test_the_brief_opens_with_the_perspective_and_rate_passes_it_through(spec_cfg):
    cfg = spec_cfg
    problem = registry.load(cfg).problems[0]["problem_id"]
    lines = interface.brief(cfg, problem).splitlines()
    assert lines[1].startswith("Metric: ") and lines[2].startswith("You are rating as the owner of intent ") and "Every person is greeted" in lines[2]
    assert interface.rate(cfg, problem, levels(cfg, 0.75))["perspective"] == ""
    with pytest.raises(ValueError):
        interface.rate(cfg, problem, levels(cfg, 0.75), perspective="no-such-intent")
