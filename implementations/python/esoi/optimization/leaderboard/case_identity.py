"""What a results row was scored on (the case files, their digest and the comparison key), so that only rows scored on the same cases are ever compared."""
from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

from esoi.optimization.leaderboard.results_log import Row
from esoi.structure.intent_registry import project_code


def named_in_scorer(folder: Path) -> List[Path]:
    """The case file a scorer names, ``CASES = "../../../labelled.csv"`` seen from its folder, read without running it: cases a person keeps where they were."""
    score = folder / "score.py"
    named = re.search(r"^CASES = ([\"'])(.+)\1$", score.read_text(encoding="utf-8"), re.M) if score.is_file() else None
    return [(folder / named[2]).resolve()] if named else []


def cases_files(component: str, eval_dir: Path) -> List[Path]:
    """The case files a component is scored on: ``cases.json`` (or ``cases.csv`` when the dataset is reviewed as a
    sheet, or the file the scorer names), plus every ``datasets/*.json`` of a component whose cases live in a dataset folder, plus the ``case_corrections.csv`` people keep."""
    folder = Path(eval_dir) / component
    main = next((path for path in [folder / "cases.json", folder / "cases.csv", *named_in_scorer(folder)] if path.is_file()), None)
    corrections = folder / "case_corrections.csv"   # people's labels and choices are part of the case set (case_corrections)
    return ([main] if main else []) + sorted((folder / "datasets").glob("*.json")) + ([corrections] if corrections.is_file() else [])


def publish_case_sources(component: str, eval_dir: Path) -> None:
    """Let a component with case sources outside the repository (a private dataset named by an environment variable) write
    their digest into its ``datasets/`` folder before that folder is hashed. The component offers ``case_sources.py`` with a
    ``publish()``; without the call here only a run (which loads the cases) would publish, so a run recorded with the dataset
    and a check made without running would hash different cases for the same case set."""
    hook = Path(eval_dir) / component / "case_sources.py"
    if not hook.is_file() or project_code.withhold(f"case_sources.py of {component}"):
        return
    entry = str(Path(eval_dir).resolve())
    if entry not in sys.path:
        sys.path.insert(0, entry)
    spec = importlib.util.spec_from_file_location(f"{component}_case_sources_hook", hook)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.publish()


def cases_digest(component: str, eval_dir: Path) -> str:
    """Short hash of everything ``cases_files`` names: the ``cases_sha`` a recorded run is pinned to. Line endings
    are normalised first, because a dataset reviewed as a sheet comes back from the sheet with either kind."""
    publish_case_sources(component, eval_dir)
    files = cases_files(component, eval_dir)
    if not files:
        return ""
    from esoi.optimization.measurement_harness import case_corrections
    said = [f.read_bytes().replace(b"\r\n", b"\n") for f in files]
    return hashlib.sha256(b"".join(case_corrections.without_confirmations(text) if f.name == case_corrections.FILE else text for f, text in zip(files, said))).hexdigest()[:8]


READ = "read-"      # starts the digest of cases that a scorer reads itself, from no file that it names


def cases_now(config, component: str) -> str:
    """The ``cases_sha`` of a component's cases as they are: of their files (``cases_digest``), else of the cases its ``load_cases`` reads, wherever it has them from. Blank where nobody can tell which they are."""
    from esoi.structure.intent_registry.tables import once_per_snapshot
    return (not once_per_snapshot(("cases beside", str(config.root), component), lambda: only_beside(config, component)) and cases_digest(component, config.evaluation)) or once_per_snapshot(("cases read", str(config.root), component), lambda: read_digest(config, component))


