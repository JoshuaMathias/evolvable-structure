"""A recorded result as the cells of a table, and the interval that the leaderboard shows."""
from esoi.optimization.leaderboard import evidence_table as et, results_log
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry

HEAD = "date,component,impl,cases,passed,heldout,model_calls,tokens_in,tokens_out,cost_usd,seconds,cases_sha,sample\n"
LOG = "component,impl,cases_sha,circumstances_sha,sample,case_id,heldout,ok,calls,tokens_in,tokens_out,seconds,circumstances\n"


def project(tmp_path, per_case=True):
    cfg = Config(root=tmp_path)
    folder = tmp_path / "evaluation" / "components"
    folder.mkdir(parents=True)
    (folder / "results.csv").write_text(
        HEAD + "2026-01-01,mini,a,40,20,0/0,0,0,0,1.0,80,x,\n2026-01-01,mini,b,40,32,0/0,0,0,0,1.2,100,x,\n")
    if per_case:
        lines = []
        for impl, ok in (("a", [1] * 20 + [0] * 20), ("b", [1] * 20 + [0] * 8 + [1] * 12)):
            lines += [f"mini,{impl},x,,,k{i},,{v},0,0,0,{1 + i % 3},\n" for i, v in enumerate(ok)]
        (folder / "per_case.csv").write_text(LOG + "".join(lines))
    registry = Registry(solutions=[{"solution_id": "s", "selected": "a", "metric_command": "esoi run mini --impl a"}],
                        implementations=[{"implementation_id": "s:a", "solution_id": "s", "name": "a", "uses_solution_ids": ""},
                                         {"implementation_id": "s:b", "solution_id": "s", "name": "b", "uses_solution_ids": ""}])
    return cfg, registry


def test_a_result_is_put_in_cells_with_its_interval_cost_and_median_seconds(tmp_path):
    cfg, registry = project(tmp_path)
    row, every = results_log.latest_results(cfg.results_path)["mini"]["a"], results_log.per_case_rows(cfg)
    assert et.rate_label(row) == "50.0% (35.2% to 64.8%), 20/40" and et.cost_label(row) == "$0.05"
    assert et.seconds_label(row, every) == "2 (median)" and et.seconds_label(row, None) == "2 (mean)"
    assert et.public_label(cfg, registry, {}, "s", "a") == "none recorded" and et.cell("a |\n b") == "a / b"


def test_the_leaderboard_shows_the_interval_and_the_difference(tmp_path):
    from esoi.optimization.leaderboard import board_report
    cfg, registry = project(tmp_path)
    said = []
    board_report.board(cfg, registry, say=said.append)
    text = "\n".join(said)
    assert "20/40 (95% 0.35 to 0.65)" in text and "32/40 (95% 0.65 to 0.90)" in text
    assert "b is better than a (0.8 against 0.5; " in text
