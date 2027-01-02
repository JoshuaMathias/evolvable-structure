"""Append one run's summary to the results log, the source of truth for metrics."""
from __future__ import annotations

import csv
import datetime
import io
import subprocess
from pathlib import Path
from typing import Any, Dict, List, Optional

from esoi.optimization.leaderboard import gate_cases
from esoi.optimization.leaderboard.case_identity import cases_now
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures.interface import code_shas, current_sha, external_code_paths, recorded_fingerprint, scorer_now
from esoi.optimization.when_metrics_are_run.know_what_a_result_measures import applied_way
from esoi.optimization.measurement_harness.resource_metering.interface import run_cost
from esoi.structure.intent_registry import intents
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import append_log, log_lines


RESULT_COLUMNS = ["date", "component", "impl", "cases", "passed", "dev", "heldout", "model_calls",
                  "tokens_in", "tokens_out", "cost_usd", "seconds", "balanced", "git_sha", "cases_sha", "sample", "model", "details"]


def record_result(summary: Dict[str, Any], config: Config, date: Optional[str] = None,
                  path: Optional[Path] = None, model_env: Optional[str] = None) -> Dict[str, Any]:
    """Append one run's summary to the results log, the source of truth for metrics. Returns the row written."""
    comp = summary.get("component", "")
    model = summary.get("model") or (model_env if summary.get("model_calls") and model_env else
                                     ("unknown" if summary.get("model_calls") else "none"))
    row = dict(summary, date=date or datetime.date.today().isoformat(),
               cost_usd=summary.get("cost_of_part", run_cost(config, summary, model)),
               git_sha=current_sha(config, summary.get("component", ""), summary.get("impl", "")), model=model, cases_sha=cases_now(config, comp))
    if not row["git_sha"].startswith("unversioned:") and (files := uncommitted_cases(config, comp)):
        summary["cases_not_kept"] = f"{NOT_IN_COMMIT} {row['git_sha']}: {', '.join(files)}"
        row["details"] = "; ".join(part for part in (str(row.get("details") or ""), summary["cases_not_kept"]) if part)
    target = Path(path) if path else config.results_path
    wanted = bool(external_code_paths(config))
    if wanted:
        row["code_shas"] = code_shas(config)
    with intents.one_state(config):
        row["code_fingerprint"] = recorded_fingerprint(config, comp, row.get("impl", ""), row["git_sha"])
        row["scorer_fingerprint"] = scorer_now(config, comp)
        row[applied_way.COLUMN] = applied_way.noted(config, comp, row)
    append_row(target, row, wanted, [c for c in ("code_fingerprint", "scorer_fingerprint", applied_way.COLUMN, "builds_on", "shares", "stopped", "score_basis", "slowest_case") + gate_cases.COLUMNS if row.get(c)])
    return row


NOT_IN_COMMIT = "the cases have changes that are not in commit"


def uncommitted_cases(config: Config, component: str) -> List[str]:
    """The files that the cases of a component are read from and that no commit holds as they are, so that a result never names a commit in which its cases can't be found without saying so."""
    from esoi.optimization.leaderboard.case_identity import cases_files
    from esoi.optimization.measurement_harness.case_loading import load_cases
    from esoi.optimization.measurement_harness.seen_inputs import watching
    with watching() as seen:
        load_cases(component, config)
    root = config.root.resolve()
    read = {p.resolve() for p in [*map(Path, seen.read), *cases_files(component, config.evaluation)] if p.suffix not in (".py", ".pyc") and p.is_file()}
    asked = sorted(p.relative_to(root).as_posix() for p in read if p.is_relative_to(root) and "__pycache__" not in p.parts)
    if not asked:
        return []
    changed = subprocess.run(["git", "status", "--porcelain", "-z", "--no-renames", "--", *asked], cwd=root, capture_output=True, text=True).stdout.split("\0")
    top = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=root, capture_output=True, text=True).stdout.strip() or root).resolve()
    return sorted({(top / line[3:]).relative_to(root).as_posix() for line in changed if line and (top / line[3:]).is_relative_to(root)})


def append_row(target: Path, row: Dict[str, Any], with_code_shas: bool, extra: List[str] = ()) -> None:
    """Append ``row`` to the results log. The log gains a trailing ``code_shas`` column the first time a repository with
    code in another repository records (older rows keep it blank, and a broken line stays as it is, for a person to mend)."""
    held = list(log_lines(target))
    header = held[0][0] if held else []
    wanted = RESULT_COLUMNS + (["code_shas"] if with_code_shas else []) + [c for c in extra if c not in RESULT_COLUMNS]
    columns = header + [c for c in wanted if c not in header]
    rewrite = not header or columns != header
    out = io.StringIO()
    if rewrite:
        lines = csv.writer(out, lineterminator="\n")
        lines.writerow(columns)
        lines.writerows(cells if broken else cells + [""] * (len(columns) - len(cells)) for cells, broken in held[1:])
    csv.DictWriter(out, fieldnames=columns, extrasaction="ignore", lineterminator="\n").writerow(row)
    if rewrite:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(out.getvalue(), encoding="utf-8")
    else:
        append_log(target, out.getvalue())
