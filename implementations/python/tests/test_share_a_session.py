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

    mine.write_text("# Prompt\nMake it warmer.\n", encoding="utf-8")
    main(["next", "--person", "ana", "--once"])
    for _ in range(2):
        assert main(["session", "answers", "--person", "ana", "--page", str(mine)]) == 0
    page = mine.read_text(encoding="utf-8")
    assert page.startswith("# Prompt\nMake it warmer.\n") and page.count("<!-- esoi a-") == 1 and "## 1. " in page

    capsys.readouterr()
    assert main(["session", "status", "no-such-solution"]) != 0 and main(["session", "status"]) != 0 and main(["session", "answers"]) != 0
    assert main(["session", "status", "greet-a-person"]) == 0 and "## Current milestone" in capsys.readouterr().out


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
