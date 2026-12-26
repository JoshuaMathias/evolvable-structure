"""Share a session with its owner: two pages anyone can open in an editor, for whatever the current work is about.

* The STATUS page is mainly for the AI to write: ``esoi session status SOLUTION --page FILE``. What the specifications hold (the containing solution, its problems and ideals, the top intent, the
  milestones from the top solution down to this one) is written from them each time; what only the session knows (its state, what to review, what is being done, the history) is kept as it stands.
* The OWNER's page is mainly for the owner to write: a prompt, which may change over time, then questions and answers. ``esoi session answers --person KEY --page FILE`` adds what ``esoi next`` asked that
  person and what they answered, so the page is the record of it. Nothing already on the page is changed or removed: once a question is there, its text is the owner's.

``facts`` is the same as plain data, so a caller (an agent hub, an app, a document) shows it on another surface without reading Markdown. ``SECTIONS`` is the template. No model is called.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from esoi.optimization.keep_metric_record import next_milestone
from esoi.structure.intent_registry import intents, milestones, registry
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.record_the_latest_interaction import interactions
from esoi.structure.intent_registry.tables import ids

# The status page: each section in order, whether the specifications fill it, and what stands there until the session writes something.
SECTIONS: Tuple[Tuple[str, bool, str], ...] = (
    ("To review", False, "Nothing yet."),
    ("Containing solution", True, ""),
    ("Top intent", True, ""),
    ("Current milestone", True, ""),
    ("Now", False, "- Doing now:\n- Next:"),
    ("History", False, ""),
)
ANSWERS = "# Questions and answers"
SOLUTION_FIELDS = ("purpose", "description", "measures_of_success", "milestones")
MORE_FIELDS = ("application_question", "out_of_scope", "knowledge")      # shown when they are filled in; nothing is missing without them
PROBLEM_FIELDS = ("description", "who_has_it", "significance")
IDEAL_FIELDS = ("principle", "state_description", "hints_of_measurement")
INTENT_FIELDS = ("solution_coherence",)
GAPS = "Not specified yet:"      # the line that names what is still missing; a caller may refuse to call work finished while it stands there
MOST = 5              # lines of one list; the rest is counted, so the page is taken in at a glance
WHERE = "Milestone:"  # the line under the title that says at once which milestone is worked on
LONGEST = 240
EARLIER = {"description": "problem"}   # the column a specification written before the field was named keeps its text in


def one_line(text: str, limit: int = LONGEST) -> str:
    """The first sentence of a field, cut at a word when it is long."""
    first = re.split(r"(?<=[.!?])\s", " ".join((text or "").split()), maxsplit=1)[0]
    return first if len(first) <= limit else first[:limit].rsplit(" ", 1)[0] + " ..."


def label(field: str) -> str:
    return field.replace("_", " ").capitalize()


def about(rows: List[Dict[str, str]], key: str, wanted: List[str], fields: Tuple[str, ...]) -> List[Dict[str, Any]]:
    """Each wanted specification with every field a reader needs, and the names of those still missing. A field that only repeats the name says nothing, so it counts as missing."""
    by_id, found = {row.get(key, ""): row for row in rows}, []
    for i in (i for i in wanted if i in by_id):
        row = by_id[i]
        name = " ".join((row.get("name") or "").split())
        held = {f: one_line(row.get(f) or row.get(EARLIER.get(f, ""), "")) for f in fields}
        stem = name.rstrip(". ").lower()
        missing = [label(f) for f in fields if not held[f] or (stem and held[f].rstrip(". ").lower() == stem)]
        if name.endswith(("...", "\u2026")):
            missing.append("Name (cut off)")
        found.append({"id": i, "name": name, "line": held[fields[0]] or name, "fields": held, "missing": missing})
    return found


def facts(project: Config, solution_id: str) -> Tuple[Dict[str, Any], Optional[str]]:
    """``(what the specifications say about a session on this solution, what is wrong)``."""
    loaded, tree = registry.load(project), intents.discover(project)
    row = next_milestone.solution_named(loaded, solution_id)
    if row is None:
        return {}, f"{solution_id!r} is not a solution here; `esoi find \"what the work is about\"` lists candidates and `esoi specs add INTENT solution \"TEXT\" --apply` adds one"
    by_id = {i.intent_id: i for i in tree}
    levels, seen, current = [], set(), row
    while current is not None and current["solution_id"] not in seen:      # from this solution up to the one directly under the top intent
        seen.add(current["solution_id"])
        found = next_milestone.next_of(project, loaded, current, tree=tree)
        levels.append({"id": current["solution_id"], "name": current.get("name", ""), "milestone": (found or {}).get("sentence", "") or (found or {}).get("key", ""),
                       "position": (found or {}).get("position"), "total": (found or {}).get("total"), "target": (found or {}).get("target", "")})
        intent = by_id.get(current.get("intent_id", ""))
        above = next_milestone.containing_solution(project, intent, loaded) if intent else None
        if above is None:
            break
        current = above
    top = by_id.get(current.get("intent_id", "")) or next((i for i in tree if i.is_top), None)
    top_id = top.intent_id if top else ""
    mine = set(ids(row.get("problem_ids", "")) + ids(row.get("ideal_ids", "")))      # shown with the solution, so not again with the intent
    chain = [next_milestone.solution_named(loaded, i) or {} for i in seen]               # what this work serves on the way up stands first in the intent's lists
    first = {i for s in chain for i in ids(s.get("problem_ids", "")) + ids(s.get("ideal_ids", ""))}
    metric = next((m for m in loaded.metrics if m["metric_id"] == row.get("authoritative_metric_id")), None)
    measure = (metric.get("purpose") or metric["metric_id"]) if metric else ""
    siblings = next_milestone.intent_solutions(loaded, top_id)
    return {
        "solution": {"id": solution_id, "name": row.get("name", ""), "approach": row.get("approach", ""), **{f: row.get(f, "") for f in SOLUTION_FIELDS + MORE_FIELDS}, "milestones": milestones_told(row), "metric": measure,
                     "problems": about(loaded.problems, "problem_id", ids(row.get("problem_ids", "")), PROBLEM_FIELDS),
                     "ideals": about(loaded.ideals, "ideal_id", ids(row.get("ideal_ids", "")), IDEAL_FIELDS)},
        "intent": {"id": top_id, "name": top.row.get("name", "") if top else "", "vision": top.row.get("vision_statement", "") if top else "",
                   **{f: top.row.get(f, "") if top else "" for f in ("opportunities",) + INTENT_FIELDS}, "covered": bool(mine),
                   "problems": about(loaded.problems, "problem_id", sorted((r["problem_id"] for r in loaded.problems if r.get("intent_id") == top_id and r["problem_id"] not in mine), key=lambda x: x not in first), PROBLEM_FIELDS),
                   "ideals": about(loaded.ideals, "ideal_id", sorted((r["ideal_id"] for r in loaded.ideals if r.get("intent_id") == top_id and r["ideal_id"] not in mine), key=lambda x: x not in first), IDEAL_FIELDS),
                   "solutions": [{"id": s["solution_id"], "name": s.get("name", ""), "line": one_line(s.get("purpose") or s.get("approach", "")), "here": s["solution_id"] in seen} for s in siblings]},
        "milestones": levels[::-1],
    }, None


def milestones_told(row: Dict[str, str]) -> str:
    """The milestones in order in the words that say what is reached, not by their keys and tiers."""
    entries, _, structured = milestones.of_row(row)
    if not structured:
        return row.get("milestones", "")
    return " ".join(f"{n}. {one_line(m.sentence) or m.key}{f' (met {m.met})' if m.met else ''}" for n, m in enumerate((m for m in entries if not m.archived), 1))


def listed(title: str, rows: List[Dict[str, str]]) -> List[str]:
    return ["", title] + ([f"- {'▶ ' if r.get('here') else ''}{r['name'] + ': ' if 'here' in r else ''}{r['line']}" for r in rows[:MOST]] or ["- none specified yet"]) + ([f"- and {len(rows) - MOST} more"] if len(rows) > MOST else [])


def described(title: str, rows: List[Dict[str, Any]]) -> List[str]:
    """Problems or ideals with all their fields, the rest counted."""
    out = ["", title]
    for r in rows[:MOST]:
        out.append(f"- **{r['name'] or r['id']}**")
        out += [f"  - {label(f)}: {text}" for f, text in r["fields"].items() if text and label(f) not in r["missing"]]
    return out + ([] if rows else ["- none specified yet"]) + ([f"- and {len(rows) - MOST} more"] if len(rows) > MOST else [])


def gaps(data: Dict[str, Any]) -> Dict[str, List[str]]:
    """What a reader would miss on the two levels shown: ``{"solution": [...], "intent": [...]}``. Only the specifications on the page count, so a large intent isn't asked to be filled in at once."""
    s, i = data["solution"], data["intent"]
    lacking = {"solution": [label(f) for f in ("approach",) + SOLUTION_FIELDS if not s[f]] + ([] if s["metric"] else ["Authoritative metric"]),
               "intent": ([] if i["vision"] else ["Vision statement"]) + [label(f) for f in INTENT_FIELDS if not i[f]]}
    for level, held in (("solution", s), ("intent", i)):
        for kind in ("problems", "ideals"):
            if not held[kind] and not (level == "intent" and s[kind] and i["covered"]):      # all of the intent's own may stand with the solution already
                lacking[level].append(f"{kind.capitalize()} (none{' linked' if level == 'solution' else ''})")
            lacking[level] += [f"{m} of \"{one_line(r['name'], 60) or r['id']}\"" for r in held[kind][:MOST] for m in r["missing"]]
    return lacking


