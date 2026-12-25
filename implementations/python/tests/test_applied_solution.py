"""Apply a solution to an intent: the applied row resolved from plain dicts (origin read through, version policy, bindings, answer in the shape of a use record),
the measure rows a metric may name, the repository lookup, rule S70 and the code view."""
import json

import pytest

import esoi
from esoi.structure.intent_registry import config, registry, tables
from esoi.structure.library_adoption import applied
from esoi.structure.structure_check import check
from esoi.understanding.readable_specs import readme

from test_adoption import adopt

PLAN = {"solution_id": "develop-abilities", "name": "Develop abilities", "purpose": "Grow an ability.", "application_question": "Which ability?",
        "parameters": "abilities (the abilities), pace (how often; optional)", "inputs": "levels (current levels)", "outputs": "plan (the plan)", "version": "2"}
LIBRARY = {"lib": {"develop-abilities": PLAN, "wrapper": {"solution_id": "wrapper", "adopts": "@lib/develop-abilities"}, "loop-a": {"adopts": "@lib/loop-b"}, "loop-b": {"adopts": "@lib/loop-a"}}}
LOOKUP = applied.DictLookup(LIBRARY, intents={"earlier": {"mine": {**PLAN, "solution_id": "mine"}}}, versions={"@lib/develop-abilities": {"1": {**PLAN, "version": "1", "purpose": "Old."}}})


def row(**more):
    return {"applied_id": "esr_1", "intent_id": "intent-a", "kind": "solution", "origin": "@lib/develop-abilities", "version_policy": "", "parameters": '{"abilities": {"from": "abilities"}}', **more}


def check_row(**more):
    return applied.apply_solution(row(**more), LOOKUP, applied.IntentScope(frozenset({"p1"}), frozenset({"i1"}), frozenset({"s1"})), containing_parameters=["abilities"])


def test_a_sound_row_reads_the_origin_through_and_stores_none_of_it():
    found = check_row(parameters='{"abilities": {"from": "abilities"}, "pace": "weekly"}', application_answer="Intuition", sources='{"pace": "stated"}', by="person", certainty=0.75,
                      serves_problem_ids="p1", serves_ideal_ids="i1")
    assert found.ok, found.problems
    assert found.read_through["purpose"] == "Grow an ability." and found.policy == "latest" and found.version == "2"
    assert found.bindings["abilities"].pass_down == "abilities" and found.bindings["pace"].literal == "weekly"
    assert "purpose" not in found.row and applied.code_lines([found]) == ['plan = develop_abilities(levels, abilities=abilities, pace="weekly")']


def test_the_origin_grammar_covers_a_library_the_package_and_an_intent():
    assert applied.parse_origin("@lib/x") == applied.Origin("library", "lib", "x")
    assert applied.parse_origin("@esoi/x").kind == "esoi" and applied.parse_origin("@intent:earlier/x") == applied.Origin("intent", "earlier", "x")
    assert applied.parse_origin("lib/x") is None and applied.parse_origin("") is None


def test_an_origin_that_does_not_resolve_is_a_problem_and_a_chain_is_followed_to_its_root():
    assert any("does not resolve" in p and "@lib/nope" in p for p in check_row(origin="@lib/nope").problems)
    assert any("not known" in p for p in check_row(origin="@other/x").problems)
    assert any("not written" in p for p in check_row(origin="develop").problems)
    assert any("cycle" in p for p in check_row(origin="@lib/loop-a").problems)
    through = check_row(origin="@lib/wrapper")
    assert through.ok and through.chain == ("@lib/develop-abilities",) and through.read_through["name"] == "Develop abilities"


def test_the_version_policy_defaults_to_latest_and_a_pinned_version_must_exist():
    assert applied.default_version_policy(applied.Origin("library", "lib", "x")) == "latest"
    assert applied.default_version_policy(applied.Origin("intent", "e", "x"), True) == "latest"
    assert applied.default_version_policy(applied.Origin("intent", "e", "x"), False) == "pinned"
    assert check_row(origin="@intent:earlier/mine", parameters='{"abilities": {"from": "abilities"}}').policy == "latest"
    old = check_row(version_policy="pinned:1")
    assert old.ok and old.read_through["purpose"] == "Old." and old.update_available and old.latest_version == "2"
    assert any("pinned version '9' does not exist" in p for p in check_row(version_policy="pinned:9").problems)
    assert any("version_policy" in p for p in check_row(version_policy="sometimes").problems)


