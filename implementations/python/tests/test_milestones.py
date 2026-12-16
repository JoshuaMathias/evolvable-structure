"""Structured milestones: the cell and its words, pages that round-trip, authorship, the check, `esoi next`, the migration and the remote contract."""
import json

import pytest

from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.optimization.keep_metric_record import next_milestone
from esoi.structure.intent_registry import edges, milestone_migration as migration, milestone_work, milestones, registry, rowedit
from esoi.structure.intent_registry.milestones import MetricRef, Milestone
from esoi.structure.intent_registry.tables import read_csv
from esoi.structure.structure_check import check
from esoi.understanding.readable_specs import spec_fields as rf
from esoi.understanding.remote_copy_sync import remote_values
from esoi.understanding.specification_correction import spec_page_commands as commands
from esoi.understanding.specification_correction import spec_page_sync as sync

SAY = lambda text: None  # noqa: E731
CELL = "first [metric=purpose-met@tier-2 | met=2026-10-26] > second [metric=purpose-met@tier-final | target=2027-02-01T09:30] > third"
WORDS = {"sentence": {"first": "Greetings are standard.", "second": "People confirm it.", "third": "It lasts."}, "end_condition": {"third": "When the product ends."}}


def solution_row(extra=None):
    row = {"solution_id": "s", "milestones": CELL}
    for name, values in WORDS.items():
        row[edges.column("milestones", name)] = edges.write(values, list(values))
    return {**row, **(extra or {})}


def put(cfg, cell=CELL, words=WORDS, by="person"):
    """Write structured milestones to the project-purpose solution through the specifications path."""
    found = rowedit.locate(cfg, "project-purpose")
    changes = {"milestones": cell, **{edges.column("milestones", n): edges.write(words.get(n, {}), list(words.get(n, {}))) for n in milestones.TEXT_FIELDS}}
    rowedit.write_changes(cfg, found, changes, by)


def test_a_cell_reads_back_exactly_and_names_each_part():
    found, problems = milestones.parse(CELL, WORDS)
    assert problems == [] and [m.key for m in found] == ["first", "second", "third"]
    assert found[0] == Milestone("first", "Greetings are standard.", (MetricRef("purpose-met", "tier", "2"),), "2026-10-26")
    assert found[1].target == "2027-02-01T09:30" and found[2].end_condition == "When the product ends." and found[2].open
    assert milestones.cell_of(found) == CELL
    assert milestones.columns_of(found)["milestones_sentence"] == json.dumps(WORDS["sentence"])
    assert milestones.milestone_id("s", "first") == "s#first" and milestones.split_id("s#first") == ("s", "first") and milestones.split_id("nope") == ("", "")


def test_a_cell_says_what_is_wrong_with_it():
    _, problems = milestones.parse("a [met=yesterday] > a [metric=x@tier-0 | foo=1] > b [archived=2026-1-1]", {"sentence": {"a": "x"}})
    text = " ".join(problems)
    for expected in ("not a date", "used twice", "tier is a whole number", "name from metric, met, target, archived", "b has no sentence"):
        assert expected in text, expected
    assert any("has text for 'z'" in p for p in milestones.parse("a", {"sentence": {"a": "x", "z": "y"}})[1])


def test_a_prose_cell_is_not_the_structured_form_and_still_reads():
    prose = {"milestones": "1. Reach it. [met: 2026-10-26] 2. Then more."}
    assert not milestones.is_structured(prose) and milestones.of_row(prose)[2] is False
    assert [m["met_on"] for m in milestones.legacy(prose)] == ["2026-10-26", ""]
    assert milestones.plain_text(prose) == prose["milestones"] and milestones.plain_text(solution_row()) == "1. Greetings are standard. 2. People confirm it. 3. It lasts."


