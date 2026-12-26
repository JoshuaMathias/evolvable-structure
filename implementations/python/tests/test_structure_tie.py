"""Structure fit ratings are kept, read back and dropped when the specification changes; a cascade's near tie is settled by them, the command goes from a change to a rating, and a project
without ratings is untouched."""
import json

import pytest

from esoi.__main__ import main
from esoi.optimization.leaderboard import results_log, stage_standings, structure_tie, tier_one
from esoi.structure.intent_registry import registry, tables
from esoi.structure.structure_check import check
from test_tiers import edit_implementation

SOLUTION = "greet-a-person"
STAGES = "whole [sample=full | real=yes]"


@pytest.fixture
def pair(cfg):
    """The first two arms of the example's solution."""
    loaded = registry.load(cfg)
    return [r["implementation_id"] for r in loaded.implementations if r["solution_id"] == SOLUTION][:2]


def rate(cfg, implementation, belongs, builds=1, **kwargs):
    return tier_one.record_structure(cfg, implementation, [(belongs, "why"), (builds, "why")], {"change": "c"}, **kwargs)


def standing_of(passed, repeats=()):
    """Each arm's rows: one per count in ``passed``, and ``repeats`` for the first arm on the same commit."""
    def row(impl, n):
        return {"impl": impl, "date": "2026-12-01", "cases": "20", "passed": str(n), "cases_sha": "s", "git_sha": "a1", "sample": "", "model_calls": "0"}
    history = {impl: [row(impl, n)] for impl, n in passed.items()}
    first = next(iter(passed))
    history[first] = [row(first, n) for n in repeats] + history[first]
    return history


def decide(cfg, monkeypatch, history, incumbent):
    monkeypatch.setattr(results_log, "all_results", lambda path: {"greet_a_person": history})
    from esoi.optimization.leaderboard import cascade_stages
    stages, errors = cascade_stages.parse(STAGES)
    assert not errors
    latest = {impl: rows[-1:] for impl, rows in history.items()}
    return stage_standings.decision_for(cfg, "greet_a_person", stages, latest, lambda row: "", None, incumbent)[1]


def test_a_rating_is_kept_read_back_overridden_by_a_person_and_dropped_after_an_edit(cfg, pair):
    impl = pair[0]
    row = rate(cfg, impl, 1)
    assert json.loads(row["brief"]) == {"change": "c"}
    assert tier_one.structure_rating(cfg, impl, registry.load(cfg)).passed
    rate(cfg, impl, 0.5, judge="human", by="An Owner", evidence="said in chat")
    rate(cfg, impl, 1)
    assert tier_one.structure_rating(cfg, impl, registry.load(cfg)).level("Belongs") == 0.5     # a person's counts over a newer AI's
    edit_implementation(cfg, impl.rsplit(":", 1)[-1], description="another thing")
    assert tier_one.structure_rating(cfg, impl, registry.load(cfg)) is None


def test_a_near_tie_is_settled_by_structure_only_within_measured_noise_and_only_with_ratings(cfg, pair, monkeypatch):
    first, second = (p.rsplit(":", 1)[-1] for p in pair)
    measured = standing_of({second: 17, first: 18}, repeats=())
    measured[second] = [dict(measured[second][0], passed="19")] + measured[second]              # run twice: a spread of 0.1
    untouched = decide(cfg, monkeypatch, measured, first)
    assert (untouched.winner, untouched.direction, untouched.why) == (first, "", "")
    rate(cfg, pair[0], 0.75)
    assert decide(cfg, monkeypatch, measured, first).direction == ""                           # one of the two is unrated
    rate(cfg, pair[1], 1)
    assert decide(cfg, monkeypatch, measured, first).winner == second                          # lower, better structure, within the noise
    once = standing_of({second: 17, first: 18})
    kept = decide(cfg, monkeypatch, once, second)
    assert kept.winner == first and "never measured" in kept.why                               # the higher score wins


def test_equal_results_wait_for_ratings_and_say_so_then_structure_decides(cfg, pair, monkeypatch):
    first, second = (p.rsplit(":", 1)[-1] for p in pair)
    for in_use in (first, second):                                                            # whichever is in use stays, never the first name
        waits = decide(cfg, monkeypatch, standing_of({first: 18, second: 18}), in_use)
        assert waits.winner == in_use and sorted(waits.unrated) == sorted(pair)
        assert all(f"`esoi structure-fit {one}`" in structure_tie.what_to_rate(waits) for one in pair)
    rate(cfg, pair[0], 0.75)
    rate(cfg, pair[1], 1)
    settled = decide(cfg, monkeypatch, standing_of({first: 18, second: 18}), first)
    assert settled.winner == second and not settled.unrated


