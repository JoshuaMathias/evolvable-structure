"""What changed in the cases since two implementations were last compared, and whether the new answer rests on cases that were taken out.

A metric is only as honest as its cases: whoever takes out the cases the selected implementation wins makes another win. So a promotion looks for the newest earlier case set on which both
were measured, names the cases that went, changed and came since, and says what the earlier set answered (``since_last``). The cases are read from the log of runs, which keeps each with
the digest of how it was written."""
from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Dict, List, Optional, Tuple

from esoi.optimization.leaderboard import results_log
from esoi.optimization.when_metrics_are_run import run_log
from esoi.structure.intent_registry.config import Config

MARKS = ("gate", "heldout")
SHOWN = 8   # the cases named of each kind
Outcomes = Dict[Tuple[str, str], bool]   # (case id, digest of how it was written) -> whether it passed


@dataclass(frozen=True)
class Changed:
    """The change in words, and whether the lead goes once the cases that were taken out or changed are counted too."""
    words: str
    rests_on_removed: bool


def outcomes(entries: List[Dict[str, str]], component: str, impl: str, cases_sha: str) -> Outcomes:
    """The newest outcome of each case of one case set for an implementation, from the log of runs."""
    out: Outcomes = {}
    for entry in entries:
        if entry["kind"] == "case" and (entry["component"], entry["impl"], entry["cases_sha"]) == (component, impl, cases_sha):
            out[(entry["case_id"], str(run_log.stored_row(entry).get("case_sha") or ""))] = entry["ok"] == "1"
    return out


def named(ids: List[str]) -> str:
    return ", ".join(ids[:SHOWN]) + (f" and {len(ids) - SHOWN} more" if len(ids) > SHOWN else "")


def score(row: Dict[str, str]) -> str:
    return f"{row.get('passed', '')}/{row.get('cases', '')}"


def share(row: Dict[str, str]) -> float:
    from esoi.optimization.leaderboard import ranking
    return ranking.pass_rate(row)


def only_marked(config: Config, component: str, then: set, now: set) -> Dict[Tuple[str, str], Tuple[str, str]]:
    """The earlier cases that are the same today but for a mark (must it pass, is it held out), each with its key of today: what was asked and what is right didn't change."""
    from esoi.optimization.measurement_harness.case_loading import load_cases
    from esoi.optimization.when_metrics_are_run.tier_plan import case_digest
    today, out = dict(now), {}
    for case in load_cases(component, config):
        cid = str(case["id"])
        digests = {digest for name, digest in then if name == cid} - {today.get(cid)}
        if not digests or cid not in today:
            continue
        plain = {k: v for k, v in case.items() if k not in MARKS}
        for marks in product(*([{}, {mark: False}, {mark: True}] for mark in MARKS)):
            if (digest := case_digest({**plain, **marks[0], **marks[1]})) in digests:
                out[cid, digest] = (cid, today[cid])
    return out


def since_last(config: Config, component: str, current: str, winner: str, cases_sha: str) -> Optional[Changed]:
    """What changed since the newest earlier case set on which both were measured; None when they were only ever compared on this one."""
    history = results_log.all_results(config.results_path).get(component, {})
    theirs = {(r.get("cases_sha") or ""): r for r in history.get(winner, []) if not results_log.is_partial(r)}
    before = next((r for r in reversed(history.get(current, [])) if (r.get("cases_sha") or "") not in ("", cases_sha) and r["cases_sha"] in theirs and not results_log.is_partial(r)), None)
    if before is None:
        return None
    then, rival = before["cases_sha"], theirs[before["cases_sha"]]
    entries = run_log.read(config.root / config.runs_log)
    own_then, own_now = outcomes(entries, component, current, then), outcomes(entries, component, current, cases_sha)
    other_then, other_now = outcomes(entries, component, winner, then), outcomes(entries, component, winner, cases_sha)
    same = only_marked(config, component, {key for key in [*own_then, *other_then]}, {key for key in [*own_now, *other_now]})
    own_then, other_then = ({same.get(key, key): ok for key, ok in found.items()} for found in (own_then, other_then))
    earlier = f"on the earlier cases {current} had {score(before)} and {winner} {score(rival)}"
    if not own_then or not own_now:
        return Changed(f"the cases changed since the two were last compared (which ones, the log of runs here doesn't say); {earlier}", share(before) >= share(rival))
    ids_then, ids_now = {cid for cid, _ in own_then}, {cid for cid, _ in own_now}
    gone, came = sorted(ids_then - ids_now), sorted(ids_now - ids_then)
    changed = sorted({cid for cid, _ in set(own_then) - set(own_now)} & ids_now)
    said = [f"{word} {named(ids)}" for word, ids in (("removed", gone), ("changed", changed), ("added", came)) if ids]
    out_of_it = set(own_then) - set(own_now)
    with_them = sum(other_now.values()) + sum(other_then.get(key, False) for key in out_of_it) - sum(own_now.values()) - sum(own_then[key] for key in out_of_it)
    return Changed(f"the cases changed since the two were last compared: {'; '.join(said) or 'only their order, or which of them must pass or are held out'}; {earlier}", bool(out_of_it) and share(before) >= share(rival) and with_them <= 0)
