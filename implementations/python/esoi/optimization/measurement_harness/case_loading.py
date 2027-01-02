"""Load a component's cases and pick the sample of them a run scores."""
from __future__ import annotations

import argparse
import csv
import importlib
import io
import json
from pathlib import Path
from typing import Dict, List, Optional

from esoi.optimization.leaderboard import gate_cases
from esoi.optimization.leaderboard.case_identity import cases_now, same_cases
from esoi.optimization.measurement_harness.component_folder import prepare_path
from esoi.optimization.measurement_harness.run_errors import NoCases, SetupError
from esoi.structure.intent_registry.config import Config


def stratum_of(case: dict) -> str:
    """The stratum a case belongs to: its ``stratum``, else its ``dataset``, else its ``area``."""
    return case.get("stratum") or case.get("dataset") or case.get("area") or ""


def stratified_sample(cases: List[dict], n: int, seed: int = 0) -> List[dict]:
    """``n`` cases spread over the strata (``stratum``, else ``dataset``, else ``area``), the same cases every
    time for one seed. A smaller ``n`` is a prefix of a larger one."""
    import random
    rng = random.Random(seed)
    groups: Dict[str, List[dict]] = {}
    for case in sorted(cases, key=lambda c: str(c["id"])):
        groups.setdefault(stratum_of(case), []).append(case)
    for group in groups.values():
        rng.shuffle(group)
    picked: List[dict] = []
    while len(picked) < n and any(groups.values()):
        for name in sorted(groups):
            if groups[name] and len(picked) < n:
                picked.append(groups[name].pop(0))
    return sorted(picked, key=lambda c: str(c["id"]))


def sample_label(args: argparse.Namespace, cases: List[dict], whole: int) -> str:
    """The ``sample`` cell of a run: blank for the full set, ``only:ids`` for ``--only``, else ``sample:N``."""
    if len(cases) == whole:
        return ""
    if args.only and "*" in args.only:   # a pattern names a set of cases (a tier's own), so the set keeps its name
        return "only:" + args.only
    if args.only:
        return "only:" + ",".join(str(c["id"]) for c in cases)
    return f"sample:{args.sample}"


def sample_label_args(row: Optional[Dict[str, str]]) -> List[str]:
    """The ``esoi run`` flags a row's ``sample`` label names (``only:`` or ``sample:``), read from the label alone, else ``[]``.
    It imports nothing from the repository's evaluation, so a reader that must not run its code can use it."""
    label = ((row or {}).get("sample") or "").strip()
    if label.startswith("only:"):
        return ["--only", label[len("only:"):]]
    if label.startswith("sample:"):
        return ["--sample", label[len("sample:"):]]
    return []


def sample_args(config: Config, component: str, row: Optional[Dict[str, str]]) -> List[str]:
    """The ``esoi run`` flags that reproduce the sample a recorded row was scored on (``[]`` for the full set). A row
    recorded before the ``sample`` column that scored fewer cases than the set has is read as ``--sample`` of that size,
    which is what ``--sample`` recorded (stratified_sample is deterministic and a smaller N is a prefix of a larger). That
    reading holds only while the case file is unchanged; on other cases the old count says nothing, so the full set runs."""
    if not row:
        return []
    if labelled := sample_label_args(row):
        return labelled
    if not same_cases(row.get("cases_sha") or "", cases_now(config, component)):
        return []   # a legacy count on other cases says nothing about a sample: the full set
    try:
        count = int(float(row.get("cases") or 0))
    except ValueError:
        return []
    try:
        return ["--sample", str(count)] if 0 < count < len(load_cases(component, config)) else []
    except SetupError:      # the run itself says what is wrong with them, and goes on with the other components
        return []


def load_cases(component: str, config: Config) -> List[dict]:
    """The component's cases: the ``load_cases()`` of its score module when it has one (a dataset folder another
    harness also reads), else ``cases.json``, or ``cases.csv`` when the dataset is reviewed as a sheet (a
    ``heldout`` cell of ``yes`` marks a held-out case and a ``gate`` cell of ``yes`` a gate case, see ``leaderboard.gate_cases``), with the corrections and choices people recorded in ``case_corrections.csv`` applied."""
    from esoi.optimization.measurement_harness import case_corrections
    folder = config.evaluation / component
    rows = case_corrections.read(folder)
    if not rows:
        return written_cases(component, config)
    from esoi.optimization.leaderboard.provenance import stage_requires_person
    return case_corrections.apply(written_cases(component, config), rows, config, stage_requires_person(config, component))


