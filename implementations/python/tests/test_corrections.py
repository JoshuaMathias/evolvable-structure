"""The owner's corrections as data: captured when a person changes AI text, read from git for older ones, shown in the writing brief, checked offline as cases."""
import subprocess

from test_specification_quality import spec_cfg  # noqa: F401  (the scaffolded repository with the root metric)
from esoi.structure.intent_registry import corrections, registry, rowedit, tables
from esoi.understanding.specification_writing import interface, learning

GIT = ["git", "-c", "user.name=test", "-c", "user.email=test@example.com"]


def a_problem(cfg):
    return registry.load(cfg).problems[0]["problem_id"]


def test_a_persons_change_over_text_is_kept_as_a_pair_and_an_ai_change_is_not(spec_cfg):
    cfg = spec_cfg
    ident = a_problem(cfg)
    old = rowedit.locate(cfg, ident).row["description"]
    rowedit.set_fields(cfg, ident, {"description": "An AI draft."}, by="ai")
    assert corrections.read(cfg) == []
    rowedit.set_fields(cfg, ident, {"description": "The owner's own words."}, by="person")
    rows = corrections.read(cfg)
    assert [(r["record_id"], r["kind"], r["field"], r["before"], r["after"], r["by"]) for r in rows] == [
        (ident, "problem", "description", "An AI draft.", "The owner's own words.", "person")]
    assert rows[0]["before_by"] == "" and rows[0]["source"] == "records set" and old != "An AI draft."
    rowedit.set_fields(cfg, ident, {"description": "The owner's own words."}, by="person")   # nothing changed: nothing recorded
    assert len(corrections.read(cfg)) == 1
    assert corrections.record(cfg, rows) == 0   # a pair is recorded once


def test_a_field_that_was_empty_or_is_a_link_is_not_a_correction(spec_cfg):
    cfg = spec_cfg
    ident = a_problem(cfg)
    rowedit.set_fields(cfg, ident, {"impediment": ""}, by="ai")
    rowedit.set_fields(cfg, ident, {"impediment": "Because of the nature of the problem."}, by="person")
    rowedit.set_fields(cfg, ident, {"solution_ids": "specification-writing"}, by="person")
    assert corrections.read(cfg) == []


def test_pairs_are_read_from_git_between_two_revisions(spec_cfg):
    cfg = spec_cfg
    ident = a_problem(cfg)
    run = lambda *args: subprocess.run(GIT + list(args), cwd=cfg.root, check=True, capture_output=True)
    run("init", "-q")
    run("add", "-A")
    run("commit", "-q", "-m", "before")
    before = rowedit.locate(cfg, ident).row["significance"]
    rowedit.set_fields(cfg, ident, {"significance": "The degree of harm, across its range."})
    pairs, note = corrections.from_git(cfg, ident, "HEAD")
    assert note == "" and [(p["field"], p["before"], p["after"], p["before_by"]) for p in pairs] == [
        ("significance", before.strip(), "The degree of harm, across its range.", "ai")]
    assert corrections.record(cfg, pairs) == 1 and corrections.from_git(cfg, "nobody", "HEAD")[1]


def teach(cfg, ident):
    """A lesson, an example and one correction for the problem's description."""
    cfg.examples = {"records": [ident], "corrections": str(cfg.structure.relative_to(cfg.root) / "corrections.csv")}
    header = ["knowledge_id", "claim", "kind", "source", "solution_ids", "status", "status_by", "recorded", "expiration"]
    tables.write_csv(cfg.structure / "knowledge.csv", header, [dict(knowledge_id="k-specification-writing-lesson-1", claim="Write at the level of the intent.",
                                                                  kind="lesson", source="test", solution_ids="specification-writing", status="active")])
    corrections.record(cfg, [dict(record_id="other", kind="problem", field="description", before="How the code does it.", after="What is meant.",
                                  date="2026-12-13", by="person", before_by="ai", source="test", lesson_id="k-specification-writing-lesson-1")])


def test_the_brief_for_a_field_shows_the_example_the_correction_and_the_lesson_within_the_budget(spec_cfg):
    cfg = spec_cfg
    ident = a_problem(cfg)
    teach(cfg, ident)
    text = interface.brief(cfg, ident, field="description")
    example = rowedit.locate(cfg, ident).row["description"].strip()
    assert f"The author's confirmed example of problem description ({ident}): {example[:60]}" in text
    assert "was \"How the code does it.\" now \"What is meant.\"" in text
    assert "Lesson: Write at the level of the intent." in text
    assert sum(len(line) for line in learning.guide(cfg, "problem", "description")) <= learning.BUDGET
    assert "taught about writing a problem" in interface.brief(cfg, ident) and "Write at the level of the intent." in interface.brief(cfg, ident)


def test_the_corrections_are_cases_checked_offline(spec_cfg):
    cfg = spec_cfg
    teach(cfg, a_problem(cfg))
    lines, ok = learning.calibrate(cfg)
    assert ok and lines[0].startswith("1 labelled case") and "no model arm was run" in lines[-1]
    assert [c["case_id"] for c in learning.cases(cfg)] == ["other/description"]


def test_the_lessons_are_read_from_the_projects_copy_of_the_skill():
    from pathlib import Path
    from esoi.structure.intent_registry.registry import load_project
    repo, _ = load_project(str(Path(__file__).resolve().parents[3]))
    known = learning.lessons(repo)
    lines = (repo.root / "skill" / "evolvable-structure" / learning.LESSONS_FILE).read_text(encoding="utf-8").splitlines()
    numbered = [line for line in lines if line[:1].isdigit() and ". " in line[:5]]
    assert numbered and all(learning.LESSON_ID.format(line.split(". ", 1)[0]) in known for line in numbered)
    assert known[learning.LESSON_ID.format(1)] == numbered[0].split(". ", 1)[1].strip()
