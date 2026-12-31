"""A metric is tied to its solutions: template groups, the fallback reading, the migration, the switching tier default and the knowledge prompts."""
import csv
import json
from types import SimpleNamespace

from esoi.optimization.leaderboard import switching_policy
from esoi.structure.intent_registry import measuring
from esoi.structure.intent_registry.template_sync import template
from esoi.structure.intent_registry.tables import write_csv
from esoi.understanding.readable_specs import spec_knowledge
from esoi.understanding.solution_consideration import knowledge_template

SAMPLE = """# A skill

Intent specification:
The five specification templates within an intent:
- **Solution**: A way.
    - Specify:
        - Name: What is it called?
        - Limitations (optional): What are inherent limitations?
- **Metric**: A measure.
    - Specify:
        - Customized field prompts for solutions intended as metrics:
            - Name: What is measured?
            - Purpose (one-liner): What does it ensure?
            - Limitations (optional): What can it not see?
        - The solution's metric:
            - Record: What is recorded?
            - Switching tier (optional): At which conditional to switch? Tier 4 by default
            - Expiration (optional): When rerun?
    - Connects to:
        - The one **Solution** that it measures

## Principles
"""


def keys(rows, entity, group):
    return [r["field_key"] for r in rows if r["entity"] == entity and r["group"] == group]


def test_a_group_line_with_nested_fields_is_read_as_fields():
    rows, notes = template.parse(SAMPLE)
    assert keys(rows, "metric", "specify") == ["record", "switching_tier", "expiration"]
    assert keys(rows, "metric", "measuring") == ["name", "purpose", "limitations"]
    assert keys(rows, "solution", "specify") == ["name", "limitations"]
    required = {r["field_key"]: r["required"] for r in rows if r["entity"] == "metric" and r["group"] != "meta"}
    assert required == {"name": "no", "purpose": "no", "limitations": "no", "record": "yes", "switching_tier": "no", "expiration": "no"}
    assert next(r for r in rows if r["entity"] == "metric" and r["field_key"] == "purpose")["one_liner"] == "yes"
    assert not any("guessed" in n for n in notes)


def test_a_metric_reads_its_text_from_the_measuring_solution_and_falls_back_to_its_own():
    metrics = [{"metric_id": "m1", "measuring_solution_ids": "s1", "name": "", "purpose": ""},
               {"metric_id": "m2", "name": "Old", "purpose": "Old purpose"}]
    solutions = [{"solution_id": "s1", "name": "New", "purpose": "New purpose", "limitations": "Blind to tone"}]
    legacy = measuring.resolve(metrics, solutions)
    assert (metrics[0]["name"], metrics[0]["purpose"], metrics[0]["limitations"]) == ("New", "New purpose", "Blind to tone")
    assert metrics[1]["purpose"] == "Old purpose" and legacy == ["m2"]


def test_a_library_way_of_measuring_does_not_replace_what_the_metric_says_it_ensures():
    metrics = [{"metric_id": "m", "measuring_solution_ids": "s1", "purpose": "Ensures that bread rises.", "limitations": ""}]
    measuring.resolve(metrics, [{"solution_id": "s1", "adopts": "@lib/s1", "purpose": ""}], lambda row: {"purpose": "Let people rely on results.", "limitations": "Only what is run."})
    assert metrics[0]["purpose"] == "Ensures that bread rises." and metrics[0]["limitations"] == "Only what is run."


def test_a_measuring_solution_adopted_from_a_library_gives_the_library_words_unless_the_row_states_its_own():
    metrics = [{"metric_id": "m1", "measuring_solution_ids": "s1", "name": "", "purpose": ""},
               {"metric_id": "m2", "measuring_solution_ids": "s2", "name": "", "purpose": ""}]
    solutions = [{"solution_id": "s1", "adopts": "@lib/s1", "name": "", "purpose": ""},
                 {"solution_id": "s2", "adopts": "@lib/s2", "name": "Ours", "purpose": ""}]
    library = {"@lib/s1": {"name": "Case-set score", "purpose": "Score cases", "limitations": "Unwritten kinds unseen"},
               "@lib/s2": {"name": "Theirs", "purpose": "Their purpose"}}
    measuring.resolve(metrics, solutions, lambda row: library.get(row["adopts"]))
    assert (metrics[0]["name"], metrics[0]["purpose"], metrics[0]["limitations"]) == ("Case-set score", "Score cases", "Unwritten kinds unseen")
    assert (metrics[1]["name"], metrics[1]["purpose"]) == ("Ours", "Their purpose")   # a field the row states is its own; one it leaves empty is the library's


