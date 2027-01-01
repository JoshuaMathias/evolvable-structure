import json

import pytest

import esoi
from esoi.optimization.provide_measuring_solutions.measuring.perspective_coverage.interface import OTHER, QUESTION, Argument, Voice, chance_of_new, coverage, next_kind, prompt, read

USES, KINDS = ["plan a week", "plan a year"], ["technical", "business", "new to it"]


def everyone(**more):
    """Three voices of three kinds who found the same, over both uses."""
    return [Voice(kind, kind, tuple(USES), ("no example",), **more) for kind in KINDS]


def test_complete_when_every_kind_is_heard_and_nothing_stands():
    found = coverage(USES, KINDS, everyone(), second_look=USES + KINDS)
    assert found.complete and found.share == 1 and found.chance_of_new == 0 and not found.why and not found.next_kind


def test_a_short_list_of_voices_no_longer_gets_a_full_score():
    found = coverage(USES, KINDS, everyone()[:1])
    assert not found.complete and found.share == pytest.approx(3 / 5) and found.missing_kinds == ("business", "new to it") and found.next_kind == "business"


def test_lists_nobody_checked_are_never_complete_however_short():
    alone = coverage(["cook"], ["home cook"], [Voice("me", "home cook", ("cook",))])
    assert alone.share == 1 and not alone.complete and "nobody else has looked" in alone.why[0]
    looked = coverage(["cook"], ["home cook"], [Voice("me", "home cook", ("cook",))], second_look=["home cook", "someone with an allergy"])
    assert looked.unlisted == ("someone with an allergy",) and not looked.complete


@pytest.mark.parametrize("given", [{"second_look": "guest"}, {"uses": "cook"}, {"perspectives": "cook"}])
def test_one_text_is_not_a_list_of_kinds(given):
    with pytest.raises(ValueError, match="not one text"):
        esoi.run("measure-perspective-coverage", {"uses": USES, "perspectives": KINDS, "heard": [], **given})


def test_a_second_look_that_names_nothing_was_none():
    assert not coverage(USES, KINDS, everyone(), second_look=[]).complete


def test_no_findings_is_not_nothing_new():
    silent = [Voice(k, k, tuple(USES)) for k in KINDS]
    assert chance_of_new(silent) is None and not coverage(USES, KINDS, silent, new_enough=0.1, second_look=KINDS).complete


def test_one_text_is_not_a_list_of_findings():
    with pytest.raises(ValueError, match="list"):
        esoi.run("measure-perspective-coverage", {"uses": USES, "perspectives": KINDS, "heard": [{"who": "a", "kind": "business", "found": "no timings"}]})


def test_only_a_missing_voice_sends_one_to_hear_another():
    found = coverage(USES, KINDS, everyone(argues=Argument("paper", "seen")), second_look=KINDS)
    assert not found.complete and found.standing and found.next_kind == ""


def test_uses_are_covered_as_well_as_perspectives():
    found = coverage(USES, KINDS, [Voice(k, k, ("plan a week",), ("no example",)) for k in KINDS])
    assert found.missing_uses == ("plan a year",) and not found.missing_kinds and not found.complete


@pytest.mark.parametrize("argument,stands", [
    (Argument("pen and paper", "took half the time in three tries"), True), (Argument("pen and paper"), False), (Argument("pen and paper", "None."), False),
    (Argument("pen and paper", "took half the time", "compared"), False), (Argument("pen and paper", "took half the time", "disproved"), False)])
def test_an_argument_stands_while_evidence_justifies_it_and_nothing_answers_it(argument, stands):
    found = coverage(USES, KINDS, everyone(argues=argument), second_look=KINDS)
    assert bool(found.standing) == stands and found.complete == (not stands)


def test_an_argument_is_answered_only_by_comparison_or_evidence():
    with pytest.raises(ValueError):
        Argument("pen and paper", "x", "we disagree")


def test_a_voice_that_fits_nowhere_says_the_list_lacks_a_kind():
    found = coverage(USES, KINDS, everyone() + [Voice("a judge", OTHER, ("plan a week",), ("no example",))])
    assert found.fits_nowhere == ("a judge",) and not found.complete
    with pytest.raises(ValueError, match="legal"):
        coverage(USES, KINDS, [Voice("a judge", "legal", ("plan a week",))])


def test_the_chance_of_something_new_falls_as_findings_repeat():
    fresh = [Voice(str(n), "technical", (), (f"only {n}",)) for n in range(4)]
    mixed = fresh[:1] + [Voice(str(n), "technical", (), ("shared", "both")) for n in range(1, 4)]
    assert chance_of_new(fresh) == 1 and 0 < chance_of_new(mixed) < 0.2 and chance_of_new(fresh[:1]) is None


def test_what_is_new_is_shown_and_decides_only_when_asked_to():
    voices = [Voice(k, k, tuple(USES), (f"only {k}",)) for k in KINDS]
    assert coverage(USES, KINDS, voices, second_look=KINDS).complete and coverage(USES, KINDS, voices).chance_of_new == 1
    strict = coverage(USES, KINDS, voices, new_enough=0.1, second_look=KINDS)
    assert not strict.complete and strict.next_kind == "technical" and "would be new" in strict.why[0]


def test_next_is_the_kind_heard_least():
    voices = everyone()
    assert next_kind(KINDS, voices[:2]) == "new to it" and next_kind(KINDS, []) == "technical" and next_kind(KINDS, voices + voices[:1]) == "business"


def test_the_question_is_asked_and_its_answer_read():
    asked = prompt("a baker", "A way to plan", ["a calendar"])
    assert QUESTION in asked and "a calendar" in asked
    voice = read('Sure: {"option": "a wall list", "evidence": "used it for ten years", "found": ["no example", ""]}', "a baker", "new to it", USES)
    assert voice.argues.stands and voice.found == ("no example",) and read('{"option": "", "evidence": "", "found": []}', "x", "business").argues is None
    for bad in ("no", '{"found": []}', '{"option": "", "found": "a"}'):
        with pytest.raises(ValueError):
            read(bad, "x", "business")


def test_it_runs_through_its_solution():
    heard = [{"who": k, "kind": k, "uses": USES, "found": ["no example"], "argues": {"option": "paper", "evidence": "seen"}} for k in KINDS]
    given = json.loads(json.dumps({"uses": USES, "perspectives": KINDS, "heard": heard}))
    found = esoi.run("measure-perspective-coverage", given)
    assert found["share"] == 1 and not found["complete"] and len(found["standing"]) == 3
