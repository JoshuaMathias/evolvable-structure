"""Content quality as a foundation scale: scales build on it with their own meaning per value (the owner, 2026-12-15)."""
import dataclasses

import pytest

import esoi
from esoi.optimization.leaderboard import rating_scale as rs

FROZEN_WRITING_QUALITY = (
    "construct: how fully the writing has the quality the question asks for, for its owner and its readers; "
    "object: one piece of writing (a page, a post, an email, a script, a specification or a part of one), as its readers meet it, before its results are known; "
    "domain: the writing, its owner's own words and stated purpose, who its readers are and what background they bring, and the application's own meaning for each level, and not its results (reach, replies, sales) or anything outside the brief; "
    "levels because: five levels separate what the writer does next: start again from the owner's words, rework most of it, mend the part that falls short, fix what the reasons name and publish or build on it, or leave it alone, and a finer split is a precision a reading does not support; "
    "direction: higher is better; "
    "0 (Absent) means it lacks the quality the question asks for, or works against it; "
    "0.25 (Slight) means it has the quality only in small part; "
    "0.5 (Partial) means it has the quality in most of the writing, and the rest falls short in a way likely to affect readers; "
    "0.75 (Sound) means it has the quality throughout, and what remains to improve is unlikely to affect readers; "
    "1 (Full) means it has the quality throughout, and nothing remains to improve; "
    "n/a (Unknown) means neither the owner's words nor the writing's stated purpose say what is meant for this writing; "
    "questions: How likely would the writing say, with a scientist's precision, all that its owner means and nothing the owner did not mean, with every claim true to its source? = 0.5, How likely would the writing carry its owner's meaning with a poet's efficiency: do its words together carry as much of the meaning and its connotations as possible, while avoiding unintended meaning and words that could obfuscate or waste the readers' attention from what matters most? = 0.25, How likely would the writing's readers understand it with a teacher's clarity: would a reader who brings only the background its readers share, and what the writing itself gives, understand it as its owner would want? = 0.25; "
    "areas: Precision, Efficiency, Clarity; "
    "0 for Precision (Wrong) means hardly any of it says what its owner means, or its claims do not hold; "
    "0.25 for Precision (Mostly off) means little of it says what its owner means; "
    "0.5 for Precision (Partly off) means most of it says what its owner means, and the rest adds, omits, overstates or changes something likely to affect readers; "
    "0.75 for Precision (Loosely right) means all of it says what its owner means, loosely in places, in ways unlikely to affect readers; "
    "1 for Precision (Exact) means all of it says exactly what its owner means, every claim true to its source, nothing added and nothing missing; "
    "0 for Efficiency (Hollow) means its words together carry little of the meaning; "
    "0.25 for Efficiency (Thin) means its words together carry part of the meaning, diluted by many that add nothing; "
    "0.5 for Efficiency (Uneven) means its words together carry most of the meaning, and some dilute or blur it; "
    "0.75 for Efficiency (Dense) means its words together carry the whole meaning, and a few still dilute it or imply what was not meant; "
    "1 for Efficiency (Distilled) means every word carries the best known representation to translate its owner's intuition to the intuition of its readers, without wasting their attention; "
    "0 for Clarity (Opaque) means such a reader could not tell what is meant; "
    "0.25 for Clarity (Subject only) means such a reader would grasp the subject and little else; "
    "0.5 for Clarity (Must ask on some) means such a reader would understand most of it as its owner would want, and have to ask or guess about the rest; "
    "0.75 for Clarity (With effort) means such a reader would come to understand all of it as its owner would want, with effort in places; "
    "1 for Clarity (Readily) means such a reader would understand what they came to understand at first read, as its owner would want; "
    "weights because: precision carries half because writing that says what its owner did not mean fails whatever else it does, and efficiency and clarity share the other half as the two ways right words still fail to reach their readers, each question asking for one quality of the skill's principle 13 so none is rated twice, and the floor at the pass level because only all three together achieve pragmatic understanding; "
    "pass: 0.75; "
    "floor: 0.75")

