"""Critical thinking and approach choice: applying ESOI, when choosing an intent's solutions, judging a candidate approach before it has runs (the owner,
2026-12-16: "This could finally close the gap on how to decide what solutions to have given problems and ideals.")."""
import pytest

from esoi.optimization.leaderboard import rating_scale as rs

EVIDENCE_ONLY = "\n".join([
    "value,meaning",
    "builds on,approach-choice",
    'object,"one learning program, as its students practice it"',
    'domain,"published studies of the program and its students\' recorded results; not the teacher\'s own skill"',
    "0 for Evidence (No sign),studies of the program found no effect",
    "0.25 for Evidence (Testimonies),students describe gains in their own words only",
    "0.5 for Evidence (Students show it),students other than the teacher show the result on record",
    "0.75 for Evidence (Studied),studies show effects on steps toward the result",
    "1 for Evidence (Shown under control),controlled studies show students reaching the result",
    'n/a (Unknown),"no public evidence about students\' results was found"',
    "questions,How well does public evidence suggest this program develops the skill in its students? = 1",
    "areas,Evidence",
])


def test_critical_thinking_is_the_parent_foundation():
    assert rs.CRITICAL_THINKING_NAME in rs.FOUNDATION_SCALES and rs.problem(rs.CRITICAL_THINKING_NAME) == ""
    parent = rs.named_scale(rs.CRITICAL_THINKING_NAME)
    assert parent.areas == ("Evidence", "Fit", "Perspectives", "Skill") and parent.builds_on == ""


def test_named_foundation_meets_the_standard():
    name = rs.APPROACH_CHOICE_NAME
    assert name in rs.NAMED and rs.problem(name) == ""
    assert rs.named_scale(name).builds_on == rs.CRITICAL_THINKING_NAME
    scale = rs.named_scale(name)
    assert list(scale.values) == [0.0, 0.25, 0.5, 0.75, 1.0]
    assert scale.not_applicable and "evidence, not the people" in scale.domain and "reach" in scale.domain


def test_four_parts_each_in_its_own_terms():
    scale = rs.named_scale(rs.APPROACH_CHOICE_NAME)
    assert scale.areas == ("Evidence", "Fit", "Perspectives", "Skill")
    assert [w for _, w in scale.questions] == [0.4, 0.2, 0.2, 0.2]
    assert [scale.phrase(0.75, a) for a in scale.areas] == ["Studied", "Fits", "Converging", "Witnessed"]
    assert scale.phrase(0.75) == "Probable"


def test_levels_state_their_likelihood():
    scale = rs.named_scale(rs.APPROACH_CHOICE_NAME)
    for value, probability in rs.APPROACH_PRIORS.items():
        assert f"{round(probability * 10)} in 10" in scale.meaning(value)


def rate(*levels):
    scale = rs.named_scale(rs.APPROACH_CHOICE_NAME)
    return rs.answers(scale, list(scale.questions), [(level, "a reason") for level in levels])


def test_parts_combine_into_one_forecast():
    out = rs.approach_forecast(rate("Studied", "Fits", "Converging", "Witnessed"))
    assert out["number"] == 0.75 and out["level"] == 0.75 and out["prior"] == 0.7 and out["probability"] == 0.7
    assert out["basis"] == "stated prior" and out["interval"][0] < 0.7 < out["interval"][1]


def test_an_unknown_part_is_left_out_not_counted_as_zero():
    assert rs.approach_forecast(rate("Studied", "Fits", "n/a", "n/a"))["number"] == 0.75
    with pytest.raises(rs.ScaleError):
        rs.approach_forecast(rate("n/a", "n/a", "n/a", "n/a"))


def test_outcomes_test_the_forecast_and_narrow_it():
    before = rs.approach_forecast(rate("Even", "Needs adapting", "Some agreement", "Shown"))
    after = rs.approach_forecast(rate("Even", "Needs adapting", "Some agreement", "Shown"), successes=18, trials=20)
    assert before["probability"] == 0.5 and after["probability"] > 0.8
    assert after["interval"][1] - after["interval"][0] < before["interval"][1] - before["interval"][0]
    with pytest.raises(rs.ScaleError):
        rs.approach_forecast(rate("Even", "Fits", "Converging", "Shown"), successes=3, trials=2)


def test_an_application_may_rate_one_part_in_its_own_words(tmp_path):
    path = tmp_path / "program_evidence.csv"
    path.write_text(EVIDENCE_ONLY, encoding="utf-8")
    scale = rs.parse(str(path))
    assert scale.builds_on == rs.CRITICAL_THINKING_NAME and scale.areas == ("Evidence",)   # the nearest foundation in the chain
    assert scale.construct == rs.named_scale(rs.APPROACH_CHOICE_NAME).construct
    assert scale.phrase(0.5, "Evidence") == "Students show it" and list(scale.values) == [0.0, 0.25, 0.5, 0.75, 1.0]
    assert rs.problem(str(path)) == ""
    answers = rs.answers(scale, list(scale.questions), [("Students show it", "students on video")])
    assert rs.approach_forecast(answers, scale=scale)["prior"] == 0.5


def test_an_application_cannot_add_a_value(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("value,meaning\nbuilds on,approach-choice\nobject,one teacher\n0.6 (Extra),an added level\n", encoding="utf-8")
    with pytest.raises(rs.ScaleError):
        rs.parse(str(path))
