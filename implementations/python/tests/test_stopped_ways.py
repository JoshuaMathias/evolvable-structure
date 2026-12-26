"""A way that crossed a line is stopped until somebody decides: it is no decision of a person, and what to do is said both for when somebody was harmed and for when nobody was."""
import pytest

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
    note(shop, "Ask ten customers", "3/10", "--nothing-crossed")
    said = shop("select", "--promote", "find-buyers")[1]
    assert "the only one left to choose" not in said and "Not tried yet: tuesday-market-in-working-hours-only" in said


@pytest.mark.parametrize("what", ["one child fell ill", "evening work"])
def test_whether_somebody_was_harmed_is_not_guessed_so_both_cases_are_named(shop, what):
    said = note(shop, "Tuesday market", "9/10", "--crossed", what)
    assert "If somebody was harmed, don't go on with it in any form" in said and "If nobody was" in said and "esoi new implementation find-buyers" in said


def test_a_line_crossed_by_the_way_in_use_offers_the_change_too(shop):
    shop("override", "find-buyers", "--implementation", "tuesday-market", "--why", "closer", "--by", "Ana", "--apply")
    note(shop, "Tuesday market", "9/10", "--crossed", "evening work")
    assert selected(shop) == "tuesday-market" and "Change it, if nobody was harmed: esoi new implementation find-buyers" in shop("check")[1] and "change it?" in shop("next")[1]


@pytest.mark.parametrize("words", ["no one", "nobody", "nothing", "nobody was hurt", "nobody asked them"])
def test_a_harm_in_words_that_may_say_none_is_asked_about_and_not_kept(shop, words):
    code, said = shop("attest", "find-buyers", "Tuesday market", "--result", "8/10", "--crossed", words)
    assert code == 2 and "1 No, nothing happened:" in said and "--nothing-crossed" in said and "2 Yes" in said and not list(shop.root.rglob("results.csv"))


def test_a_way_that_was_chosen_although_it_crossed_a_line_can_be_what_somebody_did(shop):
    note(shop, "Tuesday market", "9/10", "--crossed", "evening work")
    shop("override", "find-buyers", "--implementation", "tuesday-market", "--why", "they agreed", "--by", "Ana", "--apply")
    note(shop, "Ask ten customers", "3/10", "--nothing-crossed")
    from esoi.optimization.keep_metric_record import specify_acts
    from esoi.structure.intent_registry import config as config_module, registry
    config = config_module.load(shop.root)
    loaded = registry.load(config)
    act = specify_acts.go_and_try_act(config, loaded, next(r for r in loaded.every_solution() if r["solution_id"] == "find-buyers"))
    assert list(act["ways"].values()).count("Tuesday market") == 1 and len(act["ways"]) == 2