def test_a_recorded_run_that_ends_in_a_tie_says_what_to_rate(cfg, pair, monkeypatch):
    monkeypatch.setattr(stage_standings, "decision_for", lambda *a, **k: ({}, stage_standings.Decision(pair[0], unrated=pair)))
    lines = structure_tie.after_run(cfg, "greet_a_person")
    assert lines and "esoi structure-fit" in lines[0]


def test_one_command_goes_from_a_change_to_a_rating_and_the_advisory_lists_the_unrated(cfg, pair, capsys):
    root = cfg.root
    log = root / "evaluation/components/results.csv"
    log.write_text(log.read_text().replace("shout,2,1,1/2", "shout,2,2,2/2"))                     # the two arms measure the same, so a rating decides
    (root / "places.md").write_text("# Doc\n\n## Where\nlibrary: general rules\n\n## Other\nnot this\n")
    command = ["--config", str(root / "esoi.toml"), "structure-fit", pair[0], "--places", "places.md#Where", "--next", "greet everyone"]
    assert main(command) == 0
    shown = capsys.readouterr().out
    assert "library: general rules" in shown and "not this" not in shown and "Belongs" in shown
    assert not tier_one.read_ratings(cfg)
    def tied():
        return [line for line in check.check_all(cfg)[1] if line.startswith("S75") and "near tie" in line]
    assert tied()                                                                             # a tie is named even before the project keeps any rating
    reply = json.dumps({area: {"reason": "r", "level": 1} for area in ("Belongs", "Builds")})
    assert main(command + ["--answer", reply]) == 0
    assert tier_one.structure_rating(cfg, pair[0], registry.load(cfg)).passed
    waiting = [one.split("`")[0] for one in tied()[0].split("`esoi structure-fit ")[1:]]
    rate(cfg, waiting[0], 1)
    assert not [line for line in tied() if f"`esoi structure-fit {waiting[0]}`" in line]        # rated, so no longer asked for
    edit_implementation(cfg, pair[0].rsplit(":", 1)[-1], description="another thing")           # its rating stops counting
    listed = [line for line in check.check_all(cfg)[1] if line.startswith("S75")]           # opted in: listed though the solution carries no structure tag
    assert [line for line in listed if line.startswith(f"S75 {SOLUTION}:")]
    assert not [line for line in check.check_all(cfg)[0] if line.startswith("S75")]         # and it never fails


def test_a_brief_names_neither_the_rated_implementation_nor_its_alternatives_as_already_existing(cfg, pair):
    from esoi.optimization.provide_measuring_solutions.measuring.structure_fit import rate_implementation
    loaded = registry.load(cfg)
    for implementation in pair:
        found = rate_implementation.brief_for(cfg, loaded, implementation).exists
        lines = found.split("\n")
        assert not [line for line in lines if line.startswith((f"{SOLUTION}:", f"{SOLUTION}: "))], found
    words = rate_implementation.brief_for(cfg, loaded, pair[1]).change
    elsewhere = rate_implementation.exists_of(cfg, words, "another-solution")                 # the same words under a different solution: still named
    assert f"{pair[1]}: " in elsewhere, elsewhere


def test_a_tie_between_names_no_specification_has_says_so_instead_of_passing_in_silence(cfg, monkeypatch):
    waits = decide(cfg, monkeypatch, standing_of({"measured_one": 18, "measured_two": 18}), "measured_two")
    assert waits.winner == "measured_two" and len(waits.unnamed) == 2
    assert "add `esoi run greet_a_person --impl measured_one` to the artifacts" in structure_tie.what_to_rate(waits)


def test_a_stage_that_a_person_judges_says_that_its_numbers_are_not_checked_independently_yet(cfg):
    from esoi.optimization.leaderboard.provenance import UNCHECKED
    from esoi.optimization.leaderboard import cascade_stages
    rows = {impl: [dict(component="c", impl=impl, passed=passed, cases="10", cases_sha="s", git_sha="g", date="2026-12-01", sample="")] for impl, passed in (("a", "9"), ("b", "2"))}
    said = lambda by: (lambda d: "; ".join(d.notes) + d.why)(stage_standings.decision_for(      # noqa: E731
        cfg, "c", cascade_stages.parse(f"seen [sample=full{by}]")[0], rows, lambda row: "", incumbent="a")[1])
    assert "seen decides" in said(" | by=human") and UNCHECKED in said(" | by=human") and UNCHECKED not in said("")