def test_parameters_are_a_json_object_or_plain_text_for_one_measuring_solution():
    assert measuring.parameters_of({"measuring_solution_ids": "a;b", "parameters": json.dumps({"a": "x", "b": "y"})}) == {"a": "x", "b": "y"}
    assert measuring.parameters_of({"measuring_solution_ids": "a", "parameters": "plain"}) == {"a": "plain"}
    assert measuring.more_than_one_measured([{"metric_id": "m", "solution_ids": "a;b"}]) == [("m", ["a", "b"])]


def make_repo(tmp_path):
    folder = tmp_path / "esoi"
    folder.mkdir()
    write_csv(folder / "metrics.csv", ["metric_id", "name", "purpose", "record", "limitations", "solution_ids", "human_written_fields"],
              [{"metric_id": "metric-speed", "name": "Speed", "purpose": "Ensures it is fast.", "record": "ms", "limitations": "Warm only.", "solution_ids": "sol",
                "human_written_fields": "purpose"}])
    write_csv(folder / "solutions.csv", ["solution_id", "name", "description", "purpose", "approach", "measures_of_success", "milestones", "reviewed_by", "human_written_fields"],
              [{"solution_id": "sol", "name": "Sol", "purpose": "Do it."}])
    (tmp_path / "esoi.toml").write_text('structure_dir = "esoi"\n', encoding="utf-8")
    return tmp_path


def read(path):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_the_migration_moves_the_text_once_and_a_dry_run_writes_nothing(tmp_path):
    from esoi.structure.intent_registry.config import load
    root = make_repo(tmp_path)
    config = load(root)
    before = (root / "esoi" / "metrics.csv").read_text(encoding="utf-8")
    plan = measuring.migrate(config, apply=False, today="2026-12-15")
    assert (plan.migrated, plan.created, plan.reused, plan.needs_author) == (1, 1, 0, ["measure-speed"]) and (root / "esoi" / "metrics.csv").read_text(encoding="utf-8") == before
    measuring.migrate(config, apply=True, today="2026-12-15")
    metric = read(root / "esoi" / "metrics.csv")[0]
    assert metric["measuring_solution_ids"] == "measure-speed" and "purpose" not in metric and "name" not in metric
    made = next(r for r in read(root / "esoi" / "solutions.csv") if r["solution_id"] == "measure-speed")
    assert (made["name"], made["purpose"], made["limitations"]) == ("Speed", "Ensures it is fast.", "Warm only.")
    assert made["human_written_fields"] == "purpose"
    assert made["description"] == "Ensures it is fast. It records ms." and made["measures_of_success"] == "A good value of: ms. Measured on sol."
    assert (made["approach"], made["milestones"], made["milestones_sentence"]) == ("", "", "") and measuring.placeholder_fields(made) == []
    again = measuring.migrate(config, apply=True, today="2026-12-15")
    assert again.migrated == 0 and len(read(root / "esoi" / "solutions.csv")) == 2


def test_the_migration_reuses_a_solution_with_the_same_purpose(tmp_path):
    from esoi.structure.intent_registry.config import load
    root = make_repo(tmp_path)
    solutions = read(root / "esoi" / "solutions.csv")
    solutions.append({"solution_id": "already", "name": "Already", "purpose": "Ensures it is fast."})
    write_csv(root / "esoi" / "solutions.csv", list(solutions[0]), solutions)
    plan = measuring.migrate(load(root), apply=True, today="2026-12-15")
    assert (plan.created, plan.reused) == (0, 1)
    assert read(root / "esoi" / "metrics.csv")[0]["measuring_solution_ids"] == "already"


def test_a_metric_states_its_switching_tier_as_the_default_and_the_configuration_overrides_it(tmp_path):
    config = SimpleNamespace(switching={}, root=tmp_path, structure=tmp_path)
    assert switching_policy.sufficient_tier_for(config, "s", {"switching_tier": "Tier 3"}) == "3"
    assert switching_policy.sufficient_tier_for(config, "s", {"switching_tier": "final"}) == "final"
    assert switching_policy.sufficient_tier_for(config, "s", {}) == ""
    stated = SimpleNamespace(switching={"s": {"sufficient_tier": "2"}}, root=tmp_path, structure=tmp_path)
    assert switching_policy.sufficient_tier_for(stated, "s", {"switching_tier": "Tier 3"}) == "2"


