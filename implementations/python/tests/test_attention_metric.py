"""The overall metric reads what separate judges said: half for the purpose, half for what else the help should do; it counts a pass only from one whole run, and says when the guidance changed since."""
import json

import pytest

import test_components  # noqa: F401  (puts the evaluation components on the path)
from attention_where_it_matters import interface, score

PERSON = {"who": "Baker", "about": "x", "asks": "a", "later": "l", "usual_way": "u", "doubt": "d"}


def level(number, **other):
    return {**dict.fromkeys(interface.WEIGHTS, number), **other}


@pytest.fixture
def kept(tmp_path, monkeypatch):
    monkeypatch.setattr(interface, "HERE", tmp_path)

    def write(run="r1", guide=None, count=30, **ratings):
        said = {f"P-{n:03d}": {"perspective": {**PERSON, "who": f"Baker {n}"}, "guide": guide or interface.guide_now(), "run": run if n > 1 else "r1", "feedback": "I would use it.",
                               "ratings": {"esoi": level(0.75, **ratings), "plain": level(0.5), "generic": level(0)}} for n in range(1, count + 1)}
        (tmp_path / "judgements.json").write_text(json.dumps(said))
        answer = {"message": "Ring them.", "kept": ""}
        (tmp_path / "answers.json").write_text(json.dumps({i: {"esoi": {"first": answer, "second": answer}, "plain": {"first": answer, "second": answer}} for i in said}))
    return write


def rate(helper, n=1):
    return score.score_case(interface.reader(helper), {"kind": "perspective", "args": {**PERSON, "who": f"Baker {n}"}})


def test_half_is_the_purpose_and_likely_passes(kept):
    kept()
    assert rate("esoi")["ok"] and not rate("plain")["ok"] and rate("generic")["value"] == 0
    kept(ready=0.5)
    assert rate("esoi")["value"] == 0.725 and not rate("esoi")["ok"]
    assert interface.value(level(0, purpose=1)) == 0.5


def test_nobody_judged_is_an_error_and_never_a_zero(kept):
    kept(count=1)
    with pytest.raises(interface.NotJudged):
        rate("esoi", 2)


def test_help_given_with_an_earlier_guide_says_so(kept):
    kept(guide="old")
    assert "earlier guide" in rate("esoi")["note"] and score.aggregate([rate("esoi")])["with_an_earlier_guide"] == 1


@pytest.mark.parametrize("given,broken", [({}, False), ({"run": "r2"}, True), ({"count": 29}, True)])
def test_thirty_count_only_when_judged_in_one_run(kept, given, broken):
    kept(**given)
    out = score.score_case(interface.reader("esoi"), {"kind": "limits", "args": {"check": "one-run"}})
    assert out["ok"] is not broken


def test_the_hundred_differ_and_the_first_thirty_are_the_ones_a_sample_of_thirty_takes():
    from pathlib import Path

    from esoi.optimization.measurement_harness import case_loading
    cases = json.loads((Path(score.__file__).parent / "cases.json").read_text(encoding="utf-8"))
    people = [case for case in cases if case["kind"] == "perspective"]
    assert len(people) == 100 == len({case["args"]["who"] for case in people}) and len({case["area"] for case in people}) == 13
    taken = case_loading.stratified_sample(cases, 30)
    assert {case["id"] for case in taken} == {f"P-{n:03d}" for n in range(1, 31)}