FROZEN_SPECIFICATION_QUALITY = (
    "construct: how fully the specification has the quality the question asks for; "
    "object: one specification of any type (intent, problem, ideal, solution, implementation or metric), before anything is built, chosen or measured from it; "
    "domain: the specification, the specifications it connects to, the template's prompt for each of its fields, the skill's principles (which decide what is worth specifying and where to stop) and the owner's own words where the brief shows them, and not code, results or anything outside the brief; "
    "levels because: five levels separate what the writer does next: start again from the owner's words, rework most of it, mend the part that falls short, fix what the reasons name and build on it, or leave it alone, and a finer split is a precision a reading does not support; "
    "direction: higher is better; "
    "0 (Absent) means it lacks the quality the question asks for, or works against it; "
    "0.25 (Slight) means it has the quality only in small part; "
    "0.5 (Partial) means it has the quality in most of the specification, and the rest falls short in a way likely to affect readers; "
    "0.75 (Sound) means it has the quality throughout, and what remains to improve is unlikely to affect readers; "
    "1 (Full) means it has the quality throughout, and nothing remains to improve; "
    "n/a (Unknown) means neither the owner's words nor the specifications it connects to say what is meant for this specification; "
    "questions: How likely would the specification achieve the purpose of this metric with a scientist's precision: does each field answer its template prompt with all the intent owner means, and nothing the intent owner did not mean? = 0.5, How likely would the specification solve this problem (intent lost in its specification) with a poet's efficiency: do the specification's words together carry as much meaning and connotations as possible to represent the intent, while avoiding unintended meaning and words that could obfuscate or waste the reader's attention from what matters most? = 0.25, How likely would the specification bring about this ideal (exact specification) with a teacher's clarity: would a reader with no other context than the specification fields and connections of this intent, understand it as the intent owner would want? = 0.25; "
    "areas: Precision, Efficiency, Clarity; "
    "0 for Precision (Wrong) means hardly any of it says what the intent owner means; "
    "0.25 for Precision (Mostly off) means little of it says what the intent owner means; "
    "0.5 for Precision (Partly off) means most of it says what the intent owner means, and the rest adds, omits or changes something likely to affect readers; "
    "0.75 for Precision (Loosely right) means all of it says what the intent owner means, loosely in places, in ways unlikely to affect readers; "
    "1 for Precision (Exact) means all of it says exactly what the intent owner means, nothing added and nothing missing; "
    "0 for Efficiency (Hollow) means its words together carry little of the intent; "
    "0.25 for Efficiency (Thin) means its words together carry part of the intent, diluted by many that add nothing; "
    "0.5 for Efficiency (Uneven) means its words together carry most of the intent, and some dilute or blur it; "
    "0.75 for Efficiency (Dense) means its words together carry the whole intent, and a few still dilute it or imply what was not meant; "
    "1 for Efficiency (Distilled) means every word carries the best known representation to translate the intent owner's intuition to the intuition of readers (whose backgrounds match the intent's background field while being different in all other respects), without wasting the readers' attention; "
    "0 for Clarity (Opaque) means such a reader could not tell what is meant; "
    "0.25 for Clarity (Subject only) means such a reader would grasp the subject and little else; "
    "0.5 for Clarity (Must ask on some) means such a reader would understand most of it as the intent owner would want, and have to ask or guess about the rest; "
    "0.75 for Clarity (With effort) means such a reader would come to understand all of it as the intent owner would want, with effort in places; "
    "1 for Clarity (Readily) means such a reader would understand what they came to understand at first read, as the intent owner would want; "
    "weights because: ESOI's default split, half on the metric's purpose and half shared by the one problem and the one ideal of the metric's solution, with each question asking for one quality of the skill's principle 13 (precision, efficiency, clarity) so that none is rated twice, and the floor at the pass level because only all three together achieve pragmatic understanding; "
    "pass: 0.75; "
    "floor: 0.75")

AREA_OWN = "; ".join(
    f"{v} for {a} ({p}) means {a.lower()} {p.lower()} in my words"
    for a in ("Precision", "Efficiency", "Clarity")
    for v, p in ((0, "Wrong"), (0.25, "Off"), (0.5, "Half"), (0.75, "Near"), (1, "Exact")))
OWN_OBJECT = "object: one newsletter issue, as its readers meet it"


def test_writing_quality_is_a_named_scale_and_standard():
    assert rs.problem("content-quality") == "" and rs.problem("writing-quality") == ""
    assert esoi.named_scale("writing-quality").builds_on == "content-quality"
    scale = esoi.named_scale("content-quality")
    assert scale.builds_on == "" and scale.areas == ("Precision", "Efficiency", "Clarity")
    assert scale.value_of("Sound") == 0.75


def test_adaptation_with_own_object_and_every_area_passes():
    spec = f"writing-quality; {OWN_OBJECT}; {AREA_OWN}"
    assert rs.problem(spec) == ""
    scale = rs.parse(spec)
    assert scale.builds_on == "writing-quality" and scale.source == "the metric's scale text"
    assert scale.meaning(0.5, "Clarity") == "clarity half in my words"


def test_area_left_on_the_base_meanings_is_found():
    own = "; ".join(p for p in AREA_OWN.split("; ") if " for Clarity " not in p)
    clarity_base = "; ".join(p for p in rs.split_parts(rs.WRITING_QUALITY_SPEC) if " for Clarity " in p)
    found = rs.problem(f"writing-quality; {OWN_OBJECT}; {own}")
    assert "Clarity still uses the base's meanings" in found and "builds on writing-quality" in found
    assert "Precision still" not in found
    assert clarity_base  # the base does define Clarity's own levels


