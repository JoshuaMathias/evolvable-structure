"""Keep what the judges said: ``python keep_judgements.py RESULT.json [...]`` takes the results of ``judge_with_subagents.js`` (later ones replace earlier ones of the same perspective) and writes
``judgements.json`` (the levels and words, which the metric reads), ``answers.json`` (the help itself, so anyone can judge it again) and ``perspectives.csv`` (one line for each perspective, for a sheet).
``--perspectives FOLDER`` writes the files the agents read, one for each case."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from attention_where_it_matters.interface import HERE, guide_now, judgements, value  # noqa: E402

AREAS = {"owner": "The author", "technical": "Technical", "business": "Business", "philosophy": "Philosophy and religion", "science": "Science", "enduser": "New to all this", "arts": "Arts", "health": "Health",
         "education": "Education", "law": "Law", "government": "Government", "trades": "Trades", "community": "Community"}


def cases() -> List[Dict[str, Any]]:
    return [case for case in json.loads((HERE / "cases.json").read_text(encoding="utf-8")) if case["kind"] == "perspective"]


def write(name: str, held: Any) -> None:
    (HERE / name).write_text(json.dumps(held, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")


def keep(paths: List[str]) -> None:
    known, said = {case["id"]: case["args"] for case in cases()}, judgements()
    path = HERE / "answers.json"
    answers = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    for name in paths:
        found = json.loads(Path(name).read_text(encoding="utf-8"))
        for one in found["result"] if isinstance(found, dict) else found:
            if "ratings" not in one:
                print(f"{one['id']}: {one.get('error')}; not kept")
                continue
            tries = said.get(one["id"], {}).get("tries", 0) + 1
            said[one["id"]] = {"perspective": known[one["id"]], "judge": f"ai:{one['judge']}", "guide": guide_now(), "ratings": one["ratings"], "feedback": one["feedback"], "weakness": one["weakness"],
                               "best": one["best"], "tries": tries, "run": Path(name).stem}
            answers[one["id"]] = one["help"]
    write("judgements.json", said)
    write("answers.json", answers)
    table(said)


def table(said: Dict[str, Any]) -> None:
    head = ["Id", "Who", "Rating of ESOI", "In their words", "Same AI without ESOI", "What would raise it most", "What they ask", "What changes later", "How they do it now", "Their doubt", "Area", "First run in"]
    with (HERE / "perspectives.csv").open("w", newline="", encoding="utf-8") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(head)
        for case in cases():
            a, one = case["args"], said.get(case["id"])
            rated = [value(one["ratings"]["esoi"]), one["feedback"], value(one["ratings"]["plain"]), one["weakness"]] if one else ["", "", "", ""]
            out.writerow([case["id"], a["who"], *rated, a["asks"], a["later"], a["usual_way"], a["doubt"], AREAS[case["area"]], "Tier 5" if case["stratum"] == "later" else "Tier 4"])


def perspectives(folder: Path) -> None:
    for name, fields in (("start", ("who", "about", "asks")), ("known", ("who", "about", "asks", "usual_way", "doubt")), ("later", ("who", "about", "asks", "later")), ("full", ("who", "about", "asks", "later", "usual_way", "doubt"))):
        (folder / name).mkdir(parents=True, exist_ok=True)
        for case in cases():
            (folder / name / f"{case['id']}.json").write_text(json.dumps({k: case["args"][k].split(" (an AI")[0] for k in fields}, ensure_ascii=False), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--perspectives"]:
        perspectives(Path(sys.argv[2]))
    else:
        keep(sys.argv[1:])
