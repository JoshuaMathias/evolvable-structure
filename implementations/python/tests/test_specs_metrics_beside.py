"""A metric beside the one that decides may have no program yet; the one that decides needs one."""
from types import SimpleNamespace

from esoi.structure.intent_registry.specs import SpecSet


def decides_nothing_yet(authoritative: str, specified: set) -> bool:
    solution = {"solution_id": "greet", "authoritative_metric_id": authoritative}
    rs = SimpleNamespace(specified=specified, index={"solution": {"greet": solution}})
    return SpecSet.specification_only(rs, "metric", {"metric_id": "metric-effort", "solution_ids": "greet"})


def test_only_the_deciding_metric_needs_a_program():
    assert decides_nothing_yet("metric-agreement", set())
    assert not decides_nothing_yet("metric-effort", set())
    assert not decides_nothing_yet("", set())
    assert decides_nothing_yet("", {"greet"})