def test_bindings_name_real_parameters_pass_down_a_containing_parameter_and_cover_the_required_ones():
    assert any("'speed'" in p and "not a parameter" in p for p in check_row(parameters='{"abilities": 1, "speed": 2}').problems)
    assert any("required parameter 'abilities'" in p for p in check_row(parameters='{"pace": "weekly"}').problems)
    assert any("not a parameter of the containing solution" in p for p in check_row(parameters='{"abilities": {"from": "skills"}}').problems)
    nowhere = applied.apply_solution(row(), LOOKUP)
    assert any("no containing solution" in p for p in nowhere.problems)
    assert any("not a JSON object" in p for p in check_row(parameters="abilities=1").problems)
    assert check_row(parameters='{"abilities": 1, "levels": "low"}').ok   # an input a person supplies may be given a value


def test_the_row_serves_ids_of_its_intent_holds_an_answer_only_where_there_is_a_question_and_copies_nothing():
    assert any("serves_problem_ids names 'p9'" in p for p in check_row(serves_problem_ids="p9").problems)
    assert any("serves_ideal_ids names 'i9'" in p for p in check_row(serves_ideal_ids="i9").problems)
    assert any("it carries name, purpose" in p for p in check_row(name="Mine", purpose="Mine").problems)
    quiet = applied.DictLookup({"lib": {"x": {"solution_id": "x", "parameters": ""}}})
    assert any("no application question" in p for p in applied.apply_solution(row(origin="@lib/x", parameters="", application_answer="hello"), quiet).problems)
    assert any("kind" in p for p in check_row(kind="role").problems)


def test_a_measure_row_serves_one_solution_and_a_metric_may_name_it():
    measure = row(applied_id="m1", kind="measure", origin="@lib/develop-abilities", serves_solution_id="s1")
    assert applied.apply_solution(measure, LOOKUP, applied.IntentScope(solution_ids=frozenset({"s1"})), containing_parameters=["abilities"]).ok
    assert any("serves no solution" in p for p in check_row(kind="measure").problems)
    assert any("not a solution of the applying intent" in p for p in check_row(kind="measure", serves_solution_id="zz").problems)
    assert any("only a measure row has" in p for p in check_row(serves_solution_id="s1").problems)
    assert applied.measure_ids([measure, row()]) == {"m1"} and esoi.apply_solution_measure_ids([measure]) == {"m1"}
    assert applied.metric_measure_problems({"solution_ids": "s1", "measuring_solution_ids": "m1"}, [measure]) == []
    assert applied.metric_measure_problems({"solution_ids": "s2", "measuring_solution_ids": "m1"}, [measure])


def test_the_answer_takes_the_shape_of_a_use_record_and_certainty_is_on_the_named_scale():
    assert not check_row(by="person", application_answer="x").problems      # how sure they are is optional
    assert any("not a level" in p for p in check_row(by="person", certainty=0.6).problems)
    assert any("AI draft" in p for p in check_row(by="ai draft", certainty=0.5).problems)
    assert check_row(by="ai draft", application_answer="x").ok and check_row(by="person", certainty="Leaning", application_answer="x").ok
    assert any("one of stated" in p for p in check_row(sources='{"abilities": "guessed"}').problems)
    record = {"solution_id": "develop-abilities", "values": {"abilities": "x"}, "sources": {"abilities": "known"}, "certainty": 0.5, "certainty_name": "Between a few", "by": "person"}
    fields = applied.fields_of_use_record(record, "my words")
    assert check_row(**fields).ok and applied.use_record_of({**row(), **fields}) == {k: record[k] for k in ("values", "sources", "certainty", "by")}


def test_the_packages_own_solutions_resolve_as_esoi_and_chain_with_an_applications_own_lookup():
    mine = applied.chained(LOOKUP, esoi.esoi_solution_lookup)
    found = applied.apply_solution({"applied_id": "a", "intent_id": "q", "kind": "measure", "origin": "@esoi/measure-count-against-target", "serves_solution_id": "s1",
                                    "parameters": json.dumps({"counted_thing": "sessions", "target": 3, "period": "week"})}, mine, applied.IntentScope(solution_ids=frozenset({"s1"})))
    assert found.ok, found.problems
    assert found.version == esoi.__version__ and found.read_through["application_question"].startswith("What do you count")
    assert any("required parameter 'target'" in p for p in applied.apply_solution({"applied_id": "a", "intent_id": "q", "kind": "solution", "origin": "@esoi/measure-count-against-target",
                                                                                   "parameters": '{"counted_thing": "x", "period": "week"}'}, mine).problems)
    assert any("does not exist" in p for p in applied.apply_solution({"applied_id": "a", "intent_id": "q", "kind": "solution", "origin": "@esoi/measure-daily-streak",
                                                                      "version_policy": "pinned:0.0.1", "parameters": '{"done_definition": "x"}'}, mine).problems)


