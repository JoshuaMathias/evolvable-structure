"""Which scorer gave each result of a component, so that numbers of two scorers are never read side by side as if one had given both.

A row notes its scorer since esoi stores it (``scorer_fingerprint``). For an older row git's history is asked, so that it isn't compared with one of another scorer; where the history can't tell, it is compared
as before. Nor can it tell of a row with reused cases, which an earlier esoi could take from another scorer. What is worked out that way only informs: it never fails ``--strict``."""
from __future__ import annotations

from typing import Dict, List, Tuple

from esoi.optimization.leaderboard.results_log import Row, is_partial
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config

COLUMN = "scorer_fingerprint"
WORKED_OUT = "scorer_from_history"   # on a row in memory only: its scorer was read from the history, not from the row


def with_scorers(config: Config, history: Dict[str, Dict[str, List[Row]]]) -> Dict[str, Dict[str, List[Row]]]:
    """The history of ``results_log.all_results`` with the scorer of each older row filled in, where git's history can tell."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import scorer_at
    with intents.one_state(config):   # each commit and file is read once
        for component, impls in history.items():
            rows = [r for found in impls.values() for r in found]
            if len({(r.get("git_sha"), r.get(COLUMN)) for r in rows}) < 2:   # all of one commit: nothing to tell apart
                continue
            for row in rows:
                sha = row.get("git_sha") or ""
                if not row.get(COLUMN) and not sha.endswith("-dirty") and "reused " not in (row.get("details") or "") and (then := scorer_at(config, component, sha)):
                    row.update({COLUMN: then, WORKED_OUT: "yes"})
    return history


def noted(row: Row) -> bool:
    """Whether the row itself says which scorer gave it."""
    return bool(row.get(COLUMN)) and not row.get(WORKED_OUT)


def by_another_scorer(config: Config, component: str, history: Dict[str, List[Row]], arms: List[str]) -> List[Tuple[str, Row]]:
    """``(arm, its latest whole run)`` for each of the arms whose latest result another version of the scorer gave than the one that is here now."""
    from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import other_scorer
    latest = [(arm, rows[-1]) for arm in arms if (rows := [r for r in history.get(arm, []) if not is_partial(r)])]
    return [(arm, row) for arm, row in latest if other_scorer(config, component, row)]
