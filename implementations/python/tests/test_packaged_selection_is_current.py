"""An installed package has no specifications and reads ``esoi/esoi_selection.json``, so that file must name every solution the specifications give an
implementation. On 21 Dec 2026 it lacked 18 of them: Apply philosophy had no selection in production, and every call of the hub's judge of applicable
solutions failed. Regenerate with ``esoi select --snapshot implementations/python/esoi/esoi_selection.json``."""
import json
from pathlib import Path

from esoi.runtime.implementation_selection import selection_cascade

ROOT = Path(__file__).resolve().parents[3]


def test_every_recorded_solution_has_its_selection_in_the_packaged_snapshot():
    project = selection_cascade.load_project(ROOT)
    packaged = json.loads((ROOT / "implementations/python/esoi/esoi_selection.json").read_text(encoding="utf-8"))
    expected = selection_cascade.snapshot(project.config)
    assert not sorted(set(expected) - set(packaged))
    assert {sid: entry["default"] for sid, entry in expected.items()} == {sid: packaged[sid]["default"] for sid in expected}
