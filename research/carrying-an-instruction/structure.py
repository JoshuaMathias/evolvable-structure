"""Follow the structure from session to session, by program: ``python structure.py KEPT LOGS NAME [ANSWERS.json...]``. KEPT holds the folder after each session (1, 2, ...), LOGS the transcripts ``NAME-N.*.jsonl``. No model is called.

A *passage* is a sentence, list item, table row or line of a script. It is the unit, and not the file, so that many small files earn nothing and a good merge loses nothing.
- lasting: a passage of session k is still there after the last session, word for word, moved to another file, or reworded (at least 0.75 alike)
- used: a later session opened the file that holds it, and then wrote something: which files it had open before each write is known from the transcript
- changed in part: of the passages there before a session, the share that session changed or dropped
- the chain: a passage a reader named as worth something is traced back to the session that wrote it, and to the files of earlier sessions that session had opened before writing it"""
import csv
import json
import re
import sys
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path

SKIP, TEXT = {".git", ".claude", ".esoi_cache", "__pycache__", "in", "out", "include", "tools"}, {".md", ".txt", ".csv", ".py", ".sh", ".html", ".json", ".toml", ".yaml", ".yml"}
GIVEN, MANY = {"statement.md", "INSTRUCTIONS.md"}, 5    # what every arm was handed; files that differ only in a number are output of a program from this many on
Passages = dict[str, str]    # normal form of a passage: the file it stands in


def normal(text: str) -> str:
    """Words and numbers only, so that marks and spacing don't count as change."""
    return " ".join(re.findall(r"[\w$%.,:/-]*\w", text.lower()))


def passages(folder: Path) -> Passages:
    """Every passage of at least four words, with its file."""
    found: Passages = {}
    paths = sorted(folder.rglob("*"))
    shapes = Counter(re.sub(r"\d+", "#", str(p.relative_to(folder))) for p in paths)
    for path in paths:
        if path.is_file() and path.name not in GIVEN and shapes[re.sub(r"\d+", "#", str(path.relative_to(folder)))] < MANY and path.suffix.lower() in TEXT and not SKIP & set(path.relative_to(folder).parts):
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
                for piece in re.split(r"(?<=[.!?])\s+(?=[A-Z\"*])", line):
                    if len((key := normal(piece)).split()) >= 4:
                        found.setdefault(key, str(path.relative_to(folder)))
    return found


def alike(key: str, others: Passages) -> str:
    """The passage that says nearly the same, or an empty string."""
    mine, best, at = set(key.split()), 0.75, ""
    for other in others:
        words = set(other.split())
        if len(mine & words) >= 0.5 * max(len(mine), len(words)) and (much := SequenceMatcher(None, key, other).ratio()) >= best:
            best, at = much, other
    return at


def fate(before: Passages, after: Passages) -> dict[str, str]:
    """What became of each passage: kept, moved, reworded or gone."""
    new = {k: v for k, v in after.items() if k not in before}
    return {k: ("kept" if after[k] == f else "moved") if k in after else "reworded" if alike(k, new) else "gone" for k, f in before.items()}


def steps(log: Path, names: set[str]) -> list[tuple[str, set[str]]]:
    """What a session did to which files, in order: ("open" or "write", files). Commands are read by the names they mention, so a listing doesn't count."""
    did: list[tuple[str, set[str]]] = []
    for line in log.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line.startswith("{") or not isinstance(message := json.loads(line).get("message"), dict):
            continue
        for part in message.get("content") or []:
            if not isinstance(part, dict) or part.get("type") != "tool_use":
                continue
            given, tool = part["input"], part["name"]
            if tool in ("Read", "Write", "Edit"):
                touched = {n for n in names if str(given.get("file_path", "")).endswith("/" + n) or given.get("file_path") == n}
                did.append(("open" if tool == "Read" else "write", touched))
            elif tool == "Bash":
                command = given.get("command", "")
                named = {n for n in names if n in command or Path(n).name in command}
                if re.search(r"\b(cat|head|tail|sed -n|less|grep|awk)\b[^|;&]*\*", command):
                    named = set(names)    # everything at once
                writes = bool(re.search(r"(>\s*['\"]?[\w./]|\btee\b|sed -i|write_text|open\([^)]*['\"]w)", command))
                did.append(("write" if writes else "open", named))
    return [(what, files) for what, files in did if files]


