"""Run a round of the overall metric (``how_to_run_a_round.md``):

    rounds.py next                                       what comes next, and why
    rounds.py draw --seed N                              people for the next round, drawn at random, as JSON
    rounds.py setup NEW_FOLDER --people F --mine F --faults F   a folder for each: their own files, a copy without history, ESOI installed
    rounds.py keep ROUND.json --weights A B --met C      put the judges' verdicts together, keep the round in rounds/ and renew perspectives.csv
    rounds.py show [N]                                   a round's result, person by person

It only creates and copies. Nothing is deleted, and nothing is written over except a round of the same number and perspectives.csv."""
from __future__ import annotations

import argparse
import json
import random
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parents[3])]
from would_they_use_it import rule  # noqa: E402
from would_they_use_it.interface import FIRST, HERE, reviews, rounds  # noqa: E402
from would_they_use_it.keep_reviews import cases, table  # noqa: E402

GROUPS = ("technical", "expert", "new")
REPOSITORY = HERE.parents[4]
TOLD_BEFORE = ("rounds", "reviews.json", "perspectives.csv")   # what earlier people found


def group(case: Dict[str, Any]) -> str:
    return {"technical": "technical", "enduser": "new"}.get(case["area"], "expert")


def spread(pool: List[Dict[str, Any]], count: int, chance: random.Random) -> List[Dict[str, Any]]:
    """So many people drawn at random, one group after the other, so that each group is there as long as it has somebody."""
    shuffled = chance.sample(pool, len(pool))
    waiting = {name: [case for case in shuffled if group(case) == name] for name in GROUPS}
    picked: List[Dict[str, Any]] = []
    while len(picked) < count and any(waiting.values()):
        picked += [waiting[name].pop() for name in GROUPS if waiting[name]][:count - len(picked)]
    return picked


def draw(everyone: List[Dict[str, Any]], held: List[rule.Round], gate: int, seed: int, uncounted: int = 2) -> Dict[str, List[Dict[str, Any]]]:
    """Who is asked: three or ten from the later seventy who never looked, the first thirty for Tier 4 (others who never looked once these have), and all hundred for Tier 5, the thirty among them.
    The uncounted, who get the copy with hidden faults, are people who aren't in the round."""
    chance = random.Random(seed)
    looked = {name for one in held for name in [person["id"] for person in one["people"]] + one["hidden"].get("people", [])}
    fresh = [case for case in everyone if case["id"] not in looked]
    later, first = [case for case in fresh if int(case["id"][2:]) > FIRST], [case for case in fresh if int(case["id"][2:]) <= FIRST]
    counted = chance.sample(everyone, len(everyone)) if gate == 100 else first if gate == 30 and len(first) == FIRST else spread(fresh if gate == 30 else later, gate, chance)
    if len(counted) < gate:
        raise SystemExit(f"Only {len(counted)} of the {gate} people needed never looked before. Write more people in cases.json first, before anyone knows their result.")
    names = {case["id"] for case in counted}
    others = [case for case in later if case["id"] not in names] or everyone
    return {"counted": counted, "uncounted": spread(others, uncounted, chance)}


def swap(project: Path, fault: Dict[str, str]) -> None:
    """Hide one fault: the text it replaces has to be there exactly once."""
    path = project / fault["file"]
    text = path.read_text(encoding="utf-8")
    if text.count(fault["old"]) != 1:
        raise SystemExit(f"The text to replace has to be in {fault['file']} once and is there {text.count(fault['old'])} times: {fault['old'][:80]}")
    path.write_text(text.replace(fault["old"], fault["new"]), encoding="utf-8")