def generated(data: Dict[str, Any]) -> Dict[str, str]:
    """The sections the specifications fill, as Markdown."""
    s, i, lacking = data["solution"], data["intent"], gaps(data)
    solution = [f"**{s['name']}**: {one_line(s['approach'])}"] + [f"- {label(f)}: {' '.join(s[f].split()) or 'not specified yet'}" for f in SOLUTION_FIELDS]
    solution += [f"- Authoritative metric: {one_line(s['metric']) or 'not specified yet'}"] + [f"- {label(f)}: {one_line(s[f])}" for f in MORE_FIELDS if s[f]]
    solution += described("Problems", s["problems"]) + described("Ideals", s["ideals"])
    intent = [f"**{i['name']}**: {i['vision'] or 'no vision statement yet'}"] + [f"- {label(f)}: {' '.join(i[f].split())}" for f in ("opportunities",) + INTENT_FIELDS if i[f]]
    intent += described("Problems", i["problems"]) + described("Ideals", i["ideals"])
    intent += listed("Solutions (▶ is where this work is)", sorted(i["solutions"], key=lambda x: not x["here"]))
    for lines, level in ((solution, "solution"), (intent, "intent")):
        lines += ["", f"{GAPS} {'; '.join(lacking[level])}."] if lacking[level] else []
    lines = []
    for depth, m in enumerate(data["milestones"]):
        last = depth == len(data["milestones"]) - 1
        count = f" (milestone {m['position']} of {m['total']})" if m["total"] else ""
        target = f", by {m['target']}" if m["target"] else ""
        text = f"**{'▶ ' if last else ''}{m['name']}**: {m['milestone'] or 'no open milestone'}{count}{target}"
        lines.append("   " * depth + "- " + text)
    return {"Containing solution": "\n".join(solution), "Top intent": "\n".join(intent), "Current milestone": "\n".join(lines)}


