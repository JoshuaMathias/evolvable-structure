"""The top-implementations table of a solution page: best first, the selected arm always shown, a plain note of what the metric measures."""
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.registry import Registry
from esoi.understanding.readable_specs import readme_top_implementations as top
from esoi.understanding.readable_specs.readme_view import View


def row(impl, passed, cost="0.2"):
    return {"impl": impl, "cases": "10", "passed": str(passed), "cost_usd": cost, "model_calls": "1"}


def setup(tmp_path, rows, selected="d"):
    cfg = Config(root=tmp_path, code_paths=["src"])
    reg = Registry(solutions=[{"solution_id": "s", "name": "S", "selected": selected, "metric": "Quality"}],
                   implementations=[{"implementation_id": f"s:{n}", "solution_id": "s", "name": f"Arm {n}"} for n in "abcd"],
                   metrics=[{"metric_id": "m", "name": "Quality", "purpose": "Whether the answer is right. More words.", "command": "esoi run comp --impl a"}])
    return reg, View(cfg, results={"comp": {r["impl"]: r for r in rows}}), reg.solutions[0]


def test_top_three_best_first_plus_the_selected_arm_and_the_metric_note(tmp_path):
    reg, view, sol = setup(tmp_path, [row("a", 9), row("b", 8), row("c", 7), row("d", 2)])
    text = "\n".join(top.section(reg, view, sol))
    assert text.index("Arm a") < text.index("Arm b") < text.index("Arm c") < text.index("Arm d")
    assert "| 4 | Arm d (`d`) | 20% (2 of 10 cases) | $0.10 | selected |" in text
    assert "**How it is scored:** Quality. Whether the answer is right." in text and "More words" not in text


def test_no_recorded_result_says_so(tmp_path):
    reg, view, sol = setup(tmp_path, [])
    text = "\n".join(top.section(reg, view, sol))
    assert "No implementation has a recorded result yet" in text and "| # |" not in text
