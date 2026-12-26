"""Solution Consideration and Solution Relevance: the prompt formed from a solution's network, its order and budget, the fan-out, the
finding files and rule S60, over a small synthetic repository shaped like the incident that motivated them."""
import json
import sys
from pathlib import Path

import pytest

from esoi import __main__ as cli
from esoi.optimization.leaderboard import results_log
from esoi.structure.intent_registry import config as config_module, registry
from esoi.structure.intent_registry.tables import read_csv, write_csv
from esoi.structure.structure_check.rules import consideration_rules
from esoi.structure.structure_check.rules.base import Context
from esoi.understanding.find_applicable_solution import find_applicable
from esoi.understanding.solution_consideration import fan_out, knowledge, network_specs, solution_prompt
from esoi.understanding.solution_relevance import relevance, relevance_cases
from esoi.understanding.spec_search import spec_index

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluation" / "components"))
from shared_fixtures.consideration_fixture import write_repo  # noqa: E402


@pytest.fixture
def toy(tmp_path):
    root = write_repo(tmp_path / "toy")
    return config_module.load(root)


@pytest.fixture
def net(toy):
    return solution_prompt.load(toy, stale=False)


def test_the_losing_result_and_the_finding_reach_the_prompt(net):
    text = solution_prompt.prompt(net, "card-builder", "Adopt Graph groups?")["text"]
    assert "graph_groups: passed 3 of 63" in text and "import_cards [selected]: passed 43 of 63" in text
    assert "F-2" in text and "The matter to consider: Adopt Graph groups?" in text
    assert text.index("## Recorded results") < text.index("## Findings and candidates") < text.index("## Parent")


def test_edges_are_read_at_their_depth(net):
    builder = solution_prompt.prompt(net, "card-builder")
    assert builder["parent"] == "recall" and builder["children"] == []
    assert "Card Store (card-store): Keep cards" in builder["text"] and "Selected: local_store" in builder["text"]
    assert "its implementation card-builder:import_cards uses it" in solution_prompt.prompt(net, "card-store")["text"]


def test_a_parent_is_judged_on_how_its_children_combine(net):
    made = solution_prompt.prompt(net, "recall")
    assert made["children"] == ["card-builder", "card-store"]
    assert "## How its children combine" in made["text"] and "Card Builder -> Card Store" in made["text"]


@pytest.mark.parametrize("budget", [900, 1500, 2200])
def test_the_budget_holds_and_cuts_far_records_first(net, budget):
    made = solution_prompt.prompt(net, "card-builder", "", budget)
    assert made["chars"] <= budget
    cut = {o["section"] for o in made["omitted"]}
    if "Recorded results" in cut:
        assert "Dependencies" in cut and "Parent (the scope above)" in cut
    assert all(o["tier"] >= 0 for o in made["omitted"])


def test_an_unknown_solution_is_a_key_error(net):
    with pytest.raises(KeyError):
        solution_prompt.prompt(net, "no-such-solution")


def test_fan_out_names_solutions_then_their_parents(toy, net):
    index = spec_index.build(toy)
    found = fan_out.consider(net, index, "card builder groups files into cards", limit=3)
    roles = [(p["solution_id"], p["role"]) for p in found["prompts"]]
    assert roles[0] == ("card-builder", "solution") and ("recall", "parent") in roles
    assert [r for _, r in roles].index("parent") > [r for _, r in roles].index("solution")
    named = fan_out.consider(net, index, "", only=["card-store"])
    assert [p["solution_id"] for p in named["prompts"]] == ["card-store", "recall"]


def test_relevance_arms_and_the_shared_scorer(toy, net):
    index = spec_index.build(toy)
    for arm in relevance.ARMS:
        assert relevance.ARMS[arm](index, "graph groups", 3)[0]["solution_id"] == "card-builder"
    returned = [{"solution_id": "card-builder", "role": "solution"}, {"solution_id": "card-store", "role": "solution"},
                {"solution_id": "recall", "role": "parent"}]
    judged = relevance_cases.judge(["card-builder", "recall"], returned)
    assert judged == {"recall": 1.0, "precision": 0.5, "score": 0.8333, "missed": [], "ok": True}
    assert relevance_cases.judge(["card-store"], returned[:1])["missed"] == ["card-store"]