def marked(case: dict, column: str, shown: str) -> bool:
    """Whether a case is marked ``gate`` or ``heldout``: yes, true, y or 1 in any case, and no, false, n, 0 or nothing for one that isn't. Any other word is refused, because nobody can tell what it says."""
    said = str("" if case.get(column) is None else case[column]).strip().lower()
    if said not in (*gate_cases.YES, "no", "false", "n", "0", ""):
        raise SetupError(f"{shown}: {column} is {case[column]!r}. Write yes or no there, or leave it empty; if {column} is an input of what you measure, give the column another name. Nothing was measured")
    return said in gate_cases.YES


def case_rows(path: Path, shown: str, needs_id: bool = True, separator: str = ",", left_out: Optional[List[int]] = None) -> List[dict]:
    """The cases of a file, each with an id unless the reader gives them one, and ``separator`` between the cells of a table. One that can't be read is a ``SetupError`` that names the file as ``shown``, the line and what is wrong there.
    A line of a table with only empty cells is no case; ``left_out`` gets its number."""
    def unreadable(line: int, why: str) -> SetupError:
        return SetupError(f"{shown}, line {line} can't be read: {why}. Mend that line and run again; nothing was measured, so this says nothing about the implementation")
    data = path.read_bytes()
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError as error:
        raise unreadable(data[:error.start].count(b"\n") + 1, "it is not UTF-8 text") from error
    if path.suffix == ".json":
        try:
            cases = json.loads(text)
        except json.JSONDecodeError as error:
            raise unreadable(error.lineno, f"{error.msg} (column {error.colno})") from error
        if not isinstance(cases, list):
            raise unreadable(1, "the file must hold a list of cases")
        for at, case in enumerate(cases, 1):
            if not isinstance(case, dict) or "id" not in case:
                raise SetupError(f"{shown}: case {at} of {len(cases)} has no \"id\". Give it one and run again; nothing was measured")
        return cases
    reader = csv.DictReader(io.StringIO(text, newline=""), strict=True, delimiter=separator)
    try:
        reader.fieldnames = [name.strip() for name in reader.fieldnames or ()]
        cases = []
        for case in reader:
            if not any(value for value in case.values()):   # an empty row of a sheet
                (left_out if left_out is not None else []).append(reader.line_num)
                continue
            if None in case:
                raise unreadable(reader.line_num, f"it has more cells than the header (a {'tab' if separator == chr(9) else 'comma' if separator == ',' else 'semicolon'} inside a cell needs quotes around the cell)")
            if needs_id and not case.get("id"):
                raise unreadable(reader.line_num, "the case has no id" if "id" in (reader.fieldnames or ()) else "the header has no `id` column")
            cases.append(case)
        return cases
    except csv.Error as error:
        raise unreadable(reader.line_num, str(error)) from error


def written_cases(component: str, config: Config) -> List[dict]:
    """The cases as their files or the score module give them, before people's corrections (``case_corrections``)."""
    prepare_path(config)
    score = importlib.import_module(f"{component}.score")
    table = False      # whose cells are text, or nothing
    if hasattr(score, "load_cases"):
        try:
            cases = score.load_cases()
        except (json.JSONDecodeError, UnicodeDecodeError, csv.Error) as error:
            raise SetupError(f"the cases of {component} can't be read by load_cases in {component}/score.py: {error}. Mend the file it reads and run again; nothing was measured") from error
    else:
        folder = config.evaluation / component
        path = next((folder / name for name in ("cases.json", "cases.csv") if (folder / name).exists()), None)
        if path is None:
            raise NoCases(f"{component} has no cases: add {config.evaluation_dir}/{component}/cases.json (or cases.csv)")
        table = path.name == "cases.csv"
        cases = case_rows(path, f"{config.evaluation_dir}/{component}/{path.name}")
    for case in cases:
        for column in ("heldout", "gate"):
            if table or not isinstance(case.get(column), (bool, type(None))):
                case[column] = marked(case, column, f"{component}, case {case.get('id')}")
    return cases