def test_knowledge_perspective_and_context_are_two_optional_fields_that_round_trip_on_the_page():
    items = [{"id": "k-a-1", "claim": "A claim.", "kind": "lesson", "source": "person:J", "perspective": "Joshua", "context": "the library"}]
    lines = spec_knowledge.render(items)
    assert lines == ["- A claim. *(lesson; person:J)* [perspective: Joshua] [context: the library] <!-- k-a-1 -->"]
    assert spec_knowledge.parse(lines[0], [])[0]["perspective"] == "Joshua" and spec_knowledge.parse(lines[0], [])[0]["context"] == "the library"
    plain = spec_knowledge.parse("- A claim. *(lesson; person:J)* <!-- k-a-2 -->", [])[0]
    assert plain["perspective"] == "" and plain["context"] == ""
    prompts = {r["field_key"]: r for r in knowledge_template.rows() if r["group"] == "specify"}
    assert prompts["perspective"]["required"] == "no" and prompts["context"]["required"] == "no" and prompts["claim"]["required"] == "yes"


def test_the_same_claim_from_distinct_perspectives_is_two_knowledge_items(tmp_path):
    from esoi.structure.intent_registry.config import load
    from esoi.understanding.solution_consideration import knowledge
    config = load(make_repo(tmp_path))
    base = {"claim": "Structure follows the problems.", "kind": "lesson", "source": "person:J", "solution_ids": ["sol"]}
    first, made = knowledge.add(config, {**base, "perspective": "Joshua"})
    again, repeated = knowledge.add(config, {**base, "perspective": "joshua"})
    other, distinct = knowledge.add(config, {**base, "perspective": "the dissertation's field", "context": "ESOI, 2026"})
    assert made and not repeated and distinct and len({first, again, other}) == 2
    rows = read(tmp_path / "esoi" / "knowledge.csv")
    assert [r["perspective"] for r in rows] == ["Joshua", "the dissertation's field"] and rows[1]["context"] == "ESOI, 2026"


def test_feedback_is_a_kind_of_knowledge_that_names_who_gave_it(tmp_path):
    from types import SimpleNamespace
    from esoi.structure.intent_registry.config import load
    from esoi.understanding.solution_consideration import knowledge
    config = load(make_repo(tmp_path))
    given = {"kind": "feedback", "solution_ids": ["sol"]}
    knowledge.add(config, {**given, "claim": "The page is too long.", "source": "person:Ana, 2026-12-30"})
    nameless, _ = knowledge.add(config, {**given, "claim": "The button is hard to find.", "source": "a survey"})
    registry = SimpleNamespace(every_solution=lambda: [{"solution_id": "sol"}])
    assert [key for key, problem in knowledge.problems(config, registry, {}) if "who gave it" in problem] == [nameless]


OLD = {"approach": "See the metric's record and cascading conditionals.", "description": "Carries out metric-speed for sol.",
       "measures_of_success": "metric-speed is recorded for every implementation of sol.", "milestones": "carries-out-metric",
       "milestones_sentence": json.dumps({"carries-out-metric": "metric-speed is carried out and its result recorded."})}


def test_the_fixed_sentences_an_earlier_migration_wrote_are_found_and_real_words_are_not():
    assert measuring.placeholder_fields(OLD) == ["approach", "description", "measures_of_success", "milestones", "milestones_sentence"]
    assert measuring.placeholder_fields({**OLD, "measures_of_success": "metric-speed is recorded for every implementation it measures."}) == [
        "approach", "description", "measures_of_success", "milestones", "milestones_sentence"]
    real = {"approach": "Run each case through the path its users take.", "description": "Carries out the cases one by one through the path its users take.",
            "measures_of_success": "The share of cases that pass.", "milestones": "cases-pass",
            "milestones_sentence": json.dumps({"cases-pass": "Every case passes."})}
    assert measuring.placeholder_fields(real) == [] and measuring.placeholder_fields({}) == []


def test_advisory_s68_names_a_solution_that_still_holds_the_fixed_sentences_and_a_waiver_silences_it(repo):
    from esoi.structure.intent_registry import config, tables
    from esoi.structure.structure_check import check
    path = repo / "esoi" / "solutions.csv"
    rows, header = tables.read_csv(path), tables.read_header(path)
    target = next(r for r in rows if r["solution_id"] == "project-structure")
    target.update(OLD)
    tables.write_csv(path, header, rows)
    lines = [line for line in check.check_all(config.load(repo))[1] if line.startswith("S68 project-structure")]
    assert len(lines) == 1 and "approach, description, measures_of_success, milestones, milestones_sentence" in lines[0]
    tables.write_csv(repo / "esoi" / "waivers.csv", ["rule", "path", "reason"], tables.read_csv(repo / "esoi" / "waivers.csv") + [
        {"rule": "S68", "path": "project-structure", "reason": "a test waiver"}])
    assert [line for line in check.check_all(config.load(repo))[1] if line.startswith("S68 project-structure")] == []