def test_a_page_shows_each_milestone_and_a_person_s_edit_reaches_the_file_and_the_list_of_human_fields(cfg):
    put(cfg)
    sync.sync(cfg, lambda: registry.load(cfg), "write", say=SAY)
    page = (cfg.structure / "SPECS.md").read_text(encoding="utf-8")
    assert "- second [metric=purpose-met@tier-final | target=2027-02-01T09:30]\n  - **Sentence**: People confirm it." in page
    assert "  - **End condition**: When the product ends." in page
    assert sync.problems_of(sync.plans(cfg, registry.load(cfg)), cfg) == []   # reads back without a change
    path = cfg.structure / "SPECS.md"
    path.write_text(page.replace("People confirm it.", "People confirm it, in their words.").replace("- third\n", "- third [target=2027-03-01]\n"), encoding="utf-8")
    sync.sync(cfg, lambda: registry.load(cfg), "apply", by="person", say=SAY)
    row = next(r for r in read_csv(cfg.structure / "solutions.csv") if r["solution_id"] == "project-purpose")
    assert edges.read(row["milestones_sentence"])["second"] == "People confirm it, in their words."
    assert row["milestones"].endswith("third [target=2027-03-01]") and "milestones" in row["human_written_fields"].split(";")
    assert "**Milestones [human]**" in commands.document(cfg, "project-purpose")


def test_an_ai_may_translate_and_date_but_not_reword_a_persons_milestones(cfg):
    put(cfg, cell="first > second > third", by="person")
    found = rowedit.locate(cfg, "project-purpose")
    rowedit.write_changes(cfg, found, {"milestones": "first [metric=purpose-met@tier-2 | met=2026-12-01] > second > third"}, "ai")   # a translation: allowed
    again = rowedit.locate(cfg, "project-purpose")
    assert "met=2026-12-01" in again.row["milestones"] and "milestones" in again.row["human_written_fields"].split(";")
    with pytest.raises(ValueError):   # a new target time is the owner's
        rowedit.write_changes(cfg, again, {"milestones": again.row["milestones"].replace("second", "second [target=2027-01-01]")}, "ai")
    with pytest.raises(ValueError):   # so are the owner's words
        rowedit.write_changes(cfg, again, {"milestones_sentence": edges.write({"first": "Changed", "second": "x", "third": "y"}, [])}, "ai")
    rowedit.write_changes(cfg, again, {"milestones_sentence": edges.write({"first": "Changed", "second": "x", "third": "y"}, [])}, "ai", replace_human=True)


def test_the_check_reads_the_list_and_each_metric_and_tier_it_names(cfg):
    put(cfg)
    lines = [line for line in check.check(cfg) if line.startswith("S66")]
    assert lines == []   # purpose-met is a metric of the solution, with no cascade to hold a tier against
    put(cfg, cell="first [metric=nope@tier-1] > first", words={"sentence": {"first": "x"}})
    text = "\n".join(check.check(cfg))
    assert "S66" in text and "used twice" in text
    put(cfg, cell="first [metric=nope@tier-1]", words={"sentence": {"first": "x"}})
    assert "S66 solutions.csv project-purpose#first: metric nope is not a metric specification" in check.check(cfg)
    put(cfg, cell="1. Prose still validates. Met: Not yet.", words={})
    assert not any(line.startswith("S66") for line in check.check(cfg))


def test_next_names_the_first_open_milestone_with_its_id_and_act(cfg):
    put(cfg, cell="first [met=2026-10-26] > second [metric=purpose-met@tier-2] > third [archived=2026-11-01]", words={"sentence": {"first": "A.", "second": "B.", "third": "C."}})
    loaded = registry.load(cfg)
    found = next_milestone.next_of(cfg, loaded, next(s for s in loaded.every_solution() if s["solution_id"] == "project-purpose"))
    assert found["id"] == "project-purpose#second" and found["position"] == 2 and found["act"]["kind"] in ("describe", "run", "rate", "mark-met")
    lines = []
    assert next_milestone.run_cli(cfg, "project-purpose", True, say=lines.append) == 0
    assert json.loads("\n".join(lines))["milestone"]["id"] == "project-purpose#second"
    lines.clear()
    assert next_milestone.run_cli(cfg, "project-purpose#first", False, say=lines.append) == 0 and "project-purpose#first" in "\n".join(lines)
    assert next_milestone.run_cli(cfg, "nonsense", False, say=lines.append) == 2