def setup(out: Path, people: Dict[str, Any], mine: Path, faults: List[Dict[str, str]], install: bool = True) -> str:
    """Make one folder for each person and return the version they get."""
    version = subprocess.run(["git", "-C", str(REPOSITORY), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    asked = [(case["id"], hidden) for kind, hidden in (("counted", False), ("uncounted", True)) for case in people[kind]]
    if missing := [name for name, hidden in asked if not (mine / name).is_dir()]:
        raise SystemExit(f"Nothing is written yet for {', '.join(missing)}: put their task and their files in {mine}/ID/ first.")
    if not faults:
        raise SystemExit("Without hidden faults a round can't show that a flaw would be noticed. Write some first.")
    archive = subprocess.run(["git", "-C", str(REPOSITORY), "archive", version], capture_output=True, check=True).stdout
    out.mkdir(parents=True)
    for name, hidden in asked:
        project = out / name / "project"
        shutil.copytree(mine / name, out / name / "mine")
        project.mkdir()
        subprocess.run(["tar", "-x", "-C", str(project)], input=archive, check=True)
        for found in TOLD_BEFORE:
            kept = project / HERE.relative_to(REPOSITORY) / found
            if kept.exists():
                (out / "left_out" / name).mkdir(parents=True, exist_ok=True)
                shutil.move(str(kept), str(out / "left_out" / name / found))
        for fault in faults if hidden else []:
            swap(project, fault)
        if install:
            subprocess.run([sys.executable, "-m", "venv", str(out / name / "venv")], check=True)
            subprocess.run([str(out / name / "venv/bin/python"), "-m", "pip", "install", "-q", str(project / "implementations/python")], check=True)
    return version


def gather(one: rule.Round, weights: List[List[Dict[str, Any]]], met: List[Dict[str, Any]]) -> rule.Round:
    """Put the three judges' verdicts into the findings of a round. What the round says itself stays."""
    said = [{verdict["id"].casefold(): verdict for verdict in judge} for judge in (*weights, met)]
    for finding in (finding for person in one["people"] for finding in person["findings"]):
        key = finding["id"].casefold()
        if not all(key in judge for judge in said):
            raise SystemExit(f"{finding['id']} wasn't judged by all three. Ask the one who left it out.")
        *two, third = (judge[key] for judge in said)
        way = third.get("supported_way") or ""
        given = {"true": third["true"], "weights": [verdict["weight"] for verdict in two], "change": [verdict["incorporate"] for verdict in two], "met": third["met"], "misleads": third.get("misleads"),
                 "supported_way": way, "way_worked": bool(way and third.get("way_worked")), "same_as": "", "recheck": ""}
        finding.update({name: finding.get(name, answer) for name, answer in given.items()})
    return one


def keep(one: rule.Round, folder: Path = HERE / "rounds") -> List[str]:
    """Write a round that has every verdict it needs and is in order; otherwise say what is wrong and write nothing."""
    before = [old for old in rounds(folder) if old["round"] < one["round"]]
    if wrong := rule.faults(one) or rule.replay([*before, one]).problems:
        return wrong
    (folder / f"{one['round']}.json").write_text(json.dumps(one, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return []


def told(one: rule.Round, thirty: Optional[rule.Round] = None) -> List[str]:
    """A round in words, person by person."""
    found = rule.round_result(one, thirty)
    lines = [f"Round {one['round']} on {one['version']}, {one['date']}: " + ("void, because most hidden faults were missed" if found["void"] else f"ESOI didn't fail with {found['held']} of {found['people']} "
             f"(95% interval {found['low']:.0%} to {found['high']:.0%}); {rule.GATES[one['gate']]} are needed"),
             f"New findings to change: {found['new_each']:g} a person ({found['change']} to change in all). The two judges agreed on {found['agree']} of {found['findings']}. Hidden faults met: {found['hidden_met']} of {found['hidden']}.", ""]
    for person in one["people"]:
        result = rule.person_result(person)
        lines.append(f"{person['id']} {'passes' if result['passed'] else 'fails'}, {result['change']} to change. {result['why']}")
    return lines


def what_next() -> List[str]:
    after = rule.replay(rounds())
    lines = [f"To mend: {problem}" for problem in after.problems] + [f"{after.why}."]
    if after.stop:
        return [*lines, f"Stop: {after.stop}. Look at the metric and the design first, and write what was decided under `looked` in the next round."]
    return [*lines, f"Next: {after.gate} people{', once everything to change is fixed and checked by somebody who did not fix it' if rounds() else ''}." if after.gate else "Every gate is passed. Next are real people (how_to_run_a_round.md)."]


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="do", required=True)
    sub.add_parser("next")
    one = sub.add_parser("draw")
    one.add_argument("--seed", type=int, required=True)
    one.add_argument("--uncounted", type=int, default=2)
    one = sub.add_parser("setup")
    one.add_argument("folder", type=Path)
    for name in ("--people", "--mine", "--faults"):
        one.add_argument(name, type=Path, required=True)
    one = sub.add_parser("keep")
    one.add_argument("round", type=Path)
    one.add_argument("--weights", type=Path, nargs=2, required=True)
    one.add_argument("--met", type=Path, required=True)
    one = sub.add_parser("show")
    one.add_argument("number", type=int, nargs="?")
    args = parser.parse_args(argv)

    def read(path: Path) -> Any:
        return json.loads(path.read_text(encoding="utf-8"))
    if args.do == "next":
        print("\n".join(what_next()))
    elif args.do == "draw":
        gate = rule.replay(rounds()).gate
        if gate is None:
            raise SystemExit("Every gate is passed, so nobody is drawn.")
        print(json.dumps(draw(cases(), rounds(), gate, args.seed, args.uncounted), indent=1, ensure_ascii=False))
    elif args.do == "setup":
        print(f"Ready in {args.folder}, version {setup(args.folder, read(args.people), args.mine, read(args.faults))}")
    elif args.do == "keep":
        if wrong := keep(gather(read(args.round), [read(path) for path in args.weights], read(args.met))):
            raise SystemExit("Not kept:\n" + "\n".join(f"- {line}" for line in wrong))
        table(reviews())
        print("\n".join(what_next()))
    else:
        held = rounds()
        for at, each in enumerate(held):
            if args.number in (None, each["round"]):
                print("\n".join(told(each, next((old for old in reversed(held[:at]) if old["gate"] == 30 and not rule.is_void(old)), None))) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