def test_missing_own_object_is_found():
    assert "its own `object:`" in rs.problem(f"writing-quality; {AREA_OWN}")


def test_lowering_pass_or_floor_raises():
    with pytest.raises(rs.ScaleError, match="tightens, never loosens"):
        rs.parse("writing-quality; pass: 0.5; floor: 0.5")
    assert rs.parse("writing-quality; pass: 1; floor: 0.75").pass_level == 1


def test_adding_or_removing_a_value_raises():
    with pytest.raises(rs.ScaleError, match="keeps its values"):
        rs.parse("writing-quality; 0.6 means something between")
    with pytest.raises(rs.ScaleError, match="keeps its values"):
        rs.parse("writing-quality; 0.6 for Clarity means something between")


def test_part_written_twice_in_the_adopter_raises():
    with pytest.raises(rs.ScaleError, match="written twice"):
        rs.parse("writing-quality; object: a; object: b")


def test_plain_named_scale_still_refuses_a_repeated_part():
    with pytest.raises(rs.ScaleError, match="written twice"):
        rs.parse("default; direction: higher is better; direction: higher is better")


def test_specification_quality_is_unchanged_by_becoming_an_adaptation():
    old = rs.parse(FROZEN_SPECIFICATION_QUALITY)
    new = esoi.named_scale("specification-quality")
    assert new.source == rs.SPECIFICATION_QUALITY_NAME and new.builds_on == "writing-quality"
    for field in dataclasses.fields(rs.Scale):
        if field.name not in ("source", "builds_on"):
            assert getattr(new, field.name) == getattr(old, field.name), field.name
    assert rs.problem("specification-quality") == ""


def test_csv_adaptation_builds_on_a_foundation(tmp_path):
    lines = ["value,meaning", "builds on,writing-quality", 'object,"one newsletter issue as its readers meet it"']
    for a in ("Precision", "Efficiency", "Clarity"):
        for v, p in ((0, "Wrong"), (0.25, "Off"), (0.5, "Half"), (0.75, "Near"), (1, "Exact")):
            lines.append(f"{v} for {a} ({p}),{a.lower()} {p.lower()} in my words")
    lines.append("0.5 (Partial),most of the issue has the quality")
    (tmp_path / "scale.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert rs.problem("scale.csv", tmp_path) == ""
    scale = rs.parse("scale.csv", tmp_path)
    assert scale.builds_on == "writing-quality" and scale.meaning(0.5) == "most of the issue has the quality"
    assert scale.meaning(0.25, "Efficiency") == "efficiency off in my words"


def test_writing_quality_is_unchanged_by_becoming_an_adaptation():
    old = rs.parse(FROZEN_WRITING_QUALITY)
    new = esoi.named_scale("writing-quality")
    assert new.source == rs.WRITING_QUALITY_NAME and new.builds_on == "content-quality"
    for field in dataclasses.fields(rs.Scale):
        if field.name not in ("source", "builds_on"):
            assert getattr(new, field.name) == getattr(old, field.name), field.name


def test_adaptation_of_an_adaptation_is_checked_against_the_nearest_base():
    assert rs.problem(f"content-quality; {OWN_OBJECT}; {AREA_OWN}") == ""
    # the writing base's own area meanings count as the base: keeping them is found
    kept = rs.problem(f"writing-quality; {OWN_OBJECT}")
    assert "still uses the base's meanings" in kept and "builds on writing-quality" in kept
    assert rs.problem(f"writing-quality; {OWN_OBJECT}; {AREA_OWN}") == ""
    with pytest.raises(rs.ScaleError, match="tightens, never loosens"):
        rs.parse("writing-quality; pass: 0.5; floor: 0.5")


def test_measurement_hierarchy_parses_and_chains():
    assert rs.problem("measurement-quality") == "" and rs.problem("rating-quality") == ""
    assert esoi.named_scale("measurement-quality").builds_on == ""
    assert esoi.named_scale("rating-quality").builds_on == "measurement-quality"
    assert esoi.named_scale("rating-quality").areas == ("Validity", "Reliability", "Economy")
    assert esoi.named_scale("metric-fit").builds_on == ""


def test_rate_scale_passes_and_fails():
    good = esoi.rate_scale("certainty", [("Sound", "levels checkable"), (0.75, "distinct"), ("Full", "fewest")])
    assert good.passed and good.level == 0.75 and len(good.answers) == 3 and good.scale_problem == ""
    bad = esoi.rate_scale("certainty", [(0.25, "levels vague"), (0.75, "distinct"), (1, "fewest")])
    assert not bad.passed and "floor" in bad.why
    with pytest.raises(rs.ScaleError, match="no reason"):
        esoi.rate_scale("certainty", [(1, ""), (1, "x"), (1, "y")])
    with pytest.raises(rs.ScaleError, match="answer every question"):
        esoi.rate_scale("certainty", [(1, "x")])
