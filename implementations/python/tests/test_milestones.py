"""Structured milestones: the cell and its words, pages that round-trip, authorship, the check, `esoi next`, the migration and the remote contract."""
import json
from pathlib import Path

import pytest

from conftest import fill_top_intent  # noqa: F401  (the cfg fixture fills the top intent)
from esoi.optimization.keep_metric_record import next_milestone
from esoi.structure.intent_registry import edges, milestone_migration as migration, milestone_work, milestones, registry, rowedit
from esoi.structure.intent_registry.milestones import MetricRef, Milestone
from esoi.structure.intent_registry.tables import read_csv, write_csv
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
    assert "- second [metric=purpose-met@tier-final | target=2027-02-01T09:30]\n  - **Sentence:** People confirm it." in page
    assert "  - **End condition:** When the product ends." in page
    assert sync.problems_of(sync.plans(cfg, registry.load(cfg)), cfg) == []   # reads back without a change
    path = cfg.structure / "SPECS.md"
    path.write_text(page.replace("People confirm it.", "People confirm it, in their words.").replace("- third\n", "- third [target=2027-03-01]\n"), encoding="utf-8")
    sync.sync(cfg, lambda: registry.load(cfg), "apply", by="person", say=SAY)
    row = next(r for r in read_csv(cfg.structure / "solutions.csv") if r["solution_id"] == "project-purpose")
    assert edges.read(row["milestones_sentence"])["second"] == "People confirm it, in their words."
    assert row["milestones"].endswith("third [target=2027-03-01]") and "milestones" in row["human_written_fields"].split(";")
    assert "**Milestones [human]:**" in commands.document(cfg, "project-purpose")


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
    assert len(lines) == 2 and "purpose-met has no tier 2" in lines[0]   # its cascade has a first tier only
    metrics = read_csv(cfg.structure / "metrics.csv")
    for row in metrics:
        if row["metric_id"] == "purpose-met":
            row["cascading_conditionals"] = "whole [sample=full | real=no | gate=all-pass | tier=2] > people [sample=full | real=yes | gate=all-pass | tier=final]"
    write_csv(cfg.structure / "metrics.csv", list(metrics[0]), metrics)
    assert [line for line in check.check(cfg) if line.startswith("S66")] == []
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