def test_a_candidate_reaches_the_solution_of_the_implementation_it_names(toy):
    loaded = registry.load(toy)
    spec = network_specs.SpecFile(Path("x.csv"), "finding", "id", "", "candidate")
    reached = network_specs.row_solutions(spec, {"id": "1", "candidate": "Graph"}, loaded.implementations, {}, set())
    assert reached == {"card-builder": "candidate Graph is implementation card-builder:graph_groups"}
    assert network_specs.candidate_words("any-llm") == set()


def rule_lines(cfg):
    ctx = Context(cfg, registry.load(cfg), [], {}, {}, history=results_log.all_results(cfg.results_path))
    return consideration_rules.run(ctx)


def test_s60_asks_a_rating_to_cite_the_recorded_results(toy):
    lines = rule_lines(toy)
    lines = [line for line in lines if line.startswith("S60")]
    assert len(lines) == 1 and lines[0].startswith("S60 registry/findings.csv F-1: rated against card-builder")
    path = toy.root / "registry" / "findings.csv"
    path.write_text(path.read_text() + "F-3,card-builder;card-store,,0.5,both (esoi/results.csv)\n")
    assert any("F-3: one row rates 2 solutions" in line for line in rule_lines(toy))


def test_s60_needs_a_solution_column(toy):
    path = toy.root / "registry" / "findings.csv"
    lines = path.read_text().splitlines()
    path.write_text("\n".join(line.replace("solution_id,", "area,", 1) for line in lines) + "\n")
    assert any("no column names the solution" in line for line in rule_lines(toy))