def test_next_for_a_prose_cell_points_at_the_migration(cfg):
    lines = []
    next_milestone.run_cli(cfg, "project-purpose", False, say=lines.append)
    text = "\n".join(lines)
    assert "not yet structured" in text and "esoi milestones migrate" in text


def test_an_intents_next_milestones_are_ordered_by_target_time_with_none_last():
    entries = [{"target": "", "id": "a"}, {"target": "2027-03-01", "id": "b"}, {"target": "2027-03-01T08:00", "id": "c"}, {"target": "2027-02-01", "id": "d"}]
    assert [e["id"] for e in next_milestone.order(entries)] == ["d", "b", "c", "a"]


def test_a_target_is_set_through_the_records_path_and_respects_human_fields(cfg):
    put(cfg, cell="first > second", words={"sentence": {"first": "A.", "second": "B."}})
    say = []
    assert next_milestone.set_field(cfg, "project-purpose#second", "target", "2027-05-01", "ai", False, say.append) == 2   # a person wrote the list
    assert next_milestone.set_field(cfg, "project-purpose#second", "target", "2027-05-01", "person", False, say.append) == 0
    assert next_milestone.set_field(cfg, "project-purpose#second", "target", "May", "person", False, say.append) == 2
    row = rowedit.locate(cfg, "project-purpose").row
    assert "second [target=2027-05-01]" in row["milestones"]


REAL = {
    "plain": "1. Every constructed use is served as decided. [met: 2026-11-06] 2. In one system in real operation, it serves every use. 3. Across three systems.",
    "not-yet": "1. All of 30 diverse simulated AI intent owners establish ESOI. Met: Not yet. 2. All of 7 humans do the same. Met: Not yet.",
    "tiers": "1. Tier 2 of Division quality agreement passes: no other scorer has a higher score. [met: 2026-11-07] 2. Tier 3 passes: the same holds with the history of changes also read. "
             "3. The offline tier of Specification editability passes: every kind of change reaches its specification. 4. The final tier: all of 7 humans indicate it.",
    "single": "Reach the target.",
}
METRICS = [{"metric_id": "metric-division", "name": "Division quality agreement", "solution_ids": "sol"},
           {"metric_id": "metric-edit", "name": "Specification editability", "solution_ids": "sol"}]
SOL = {"solution_id": "sol", "metric_ids": "metric-division;metric-edit", "authoritative_metric_id": "metric-division"}


def words_of(found):
    return " ".join(m.sentence for m in found.milestones)


def test_the_migration_keeps_every_word_and_moves_met_and_tier_into_fields():
    plain = migration.convert(REAL["plain"], SOL, METRICS)
    assert plain.convertible and [m.met for m in plain.milestones] == ["2026-11-06", "", ""]
    assert words_of(plain) == "Every constructed use is served as decided. In one system in real operation, it serves every use. Across three systems."
    notyet = migration.convert(REAL["not-yet"], SOL, METRICS)
    assert [m.met for m in notyet.milestones] == ["", ""] and not any("Met" in m.sentence for m in notyet.milestones)
    tiers = migration.convert(REAL["tiers"], SOL, METRICS, lambda mid: ["1", "2", "3", "final"], lambda mid, name: "2" if name == "offline" else None)
    assert tiers.milestones[0].metrics == (MetricRef("metric-division", "tier", "2"),) and tiers.milestones[1].metrics == (MetricRef("metric-division", "tier", "3"),)
    assert tiers.milestones[2].metrics == (MetricRef("metric-edit", "tier", "2"),)   # the offline stage of that metric is tier 2
    assert tiers.milestones[3].metrics == (MetricRef("metric-edit", "tier", "final"),) and not tiers.untranslated   # a tier with no metric named takes the metric the milestone before it named
    unknown = migration.convert(REAL["tiers"], SOL, METRICS, lambda mid: ["1", "2"], lambda mid, name: None)
    assert unknown.milestones[1].metrics == (MetricRef("metric-division"),) and any("tier 3" in n for n in unknown.untranslated) and any("offline" in n for n in unknown.untranslated)
    assert tiers.milestones[0].sentence.startswith("Tier 2 of Division quality agreement passes:")   # the statement keeps its words
    one = migration.convert(REAL["single"], SOL, METRICS)
    assert one.convertible and one.milestones[0].sentence == "Reach the target."
    assert len({m.key for m in tiers.milestones}) == 4


