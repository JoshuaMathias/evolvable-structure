"""What the specifications say about a solution a flow calls: its row, the files of its selected implementation, and whether running it is paid for."""
from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Dict, List, Optional

from esoi.structure.intent_registry.config import Config

RUNNER_OWN = ("evaluate-a-condition",)   # solutions the runner itself carries out (`if`, `repeat_until`, `bind`): a flow does not call them, so a call is refused, not paused


def spec_row(config: Config, solution_id: str) -> Optional[Dict[str, str]]:
    """The specification row of a solution of the project, else of this library (its approach tells a model or a person what applying it means)."""
    from esoi.structure.intent_registry import config as config_module, registry as registry_module
    for conf in (config, None):
        try:
            if conf is None:
                import esoi
                found = config_module.load(Path(esoi.__file__).resolve().parent)
                conf = found[0] if isinstance(found, tuple) else found
            row = next((r for r in registry_module.load(conf).every_solution() if r.get("solution_id") == solution_id), None)
        except Exception:
            row = None
        if row is not None:
            return row
    return None


def selected_artifacts(config: Config, solution_id: str) -> List[Path]:
    """The files of the selected implementation of a solution, from the specifications (the project's, else this library's)."""
    from esoi.structure.intent_registry import config as config_module, registry as registry_module
    from esoi.structure.intent_registry.tables import ids
    loaded, root = registry_module.load(config), Path(config.root)
    if not any(r.get("solution_id") == solution_id for r in loaded.every_solution()):   # a solution of this library: its specifications and files are beside its code
        try:
            import esoi
            found = config_module.load(Path(esoi.__file__).resolve().parent)
            lib = found[0] if isinstance(found, tuple) else found
            loaded, root = registry_module.load(lib), Path(lib.root)
        except Exception:
            return []
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == solution_id), None)
    if row is None:
        return []
    chosen = (row.get("selected") or "").strip()
    out: List[Path] = []
    for imp in loaded.implementations:
        if imp.get("solution_id") == solution_id and (not chosen or imp.get("implementation_id", "").split(":", 1)[-1] == chosen):
            out += [root / a.split("::")[0].strip() for a in ids(imp.get("artifacts", ""))]
    return [p for p in out if p.is_file()]


def code_digest(config: Config, solution_id: str) -> str:
    """A digest of the files the specification of the solution's selected implementation names, for one that no code declares."""
    return hashlib.sha256(b"".join(p.read_bytes() for p in selected_artifacts(config, solution_id))).hexdigest()[:12]


def is_paid(config: Config, solution_id: str) -> bool:
    from esoi.optimization.when_metrics_are_run.paid_gating import declares_paid
    return any(declares_paid(p) for p in selected_artifacts(config, solution_id))


def project_runner_for(config: Config):
    """The project's own `run` when its package exposes one (what a flow call reaches first)."""
    import importlib
    import sys
    package = getattr(config, "package", "") or ""
    if not package or package == "esoi":
        return None
    if str(config.root) not in sys.path:
        sys.path.insert(0, str(config.root))
    try:
        return getattr(importlib.import_module(package), "run", None)
    except ImportError:
        return None
