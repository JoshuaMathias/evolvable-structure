"""The two pages of a session, through the command: a real project, a page edited by hand, and what `esoi next` asked."""
from esoi.__main__ import main


def test_the_pages_of_a_session(tmp_path, monkeypatch, capsys):
    main(["init", str(tmp_path), "--example"])
    monkeypatch.chdir(tmp_path)
    status, mine = tmp_path / "work" / "greeting.status.md", tmp_path / "greeting.md"
    assert main(["session", "status", "greet-a-person", "--page", str(status)]) == 0
    page = status.read_text(encoding="utf-8")
    assert page.startswith("# greeting\nMilestone: ") and "**Greet a person**: Format the given name" in page and "▶ Greet a person" in page
    status.write_text(page.replace("Nothing yet.", "- look at the greeting") + "- 2026-01-01: began\n", encoding="utf-8")
    main(["specs", "set", "greet-a-person", "purpose", "Greet everybody by name.", "--by", "person"])
    assert main(["session", "status", "greet-a-person", "--page", str(status)]) == 0
    page = status.read_text(encoding="utf-8")
    assert "Greet everybody by name." in page and "- look at the greeting" in page and page.endswith("- 2026-01-01: began\n")

    from esoi.ui.share_a_session.session_page import GAPS, about, PROBLEM_FIELDS, gaps
    rows = [{"problem_id": "p", "name": "Too cold", "description": "Too cold.", "who_has_it": "guests", "significance": ""}]
    held = about(rows, "problem_id", ["p"], PROBLEM_FIELDS)
    assert held[0]["missing"] == ["Description", "Significance"]      # a description that repeats the name says nothing
    full = {"name": "S", "approach": "a", "purpose": "b", "description": "c", "measures_of_success": "d", "milestones": "e", "metric": "f", "problems": held, "ideals": []}
    lacking = gaps({"solution": full, "intent": {"vision": "v", "solution_coherence": "w", "problems": [], "ideals": [], "covered": True}})
    assert lacking["solution"] == ['Description of "Too cold"', 'Significance of "Too cold"', "Ideals (none linked)"] and lacking["intent"] == ["Ideals (none)"], lacking
    capsys.readouterr()
    main(["session", "status", "greet-a-person", "--page", str(status)])
    assert (GAPS in status.read_text(encoding="utf-8")) == ("Fill these in" in capsys.readouterr().out)

    mine.write_text("# Prompt\nMake it warmer.\n", encoding="utf-8")
    main(["next", "--person", "ana", "--once"])
    for _ in range(2):
        assert main(["session", "answers", "--person", "ana", "--page", str(mine)]) == 0
    page = mine.read_text(encoding="utf-8")
    assert page.startswith("# Prompt\nMake it warmer.\n") and page.count("<!-- esoi a-") == 1 and "## 1. " in page

    capsys.readouterr()
    assert main(["session", "status", "no-such-solution"]) != 0 and main(["session", "status"]) != 0 and main(["session", "answers"]) != 0
    assert main(["session", "status", "greet-a-person"]) == 0 and "## Current milestone" in capsys.readouterr().out


def test_the_ai_page_shows_what_is_known_and_the_metric_in_its_own_words():
    from pathlib import Path
    from esoi.structure.intent_registry.config import load
    from esoi.ui.share_a_session import session_page
    data = session_page.facts(load(Path(__file__).resolve().parents[3]), "understand-next-focus")[0]
    page = session_page.status_page(data)
    assert "- Authoritative metric: How far the person whose intent it is agrees" in page and "Ensures a person can see how often" not in page
    assert "knowledge.csv:" not in page and f"- Knowledge:\n  - {session_page.one_line(data['solution']['known'][0])}" in page
    long = "One rule for all of the beds in the garden, whatever the weather brings next week or the week after that"
    assert session_page.one_line(long, 80) == "One rule for all of the beds in the garden ..." and session_page.one_line(long.replace(",", ""), 30) == "One rule for all of the beds ..."


def test_a_rating_kept_under_the_full_id_is_found_by_the_name_a_run_uses():
    from pathlib import Path
    from esoi.optimization.leaderboard import tier_one
    from esoi.structure.intent_registry import registry
    from esoi.structure.intent_registry.config import load
    config = load(Path(__file__).resolve().parents[3])
    loaded = registry.load(config)
    metric = tier_one.metric_row(loaded, "metric-share-a-session")
    assert tier_one.rated_id(config, loaded, metric, "two_pages") == "share-a-session:two_pages"
    assert tier_one.rated_id(config, loaded, metric, "share-a-session:two_pages") == "share-a-session:two_pages"
    assert tier_one.rated_id(config, loaded, metric, "no_such_arm") == "no_such_arm"