def test_next_with_no_intent_returns_the_entry_act_and_an_intent_with_nothing_asks_for_the_first_type(tmp_path):
    from esoi.structure.intent_registry import config as config_module
    (tmp_path / "esoi").mkdir()
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    header = "intent_id,name,vision_statement,opportunities,owner,background,solution_coherence,solution_diagram,implements\n"
    (tmp_path / "esoi" / "intent.csv").write_text(header, encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    out = []
    assert next_milestone.run_cli(cfg, "", True, say=out.append) == 0
    act = json.loads(out[0])["act"]
    assert act["kind"] == "entry" and act["applies"] == "start-where-owner-is" and act["holder"] == {"type": "", "name": ""} and act["perspective"] == {"kind": "", "name": ""}
    assert act["question"] and act["question"] in act["text"] and "to be taken as the answer" in act["text"]   # the question is read from the specification, not worded in code
    (tmp_path / "esoi" / "intent.csv").write_text(header + "demo,Demo,A demo.,,,,,,\n", encoding="utf-8")
    out.clear()
    assert next_milestone.run_cli(cfg, "", True, say=out.append) == 0
    act = json.loads(out[0])["act"]
    assert act["kind"] == "specify-first-type" and act["applies"] == "specification-writing" and act["parameters"] == {"specification_type": "problems"}


def test_a_perspective_is_a_kind_with_an_optional_name_and_defaults_to_automated():
    assert next_milestone.split_perspective("blind-walker:ai") == {"kind": "blind-walker", "name": "ai"}
    assert next_milestone.split_perspective("domain-expert") == {"kind": "domain-expert", "name": ""}
    assert next_milestone.split_perspective("") == {"kind": "automated", "name": ""}


def test_a_holder_is_a_type_with_an_optional_name_and_defaults_come_down_the_class_chain_and_a_tier_overrides_them():
    import dataclasses
    from pathlib import Path
    import esoi
    from esoi.optimization.leaderboard import cascade_stages
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.library_adoption.resolve import holder_of, perspective_of
    assert next_milestone.split_holder("ai:haiku") == {"type": "ai", "name": "haiku"}
    assert next_milestone.split_holder("") == {"type": "code", "name": ""}
    found = config_module.load(Path(esoi.__file__).resolve().parent)
    loaded = registry.load(found[0] if isinstance(found, tuple) else found)
    assert (perspective_of(loaded, "measure-evolvability"), holder_of(loaded, "measure-evolvability")) == ("automated", "code")   # no class below states one: the base default
    assert (perspective_of(loaded, "measure-structure-completeness"), holder_of(loaded, "measure-structure-completeness")) == ("blind-walker", "ai")   # the walk's class
    stages, _ = cascade_stages.parse("walk [perspective=domain-expert:a-person | holder=human:a-person | sample=full]")
    assert stages[0].perspective == "domain-expert:a-person" and stages[0].holder == "human:a-person" and dataclasses.replace(stages[0], holder="").holder == ""


def test_next_for_a_prose_cell_points_at_the_migration(cfg):
    lines = []
    next_milestone.run_cli(cfg, "project-purpose", False, say=lines.append)
    text = "\n".join(lines)
    assert "its milestones are prose" in text and "esoi milestones migrate" in text and "project-purpose#KEY" in text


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


def test_intent_add_writes_a_bare_intent_folder_refuses_to_overwrite_and_dry_runs(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module
    (tmp_path / "esoi").mkdir()
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    header = "intent_id,name,vision_statement,opportunities,owner,background,solution_coherence,solution_diagram,implements\n"
    (tmp_path / "esoi" / "intent.csv").write_text(header + "demo,Demo,A demo.,,,,,,\n", encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    out = []
    assert add_intent.run_cli(cfg, "Garden", "I grow food.", "Zoe", None, False, say=out.append) == 0 and "would write" in out[0]
    assert not (tmp_path / "esoi" / "garden").exists()   # a dry run writes nothing
    assert add_intent.run_cli(cfg, "Garden", "I grow food.", "Zoe", None, True, say=out.append) == 0
    folder = tmp_path / "esoi" / "garden"
    rows = read_csv(folder / "intent.csv")
    assert rows[0]["intent_id"] == "garden" and rows[0]["name"] == "Garden" and rows[0]["vision_statement"] == "I grow food." and rows[0]["owner"] == "Zoe"
    for name in ("problems", "ideals", "solutions", "implementations", "metrics"):
        assert read_csv(folder / f"{name}.csv") == []   # header only: no example content
    assert not list(folder.glob("*.py")) and not (folder / "esoi.toml").exists()
    out.clear()
    assert add_intent.run_cli(cfg, "Garden", "again", "", None, True, say=out.append) == 2 and "already exists" in out[0]
    assert add_intent.run_cli(cfg, "Pond", "", "", None, True, say=out.append) == 2   # a vision statement is required


def test_intent_add_in_a_folder_with_only_a_configuration_makes_the_first_intent_its_top_intent(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    out = []
    assert add_intent.run_cli(cfg, "My life", "I live well.", "", None, True, say=out.append) == 0
    assert read_csv(tmp_path / "esoi" / "intent.csv")[0]["intent_id"] == "my-life"
    result = []
    assert next_milestone.run_cli(cfg, "my-life", True, say=result.append) == 0 and json.loads(result[0])["act"]["kind"] == "specify-first-type"
    assert add_intent.run_cli(cfg, "My life", "again", "", None, True, say=out.append) == 2   # nothing is overwritten


def test_choose_intent_lists_candidates_and_a_subfolder_intent_is_not_parentless(tmp_path):
    from types import SimpleNamespace
    from esoi.structure.intent_registry import add_intent, config as config_module
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    out = []
    for name in ("My life", "Body", "Work"):
        assert add_intent.run_cli(cfg, name, "A vision.", "", None, True, say=out.append) == 0
    result = []
    assert next_milestone.run_cli(cfg, "", True, say=result.append) == 0
    act = json.loads(result[0])["act"]   # nothing connects the three yet, so what comes first is asked before anything is written for one of them
    assert act["kind"] == "choose-intent" and [c["id"] for c in act["candidates"]] == ["my-life", "body", "work"] and "others wait on" in act["question"]
    (tmp_path / "esoi" / "problems.csv").write_text("problem_id,intent_id,name,description\np1,my-life,A,B\n", encoding="utf-8")
    result.clear()
    assert next_milestone.run_cli(cfg, "", True, say=result.append) == 0
    assert json.loads(result[0])["act"]["kind"] == "specify-next-type"   # one that has begun goes on: subfolder intents are not parent-less
    assert any("placed in the folder of my-life, implements nothing yet" in line for line in out)
    act = next_milestone.choose_intent_act(registry.load(cfg), [SimpleNamespace(intent_id="a", row={"name": ""}), SimpleNamespace(intent_id="b", row={"name": "B"})])
    assert act["kind"] == "choose-intent" and act["candidates"] == [{"id": "a", "name": "(unnamed)"}, {"id": "b", "name": "B"}] and "Which of these is this about, or is it something new?" in act["text"]


def test_a_partly_specified_intent_asks_for_the_first_type_it_lacks(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    add_intent.run_cli(cfg, "My life", "A vision.", "", None, True, say=lambda t: None)
    (tmp_path / "esoi" / "problems.csv").write_text("problem_id,intent_id,name,description\np1,my-life,A,B\n", encoding="utf-8")
    result = []
    assert next_milestone.run_cli(cfg, "my-life", True, say=result.append) == 0
    act = json.loads(result[0])["act"]
    assert act["kind"] == "specify-next-type" and act["parameters"]["specification_type"] == "ideals"   # one line of each type first: the problem's other fields can wait


def test_intent_add_options_id_fallback_if_missing_under(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    out = []
    assert add_intent.run_cli(cfg, "日本", "A vision.", "", None, True, say=out.append) == 0 and "hash of it" in out[0] and "intent-" in out[0]
    (tmp_path / "other").mkdir()
    assert add_intent.run_cli(cfg, "Life", "v", "", "other", True, say=out.append) == 2 and "neither inside the structure folder" in out[-1]
    out.clear()
    assert add_intent.run_cli(cfg, "Body", "v", "", None, True, say=out.append, given_id="body") == 0
    assert add_intent.run_cli(cfg, "Body", "v", "", None, True, say=out.append, given_id="body", if_missing=True) == 0 and "kept" in out[-1]
    assert add_intent.run_cli(cfg, "Body", "v", "", None, True, say=out.append, given_id="body") == 2
    assert add_intent.run_cli(cfg, "Lung", "v", "", "elsewhere", False, say=out.append) == 2   # not a folder of the project


def test_an_unplaced_subfolder_intent_is_advisory_with_its_fix_and_the_check_prints_fixes(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module
    from esoi.structure.structure_check import check
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    out = []
    add_intent.run_cli(cfg, "My life", "A vision.", "a;b", None, True, say=out.append, by="ai")
    add_intent.run_cli(cfg, "Body", "A vision.", "", None, True, say=out.append)
    assert not any("no human_written_fields column" in line for line in out)   # the first intent now gets the column, so who chose its words is recorded
    lines = []
    check.run_cli(cfg, False, False, say=lines.append, findings=True)
    text = "\n".join(lines)
    assert "Body isn't connected to a solution yet. Run `esoi next body`" in text and "esoi specs set body implements" not in text   # a plain question, no command template
    assert not any(line.startswith("S28 body") for line in lines if not line.startswith("  "))   # tracked, not a failure
    assert any(line.startswith("fix S1: a file is not listed under any component") for line in lines) or "S1 " not in text
    assert read_csv(tmp_path / "esoi" / "intent.csv")[0]["owner"] == "a;b"   # a list is stored as given


def test_an_unplaced_intent_asks_which_solution_of_its_parent_it_helps_carry_out(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    for name in ("My life", "Body"):
        add_intent.run_cli(cfg, name, "A vision.", "", None, True, say=lambda t: None)
    out = []
    next_milestone.run_cli(cfg, "body", True, say=out.append)
    act = json.loads(out[0])["act"]
    assert act["kind"] == "place-intent" and act["choices"] == [] and act["next_step"]["command"] == "esoi next my-life"   # the parent has no solution to connect to
    header = "solution_id,name,purpose\n"
    (tmp_path / "esoi" / "solutions.csv").write_text(header + "keep-fit,Keep fit,Move daily.\neat-well,Eat well,Eat food.\n", encoding="utf-8")
    out.clear()
    next_milestone.run_cli(cfg, "body", True, say=out.append)
    act = json.loads(out[0])["act"]
    assert [c["solution_id"] for c in act["choices"]] == ["keep-fit", "eat-well"] and act["choices"][0]["command"] == "esoi place body --solution keep-fit --apply" and act["choices"][0]["dry_run"] == "esoi place body --solution keep-fit"
    assert act["later"]["command"] is None and "Which one does Body help carry out?" in act["question"]
    lines = []
    next_milestone.run_cli(cfg, "body", False, say=lines.append)
    assert "- keep-fit: Keep fit: Move daily.\n     esoi place body --solution keep-fit --apply" in "\n".join(lines) and "- later: None of these, I'll decide later" in "\n".join(lines)


def test_place_is_a_dry_run_by_default_refuses_wrong_solutions_and_placed_intents_and_writes_through_the_row_writer(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module, place_intent
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    for name in ("My life", "Body"):
        add_intent.run_cli(cfg, name, "A vision.", "", None, True, say=lambda t: None)
    (tmp_path / "esoi" / "solutions.csv").write_text("solution_id,name,purpose\nkeep-fit,Keep fit,Move.\neat-well,Eat well,Eat.\n", encoding="utf-8")
    out = []
    assert place_intent.run_cli(cfg, "body", "nope", True, False, say=out.append) == 2 and "valid: keep-fit, eat-well" in out[-1]
    assert place_intent.run_cli(cfg, "my-life", "keep-fit", True, False, say=out.append) == 2 and "no parent" in out[-1]
    assert place_intent.run_cli(cfg, "ghost", "keep-fit", True, False, say=out.append) == 2
    assert place_intent.run_cli(cfg, "body", "keep-fit", False, False, say=out.append) == 0 and "would change" in out[-1]
    assert read_csv(tmp_path / "esoi" / "body" / "intent.csv")[0]["implements"] == ""   # a dry run writes nothing
    assert place_intent.run_cli(cfg, "body", "keep-fit", True, False, say=out.append) == 0
    assert read_csv(tmp_path / "esoi" / "body" / "intent.csv")[0]["implements"] == "keep-fit"
    assert place_intent.run_cli(cfg, "body", "eat-well", True, False, say=out.append) == 2 and "--replace" in out[-1]
    assert place_intent.run_cli(cfg, "body", "eat-well", True, True, say=out.append) == 0
    assert read_csv(tmp_path / "esoi" / "body" / "intent.csv")[0]["implements"] == "eat-well"


def test_prompt_routing_specs_add_and_move_owners_and_the_bare_init(tmp_path):
    import io
    from contextlib import redirect_stdout
    from esoi.standards.the_standard.scaffold import init_bare
    from esoi.structure.intent_registry import add_intent, config as config_module, place_intent, specs_edit
    from esoi.understanding.solution_consideration import knowledge
    init_bare(tmp_path, say=lambda t: None)
    assert "package" not in (tmp_path / "esoi.toml").read_text(encoding="utf-8").replace("# ", "").split("records")[0].replace("project", "")   # a clean file: no package, no code
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    out = []
    # the prompt: empty or "I don't know" is Life Design; other text is taken as the answer and left for a judgement
    next_milestone.run_cli(cfg, "", True, say=out.append, prompt="I don't know")
    assert json.loads(out[-1])["act"]["route"] == "life-design"
    next_milestone.run_cli(cfg, "", True, say=out.append, prompt="start a garden")
    act = json.loads(out[-1])["act"]
    assert act["kind"] == "interpret-request" and act["route"] in ("choose-among-candidates", "act-on-the-closest") and act["input"] == {"top_of_mind": "start a garden"}
    for name, owner in (("My life", "Zoe"), ("Garden", "Ann;Bo")):
        add_intent.run_cli(cfg, name, "A vision.", owner, None, True, say=lambda t: None)
    add_intent.run_cli(cfg, "", "", "", None, True, say=lambda t: None, unplaced=True) if False else None
    # specs add and move: dry run first, refusals for unknown ids
    lines, error = specs_edit.add(cfg, "my-life", "problem", "Weeds take over the beds", "person", False)
    assert error is None and "would add" in lines[0] and not read_csv(tmp_path / "esoi" / "problems.csv")
    specs_edit.add(cfg, "my-life", "problem", "Weeds take over the beds", "person", True)
    assert read_csv(tmp_path / "esoi" / "problems.csv")[0]["problem_id"] == "prob-weeds-take-over-the-beds"
    assert specs_edit.add(cfg, "nope", "problem", "x", "person", True)[1] and specs_edit.move(cfg, "prob-weeds-take-over-the-beds", "nope", True)[1]
    assert "would move" in specs_edit.move(cfg, "prob-weeds-take-over-the-beds", "garden", False)[0][0]
    specs_edit.move(cfg, "prob-weeds-take-over-the-beds", "garden", True)
    assert read_csv(tmp_path / "esoi" / "garden" / "problems.csv")[0]["problem_id"] == "prob-weeds-take-over-the-beds" and not read_csv(tmp_path / "esoi" / "problems.csv")
    # existing material attached to an intent, and read back
    knowledge.add(cfg, {"claim": "A shed exists.", "source": "person:Ann, 2026-12-19", "solution_ids": ["garden"]})
    assert next_milestone.existing_material(cfg, "garden") == ["A shed exists."]
    # co-owners: only a listed owner confirms, a different answer from another owner is kept, and the disagreement goes to the parent's owner
    (tmp_path / "esoi" / "solutions.csv").write_text("solution_id,name,purpose\nkeep,Keep,K.\neat,Eat,E.\n", encoding="utf-8")
    assert place_intent.plan(cfg, "garden", "keep", True, False, "Zed")[1].startswith("'Zed' is not an owner")
    place_intent.plan(cfg, "garden", "keep", True, False, "Ann")
    assert "recorded" in place_intent.plan(cfg, "garden", "eat", True, False, "Bo")[0][0]   # a recorded disagreement is an answer, not an error
    out.clear()
    next_milestone.run_cli(cfg, "garden", True, say=out.append)
    act = json.loads(out[0])["act"]
    assert act["kind"] == "owners-disagree" and act["answers"] == {"Ann": "keep", "Bo": "eat"} and act["decider"]["owners"] == ["Zoe"]


def test_the_next_step_of_a_new_specification_a_solution_without_milestones_a_spec_id_refusal_and_owner_field_proposals(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module, owner_fields, specs_edit
    (tmp_path / "esoi.toml").write_text('package = "demo"\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    for name, owner in (("My life", "Zoe"), ("Body", "Ann;Bo")):
        add_intent.run_cli(cfg, name, "A vision.", owner, None, True, say=lambda t: None)
    specs_edit.add(cfg, "body", "problem", "Stiff joints", "person", True)
    from esoi.optimization.keep_metric_record import specify_acts
    from esoi.structure.intent_registry import intents
    act = specify_acts.specify_field_act(cfg, next(i for i in intents.discover(cfg) if i.intent_id == "body"))
    assert act["kind"] == "specify-field" and act["spec_id"] == "prob-stiff-joints" and act["command"].startswith("esoi specs set prob-stiff-joints ") and act["command"].endswith("--by person")
    out = []
    assert next_milestone.run_cli(cfg, "prob-stiff-joints", False, say=out.append) == 0 and "esoi next body" in out[0] and "is a problem" in out[0]   # the refusal says what to run
    specs_edit.add(cfg, "body", "solution", "A morning stretch", "person", True)
    out.clear()
    next_milestone.run_cli(cfg, "a-morning-stretch", True, say=out.append)
    first = json.loads(out[0])["act"]
    assert first["kind"] == "add-problem" and "esoi specs add body problem" in first["command"]   # a solution with no problem that exists is asked for one first
    specs_edit.write_field(cfg, "a-morning-stretch", "problem_ids", "prob-stiff-joints", "upsert", "person", True)
    out.clear()
    next_milestone.run_cli(cfg, "a-morning-stretch", True, say=out.append)
    gap = json.loads(out[0])["act"]
    assert gap["kind"] == "specify-solution-field" and gap["field"] == "purpose" and "esoi specs set a-morning-stretch purpose" in gap["command"]
    # two owners write one field: the second is held as a proposal, and next names the disagreement for the parent's owner
    assert owner_fields.before_set(cfg, "prob-stiff-joints", "who_has_it", "Everyone", "Ann", False) == (True, "")
    rowedit.write_changes(cfg, rowedit.locate(cfg, "prob-stiff-joints"), {"who_has_it": "Everyone"}, "person")
    owner_fields.after_set(cfg, "prob-stiff-joints", "who_has_it", "Everyone", "Ann", False)
    write, message = owner_fields.before_set(cfg, "prob-stiff-joints", "who_has_it", "Office workers", "Bo", False)
    assert write is False and "held as a proposal" in message
    assert owner_fields.before_set(cfg, "prob-stiff-joints", "who_has_it", "Everyone, and drivers", "Ann", False)[0] is True   # the same owner writing again replaces
    out.clear()
    next_milestone.run_cli(cfg, "body", True, say=out.append)
    act = json.loads(out[0])["act"]
    assert act["kind"] == "owners-disagree" and act["scope"] == "field" and act["decider"]["owners"] == ["Zoe"]
    assert owner_fields.before_set(cfg, "prob-stiff-joints", "who_has_it", "Office workers", "Bo", True)[0] is False   # only the parent's owner decides
    assert owner_fields.before_set(cfg, "prob-stiff-joints", "who_has_it", "Office workers", "Zoe", True)[0] is True


def test_the_integrated_self_is_one_top_intent_with_area_solutions_and_placed_area_intents(tmp_path):
    from esoi.structure.intent_registry import add_intent, config as config_module, integrated_self, intents
    from esoi.structure.structure_check import check
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    out = []
    assert integrated_self.design(cfg, "My integrated self", "I live as one whole person.", None, "owner", False, say=out.append, seed=True) == 0 and "would write" in out[0]
    assert not (tmp_path / "esoi" / "intent.csv").exists()   # a dry run writes nothing
    assert integrated_self.design(cfg, "My integrated self", "I live as one whole person.", "Body;Work=I do work I value", "owner", True, say=out.append) == 0
    rows = {i.intent_id: i for i in intents.discover(cfg)}
    assert set(rows) == {"my-integrated-self", "body", "work"} and rows["body"].row["implements"] == "body-area" and rows["work"].row["vision_statement"] == "I do work I value"
    assert [r["solution_id"] for r in read_csv(tmp_path / "esoi" / "solutions.csv")] == ["body-area", "work-area"]
    assert read_csv(tmp_path / "esoi" / "solutions.csv")[0]["implementations"] == "body"
    assert integrated_self.design(cfg, "Again", "v", None, "owner", True, say=out.append, seed=True) == 2   # an empty project only
    assert add_intent.run_cli(cfg, "Mind", "v", "", None, True, say=out.append, implements="nope") == 2   # the solution must be one of the project's
    lines = []
    check.run_cli(cfg, False, False, say=lines.append, findings=True)
    assert not any(line.startswith("S28 ") for line in lines if not line.startswith("  "))   # the area intents are placed: S28 waits on their words as advisory only


def test_the_default_finder_the_metric_writer_and_the_loop_complete_act(tmp_path):
    from esoi.understanding.find_applicable_solution.lexical_finder import lexical_finder
    from esoi.optimization.keep_metric_record import specify_acts
    from esoi.structure.intent_registry import add_intent, config as config_module, intents, specs_edit
    entries = [{"id": "structure-check", "kind": "solution", "title": "Check the structure rules", "purpose": "Check a project's structure", "approach": "", "summary": ""},
               {"id": "bread", "kind": "solution", "title": "Bake bread", "purpose": "Bake sourdough", "approach": "", "summary": ""}, {"id": "i", "kind": "intent", "title": "Check", "summary": ""}]
    found = lexical_finder(entries, "check the structure of a project", count=3)
    assert [c["id"] for c in found] == ["structure-check"] and found[0]["likelihood"] > 0.2   # lexical: word overlap, solutions only
    assert lexical_finder(entries, "quantum chromodynamics", count=3) == []
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    found_cfg = config_module.load(tmp_path)
    cfg = found_cfg[0] if isinstance(found_cfg, tuple) else found_cfg
    add_intent.run_cli(cfg, "Garden", "I grow food.", "", None, True, say=lambda t: None)
    specs_edit.add(cfg, "garden", "solution", "Mulch the beds", "person", True)
    assert specs_edit.add(cfg, "garden", "metric", "Share of clear beds", "person", True)[1].startswith("a metric measures a solution")   # --solution is required
    lines, error = specs_edit.add(cfg, "garden", "metric", "Share of clear beds", "person", False, solution="mulch-the-beds")
    assert error is None and "would add" in lines[0] and not (tmp_path / "evaluation").exists()   # a dry run writes nothing
    row = next(r for r in __import__("esoi.structure.intent_registry.registry", fromlist=["load"]).load(cfg).every_solution() if r["solution_id"] == "mulch-the-beds")
    act = specify_acts.form_metric_act(cfg, None, row)
    assert act["kind"] == "form-metric" and act["dry_run"].endswith("--solution mulch-the-beds") and "formula" in act["fills_next"]
    specs_edit.add(cfg, "garden", "metric", "Share of clear beds", "person", True, solution="mulch-the-beds")
    assert not (tmp_path / "evaluation").exists()   # no program measures it, so no code is scaffolded: how each try went is noted by hand
    assert read_csv(tmp_path / "esoi" / "metrics.csv")[0]["command"].startswith("esoi attest mulch-the-beds ")
    assert read_csv(tmp_path / "esoi" / "solutions.csv")[0]["metric_ids"] == "metric-share-of-clear-beds"
    garden = next(i for i in intents.discover(cfg) if i.intent_id == "garden")
    assert specify_acts.specify_field_act(cfg, garden)["spec_kind"] in ("solution", "metric")


def test_the_condition_evaluator_the_flow_runner_with_its_limit_and_budget_failures_and_rollback(tmp_path, monkeypatch):
    from esoi.structure.intent_registry import add_intent, config as config_module
    from esoi.runtime.evaluate_a_condition import conditions
    from esoi.structure.intent_registry.roll_back_a_change import rollback
    from esoi.runtime.run_a_solution_flow import run_records
    from esoi.runtime.run_a_solution_flow import flow_run
    assert conditions.evaluate("n >= 3 and 'a' in tags", {"n": 3, "tags": ["a"]})["result"] is True
    assert conditions.evaluate("__import__('os')", {})["result"] is None and conditions.evaluate("m > 1", {})["findings"]   # refused, not run; an unbound name
    assert conditions.evaluate_circumstance("model=fast and size in a|b", {"model": "fast", "size": "a"})["result"] is True   # the existing grammar, one shape
    monkeypatch.setenv("ESOI_REUSE_DIR", str(tmp_path / "cache"))
    (tmp_path / "esoi.toml").write_text('records.template_version = 12\n', encoding="utf-8")
    found = config_module.load(tmp_path)
    cfg = found[0] if isinstance(found, tuple) else found
    add_intent.run_cli(cfg, "Garden", "I grow food.", "", None, True, say=lambda t: None)
    flow = {"inputs": {"beds": 0}, "steps": [{"id": "count", "repeat_until": "beds >= 5", "max": 3, "do": [{"id": "plant", "bind": {"beds": "beds + 1"}}]}]}
    (tmp_path / "esoi" / "flow.json").write_text(__import__("json").dumps(flow), encoding="utf-8")
    out = []
    assert flow_run.run_flow(cfg, "garden", False, say=out.append) == 0 and "repeat until beds >= 5" in "\n".join(out)   # a dry run shows the steps
    assert not run_records.flow_record("garden", tmp_path)
    assert flow_run.run_flow(cfg, "garden", True, say=out.append) == 0
    record = run_records.flow_record("garden", tmp_path)
    assert record["outcome"] == "limit-reached" and record["loops"][0]["iterations"] == 3 and "ask the owner" in record["loops"][0]["then"]   # the limit is data
    flow["steps"] = [{"id": "a", "call": "esoi-behaviour-judge", "input": "'" + str(Path(__file__).resolve().parents[3]) + "'", "as": "x"}, {"id": "b", "call": "esoi-behaviour-judge", "input": "'" + str(tmp_path) + "'", "as": "y"}]
    (tmp_path / "esoi" / "flow.json").write_text(__import__("json").dumps(flow), encoding="utf-8")
    flow_run.run_flow(cfg, "garden", True, budget={"calls": 1}, say=out.append)
    record = run_records.flow_record("garden", tmp_path)
    assert record["outcome"] == "budget-out" and record["remaining"] == ["b"] and record["spent"]["calls"] == 1
    act = next_milestone.flow_outcome_act(cfg, "garden")
    assert act["kind"] == "resume-or-lower-scope" and "--budget calls=2" in act["text"]
    run_records.record_failure("some-solution", "arm", {"x": 1}, ValueError("boom"), tmp_path, where="esoi.run")
    assert run_records.unresolved(tmp_path)[0]["inputs_hash"] and next_milestone.recovery_act(cfg, __import__("esoi.structure.intent_registry.registry", fromlist=["load"]).load(cfg), ["some-solution"])["kind"] == "recover"
    run_records.resolve_failures("some-solution", tmp_path)
    assert not run_records.unresolved(tmp_path)
    # rollback: a person's change over earlier text is put back, with the reason recorded; with no record, only git help is printed
    from esoi.structure.intent_registry import specs_edit
    specs_edit.add(cfg, "garden", "problem", "Weeds take over the beds", "person", True)
    for text in ("Gardeners", "Everyone who gardens"):
        rowedit.write_changes(cfg, rowedit.locate(cfg, "prob-weeds-take-over-the-beds"), {"who_has_it": text}, "person")
    lines, error = rollback.plan(cfg, "prob-weeds-take-over-the-beds", "", "", False)
    assert error is None and "back to: Gardeners" in "\n".join(lines)
    assert rollback.plan(cfg, "prob-weeds-take-over-the-beds", "", "", True)[1].startswith("a rollback records why")
    rollback.plan(cfg, "prob-weeds-take-over-the-beds", "", "it was wrong", True)
    assert read_csv(tmp_path / "esoi" / "problems.csv")[0]["who_has_it"] == "Gardeners"
    assert "git -C" in "\n".join(rollback.plan(cfg, "garden", "", "", False)[0])