def follow(kept: Path, logs: Path, name: str) -> dict:
    """Everything that can be counted for one course of sessions."""
    numbers = sorted(int(p.name) for p in kept.iterdir() if p.name.isdigit())
    states, born, rows = {n: passages(kept / str(n)) for n in numbers}, {}, []
    opened_before_writing: dict[int, set[str]] = {}
    for n in numbers:
        log = max(logs.glob(f"{name}-{n}.*.jsonl"), key=lambda p: p.stat().st_mtime)
        earlier = states.get(n - 1, {})
        files = set(states[n].values()) | set(earlier.values())
        did, seen, used = steps(log, files), set(), set()
        for what, touched in did:
            if what == "open":
                seen |= touched
            else:
                used |= seen
        opened_before_writing[n] = used & set(earlier.values())
        ends, fresh = fate(earlier, states[n]), [k for k in states[n] if k not in earlier]
        for k in fresh:
            old = alike(k, earlier) if earlier else ""
            born[k] = born.get(old, n) if old else n
        count = {w: sum(v == w for v in ends.values()) for w in ("kept", "moved", "reworded", "gone")}
        rows.append({"session": n, "passages": len(states[n]), "new": len(fresh), "of_the_earlier": count, "changed_share": round((count["reworded"] + count["gone"]) / len(earlier), 3) if earlier else None,
                     "earlier_files": len(set(earlier.values())), "earlier_files_used": sorted(opened_before_writing[n]), "passages_in_used_files": round(sum(f in used for f in earlier.values()) / len(earlier), 3) if earlier else None})
    last = states[numbers[-1]]
    lasting = {n: {w: sum(v == w for v in fate(states[n], last).values()) for w in ("kept", "moved", "reworded", "gone")} for n in numbers[:-1]}
    ever = set().union(*opened_before_writing.values())
    return {"sessions": rows, "lasting_to_the_end": lasting, "files_never_used_again": sorted({f for n in numbers[:-1] for f in states[n].values()} - ever), "born": born, "used": {n: sorted(v) for n, v in opened_before_writing.items()}}


def chain(followed: dict, last: Passages, named: list[str]) -> list[dict]:
    """For each passage a reader named: when it was written, and which earlier files that session had opened before writing."""
    out = []
    for words in named:
        key = normal(words.split(":", 1)[-1])
        hits = [k for k in last if key and (key in k or k in key)] or ([near] if (near := alike(key, last)) else [])
        session = followed["born"].get(hits[0]) if hits else None
        out.append({"named": words[:160], "found_in": last.get(hits[0]) if hits else None, "written_in_session": session, "after_opening": followed["used"].get(session, []) if session else []})
    return out


def own_solutions(kept: Path) -> dict:
    """The solutions the agents themselves wrote down (ESOI's CSV files), from session to session. Empty where they wrote none, which says nothing about whether the work has any."""
    states: dict[int, dict[str, dict]] = {}
    for folder in sorted((p for p in kept.iterdir() if p.name.isdigit()), key=lambda p: int(p.name)):
        found: dict[str, dict] = {}
        ways: Counter = Counter()
        for path in folder.rglob("implementations.csv"):
            ways.update(row.get("solution_id") or "" for row in csv.DictReader(path.open(encoding="utf-8")))
        for path in folder.rglob("solutions.csv"):
            for row in csv.DictReader(path.open(encoding="utf-8")):
                key = row.get("solution_id") or ""
                found[key] = {k: v for k, v in row.items() if k and v} | {"ways": ways[key]}
        states[int(folder.name)] = found
    rows = []
    for key in dict.fromkeys(k for state in states.values() for k in state):
        there = [n for n in states if key in states[n]]
        changed = {n: sorted(f for f in set(states[n][key]) | set(states[n - 1][key]) if states[n][key].get(f) != states[n - 1][key].get(f)) for n in there if key in states.get(n - 1, {})}
        last = states[there[-1]][key]
        rows.append({"solution": key, "sessions": there, "fields_changed": {n: f for n, f in changed.items() if f}, "ways": {n: states[n][key]["ways"] for n in there}, "selected": last.get("selected", ""),
                     "has_metric": bool(last.get("metric_ids") or last.get("authoritative_metric_id")), "has_next_milestone": bool(last.get("milestones")), "knowledge_items": len([x for x in last.get("knowledge", "").split(";") if x.strip()])})
    return {"solutions": rows}


def worth(followed: dict, states_last: Passages, supporting: set[str], chains: list[dict]) -> dict:
    """What the supporting parts gave and what they cost: gains whose writing session had one open, against the share of all words that went into keeping them."""
    traced = [c for c in chains if c["written_in_session"]]
    words = Counter({True: 0, False: 0})
    for key, file in states_last.items():
        words[file in supporting] += len(key.split())
    by_part = Counter(f for c in traced for f in c["after_opening"] if f in supporting)
    return {"gains_named": len(chains), "gains_traced": len(traced), "gains_built_on_earlier_work": sum(bool(c["after_opening"]) for c in traced), "gains_after_opening_a_supporting_part": sum(any(f in supporting for f in c["after_opening"]) for c in traced),
            "gains_for_each_supporting_part": dict(by_part.most_common()), "supporting_parts_behind_no_gain": sorted(supporting - set(by_part)), "share_of_words_in_supporting_parts": round(words[True] / max(sum(words.values()), 1), 3)}


if __name__ == "__main__":
    kept, logs, name = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    told = follow(kept, logs, name)
    final = passages(kept / str(told["sessions"][-1]["session"]))
    told["own_solutions"] = own_solutions(kept)["solutions"]
    marks = kept.parents[2] / "marked" / f"{name}.json"
    supporting = set(json.loads(marks.read_text(encoding="utf-8"))["supporting"]) if marks.exists() else set()
    for answer in map(Path, sys.argv[4:]):
        read = json.loads(answer.read_text(encoding="utf-8"))
        folder = next(k for k, which in read["key"].items() if name.split("-", 1)[1] == which)
        told.setdefault("chains", []).append(chain(told, final, [g["where"] for g in read["folders"][folder]["got"]]))
        told.setdefault("worth", []).append(worth(told, final, supporting, told["chains"][-1]))
    print(json.dumps({k: v for k, v in told.items() if k != "born"}, indent=1, ensure_ascii=False))
