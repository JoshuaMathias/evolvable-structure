"""What ESOI holds, shows and offers after every step of a story, whichever way it was told (``stories``). A few steps with fixed seeds here; ``--stories 300`` plays that many longer ones, in a few processes and with seeds of their own."""
from __future__ import annotations

import multiprocessing
import os
import random
from collections import Counter
from pathlib import Path

import stories
import stories_undecided

STEPS = 7      # of each long story


def mismatches(found) -> str:
    return "\n".join([f"{count} {cause}" for cause, count in Counter(cause for cause, _ in found).most_common()] + [detail[:3000] for _, detail in sorted(found, key=lambda one: len(one[1]))[:3]])


def told(place) -> list:
    root, seed, steps = place
    os.environ["ESOI_REUSE_DIR"] = str(root / "outputs")
    return stories.play(root, seed, steps)[1] + stories_undecided.play(root / "undecided", seed, steps)[1]


def test_a_story_told_in_the_form_by_commands_and_at_a_terminal_leaves_the_same_and_shows_what_happened(tmp_path):
    found = [one for seed, steps in ((8, 2), (16, 2)) for one in stories.play(tmp_path / str(seed), seed, steps)[1]]
    assert not found, mismatches(found)


def test_a_story_of_somebody_who_has_not_decided_shows_every_option_and_keeps_not_now(tmp_path):
    found = stories_undecided.play(tmp_path, 3, 3)[1]
    assert not found, mismatches(found)


def test_many_long_stories(tmp_path, request):
    many = request.config.getoption("--stories")
    if not many:
        import pytest
        pytest.skip("asked for with --stories 300")
    first = request.config.getoption("--stories-from") or random.randrange(10 ** 6)
    with multiprocessing.get_context("spawn").Pool(max(1, (os.cpu_count() or 2) - 1)) as pool:
        found = [one for some in pool.imap_unordered(told, [(Path(tmp_path) / str(seed), seed, STEPS) for seed in range(first, first + many)]) for one in some]
    assert not found, f"--stories {many} --stories-from {first}\n{mismatches(found)}"


# ---- one behaviour each --------------------------------------------------------------------------------------------------------------------------------------------------------------------

FIRST, SECOND, THIRD = stories.WAYS[4], stories.WAYS[2], stories.WAYS[0]


def begun(root, how, ways, *steps, kind=stories.COUNTED):
    """A project told these steps, and the model of it."""
    model = {"ways": {}, "day": "", "never": stories.NEVER, "harms": [], "loose": False, "kind": kind, "others": [], "amounts": "a count", "better": "" if kind == stories.UNSURE else "higher"}
    for way in ways:
        stories.told(model, ("add", way))
    project = stories.Project(root / how, how, list(ways), kind)
    for step in steps:
        project.step(step, model)
        stories.told(model, step)
    assert not project.faults, project.faults
    return project


def page(project) -> str:
    return (project.root / "esoi" / "README.md").read_text(encoding="utf-8")


def test_stopping_the_first_of_two_ways_in_the_form_leaves_the_solution_and_the_other_way(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND), ("choose", [FIRST, SECOND], "both fit", "line and words"), ("stop", FIRST, "too loud"))
    assert f"Ruled out: {FIRST}, because: too loud" in page(project) and f"Ruled out: {stories.NAME}" not in page(project)
    said = project.run("next --once")
    assert said.count(SECOND) == 1 and FIRST not in said and stories.WORDS in page(project)


def test_each_way_has_its_own_last_result_on_the_page_and_a_way_nobody_tried_has_none(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND, THIRD), ("went", FIRST, "3"), ("went", SECOND, "5"), ("choose", [FIRST, SECOND, THIRD], "they fit", "line and words"))
    told_of = stories.part(page(project), "## What it applies", "\n## ")
    assert f"{FIRST}. How it went last: 3" in told_of and f"{SECOND}. How it went last: 5" in told_of and f"  - {THIRD}\n" in told_of
    assert told_of.count(stories.WORDS) == 1


