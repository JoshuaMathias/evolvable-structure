"""Read a project's intents, solutions and implementations from its specifications, and the intent map an installed package ships beside its snapshot."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from esoi.runtime.assemble_by_name.entry_types import EntryError, Target
from esoi.runtime.implementation_selection import selection_cascade
from esoi.optimization.leaderboard.interface import lock_evidence_attach_evidence
from esoi.runtime.implementation_selection import selection_registry
from esoi.structure.intent_registry import sub_intents
from esoi.structure.intent_registry.template_sync.template import load_for


INTENT_KEY = "@intents"   # where esoi_selection.json keeps the intent map (see ``intent_map``)


def specs_root(assembler: Any) -> Optional[Path]:
    """The folder holding the package's ``esoi.toml``: the Assembler's ``records``, else a checkout beside the package."""
    if getattr(assembler, "records", None) is not None:
        return Path(assembler.records)
    for base in (Path(assembler.package_dir).parent, Path(assembler.package_dir).parent.parent):
        if (base / "esoi.toml").is_file():
            return base
    return None


def tree(root: Path) -> Tuple[Dict[str, Any], Dict[str, Dict[str, str]], List[Dict[str, str]]]:
    """``(intents by id, solutions by id, implementations)`` of the project at ``root``."""
    from esoi.structure.intent_registry import config as config_module
    from esoi.structure.intent_registry import intents as intents_module
    from esoi.structure.intent_registry.tables import read_csv
    cfg = config_module.load(root / "esoi.toml")
    found = {i.intent_id: i for i in intents_module.discover(cfg)}
    solutions: Dict[str, Dict[str, str]] = {}
    implementations: List[Dict[str, str]] = []
    from esoi.structure.intent_registry.measuring import measuring_set
    from esoi.structure.library_adoption.inheritance import note_approaches
    carried = measuring_set(m for _, folder in intents_module.folders(cfg) for m in read_csv(folder / "metrics.csv"))   # a measuring solution is tied to its metric's solution: never an entry or a root
    for intent_id, folder in intents_module.folders(cfg):
        for row in (r for r in read_csv(folder / "solutions.csv") if r.get("solution_id", "") not in carried):
            solutions[row["solution_id"]] = dict(row, intent_id=intent_id)
        implementations += read_csv(folder / "implementations.csv")
    implementations += sub_intents.implementation_rows(list(found.values()), list(solutions.values()), load_for(cfg))
    note_approaches(list(solutions.values()), implementations, cfg)
    return found, solutions, implementations


def selected_uses(solutions: Mapping[str, Mapping[str, str]], implementations: Sequence[Mapping[str, str]]) -> Dict[str, List[str]]:
    from esoi.runtime.implementation_selection.select import default_name
    from esoi.structure.intent_registry.tables import calls
    out: Dict[str, List[str]] = {}
    for sid, row in solutions.items():
        chosen = selection_registry.key(default_name(row, list(implementations)) or "")
        spec = next((r for r in implementations if r.get("solution_id") == sid
                       and selection_registry.key(r["implementation_id"].split(":", 1)[-1]) == chosen), {})
        out[sid] = [t for t in calls(spec) if t != sid]
    return out


def root_solutions(intent_id: str, solutions: Dict[str, Any], implementations: Any) -> List[str]:
    """The intent's solutions that none of its other solutions use, on the selected implementations."""
    mine = sorted(s for s, r in solutions.items() if r["intent_id"] == intent_id)
    uses = selected_uses(solutions, implementations)
    used = {t for s in mine for t in uses[s] if t in mine}
    return [s for s in mine if s not in used]


def library_only(intent: Any) -> bool:
    """Whether every solution in an intent's folder adopts a library's solution: their code is the library's, so the intent has no one line of its
    own to load (the library's own entries run them)."""
    from esoi.structure.intent_registry.tables import read_csv
    rows = read_csv(intent.folder / "solutions.csv")
    return bool(rows) and all((r.get("adopts") or "").strip() for r in rows)


def intent_target(intent_id: str, root: Path) -> Target:
    """The solution an intent's one line runs: its single root, else the parent solution with the arm the intent is."""
    found, solutions, implementations = tree(root)
    intent = found[intent_id]
    roots = root_solutions(intent_id, solutions, implementations)
    if len(roots) == 1:
        return Target(intent_id, roots[0], "intent")
    implements = (intent.row.get("implements") or "").strip()
    if sub_intents.solution_of(implements):
        return Target(intent_id, implements, "intent", intent_id)
    if implements and ":" in implements and not implements.startswith("@"):
        return Target(intent_id, implements.split(":", 1)[0], "intent", implements.split(":", 1)[1])
    raise EntryError(f"intent {intent_id} has {len(roots)} root solutions ({', '.join(roots) or 'none'}) and implements no local "
                     "solution, so no one solution is its entry; give it one root (metric-solution-coherence reports it)")


def intent_map(root: Path, scope: str) -> Dict[str, Any]:
    """What an installed package needs to answer ``run(<intent id>)`` without its specifications: for each intent its root solution (or
    the parent solution and arm it is), and the scope of each solution id. ``esoi select --snapshot`` writes it."""
    found, solutions, _ = tree(root)
    intents: Dict[str, Dict[str, str]] = {}
    for iid in sorted(found):
        try:
            where = intent_target(iid, root)
        except EntryError:
            continue
        intents[iid] = {"root": where.solution_id, "arm": where.arm}
    return {"intents": intents, "scopes": {sid: scope for sid in sorted(solutions)}}


def snapshot(config: Any) -> Dict[str, Any]:
    """``runtime.snapshot`` plus each solution's results-log evidence and, under ``"@intents"``, the intent map: what an installed package needs to answer
    ``run("<intent id>")`` without its specifications. ``esoi select --snapshot`` writes this."""
    out = selection_cascade.snapshot(config)
    try:
        lock_evidence_attach_evidence(config, out)
    except Exception:
        pass   # a snapshot without evidence is still a snapshot
    try:
        if config.intent_mode:
            out[INTENT_KEY] = intent_map(config.root, config.package or "")
    except Exception:
        pass   # a snapshot without the intent map still serves every solution id
    return out


def packaged_map(assembler: Any) -> Optional[Dict[str, Any]]:
    """The intent map in the ``esoi_selection.json`` beside an installed package, or None."""
    try:
        data = json.loads((Path(assembler.package_dir) / selection_registry.SNAPSHOT_NAME).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    found = data.get(INTENT_KEY) if isinstance(data, dict) else None
    return found if isinstance(found, dict) else None
