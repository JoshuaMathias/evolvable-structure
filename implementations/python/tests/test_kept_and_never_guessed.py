"""What somebody says is kept as they said it, nothing is guessed that nobody said, and what doesn't belong together stands side by side."""
from __future__ import annotations

import re

import pytest
import stories
import stories_undecided as undecided
from test_stories import FIRST, SECOND, THIRD, begun, page

HIGHER, LOWER = "--higher-is-better", "--lower-is-better"
TOLD = "I spent it all on Friday night and I am ashamed"


def outcome(project, way, said, **more):
    return project.answer(said, answers=[{"for": project.line, "origin": "stated", "about": "outcome", "field": way, "answer": said, "words": said, **more}])


def went(project, way, said):
    """How each way in says a result, without a word on which way is better."""
    return {"the form": lambda: outcome(project, way, said), "attest": lambda: project.run(["attest", project.ident, way, "--result", said]),
            "answer": lambda: project.run(["answer", "weekdays", "--went", f"{project.line}:{project.token(way, 'id')}={said}", "--apply"]), "an AI": lambda: project.run(["attest", project.ident, way, "--result", said], ai=True)}


# ---- which way is better -------------------------------------------------------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("how", ["the form", "attest", "answer", "an AI"])
@pytest.mark.parametrize("said", ["8/10", "45"])
def test_which_way_is_better_is_asked_in_words_whichever_way_a_result_is_said(tmp_path, how, said):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND), kind=stories.UNSURE)
    asked = went(project, FIRST, said)[how]()
    assert project.code == 0 and "Is more or less of it better" in asked and "More of it is better" in asked and "Less of it is better" in asked
    shown = page(project) + project.run("leaderboard") + project.run("next --once")
    assert f"“{said}” on {stories.TODAY}, not counted yet, because nobody has said whether more or less of it is better" in page(project) and not re.search("counts as better|results propose|Didn't work before", shown)


def test_once_it_is_said_the_least_comes_first_and_what_waited_counts_too(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND), kind=stories.UNSURE)
    for way, said in ((FIRST, "8/10"), (SECOND, "1/10")):
        outcome(project, way, said)
    project.run(next(line for line in stories.offered(project.run("next --once")) if LOWER in line).removeprefix("esoi "))
    board = project.run("leaderboard")
    assert "not counted yet" not in page(project)
    assert stories.holds(project)["ways"][FIRST]["went"] == ["8/10"] and stories.holds(project)["ways"][SECOND]["went"] == ["1/10"]
    assert board.index("message-old-clients  ") < board.index("a-deal-with-the-gym  ") and "lower counts as better" in board
    said = project.run("next --once")
    assert "Is more or less" not in said and not re.search(rf"Didn't work before +{SECOND}", said)


def test_what_hurt_somebody_is_noted_before_anybody_says_which_way_is_better(tmp_path):
    project = begun(tmp_path, stories.COMMANDS, (FIRST, SECOND), ("choose", [FIRST], "it is near", "words"), kind=stories.UNSURE)
    project.run(["attest", project.ident, FIRST, "--result", "5", "--crossed", "one was upset", "--by", "Lina"])
    assert project.code == 0 and "one was upset" in project.run("next --once") and len(stories.offered(project.run("next --once"))) == 3


# ---- choosing in the form ------------------------------------------------------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("how", stories.HOW_CHOSEN)
def test_an_existing_way_is_chosen_by_its_number_its_id_or_its_words_and_stands_on_the_page_once(tmp_path, how):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND), ("choose", [SECOND], "it fits", how))
    applies = stories.part(page(project), "## What it applies", "\n## ")
    assert stories.holds(project)["ways"][SECOND]["is"] == "in use" and applies.count(stories.WORDS) == 1 and f"**{SECOND}**" not in applies and "Not chosen" not in applies.split(stories.OTHER_WORDS)[0]
    assert "HOW IS THIS DONE" not in project.run("next --once")


