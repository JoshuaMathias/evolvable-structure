"""Rating scale values: the certainty scale, levels given as text or number, and a computed number's level."""
import pytest

import esoi
from esoi.optimization.leaderboard import rating_scale
from esoi.optimization.leaderboard.rating_scale import ScaleError

LOWER = ("construct: how slow it is; object: one run; domain: its timing; levels because: three speeds change what is chosen; "
         "direction: lower is better; 10 (Slow) means over ten seconds; 5 (Fair) means about five seconds; 1 (Fast) means about one second")


def test_the_certainty_scale_parses_prints_and_passes_the_standard():
    assert rating_scale.problem("certainty") == ""
    scale = esoi.named_scale("certainty")
    assert scale.values == [0, 0.25, 0.5, 0.75, 1] and scale.pass_level == 0.75 and scale.floor_level == 0.75 and scale.questions == ()
    assert [scale.name_of(v) for v in scale.values] == ["Open", "Guessing", "Between a few", "Leaning", "Decided"]
    text = scale.text()
    assert "1 Decided" in text and "n/a Unseen" in text and "exploration finds candidates" in text and "Research Question" not in text
    assert not any(";" in meaning or "(" in meaning or chr(0x2014) in meaning for _, meaning in scale.levels)


def test_a_name_that_is_not_a_scale_is_refused():
    with pytest.raises(ScaleError):
        esoi.named_scale("no-such-scale")


def test_value_of_takes_a_number_a_numeric_string_or_a_phrase_in_any_case():
    scale = esoi.named_scale("certainty")
    assert scale.value_of(0.75) == 0.75 and scale.value_of(1) == 1.0 and scale.value_of("0.5") == 0.5
    assert scale.value_of("Leaning") == 0.75 and scale.value_of("  between   A FEW ") == 0.5 and scale.value_of("decided") == 1.0
    assert scale.value_of("n/a") == "n/a" and scale.value_of("N/A ") == "n/a" and scale.value_of("unseen") == "n/a"
    assert isinstance(scale.value_of("1"), float)


@pytest.mark.parametrize("bad", [0.6, "0.6", "maybe", "", None, True, float("nan")])
def test_value_of_refuses_an_undefined_value_and_names_the_levels(bad):
    with pytest.raises(ScaleError) as error:
        esoi.named_scale("certainty").value_of(bad)
    assert "0.75 Leaning" in str(error.value) and "n/a Unseen" in str(error.value)


def test_a_scale_with_no_n_a_refuses_it_and_one_without_phrases_takes_numbers():
    with pytest.raises(ScaleError):
        rating_scale.parse(LOWER).value_of("n/a")
    plain = rating_scale.parse("default")
    assert plain.value_of("0.75") == 0.75 and plain.name_of(0.75) == ""


def test_level_at_reads_a_computed_number_as_the_highest_level_it_reaches():
    scale = esoi.named_scale("specification-quality")
    assert scale.level_at(0.75) == 0.75 and scale.level_at(0.6875) == 0.5 and scale.level_at(1) == 1 and scale.level_at(0.0) == 0
    assert scale.name_of(scale.level_at(0.6875)) == "Partial"
    with pytest.raises(ScaleError):
        scale.level_at(-0.1)
    with pytest.raises(ScaleError):
        scale.level_at(float("nan"))


def test_level_at_follows_a_lower_is_better_scale():
    scale = rating_scale.parse(LOWER)
    assert scale.level_at(5) == 5 and scale.level_at(3) == 5 and scale.level_at(0.5) == 1 and scale.level_at(7) == 10 and scale.level_at(1) == 1
    with pytest.raises(ScaleError):
        scale.level_at(11)


def test_answers_accept_a_phrase_or_a_number_and_store_the_number():
    scale = esoi.named_scale("certainty")
    by_phrase = rating_scale.answer(scale, "How sure?", 1.0, "Leaning", "prefers it")
    by_number = rating_scale.answer(scale, "How sure?", 1.0, 0.75, "prefers it")
    assert by_phrase.level == by_number.level == 0.75 and by_phrase.phrase == "Leaning" and by_phrase.meaning == by_number.meaning
    given = rating_scale.answers(scale, [("a", 1.0), ("b", 1.0)], [("Decided", "chose"), ("n/a", "AI draft")])
    assert [g.level for g in given] == [1.0, "n/a"] and not given[1].scored
    with pytest.raises(ScaleError):
        rating_scale.answer(scale, "How sure?", 1.0, "very", "x")


def test_a_certainty_rating_is_safe_to_act_on_from_leaning_up():
    scale = esoi.named_scale("certainty")
    assert all(rating_scale.passes(scale, [rating_scale.answer(scale, "q", 1.0, level, "why")])[0] for level in ("Decided", "Leaning"))
    assert not any(rating_scale.passes(scale, [rating_scale.answer(scale, "q", 1.0, level, "why")])[0] for level in ("Between a few", "Guessing", "Open", "n/a"))
    assert "safe to act on" in scale.meaning(0.75) and "lower the level the higher the priority" in scale.levels_because


def test_by_priority_puts_n_a_first_then_the_lowest_certainty():
    assert rating_scale.by_priority([1.0, 0.5, "n/a", 0, 0.75, 0.25]) == ["n/a", 0, 0.25, 0.5, 0.75, 1.0]
    scale = esoi.named_scale("certainty")
    answers = [rating_scale.answer(scale, q, 1.0, level, "why") for q, level in (("a", "Decided"), ("b", "Open"), ("c", "n/a"), ("d", "Open"))]
    assert [a.question for a in rating_scale.by_priority(answers, key=lambda a: a.level)] == ["c", "b", "d", "a"]