def test_no_way_is_said_to_be_in_use_before_one_is_chosen(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND))
    assert stories.WORDS in page(project) and "Way in use" not in page(project)
    applied = project.root / "esoi" / "applied_solutions.csv"
    applied.write_text(applied.read_text(encoding="utf-8").replace(f'"{stories.WORDS}"', "", 1), encoding="utf-8")      # as an earlier version left it, with nothing but the solution's name
    project.run("readmes")
    assert "**Way in use:** None chosen yet" in page(project)


def test_after_harm_a_person_is_offered_to_keep_to_stop_and_to_change_it(tmp_path):
    project = begun(tmp_path, stories.COMMANDS, (FIRST, SECOND), ("choose", [FIRST], "it is near", "line and words"), ("harm", FIRST, "one was upset", "2"))
    said = project.run("next --once")
    assert [line.split()[1] for line in stories.offered(said)] == ["override", "override", "new"], said
    seen = []
    project.run("next", typed=lambda screen: seen.append(stories.asked(screen)))
    assert all(f"\n  {number} " in seen[0] for number in "123"), seen


def test_a_number_is_kept_and_which_way_is_better_is_asked_or_said_with_the_command(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST,), kind=stories.UNSURE)
    offer = next(line for line in stories.offered(project.run("next --once", ai=True)) if "--went" in line).removeprefix("esoi ").replace("RESULT", "5").replace("WHAT HAPPENED", "two came")
    said = project.run(offer, ai=True)
    assert project.code == 0 and "Is more or less of it better" in said and '"better"' not in said and "two came" in said
    project.run(f"{offer} --higher-is-better", ai=True)
    assert project.code == 0 and "How it went last: 5" in page(project) and "two came" in page(project)


def test_a_small_number_typed_for_a_metric_is_the_number_and_not_a_choice_from_a_list(tmp_path):
    for n, typed in enumerate(("3", "45")):
        project = begun(tmp_path / str(n), stories.TYPED, (FIRST,), ("went", FIRST, typed))
        assert f"How it went last: {typed} on" in page(project)


def test_several_numbers_with_a_word_behind_them_choose_several():
    from esoi.optimization.leaderboard import closed_answers
    assert [closed_answers.pick(said, ["A", "B", "C"]).numbers for said in ("1 and 2, both", "1 & 3", "1 and 2", "1,2")] == [[1, 2], [1, 3], [1, 2], [1, 2]]


def test_the_page_shows_what_is_decided_before_the_intent_has_a_name(tmp_path):
    project = object.__new__(stories.Project)
    project.__dict__.update(root=tmp_path, log=[], faults=[])
    (tmp_path / "examples_of_wards.py").write_text("def old(text):\n    return text[:1]\n\n\ndef new(text):\n    return text[:2]\n", encoding="utf-8")
    (tmp_path / "wards.csv").write_text("text,ward\n" + "".join(f"A{n} bed,A{n}\n" for n in range(6)), encoding="utf-8")
    for line in ("compare examples_of_wards.py:old examples_of_wards.py:new --cases wards.csv --expected ward --keep wards", 'override wards --implementation new --why "it is on the door" --by Ana --apply', "readmes"):
        said = project.run(line)
        assert not project.code, said
    assert "Nothing is written here yet" not in page(project) and "it is on the door" in page(project) and page(project).startswith("# The intent of this project")


def test_when_every_way_is_stopped_the_next_thing_asked_is_what_else_could_be_done(tmp_path):
    project = begun(tmp_path, stories.COMMANDS, (FIRST,), ("choose", [FIRST], "it is near", "line and words"), ("stop", FIRST, "too loud"))
    project.run(["answer", project.ident, "--look", stories.TODAY, "--apply"])
    said = project.run("next --once")
    assert "How did it go" not in said and "No way to do it is left" in said and "What else could you do?" in said and "too loud" in said


def test_a_result_noted_without_words_shows_no_name_in_their_place(tmp_path):
    project = begun(tmp_path, stories.COMMANDS, (FIRST,))
    project.run(["attest", project.ident, FIRST, "--result", "5", "--by", "Maya"])
    assert "How it went last: 5 on" in page(project) and "(Maya)" not in page(project)