def test_words_that_fit_two_are_asked_about_and_choose_nothing(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND))
    project.answer("One more", options=[{"answer": stories.OTHER_WORDS}], answers=[{"about": "solution", "answer": "Ask at the gym", "origin": "stated", "words": "One more", "new": {"name": "Ask at the gym", "purpose": "More clients"}},
                                                                                 {"about": "way", "for": "Ask at the gym", "answer": FIRST, "origin": "suggested"}])
    before = stories.rows(project)
    project.faults = []
    said = project.answer(FIRST, choose=[FIRST])
    assert project.code == 2 and "fits 2 of them, so say which one" in said and stories.rows(project) == before


def test_a_way_that_was_ruled_out_is_no_new_option_when_it_is_chosen(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND), ("stop", FIRST, "too loud"))
    said = project.answer(FIRST, choose=[FIRST])
    assert project.code == 2 and f"esoi specs set {project.ident}:a-deal-with-the-gym archived" in said and f"**{FIRST}**" not in page(project)


# ---- how it went, in words ----------------------------------------------------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("kind", [stories.COUNTED, stories.WORKED])
def test_what_went_badly_is_kept_in_their_words_beside_the_earlier_result(tmp_path, kind):
    first = "3" if kind == stories.COUNTED else "pass"
    project = begun(tmp_path, stories.FORM, (FIRST,), ("went", FIRST, first), kind=kind)
    outcome(project, FIRST, TOLD)
    assert project.code == 0 and stories.holds(project)["ways"][FIRST]["went"] == [first] and f"“{TOLD}” on {stories.TODAY}" in stories.part(page(project), "## What it applies", "\n## ")


def test_a_fail_where_something_is_counted_is_kept_and_replaces_nothing(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST,), ("went", FIRST, "3"))
    outcome(project, FIRST, "fail")
    assert project.code == 0 and stories.holds(project)["ways"][FIRST]["went"] == ["3"] and "--instead" not in project.run("next --once") and "“fail”" in page(project)


def test_what_is_said_of_a_way_that_was_stopped_is_kept_too(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND), ("stop", FIRST, "too loud"))
    outcome(project, FIRST, TOLD)
    assert project.code == 0 and TOLD in page(project) and TOLD not in project.run("next --once")


def test_the_latest_thing_that_was_said_is_shown_by_its_day(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST,))
    project.run(["answer", project.ident, f"How it went with {FIRST} on 2026-01-05: {TOLD}", "--apply"])
    project.run(["attest", project.ident, FIRST, "--result", "3", "--on", "2026-01-02"])
    assert f"How it went last: “{TOLD}” on 2026-01-05\n" in page(project)
    project.run(["attest", project.ident, FIRST, "--result", "4", "--on", "2026-01-07"])
    assert "How it went last: 4 on 2026-01-07\n" in page(project)


@pytest.mark.parametrize("said, typed", [("3200 euros", ["3200"]), ("6 hours", ["6"]), ("6:30", ["6.5", "390"]), ("8 of 10 nights", ["8/10"])])
def test_an_amount_with_a_unit_is_kept_and_what_to_type_is_offered(tmp_path, said, typed):
    project = begun(tmp_path, stories.FORM, (FIRST,), kind=stories.UNSURE)
    offers = [line for line in stories.offered(outcome(project, FIRST, said)) if "meaning" not in line]
    assert [re.search(r"(?:--result |=)(\S+)", line)[1] for line in offers] == typed
    asked = project.run(offers[0].removeprefix("esoi "))      # the number stands now, and what is still open about it is asked, once
    assert "Is more or less of it better" in asked and f"--result {typed[0]} " in asked and said in page(project)


def test_what_is_offered_to_type_is_only_what_is_taken_as_a_result_there(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST,), ("went", FIRST, "4/10"))
    offers = "\n".join(stories.offered(outcome(project, FIRST, "6:30")))
    assert "=6.5" not in offers and "=390" not in offers and "=pass" in offers


def test_a_number_that_waited_does_not_hide_the_harm_of_the_same_day(tmp_path):
    project = begun(tmp_path, stories.COMMANDS, (FIRST,), ("went", FIRST, "8/10"), ("harm", FIRST, "one was upset", "2/10"), ("better", "higher", FIRST, "8/10"))
    last = next(line for line in page(project).splitlines() if "How it went last" in line)
    assert "8/10" in last and "2/10" in last