def test_the_command_line_prints_a_prompt_and_the_fan_out(toy, capsys):
    root = str(toy.root)
    assert cli.main(["--config", root, "spec", "prompt", "card-builder", "--no-stale", "--budget", "4000"]) == 0
    assert "graph_groups: passed 3 of 63" in capsys.readouterr().out
    assert cli.main(["--config", root, "consider", "graph groups cards", "--no-stale"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["prompts"][0]["solution_id"] == "card-builder"
    assert cli.main(["--config", root, "spec", "prompt", "nothing", "--no-stale"]) == 2


def test_knowledge_is_offered_beside_the_stable_prompt_not_dumped_into_it(net):
    made = solution_prompt.prompt(net, "card-builder")
    assert [i["id"] for i in made["knowledge"]] == ["k-cb-2", "k-cb-1", "k-cb-4", "k-cb-6", "k-cb-3"]
    assert {i["id"]: i["status"] for i in made["knowledge_inactive"]} == {"k-cb-5": "contradicted", "k-cb-7": "expired"}
    assert "Graph groups lost to import cards" not in made["text"] and "5 knowledge items offered" in made["text"]
    ranked = solution_prompt.prompt(net, "card-builder", knowledge="ranked")["text"]
    assert "k-cb-5 (theory; evidence, grade D) [CONTRADICTED by k-cb-1]" in ranked
    assert "knowledge" not in solution_prompt.prompt(net, "card-builder", knowledge="none")
    with pytest.raises(ValueError):
        solution_prompt.prompt(net, "card-builder", knowledge="everything")


def test_the_situation_chooses_the_knowledge_through_the_adopted_finder(net):
    active, _ = knowledge.items(net, "card-builder")
    pick = lambda entries, purpose, approach, problems, ideals, count: [("k-cb-1", 3.0), ("k-cb-6", 0.2)]
    chosen = [i["id"] for i in knowledge.select(active, "Should we adopt the graph tool for building cards?", finder=pick)]
    assert chosen == ["k-cb-1"]
    assert knowledge.select(active, "") == []


@pytest.mark.no_finder
def test_choosing_knowledge_with_no_finder_adopted_says_so(net):
    active, _ = knowledge.items(net, "card-builder")
    with pytest.raises(find_applicable.FinderNotAdopted):
        knowledge.select(active, "Should we adopt the graph tool for building cards?")


def test_sources_are_read_by_kind():
    assert knowledge.source_kind("result:cards/graph@2026-01-02") == ("result", "")
    assert knowledge.source_kind("url:https://example.org grade B") == ("evidence", "B")
    assert knowledge.source_kind('person:the owner, 2026-01-01: "yes"')[0] == "person"
    assert knowledge.source_kind("mistake:M-1")[0] == "mistake"


def test_add_is_ensure_one_and_migrate_moves_free_text(toy):
    found, created = knowledge.add(toy, {"claim": "Cards age.", "kind": "lesson", "source": "mistake:M-2", "solution_ids": ["card-store"]})
    assert created and found.startswith("k-card-store-")
    assert knowledge.add(toy, {"claim": "Cards  age.", "kind": "lesson", "source": "x", "solution_ids": ["card-store"]}) == (found, False)
    with pytest.raises(ValueError):
        knowledge.add(toy, {"claim": "No source.", "solution_ids": ["card-store"]})
    path = toy.root / "esoi" / "recall_parts" / "solutions.csv"
    rows = read_csv(path)
    rows[1]["knowledge"] = "[lesson] Ids last. (source: mistake:M-3)"
    write_csv(path, list(rows[0]), rows)
    assert knowledge.migrate(toy) == ["card-store: 1 item -> new"] and "knowledge.csv:" not in path.read_text()
    assert knowledge.migrate(toy, apply=True) == ["card-store: 1 item -> k-card-store-2"]
    assert "knowledge.csv: k-card-store-2" in path.read_text() and knowledge.migrate(toy) == []
    assert any(i["id"] == "k-card-store-2" and i["kind"] == "lesson" and i["source"] == "mistake:M-3" for i in knowledge.all_items(toy))


def test_s61_flags_a_missing_source_an_expired_item_and_a_newer_result(toy):
    lines = [line for line in rule_lines(toy) if line.startswith("S61")]
    assert lines == ["S61 k-cb-7: expired on 2025-06-30; renew it with a new source or set its status to expired"]
    results = toy.root / "esoi" / "results.csv"
    results.write_text(results.read_text() + "2026-02-01,card_builder,graph_groups,63,40,,,0,0,0,0.0,50,bbbbbbb,c1,none,,,0.7\n")
    path = toy.root / "esoi" / "recall_parts" / "knowledge.csv"
    path.write_text(path.read_text() + "k-cb-8,An unsourced claim.,lesson,,card-builder,active,,,\n")
    found = [line for line in rule_lines(toy) if line.startswith("S61")]
    assert any("S61 k-cb-1: a newer result may contradict it" in line for line in found)
    assert any("S61 k-cb-8: has no source" in line for line in found)


def test_cards_carry_kind_and_source_and_the_stable_part_is_managed(toy, capsys):
    assert cli.main(["--config", str(toy.root), "knowledge", "cards", "--solution", "card-builder"]) == 0
    out = json.loads(capsys.readouterr().out)
    stable, *items = out["cards"]
    assert stable["id"] == "solution-card-builder" and "content" in stable["managed_fields"]
    assert {c["id"] for c in items} == {"knowledge-k-cb-1", "knowledge-k-cb-2", "knowledge-k-cb-3", "knowledge-k-cb-4", "knowledge-k-cb-6"}
    assert all(c["tags"][0] == "solution:card-builder" and c["source"] for c in items)
    assert {c["status"] for c in out["quarantine"]} == {"contradicted", "expired"}


def test_a_graded_scorer_sets_the_accuracy_of_the_balanced_score():
    from esoi.optimization.measurement_harness import balance
    assert balance.credits_of([{"ok": True, "score": 0.5}, {"ok": True, "score": 1.0}]) == [0.5, 1.0]
    assert balance.credits_of([{"ok": True}, {"ok": False}]) == [1.0, 0.0]
    assert relevance_cases.f_score(1.0, 0.03) < relevance_cases.f_score(0.66, 0.24)   # returning everything does not win


def test_rows_from_any_source_form_the_same_prompt_and_index(toy, net):
    import csv
    root = toy.root

    def table(name):
        with open(root / name, newline="") as handle:
            return list(csv.DictReader(handle))
    parts = "esoi/recall_parts"
    tables = {"intents": [dict(table("esoi/intent.csv")[0]), dict(table(f"{parts}/intent.csv")[0])],
              "solutions": [dict(r, intent_id="toy") for r in table("esoi/solutions.csv")]
              + [dict(r, intent_id="recall_parts") for r in table(f"{parts}/solutions.csv")],
              "implementations": table("esoi/implementations.csv") + table(f"{parts}/implementations.csv"),
              "metrics": table(f"{parts}/metrics.csv"), "problems": table(f"{parts}/problems.csv"), "ideals": table(f"{parts}/ideals.csv"),
              "results": table("esoi/results.csv"), "knowledge": table(f"{parts}/knowledge.csv"),
              "findings": [dict(r, kind="finding") for r in table("registry/findings.csv")]}
    supplied = solution_prompt.from_rows(tables, today=net.today)
    made, held = solution_prompt.prompt(supplied, "card-builder", "Adopt it?"), solution_prompt.prompt(net, "card-builder", "Adopt it?")
    for line in ("graph_groups: passed 3 of 63", "F-2", "Recall (recall)", "Card Store (card-store)", "5 knowledge items offered"):
        assert line in made["text"] and line in held["text"]
    assert [i["id"] for i in made["knowledge"]] == [i["id"] for i in held["knowledge"]]
    assert "## How its children combine" in solution_prompt.prompt(supplied, "recall")["text"]
    index = spec_index.build_from_rows(tables)
    assert fan_out.classify(supplied, index, "graph groups cards")[0]["solution_id"] == "card-builder"
    assert {e["id"] for e in index["entries"]} == {e["id"] for e in spec_index.build(toy)["entries"]}
    with pytest.raises(ValueError):
        solution_prompt.from_rows({"recipes": []})


def test_s60_refuses_a_rating_number_no_scale_defines(toy):
    path = toy.root / "registry" / "findings.csv"
    path.write_text(path.read_text() + "F-4,card-builder,Graph groups,0.85,a broad pass rated it (esoi/results.csv)\n")
    assert any("F-4: rating 0.85 is not a value the declared scale defines" in line for line in rule_lines(toy))
    config = toy.root / "esoi.toml"
    config.write_text("\n".join(line for line in config.read_text().splitlines() if not line.startswith("scale = ")) + "\n")
    assert any("is a number whose meaning nothing defines" in line for line in rule_lines(config_module.load(toy.root)))


def test_s69_asks_every_new_solution_for_a_consideration_record(toy):
    assert not [line for line in rule_lines(toy) if line.startswith("S69")]            # off until `[consider] solutions` names a file
    toy.consider["solutions"] = "registry/considerations.csv"
    (toy.root / "registry" / "considerations.csv").write_text(
        "solution_id,status,considered_on,candidates,more_foundational,decision,reason,ranked_by\n"
        "card-store,predates,,,,,,\n"
        "card-builder,considered,2026-12-17,card-store,none,applies:card-store,it only restates it,the writer\n")
    lines = [line for line in rule_lines(toy) if line.startswith("S69")]
    assert all("card-builder" not in line and "card-store" not in line for line in lines)
    assert lines and all("a solution with no consideration record" in line for line in lines)      # the others have none
    path = toy.root / "registry" / "considerations.csv"
    path.write_text(path.read_text().replace("applies:card-store", "maybe"))
    assert any("S69 card-builder: its decision is 'maybe'" in line for line in rule_lines(toy))
    path.write_text(path.read_text().replace("maybe", "beneath:nothing-like-it"))
    assert any("names 'nothing-like-it', which is not a solution" in line for line in rule_lines(toy))


def test_results_stand_as_the_leaderboard_ranks_them():
    row = lambda impl, passed, cases, sample, day: {"component": "retrieval", "impl": impl, "passed": passed, "cases": cases, "sample": sample, "date": f"2026-01-0{day}", "cases_sha": "a", "git_sha": "c1"}      # noqa: E731
    tables = {"solutions": [{"solution_id": "find", "name": "Find", "metric_ids": "m", "selected": "find:a"}], "metrics": [{"metric_id": "m", "solution_ids": "find", "command": "esoi run retrieval --impl a"}],
              "results": [row("a", "6", "16", "", day) for day in range(1, 6)] + [row("b", passed, "16", "", day) for day, passed in enumerate(("3", "3", "3", "3", "15"), 1)] + [row("b", "2", "2", "only:k0,k2", 6)]}
    text = "\n".join(solution_prompt.results_section(solution_prompt.from_rows(tables), "find", "a").lines)
    assert text.index("a [selected]: passed 30 of 80 in 5 runs") < text.index("b: passed 27 of 80 in 5 runs") and "2 of 2" not in text
