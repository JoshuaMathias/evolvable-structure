"""A way that crossed a line is stopped until somebody decides: it is no decision of a person, and the same way without what crossed the line can be tried, unless somebody was hurt."""
import pytest

from esoi.optimization.leaderboard.noted_by_hand import changed_way
from test_noted_by_hand import answered, bread, measured, note, selected  # noqa: F401


@pytest.fixture
def shop(bread):  # noqa: F811
    return answered(measured(bread, "Share of people asked who buy"), often="every day") or bread


def page(project):
    return (project.root / "esoi" / "README.md").read_text(encoding="utf-8")


def part(text, heading):
    return text.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0] if f"## {heading}\n" in text else ""


def test_it_stands_apart_from_what_somebody_decided(shop):
    note(shop, "Tuesday market", "9/10", "--crossed", "evening work")
    said = page(shop)
    assert "Tuesday market, because: evening work" in part(said, "Stopped until somebody decides") and "evening work" not in part(said, "Already decided")
    assert "Stopped until somebody decides: Tuesday market" in shop("find", "Tuesday market")[1]
    assert shop("override", "find-buyers", "--ruled-out", "Tuesday market", "--why", "nobody wants evenings", "--by", "Ana", "--apply")[0] == 0
    said = page(shop)
    assert part(said, "Stopped until somebody decides") == "" and "nobody wants evenings" in part(said, "Already decided")


def test_the_changed_way_is_offered_and_then_counted_among_what_is_left(shop):
    said = note(shop, "Tuesday market", "9/10", "--crossed", "evening work")
    offer = 'esoi new implementation find-buyers "Tuesday market, WHAT YOU CHANGE SO THAT IT CAN\'T HAPPEN AGAIN" --apply'
    assert offer in said and offer in shop("next")[1]
    shop("new", "implementation", "find-buyers", "Tuesday market, in working hours only", "--apply")
    note(shop, "Ask ten customers", "3/10", "--crossed", "nothing")
    said = shop("select", "--promote", "find-buyers")[1]
    assert "the only one left to choose" not in said and "Not tried yet: tuesday-market-in-working-hours-only" in said


def test_after_harm_to_people_only_stopping_is_offered(shop):
    said = note(shop, "Tuesday market", "9/10", "--crossed", "one child fell ill")
    assert "don't go on with it in any form" in said and "esoi new implementation" not in said and "WHAT YOU CHANGE" not in shop("next")[1]


@pytest.mark.parametrize("what, commands", [("one patient fell", 0), ("a neighbour was hurt", 0), ("evening work", 1), ("a month without pay", 1), ("sales fell short", 1)])
def test_harm_is_read_from_the_words(what, commands):
    assert len(changed_way("s", "A way", what)) == 1 + commands


def test_a_line_crossed_by_the_way_in_use_offers_the_change_too(shop):
    shop("override", "find-buyers", "--implementation", "tuesday-market", "--why", "closer", "--by", "Ana", "--apply")
    note(shop, "Tuesday market", "9/10", "--crossed", "evening work")
    assert selected(shop) == "tuesday-market" and "Change it: esoi new implementation find-buyers" in shop("check")[1] and "change it?" in shop("next")[1]