def test_last_time_is_the_last_time_of_the_way_that_is_handed_over(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND), ("went", SECOND, "3"), ("went", FIRST, "7"), ("choose", [SECOND], "it fits", "words"))
    last = re.search(r"Last time +(.+)", project.run("next --once"))[1]
    assert last.startswith("3 on")


@pytest.mark.parametrize("ways", [(FIRST,), (FIRST, SECOND)])
def test_what_is_done_for_good_is_not_handed_over_again_until_it_is_chosen_again(tmp_path, ways):
    project = begun(tmp_path, stories.FORM, ways, *([("choose", [FIRST], "it fits", "words")] if len(ways) > 1 else []), ("went", FIRST, "3"))
    project.run(next(line for line in stories.offered(project.run("next --once")) if "done: " in line).removeprefix("esoi "))
    said = project.run("next --once")
    assert project.code == 0 and not re.search(rf"How to do it +{FIRST}", said) and ("NOTHING IS LEFT TO DO" in said) == (len(ways) == 1) and "nothing more of it is left to do" in page(project)
    project.answer(FIRST, choose=[FIRST])
    assert re.search(rf"How to do it +{FIRST}", project.run("next --once"))
    assert project.run(["answer", project.ident, "done: nothing like it", "--apply"]) and project.code == 2


# ---- several intents, and somebody who hasn't decided -------------------------------------------------------------------------------------------------------------------------------------------

def test_intents_that_have_nothing_to_do_with_each_other_stand_side_by_side(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST,), ("intent", "Sleep better"), ("intent", "See my daughter more"))
    its = (project.root / "esoi" / "sleep-better" / "README.md").read_text(encoding="utf-8")
    for one, others in ((page(project), ("Sleep better", "See my daughter more")), (its, ("Weekdays", "See my daughter more"))):
        beside = stories.part(one, "## Beside it", "\n## ")
        assert all(f"[{name}]" in beside for name in others) and "sub-intent" not in one and "What this consists of" not in one and "arises as" not in one
    assert "carry it out" not in project.run("next sleep-better --once") and "Weekdays" not in stories.part(its, "## Already decided", "\n## ")


def test_whether_one_intent_helps_another_has_a_no_that_stays(tmp_path):
    project = begun(tmp_path, stories.COMMANDS, (FIRST,))
    project.run('intent add "Sleep better" --vision "I sleep" --by person --apply')
    for kind, text in (("problem", "I lie awake"), ("solution", "Read a book")):
        project.run(["specs", "add", "sleep-better", kind, text, "--apply"])
    asked = project.run("next sleep-better --all")
    assert "No, Sleep better stands on its own" in asked
    project.run("place sleep-better --solution none --apply")
    assert project.code == 0 and "carry it out" not in project.run("next sleep-better --all") and "## Beside it" in page(project) and "One level below" not in page(project)


def test_what_was_only_suggested_says_so_until_its_owner_takes_it_and_every_option_is_shown(tmp_path):
    place = undecided.Place(tmp_path / "p", stories.FORM, list(undecided.OPTIONS[:3]))
    assert f"{undecided.VISION} (a draft" in page(place) and all(f"**{one}**" in page(place) for one in undecided.OPTIONS[:3])
    place.reply("All good", keep="all")
    assert undecided.VISION in page(place) and "a draft" not in page(place)
    place.reply("Nothing until spring", choose=["Nothing until spring"])
    assert "**Nothing until spring**\n  - Chosen. How to do it is still open" in page(place)


def test_not_now_stays_until_its_day_or_until_they_choose(tmp_path):
    place = undecided.Place(tmp_path / "p", stories.FORM, list(undecided.OPTIONS[:2]))
    place.reply("Leave me alone with it until spring", choose=[f"not before {stories.LATER}"])
    for ai in (False, True):
        said = place.run(f"next {undecided.INTENT} --once", ai=ai)
        assert "NOT NOW, YOU SAID" in said and stories.LATER in said and "?" not in said and all(one in said for one in undecided.OPTIONS[:2])
    assert f"left open until {stories.LATER}" in page(place)
    place.reply("I'll go for a weekend", choose=[undecided.OPTIONS[1]])
    assert "NOT NOW" not in place.run(f"next {undecided.INTENT} --once") and "left open" not in page(place)
