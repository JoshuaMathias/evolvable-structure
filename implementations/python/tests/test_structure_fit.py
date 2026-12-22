"""Measure structure fit: the scale meets the standard, every principle is applied somewhere, a rating is spent only where it can change something, and near ties are settled without touching a score. No model is called."""
import json
import re
from pathlib import Path

import pytest

from esoi.optimization.leaderboard import rating_scale
from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import interface as sf

ROOT = Path(__file__).resolve().parents[3]
CASES = json.loads((Path(__file__).parents[1] / "evaluation/components/measure_structure_fit/cases.json").read_text(encoding="utf-8"))
BRIEF = sf.Brief("a change", "library: general", "a solution", "a priority", "nothing found for: a change")


def rated(belongs, builds):
    return sf.fit([(belongs, "why"), (builds, "why")])


def reply(belongs, builds):
    return "Here it is: " + json.dumps({"parts": "one", "Belongs": {"reason": "r", "level": belongs}, "Builds": {"reason": "r", "level": builds}})


def test_the_scale_meets_the_standard_and_orders_belongs_first():
    assert rating_scale.problem("structure-fit") == ""
    values = sf.scale().values
    ordered = sorted(((a, b) for a in values for b in values), key=lambda pair: rated(*pair).score)
    assert ordered == sorted(ordered)                         # one number, and no level of Builds outweighs one of Belongs
    assert rated(0.75, 0.75).passed and not rated(1, 0.5).passed and not rated(0.5, 1).passed and not rated("n/a", 1).passed


def test_every_principle_is_applied_and_its_checks_exist():
    assert [p.number for p in sf.PRINCIPLES] == list(range(1, 14))
    assert all(p.checks or p.rated_by for p in sf.PRINCIPLES)
    from esoi.structure.intent_registry import config
    from esoi.structure.structure_check import rules
    assert {c for p in sf.PRINCIPLES for c in p.checks} <= set(rules.summaries(config.load(ROOT)))


def test_the_page_says_what_the_table_in_code_says():
    page = (ROOT / "docs/how-to/judge-structure-fit.md").read_text(encoding="utf-8")
    for p in sf.PRINCIPLES:
        row = next(line for line in page.splitlines() if line.startswith(f"| {p.number} ")).split("|")
        assert tuple(re.findall(r"S\d+", row[2])) == p.checks
        assert p.rated_by in row[3]
    held = sf.scale()
    assert all(f"| {held.phrase(v, 'Belongs')} | {held.phrase(v, 'Builds')} |" in page for v in held.values)


def test_a_rating_is_spent_only_where_it_can_change_something():
    assert not sf.worth_rating()[0]
    assert sf.worth_rating(within_noise=True, brief=BRIEF)[0] and sf.worth_rating(creates_structure=True, brief=BRIEF)[0]
    assert "S19" in sf.worth_rating(creates_structure=True, findings=["S19 part: names no solution"])[1]
    assert sf.worth_rating(creates_structure=True, findings=["S46 name: is an id"])[0]      # it bears on the text, which its own rating judges
    unsearched = sf.Brief("a change", "library: general", "a solution", "a priority", "")
    assert "exists" in sf.worth_rating(creates_structure=True, brief=unsearched)[1]


def test_a_reply_is_read_or_is_a_failed_call():
    assert sf.read(reply(1, 0.75)).passed
    for bad in ("no json", reply(0.6, 1), json.dumps({"Belongs": {"level": 1, "reason": "r"}})):
        with pytest.raises(ValueError):
            sf.read(bad)


def test_a_rating_is_one_call_and_a_brief_with_a_part_missing_is_none():
    asked = []
    ask = lambda text: asked.append(text) or reply(0.5, 1)      # noqa: E731
    assert not sf.rate(BRIEF, ask).passed and not sf.rate(BRIEF, ask, sf.defined_levels_prompt).passed
    assert len(asked) == 2 and "Misplaced" not in asked[0] and "Misplaced" in asked[1]
    assert all(question in text for text in asked for question, _ in sf.scale().questions)
    with pytest.raises(ValueError):
        sf.rate(sf.Brief("a change", "library: general", "a solution", "a priority", ""), ask)
    assert len(asked) == 2


def near(name, score, fit=None, tier=4, below=False):
    return sf.Contender(name, tier, fit, score, below)


def test_the_higher_score_wins_unless_a_lower_one_with_better_structure_is_within_the_noise():
    good, better, bad = rated(0.75, 0.75), rated(1, 0.75), rated(0.25, 1)
    kept = near("kept", 0.90, good)
    assert sf.settle([near("new", 0.91, good), kept], "kept", 0.05).in_use == "new"                        # the higher score wins, however small its lead
    assert sf.settle([near("new", 0.91, better), kept], "kept", None).in_use == "new"
    top = near("top", 0.92, good)
    assert sf.settle([top, near("lower", 0.90, better)], "top", 0.05).in_use == "lower"                    # better structure within the noise
    assert sf.settle([top, near("lower", 0.90, better)], "top", 0.01).in_use == "top"                      # the lead is wider than the noise
    assert sf.settle([top, near("lower", 0.90, better, below=True)], "top", 0.05).in_use == "top"          # the higher one is significantly better
    unmeasured = sf.settle([top, near("lower", 0.90, better)], "top", None)
    assert unmeasured.in_use == "top" and "could not be applied" in unmeasured.why
    unrated = sf.settle([top, near("lower", 0.90)], "top", 0.05)
    assert unrated.in_use == "top" and "not rated" in unrated.why
    assert sf.settle([top, near("lower", 0.90, good)], "top", 0.05).in_use == "top"                        # an equal fit changes nothing
    assert sf.settle([near("top", 0.92, bad), near("lower", 0.90, rated(0.5, 1))], "top", 0.05).in_use == "top"   # the gate: a failing one never wins from below
    assert sf.settle([near("top", 0.92, bad), near("lower", 0.90, good)], "top", 0.05).in_use == "lower"
    proving = sf.settle([top, near("lower", 0.90, better, tier=2)], "top", 0.05)
    assert (proving.in_use, proving.direction) == ("top", "lower")
    assert sf.settle([near("a", 0.9, good), near("b", 0.9, better)], "a", None).in_use == "b"               # structure separates equal scores


def test_the_cases_name_no_adopter_and_state_a_whole_brief():
    assert all(not sf.Brief(**c["args"]).lacks() for c in CASES)
    assert {c["kind"] for c in CASES} == {"mistake", "sound"}
    assert sum(c["heldout"] for c in CASES) >= 8


def test_the_arm_returns_the_prompt_when_no_model_is_given():
    from dataclasses import asdict
    out = sf.TwoQuestionsOneCall().measure(asdict(BRIEF))
    assert not out["rated"] and "Belongs" in out["prompt"]
    assert sf.TwoQuestionsOneCall().measure(asdict(BRIEF), lambda prompt: reply(1, 1))["passed"]
