"""Keep one tab of a Google Sheet as the latest results of a metric, so a person can read them at a glance: ratings colored, words beside them, and columns of their own that no run overwrites.

``esoi run COMPONENT --record`` updates it by itself for a component the configuration names (optional: ``pip install "esoi[sheets]"``):

    [sheets]
    env_file = ".esoi_sheets.env"                   # KEY=VALUE lines, kept out of git: the ids and files below (or set them in the environment)
    [sheets.after_run.my_component]
    csv = "evaluation/components/my_component/table.csv"
    title = "Latest"
    key = "Id"
    colors = ["Rating"]                             # 0 to 1: green from 0.75, yellow from 0.5, red below
    person = ["Your feedback"]                      # columns only a person writes: read from the sheet and kept by key
    sheet_id_env = "ESOI_RESULTS_SHEET_ID"

``ESOI_SHEETS_CREDENTIALS`` names the service account's key file and ``ESOI_SHEETS_SUBJECT``, when set, the person it acts for. With no sheet id set nothing happens."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict, List, Mapping, Tuple

from esoi.structure.intent_registry.config import Config
from esoi.understanding.review_tracker.sheets import Row, SheetsApi, read_table

GREEN, YELLOW, RED, PERSON = "B7E1CD", "FCE8B2", "F4C7C3", "FFF8E1"


def environment(config: Config) -> Mapping[str, str]:
    """The process environment over the project's own file of private values."""
    path = config.root / config.sheets.get("env_file", ".esoi_sheets.env")
    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    return {**{k.strip(): v.strip() for k, sign, v in (line.partition("=") for line in lines) if sign and not k.startswith("#")}, **os.environ}


def with_person_columns(header: List[str], rows: List[Row], sheet_rows: List[Row], key: str, person: List[str]) -> Tuple[List[str], List[Row]]:
    """The results with the columns a person writes, after the third column, holding what the sheet has for the same key."""
    said = {row.get(key, ""): row for row in sheet_rows}
    names = [name for name in person if name not in header]
    return header[:4] + names + header[4:], [{**row, **{name: said.get(row.get(key, ""), {}).get(name, "") for name in names}} for row in rows]


def color(text: str) -> Dict[str, float]:
    return {name: int(text[at:at + 2], 16) / 255 for name, at in (("red", 0), ("green", 2), ("blue", 4))}


def coloring(tab: int, header: List[str], count: int, colors: List[str], person: List[str]) -> List[Dict[str, Any]]:
    """The requests that color the ratings by their value and mark the columns a person writes."""
    def cells(name: str) -> Dict[str, int]:
        at = header.index(name)
        return {"sheetId": tab, "startRowIndex": 1, "endRowIndex": count + 1, "startColumnIndex": at, "endColumnIndex": at + 1}
    out: List[Dict[str, Any]] = [{"repeatCell": {"range": cells(name), "cell": {"userEnteredFormat": {"backgroundColor": color(PERSON)}}, "fields": "userEnteredFormat.backgroundColor"}} for name in person if name in header]
    for name in (name for name in colors if name in header):
        for low, high, shade in ((0.75, 9, GREEN), (0.5, 0.75, YELLOW), (-1, 0.5, RED)):
            first = f"{chr(65 + header.index(name))}2"
            formula = f"=AND(ISNUMBER({first}),{first}>={low},{first}<{high})"
            out.append({"addConditionalFormatRule": {"index": 0, "rule": {"ranges": [cells(name)], "booleanRule": {"condition": {"type": "CUSTOM_FORMULA", "values": [{"userEnteredValue": formula}]},
                                                                                                                    "format": {"backgroundColor": color(shade)}}}}})
    return out


def numbered(row: Row, colors: List[str]) -> Dict[str, Any]:
    return {name: float(value) if name in colors and value else value for name, value in row.items()}


def update(api: Any, spec: Mapping[str, Any], path: Path) -> str:
    """Write the table to its tab and say what was done."""
    header, rows = read_table(path)
    title, colors, person = spec.get("title", path.stem), list(spec.get("colors", [])), list(spec.get("person", []))
    api.ensure_tabs([title])
    header, rows = with_person_columns(header, rows, api.read(title)[1], spec["key"], person)
    api.write(title, header, [numbered(row, colors) for row in rows])
    api.recolor(title, coloring(api.titles()[title], header, len(rows), colors, person))
    return f"sheet: {len(rows)} rows of {title} updated"


def after_run(config: Config, component: str, make_api=SheetsApi) -> List[str]:
    """Update the sheet of a component's results, when the project names one and its private values are there; a sheet that can't be reached never fails the run."""
    spec = (config.sheets.get("after_run") or {}).get(component)
    given = environment(config) if spec else {}
    sheet, credentials = given.get(spec.get("sheet_id_env", "ESOI_RESULTS_SHEET_ID"), "") if spec else "", given.get("ESOI_SHEETS_CREDENTIALS", "")
    if not (spec and sheet and credentials):
        return []
    try:
        return [update(make_api(sheet, str(Path(credentials).expanduser()), given.get("ESOI_SHEETS_SUBJECT", "")), spec, config.root / spec["csv"])]
    except Exception as error:
        return [f"sheet: not updated ({type(error).__name__}: {str(error)[:200]})"]
