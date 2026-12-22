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


def test_only_a_refusal_is_read_twice():
    def model(*replies):
        left, asked = list(replies), []
        return (lambda prompt: asked.append(prompt) or left.pop(0)), asked
    ask, asked = model(reply(1, 1))
    assert sf.rate(BRIEF, ask).passed and len(asked) == 1
    ask, asked = model(reply(0.5, 1), reply(0.75, 1))
    assert sf.rate(BRIEF, ask).passed and len(asked) == 2
    ask, asked = model(reply(0.25, 1), reply(0.5, 1))
    assert sf.rate(BRIEF, ask).level("Belongs") == 0.25 and len(asked) == 2
    ask, asked = model(reply(0.5, 1))
    assert not sf.rate(BRIEF, ask, confirm_refusal=False).passed and len(asked) == 1


def test_a_near_tie_goes_to_the_better_structure_once_it_is_proven():
    kept, better = sf.Contender("kept", 4, rated(0.75, 0.75)), rated(1, 0.75)
    assert sf.settle([kept, sf.Contender("new", 4, better)], "kept").in_use == "new"
    lower = sf.settle([kept, sf.Contender("new", 2, better)], "kept")
    assert (lower.in_use, lower.direction) == ("kept", "new")
    assert sf.settle([kept, sf.Contender("new", 4, rated(0.75, 0.75))], "kept").in_use == "kept"      # an equal fit changes nothing
    assert sf.settle([kept, sf.Contender("new", 4)], "kept").in_use == "kept"                         # nor does one nobody rated
    failing = sf.settle([sf.Contender("kept", 4, rated(0.25, 1)), sf.Contender("new", 4, rated(0.5, 1))], "kept")
    assert failing.in_use == "kept"                                                                     # neither passes
    assert sf.settle([sf.Contender("kept", 4, rated(0.25, 1)), sf.Contender("new", 4, rated(0.75, 0.75))], "kept").in_use == "new"


def test_the_cases_name_no_adopter_and_state_a_whole_brief():
    assert all(not sf.Brief(**c["args"]).lacks() for c in CASES)
    assert {c["kind"] for c in CASES} == {"mistake", "sound"}
    assert sum(c["heldout"] for c in CASES) >= 8


def test_the_arm_returns_the_prompt_when_no_model_is_given():
    from dataclasses import asdict
    out = sf.TwoQuestionsOneCall().measure(asdict(BRIEF))
    assert not out["rated"] and "Misplaced" in out["prompt"]
    assert sf.TwoQuestionsOneCall().measure(asdict(BRIEF), lambda prompt: reply(1, 1))["passed"]