def only_beside(config, component: str) -> bool:
    """Whether the ``cases.json`` or ``cases.csv`` of a component is only lying there, as the example of a new project does, while its scorer's own ``load_cases`` reads the cases from elsewhere: a digest of it
    would call a result current whatever became of the cases."""
    folder = config.evaluation / component
    score, beside = folder / "score.py", [path for path in (folder / "cases.json", folder / "cases.csv") if path.is_file()]
    text = score.read_text(encoding="utf-8") if beside and score.is_file() else ""
    if not re.search(r"^def load_cases\(", text, re.M) or any(path.name in text for path in beside) or any((folder / "datasets").glob("*.json")) or project_code.withhold(f"load_cases of {component}"):
        return False
    from esoi.optimization.measurement_harness.case_loading import written_cases
    from esoi.optimization.measurement_harness.seen_inputs import watching
    path = list(sys.path)
    try:
        with watching() as seen:
            written_cases(component, config)
    except Exception:   # the run itself says what is wrong with them
        return False
    finally:
        sys.path[:] = path
    read = {Path(name).resolve() for name in seen.read}
    return bool(read) and not any(one.resolve() in read for one in beside)


def read_digest(config, component: str) -> str:
    """The digest of the cases that a component's own ``load_cases`` gives back; blank without one, or where it can't be run or its cases have no lasting form."""
    score = config.evaluation / component / "score.py"
    if not score.is_file() or "load_cases" not in score.read_text(encoding="utf-8") or project_code.withhold(f"load_cases of {component}"):
        return ""
    from esoi.optimization.measurement_harness.case_loading import written_cases
    path = list(sys.path)
    try:
        said = json.dumps(written_cases(component, config), sort_keys=True, ensure_ascii=False, default=repr)
    except Exception:   # the run itself says what is wrong with them
        return ""
    finally:
        sys.path[:] = path
    return "" if re.search(r" at 0x[0-9a-fA-F]+>", said) else READ + hashlib.sha256(said.encode("utf-8", "surrogatepass")).hexdigest()[:8]


def same_cases(recorded: str, now: str) -> bool:
    """Whether a result was recorded on the cases there are now, as far as anybody can tell: one recorded before read cases had a digest, or whose cases can't be read here, isn't taken for one on other cases."""
    return recorded == now or not recorded and now.startswith(READ) or not now and recorded.startswith(READ)


def unverified(row: Row) -> bool:
    """A row recorded without provenance (no ``cases_sha``): shown, flagged, never trusted as evidence."""
    return not (row.get("cases_sha") or "").strip()


def cases_key(row: Row) -> Tuple[str, str, int]:
    """What a row was scored on: ``(cases_sha, sample, case count)``. ``sample`` is blank for the full set (and for rows
    recorded before the column existed, which the case count then tells apart)."""
    try:
        count = int(float(row.get("cases") or 0))
    except ValueError:
        count = 0
    return (row.get("cases_sha") or "", (row.get("sample") or "").strip(), count)


def comparable(a: Row, b: Row) -> bool:
    """Two rows are comparable only when scored on the same cases (the same case file, the same sample and the same
    number of cases; blank == blank: legacy rows) and not by scorers known to differ."""
    return cases_key(a) == cases_key(b) and not scorers_differ(a, b)


def scorers_differ(a: Row, b: Row) -> bool:
    """Whether two rows were scored by different scorers. A row recorded before that was noted says nothing, so it is compared and the leaderboard mentions it."""
    mine, theirs = a.get("scorer_fingerprint") or "", b.get("scorer_fingerprint") or ""
    return bool(mine and theirs) and mine != theirs


def largest_run(rows: Dict[str, Row]) -> Row:
    """The row the others are compared with: the one scored on the most cases, the newest then the last by arm name when they tie."""
    return max(rows.values(), key=lambda r: (int(float(r.get("cases") or 0)), r.get("date") or "", r["impl"]))


def comparable_with(rows: Dict[str, Row], reference: Row) -> Dict[str, Row]:
    """The rows scored on the same cases and sample as ``reference`` (it included)."""
    return {impl: r for impl, r in rows.items() if comparable(r, reference)}


def describe_cases(row: Row) -> str:
    """``1137 cases`` or ``40 cases (sample:40)``, with the case file when it is recorded."""
    sha, sample, count = cases_key(row)
    known = f"{count} cases" if str(row.get("cases") or "").strip() else "an unknown number of cases" + (f" ({row['not_known']})" if row.get("not_known") else "")
    return known + (f" ({sample})" if sample else "") + (f" on cases_sha {sha}" if sha else "")