def test_the_migration_reports_what_it_cannot_parse_and_leaves_that_cell_alone():
    assert not migration.convert("1. A. [met] 2. B.", SOL, METRICS).convertible
    assert not migration.convert("1. A. Met: soon. 2. B.", SOL, METRICS).convertible
    assert "does not run 1, 2, 3" in migration.convert("Intro. 3. a 4. b", SOL, METRICS).unparsed[0]


def test_the_migration_is_a_dry_run_unless_applied_and_the_result_validates(cfg):
    path = cfg.structure / "solutions.csv"
    before = path.read_text(encoding="utf-8")
    report = migration.migrate_tree(cfg, False, SAY)
    assert path.read_text(encoding="utf-8") == before and report.converted >= 1 and report.unparsed == []
    migration.migrate_tree(cfg, True, SAY)
    row = rowedit.locate(cfg, "project-purpose").row
    assert milestones.is_structured(row) and milestones.of_row(row)[0][0].sentence == "Share of greetings in the standard form: 100%."
    assert migration.migrate_tree(cfg, True, SAY).already == report.converted + 3   # the three measuring solutions of the scaffold are written structured
    assert not any(line.startswith(("S66", "R")) for line in check.check(cfg))


def test_the_remote_adapter_gets_the_milestones_as_data_with_keys_and_hands_them_back():
    ids = {"purpose-met": "m-9"}
    data = remote_values.to_remote("milestones", "solution_id", CELL, ids)
    assert [d["key"] for d in data] == ["first", "second", "third"] and data[0]["metrics"] == [{"metric_id": "m-9", "tier": "2", "value": ""}] and data[0]["met"] == "2026-10-26"
    assert remote_values.to_cell("milestones", "solution_id", data, {"m-9": "purpose-met"}) == CELL
    assert remote_values.to_remote("milestones", "solution_id", "1. prose", {}) == "1. prose"
    assert remote_values.to_remote("milestones_sentence", "solution_id", json.dumps(WORDS["sentence"]), {}) == WORDS["sentence"]


def test_the_page_form_of_a_prose_cell_is_unchanged():
    cell = "1. a 2. b"
    lines = rf.render_lines("milestones", cell, "id", "s", lambda token, solution: None, {})
    assert lines == ["", "1. a", "2. b"] and rf.parse_lines("milestones", "id", lines[0], lines[1:]) == cell


def test_next_goes_down_to_the_lowest_solution_through_the_intents_that_implement_a_solution():
    from esoi.structure.intent_registry.intents import Intent
    top, sub, leaf = Intent("top", None, "", {}), Intent("sub", None, "top", {"implements": "s-a"}), Intent("leaf", None, "sub", {"implements": "s-b"})
    rows = {"top": [{"solution_id": "s-a", "intent_id": "top"}], "sub": [{"solution_id": "s-b", "intent_id": "sub"}, {"solution_id": "s-c", "intent_id": "sub"}],
            "leaf": [{"solution_id": "s-d", "intent_id": "leaf"}]}
    entries = {"s-a": {"target": "2027-01-01", "solution_id": "s-a"}, "s-b": {"target": "", "solution_id": "s-b"}, "s-c": {"target": "2027-02-01", "solution_id": "s-c"},
               "s-d": {"target": "2027-03-01", "solution_id": "s-d"}}

    class Loaded:
        def every_solution(self):
            return [r for rs in rows.values() for r in rs]
    original = next_milestone.next_of
    next_milestone.next_of = lambda config, loaded, solution, today=None, informs=False, tree=None: entries[solution["solution_id"]]
    try:
        assert [l["entry"]["solution_id"] for l in next_milestone.descend(None, Loaded(), [top, sub, leaf], "s-a", None)] == ["s-c"]   # s-c has a target time, s-b has none
        assert [l["entry"]["solution_id"] for l in next_milestone.descend(None, Loaded(), [top, sub, leaf], "s-b", None)] == ["s-d"]
    finally:
        next_milestone.next_of = original


