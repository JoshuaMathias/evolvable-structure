"""Keep the second number, whether they would use it: ``python keep_reviews.py VERSION RESULT.json [...]`` takes the results of ``review_with_subagents.js`` on one version of the repository and writes ``reviews.json`` (which
the metric reads) and ``perspectives.csv`` (one line for each perspective, for a sheet). A result file replaces what the same perspectives said before."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[3])]
from would_they_use_it.interface import FIRST, HERE, reviews, rounds, value  # noqa: E402
from would_they_use_it.rule import is_void, person_result  # noqa: E402

AREAS = {"owner": "The author", "technical": "Technical", "business": "Business", "philosophy": "Philosophy and religion", "science": "Science", "enduser": "New to all this", "arts": "Arts", "health": "Health",
         "education": "Education", "law": "Law", "government": "Government", "trades": "Trades", "community": "Community"}


def cases() -> List[Dict[str, Any]]:
    return [case for case in json.loads((HERE / "cases.json").read_text(encoding="utf-8")) if case["kind"] == "perspective"]


def keep(version: str, paths: List[str]) -> None:
    known, said = {case["id"]: case["args"] for case in cases()}, reviews()
    for name in paths:
        found = json.loads(Path(name).read_text(encoding="utf-8"))
        for one in found["result"] if isinstance(found, dict) else found:
            if "esoi" not in one:
                print(f"{one['id']}: {one.get('error')}; not kept")
                continue
            said[one["id"]] = {**{key: item for key, item in one.items() if key != "id"}, "judge": f"ai:{one['judge']}", "perspective": known[one["id"]], "version": version, "run": Path(name).stem}
    (HERE / "reviews.json").write_text(json.dumps(said, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    table(said)


def last_looks() -> Dict[str, Dict[str, Any]]:
    """What the last round that counted each person says about them."""
    return {person["id"]: person_result(person) for one in rounds() if not is_void(one) for person in one["people"]}


def table(said: Dict[str, Any]) -> None:
    """One line for each perspective: first what decides (1 where ESOI didn't fail with them in the last round that counted them, 0 where it did), then the second number."""
    looks = last_looks()
    with (HERE / "perspectives.csv").open("w", newline="", encoding="utf-8") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(["Id", "Who", "Passed", "What decided it", "Findings to change", "Rating of ESOI", "In their words", "Would they use it", "Their usual way", "Biggest issue", "What would solve it", "How they tested it", "Their case", "How they do it now", "Their doubt", "Area", "First run in"])
        for case in cases():
            a, one = case["args"], said.get(case["id"])
            worst = (one["issues"] or [{"saw": "", "better": "", "where": ""}])[0] if one else {}
            rated = [value(one["esoi"]), one["feedback"], one["decision"], value(one["usual_way"]), f"{worst['where']}: {worst['saw']}".strip(": "), worst["better"], one["tried"]] if one else [""] * 6 + [a["tests"]]
            look = looks.get(case["id"])
            decided = [int(look["passed"]), look["why"] + ".", look["change"]] if look else [""] * 3
            out.writerow([case["id"], a["who"], *decided, *rated, a["case"], a["usual_way"], a["doubt"], AREAS[case["area"]], "Tier 4" if int(case["id"][2:]) <= FIRST else "Tier 5"])


if __name__ == "__main__":
    keep(sys.argv[1], sys.argv[2:])