def split(page: str) -> Tuple[str, Dict[str, str]]:
    """``(what stands before the first section, each section's text)``."""
    parts = re.split(r"^## +(.+?)[ \t]*$", page, flags=re.M)
    return parts[0].strip("\n"), {title: text.strip("\n") for title, text in zip(parts[1::2], parts[2::2])}


def status_page(data: Dict[str, Any], page: str = "", title: str = "") -> str:
    """The page with what the specifications hold renewed; the session's own sections, any further section and the head stay as they are."""
    head, kept = split(page)
    made = generated(data)
    here = data["milestones"][-1]
    head = "\n".join(line for line in (head or f"# {title or data['solution']['name']}").split("\n") if not line.startswith(WHERE)).rstrip("\n")
    out = [f"{head}\n{WHERE} {here['milestone'] or 'none open'} ({here['name']})"]
    names = [name for name, _, _ in SECTIONS]
    order = names[:-1] + [name for name in kept if name not in names] + names[-1:]      # a section the session added stands before the history
    empty = {name: text for name, _, text in SECTIONS}
    for name in order:
        out.append(f"## {name}\n{made[name] if name in made else kept.get(name) or empty.get(name, '')}".rstrip())
    return "\n\n".join(out) + "\n"


def asked(project: Config, person: str) -> List[Dict[str, str]]:
    """What ``esoi next --person`` asked this person and what became of it, oldest first."""
    found = []
    for entry in interactions.store_for(project).load(person).get("acts", []):
        act = entry.get("act", {})
        if entry.get("status") in ("stale", "superseded"):
            continue
        choices = "; ".join(one_line(str(c.get("text") or c.get("name") or c.get("id") or c.get("solution_id") or "")) for c in act.get("choices", []))
        found.append({"id": entry["id"], "question": " ".join((act.get("question") or act.get("text", "")).split()), "about": act.get("spec_id") or entry.get("scope", ""), "choices": choices,
                      "command": act.get("command", ""), "answer": str(entry.get("answer") or ""), "by": str(entry.get("answered_by") or "")})
    return found