def test_work_writes_to_the_next_open_milestone_and_round_trips_through_its_own_table(cfg):
    put(cfg)
    say = []
    assert next_milestone.write_work(cfg, "project-purpose", "ai", "Ran the harness once.",
                                      "https://example.org/log | the run", say=say.append) == 0
    assert "project-purpose#second" in say[0] and "ai" in say[0]
    folder = next_milestone.work_folder(cfg, "project-purpose")
    rows = read_csv(folder / milestone_work.FILE)
    assert len(rows) == 1 and rows[0]["milestone_id"] == "project-purpose#second"
    assert rows[0]["latest_work"] == "Ran the harness once." and rows[0]["latest_artifacts"] == "https://example.org/log | the run" and rows[0]["by"] == "ai"
    loaded = registry.load(cfg)
    found = next_milestone.next_of(cfg, loaded, next(s for s in loaded.every_solution() if s["solution_id"] == "project-purpose"))
    assert found["latest_work"] == "Ran the harness once." and found["latest_by"] == "ai" and found["latest_at"] == rows[0]["at"]
    lines = []
    next_milestone.run_cli(cfg, "project-purpose", False, say=lines.append)
    text = "\n".join(lines)
    assert "Latest work:       Ran the harness once." in text
    assert "Latest artifacts:  https://example.org/log | the run" in text
    assert f"Updated:           ai, {rows[0]['at']}" in text
    # a second write rewrites the row whole, never appending
    next_milestone.write_work(cfg, "project-purpose#second", "person", "Ran it again.", say=SAY)
    rows = read_csv(folder / milestone_work.FILE)
    assert len(rows) == 1 and rows[0]["latest_work"] == "Ran it again." and rows[0]["by"] == "person"
    assert rows[0]["latest_artifacts"] == "https://example.org/log | the run"   # --work alone leaves latest_artifacts as it was


def test_work_refuses_an_artifact_path_that_does_not_exist(cfg):
    put(cfg)
    say = []
    assert next_milestone.write_work(cfg, "project-purpose#second", "ai", None, "no/such/file.py", say=say.append) == 2
    assert "does not exist" in say[0]


def test_latest_work_is_never_on_the_page_and_adds_no_column_to_the_row(cfg):
    put(cfg)
    next_milestone.write_work(cfg, "project-purpose#second", "ai", "noted toward it", say=SAY)
    sync.sync(cfg, lambda: registry.load(cfg), "write", say=SAY)
    page = (cfg.structure / "SPECS.md").read_text(encoding="utf-8")
    assert "Latest work" not in page and "noted toward it" not in page
    row = next(r for r in read_csv(cfg.structure / "solutions.csv") if r["solution_id"] == "project-purpose")
    assert "latest_work" not in row and "latest_artifacts" not in row


def test_s67_flags_a_row_whose_milestone_is_gone_and_one_with_an_unresolved_path(cfg):
    put(cfg)
    folder = next_milestone.work_folder(cfg, "project-purpose")
    milestone_work.write(folder, "project-purpose#second", "ai", "ok", "no/such/file.py")
    milestone_work.write(folder, "project-purpose#gone", "ai", "stale")
    text = "\n".join(check.check(cfg))
    assert "S67" in text and "does not exist" in text and "project-purpose#gone" in text and "removed" in text