def test_the_measures_for_a_persons_goal_are_specified_with_named_parameters():
    for sid in ("measure-count-against-target", "measure-success-share", "measure-daily-streak", "measure-outcome-by-date"):
        found = applied.package_solutions()[sid]
        assert found["application_question"] and found["limitations"] and applied.interface_parameters(found)


# ---- a repository's files: rule S70, the metric link and the code view ----------------------------------------------------------------------------

def s70(cfg):
    return [line for line in check.check_all(cfg)[0] + check.check_all(cfg)[1] if line.startswith("S70")]


def add_applied(repo, **more):
    path = repo / "esoi" / "applied_solutions.csv"
    cols = list(applied.COLUMNS)
    base = {c: "" for c in cols}
    base.update(applied_id="ap-1", intent_id=registry.load(config.load(repo)).solutions[0]["intent_id"], kind="solution", origin="@hub/greet-a-person")
    base.update(more)
    tables.write_csv(path, cols, tables.read_csv(path) + [base] if path.is_file() else [base])
    return config.load(repo)


def test_s70_is_quiet_for_a_sound_row_and_names_each_defect_of_a_bad_one(repo):
    cfg = adopt(repo)
    params = registry.load(cfg).every_solution()[0].get("parameters", "")
    hub = {r["solution_id"]: r for r in registry.load(config.load(repo.parent / "hub")).every_solution()}["greet-a-person"]
    names = [i.name for i in applied.interface_items.parse(hub.get("parameters", "")) or []]
    cfg = add_applied(repo, parameters=json.dumps({n: "x" for n in names}))
    assert s70(cfg) == [], s70(cfg)
    assert len(registry.load(cfg).applied) == 1
    cfg = add_applied(repo, applied_id="ap-2", origin="@hub/missing", purpose="copied") if False else cfg
    bad = add_applied(repo, applied_id="ap-2", origin="@hub/greet-a-person", parameters='{"nope": 1}', serves_problem_ids="ghost")
    lines = s70(bad)
    assert any("ap-2" in line and "nope" in line for line in lines) and any("ghost" in line for line in lines)


def test_s70_informs_of_an_unreadable_origin_and_fails_a_duplicate_id(repo):
    cfg = add_applied(repo, origin="@nowhere/x")
    assert not any(line.startswith("S70") for line in check.check_all(cfg)[0])
    assert any("S70 ap-1" in line and "does not resolve" in line for line in check.check_all(cfg)[1])
    dup = add_applied(repo, origin="@nowhere/x")
    assert any("more than one applied row" in line for line in s70(dup))


def test_a_metric_may_name_a_measure_row_and_a_made_up_id_is_still_unknown(repo):
    cfg = adopt(repo)
    mpath = repo / "esoi" / "metrics.csv"
    cols, rows = tables.read_header(mpath), tables.read_csv(mpath)
    rows[0]["measuring_solution_ids"] = "ap-m"
    tables.write_csv(mpath, cols if "measuring_solution_ids" in cols else cols + ["measuring_solution_ids"], rows)
    cfg = add_applied(repo, applied_id="ap-m", kind="measure", origin="@nowhere/x", serves_solution_id=rows[0]["solution_ids"].split(";")[0])
    assert not [line for line in check.check_all(cfg)[0] if "ap-m" in line and "R3" in line]
    rows[0]["measuring_solution_ids"] = "ap-zzz"
    tables.write_csv(mpath, tables.read_header(mpath), rows)
    assert any("ap-zzz" in line and "R3" in line for line in check.check_all(config.load(repo))[0])


def test_the_page_code_view_lists_an_applied_solution_as_a_call_of_its_origin(repo):
    cfg = adopt(repo)
    hub = {r["solution_id"]: r for r in registry.load(config.load(repo.parent / "hub")).every_solution()}["greet-a-person"]
    names = [i.name for i in applied.interface_items.parse(hub.get("parameters", "")) or []]
    cfg = add_applied(repo, parameters=json.dumps({n: "x" for n in names}))
    page = dict(readme.pages(cfg, registry.load(cfg)))[cfg.structure / "README.md"]
    assert "greet_a_person(" in page.split("## Code view", 1)[1].split("```", 2)[1]