def answers_page(page: str, entries: List[Dict[str, str]]) -> str:
    """The owner's page with each question it lacks added at the end. An answer given on the command line is filled in only where the page has none."""
    page = page.rstrip("\n")
    if not re.search(r"^" + ANSWERS + r"[ \t]*$", page, re.M):
        page += ("\n\n\n" if page else "") + ANSWERS
    for e in entries:
        mark = f"<!-- esoi {e['id']} -->"
        if mark in page:
            if e["answer"]:
                before, _, after = page.partition(mark)
                block, rest = (re.split(r"(?=^## )", after, maxsplit=1, flags=re.M) + [""])[:2]
                block = re.sub(r"^Answer:[ \t]*$", lambda m: f"Answer:  {e['answer']}", block, count=1, flags=re.M)
                block = re.sub(r"^By:[ \t]*$", lambda m: f"By:      {e['by'] or 'you'}", block, count=1, flags=re.M)
                page = before + mark + block + rest
            continue
        number = max([int(n) for n in re.findall(r"^## (\d+)\.", page, re.M)] or [0]) + 1
        lines = [f"## {number}. {e['question']}", mark, "", f"About:   {e['about']}"]
        lines += [f"Choices: {e['choices']}"] if e["choices"] else []
        lines += [f"Answer:  {e['answer']}".rstrip(), f"By:      {(e['by'] or 'you') if e['answer'] else ''}".rstrip()]
        page += "\n\n\n" + "\n".join(lines)
    return page.rstrip("\n") + "\n"


def save(path: str, old: str, new: str) -> str:
    if new != old:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_text(new, encoding="utf-8")
    return f"{'Wrote' if new != old else 'Already current:'} {path}"


def read(path: str) -> str:
    return Path(path).read_text(encoding="utf-8") if path and Path(path).is_file() else ""


def session(project: Config, page: str, subject: str = "", person: str = "", path: str = "") -> Tuple[List[str], Optional[str]]:
    """The command: ``(lines to print, what is wrong)``. With no ``path`` the page is printed and nothing is written."""
    old = read(path)
    if page == "status":
        data, error = facts(project, subject) if subject else ({}, "say which solution the session is about: `esoi session status SOLUTION`")
        if error:
            return [], error
        new = status_page(data, old, Path(path).name.split(".")[0] if path else "")
        missing = [f"{level}: {', '.join(names)}" for level, names in gaps(data).items() if names]
        if path and missing:
            return [save(path, old, new), "Fill these in with `esoi specs`, then run this again:"] + [f"  {m}" for m in missing], None
    else:
        if not interactions.resolved(person):
            return [], "whose answers? `esoi session answers --person KEY`, with the key given to `esoi next --person KEY`"
        new = answers_page(old, asked(project, person))
    return ([save(path, old, new)] if path else new.splitlines()), None
