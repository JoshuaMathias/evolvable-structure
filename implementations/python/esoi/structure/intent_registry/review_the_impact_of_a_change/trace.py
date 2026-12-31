"""Follow the links between specifications, up to what each rests on and down to what rests on it, and keep a change current in the things that depend on it.

* ``why(ID)`` (``esoi why ID``): the trace from a specification UP to its roots: the problems and ideals of a solution, the parents those descend from, the metric it is judged by, the solution it
  specializes, the approaches its implementation applies, the implementation selected and which layer of the selection cascade chose it, and on every step the knowledge (assumptions, evidence, perspectives, overrides) recorded for it.
  The roots are where the walk ends (a specification with nothing above it), shown against ``roots.csv`` when the project has one.
* ``affects(ID)`` (``esoi affects ID``): the dependency walk DOWN, what must be looked at when a specification changes (R3: a problem, ideal, solution, metric and implementation each list what they connect to). A dry run
  lists the dependents by distance with the command that reviews each; ``--apply --why`` records ``REVIEW`` on each as knowledge, so ``esoi next`` returns a ``review-after-change`` act for it until
  ``esoi reviewed`` clears it. Nothing is rewritten for the person: what changes in a dependent is the owner's to decide.
* ``reviewed`` (``esoi reviewed ID --of CHANGED --why TEXT``): the dependent was looked at; the review item is closed with the reason."""
from __future__ import annotations

import datetime
from typing import Any, Dict, List, Optional, Tuple

from esoi.terminal_text import amount
from esoi.structure.intent_registry import intents, registry
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import SEP, read_csv
from esoi.structure.library_adoption.inheritance import BEST

UP = {"problem": ("ideal_ids", "parent_problem_ids", "parent_ideal_ids"), "ideal": ("problem_ids", "parent_ideal_ids"),
      "solution": ("problem_ids", "ideal_ids", "parent_problem_ids", "parent_ideal_ids", "specializes", "applies", "authoritative_metric_id"),
      "metric": ("measuring_solution_ids", "parent_metric_ids", "solution_ids"), "implementation": ("solution_id",), "intent": ("implements",)}
KEYS = {"problem": "problem_id", "ideal": "ideal_id", "solution": "solution_id", "metric": "metric_id", "implementation": "implementation_id"}
ASSUMPTION_KINDS = ("assumption", "theory", "perspective", "evidence", "best guess", "feedback", "lesson")


def today() -> str:
    return datetime.date.today().isoformat()


def stamp() -> str:
    return datetime.datetime.now().isoformat(timespec="seconds")


def index(config: Config) -> Dict[str, Dict[str, Any]]:
    """Every specification by id: its kind, row and the intent that holds it."""
    out: Dict[str, Dict[str, Any]] = {}
    loaded = registry.load(config)
    owner = {i.folder: i.intent_id for i in intents.discover(config)}
    for kind, rows in (("problem", loaded.problems), ("ideal", loaded.ideals), ("solution", loaded.every_solution()), ("metric", loaded.metrics), ("implementation", loaded.implementations)):
        for r in rows:
            if r.get(KEYS[kind]):
                out[r[KEYS[kind]]] = {"id": r[KEYS[kind]], "kind": kind, "row": r, "intent": r.get("intent_id", "")}
    for i in intents.discover(config):
        if i.intent_id:
            out.setdefault(i.intent_id, {"id": i.intent_id, "kind": "intent", "row": i.row, "intent": i.intent_id})
    return out


def targets(node: Dict[str, Any], columns: Tuple[str, ...]) -> List[str]:
    out: List[str] = []
    for c in columns:
        out += [t.strip() for t in str(node["row"].get(c, "")).split(SEP) if t.strip()]
    return list(dict.fromkeys(out))


def knowledge_of(config: Config, ident: str) -> List[Dict[str, Any]]:
    from esoi.understanding.solution_consideration import knowledge
    return [i for i in knowledge.all_items(config) if ident in i.get("solution_ids", [])]


def name_of(node: Dict[str, Any]) -> str:
    return str(node["row"].get("name") or node["row"].get("purpose") or node["row"].get("description") or node["row"].get("state_description") or node["id"])


def why(config: Config, ident: str, depth: int = 6) -> Tuple[Dict[str, Any], Optional[str]]:
    nodes = index(config)
    if ident not in nodes:
        return {}, f"{ident!r} is not a specification here (`esoi specs where ID` finds one)"
    seen: set = set()
    loaded = registry.load(config)
    from esoi.structure.intent_registry.review_the_impact_of_a_change import rests_on
    from esoi.understanding.solution_consideration import knowledge as knowledge_module
    held: Dict[str, List[Dict[str, Any]]] = {}   # the knowledge items by specification id, read once for the whole walk
    for item in knowledge_module.all_items(config):
        for sid in item.get("solution_ids", []):
            held.setdefault(sid, []).append(item)
    stack: List[Dict[str, Any]] = []   # the entries from the start down to the one being walked: when the links go round, the cycle is the part of it from the repeated id

    def walk(i: str, level: int) -> Dict[str, Any]:
        node = nodes[i]
        entry: Dict[str, Any] = {"id": i, "kind": node["kind"], "name": name_of(node), "because": [], "knowledge": []}
        if node["kind"] == "solution":
            entry["selected"] = (node["row"].get("selected") or "").strip() or (f"{node['row'][BEST]}, the one of the solution it specializes" if node["row"].get(BEST) else "")
            if (node["row"].get("archived") or "").strip():
                entry["archived"] = node["row"]["archived"]
            entry["uses"] = [{"id": s, "name": name_of(nodes[s]) if s in nodes else "not a solution here"} for s in rests_on.uses(loaded, i)]
        if node["kind"] in ("solution", "intent"):
            entry["look_again"] = still_open(held.get(i, []))
        entry["knowledge"] = [{"kind": k.get("kind"), "claim": str(k.get("claim", "")), "source": str(k.get("source", ""))} for k in held.get(i, [])
                              if k.get("status") == "active" and k.get("kind") in ASSUMPTION_KINDS and " @ 20" not in str(k.get("claim", ""))[-30:]]
        if i in seen:
            entry["shown_above"] = True   # the links go round (a problem and the ideal that opposes it): it is not walked again
            at = next((n for n, e in enumerate(stack) if e["id"] == i), None)
            for e in (stack[at:] if at is not None else []):   # the problems and ideals of the cycle are the root assumptions: nothing above them but each other
                if e["kind"] in ("problem", "ideal"):
                    e["cycle_root"] = True
            return entry
        if level >= depth:
            return entry
        seen.add(i)
        stack.append(entry)
        ups = [t for t in targets(node, UP[node["kind"]]) if t != i]
        if not ups and node["kind"] in ("solution", "metric", "problem", "ideal") and node.get("intent") in nodes and node["intent"] != i:
            ups = [node["intent"]]   # nothing is linked above it: it still stands inside the intent that holds it
        for t in ups:
            if t in nodes and t in seen:
                at = next((n for n, e in enumerate(stack) if e["id"] == t), None)
                if at is None or nodes[t]["kind"] in ("problem", "ideal"):   # a metric rests on no solution that it is shown under
                    entry.setdefault("also", []).append(t)   # already shown once: named here, not shown again
                for e in (stack[at:] if at is not None else []):   # the links go round: the problems and ideals of the cycle are its roots
                    if e["kind"] in ("problem", "ideal"):
                        e["cycle_root"] = True
            elif t in nodes:
                entry["because"].append(walk(t, level + 1))
        stack.pop()
        return entry
    tree = walk(ident, 0)
    roots = [r for r in read_csv(config.structure / "roots.csv")] if (config.structure / "roots.csv").is_file() else []
    return {"id": ident, "decided": reasons(config, loaded, nodes[ident]), "trace": tree, "roots_file": "roots.csv" if roots else ""}, None


def reasons(config: Config, loaded: Any, node: Dict[str, Any]) -> List[str]:
    """Why the way in use of a solution, or of the one an alternative belongs to, was chosen, and why others were not; empty for anything else."""
    from esoi.understanding.readable_specs import already_decided
    sid = node["id"].split(":", 1)[0] if node["kind"] in ("solution", "implementation") else ""
    row = next((r for r in loaded.every_solution() if r.get("solution_id") == sid), {})
    held, said = already_decided.decisions(config, loaded).get(sid) if sid else None, (row.get("selected_by") or "").strip()
    return (held.lines() if held else []) + ([f"In use: {row['selected']}, {said}"] if said and not (held and held.what) else []) or ([f"No reason is written for {sid}. To write one: `esoi override {sid} --implementation NAME --why \"WHY\" --by NAME --apply`"] if sid else [])


def render_why(found: Dict[str, Any]) -> List[str]:
    """One line for each distinct specification, the links that lead further up under it; a specification reached again is named where it is reached, not shown again."""
    lines: List[str] = [*found["decided"], *([""] if found["decided"] else [])]
    roots: List[str] = []

    def show(e: Dict[str, Any], depth: int) -> None:
        pad = "  " * depth
        lines.append(f"{pad}{e['kind']} {e['id']}: {e['name']}" + (f" (selected: {e['selected']})" if e.get("selected") else "") + (f" [ARCHIVED {e['archived']}]" if e.get("archived") else ""))
        for k in e["knowledge"]:
            lines.append(f"{pad}  Knowledge ({k['kind']}): {k['claim']}  [{k['source']}]")
        for used in e.get("uses", []):
            lines.append(f"{pad}  Uses: {used['id']}: {used['name']}")
        for waiting in e.get("look_again", []):
            lines.append(f"{pad}  Look again, because what it rests on changed: {waiting['changed']}: {waiting['why']}. Once decided: `esoi reviewed {e['id']} --of {waiting['changed']} --why TEXT --apply`")
        if e.get("cycle_root") and e["id"] not in roots:
            roots.append(e["id"])
            lines.append(f"{pad}  Root: {'an' if e['kind'][0] in 'aeiou' else 'a'} {e['kind']} that nothing outside this loop explains; the reasoning starts here")
        if e.get("also"):
            lines.append(f"{pad}  Also rests on (shown elsewhere): {', '.join(e['also'])}")
        if not e["because"] and not e.get("also"):
            lines.append(f"{pad}  (a root of this trace: nothing above it)")
        for b in e["because"]:
            show(b, depth + 1)
    show(found["trace"], 0)
    return lines


def inside(parents: Dict[str, str], ident: str) -> List[str]:
    """Every intent below one, at any depth."""
    below = [i for i, parent in parents.items() if parent == ident and i != ident]
    return below + [deeper for i in below for deeper in inside(parents, i)]


def dependents(config: Config, ident: str) -> Tuple[List[Dict[str, Any]], Optional[str]]:
    nodes = index(config)
    if ident not in nodes:
        return [], f"{ident!r} is not a specification here (`esoi specs where ID` finds one)"
    reverse: Dict[str, List[str]] = {}
    for i, node in nodes.items():
        for t in targets(node, UP[node["kind"]] + ("solution_ids", "metric_ids", "uses_solution_ids", "implementations", "selected")):
            reverse.setdefault(t, []).append(i)
    for i, node in nodes.items():   # a solution's implementations and its own listed links count as what it connects to
        for col in ("problem_ids", "ideal_ids", "metric_ids", "solution_ids"):
            for t in targets(node, (col,)):
                reverse.setdefault(t, []).append(i)
    if nodes[ident]["kind"] == "intent":   # what serves an intent is everything inside it, the intents below it too; from any other specification an intent is only passed as one of its links
        parents = {i.intent_id: i.parent for i in intents.discover(config)}
        for i, node in nodes.items():
            holder = parents.get(i, "") if node["kind"] == "intent" else node["intent"]
            if holder == ident or holder in inside(parents, ident):
                reverse.setdefault(holder, []).append(i)
    out, seen, frontier, distance = [], {ident}, [ident], 0
    while frontier and (distance < 4 or nodes[ident]["kind"] == "intent"):
        distance += 1
        nxt: List[str] = []
        for cur in frontier:
            for d in dict.fromkeys(reverse.get(cur, [])):
                if d in seen or d not in nodes:
                    continue
                seen.add(d)
                nxt.append(d)
                kind = nodes[d]["kind"]
                out.append({"id": d, "kind": kind, "name": name_of(nodes[d]), "distance": distance, "via": cur,
                            "review": f"esoi next {d}" if kind in ("solution", "intent") else f"esoi specs show {d}"})
        frontier = nxt
    return out, None


def affects(config: Config, ident: str, why_text: str = "", apply: bool = False, by: str = "person") -> Tuple[List[str], Optional[str]]:
    found, error = dependents(config, ident)
    if error:
        return [], error
    if apply and not why_text.strip():
        return [], "recording what must be reviewed says why the specification changed: pass --why TEXT"
    owners_of_ids = {n["id"]: n["intent"] for n in index(config).values()}
    lines = [f"Depending on {ident}: {amount(len(found), 'specification')}, nearest first" + (":" if found else " (nothing depends on it)")]
    if len(found) > 20:   # a change that reaches many: the count per intent, then the nearest twenty
        by_intent: Dict[str, int] = {}
        for d in found:
            by_intent[owners_of_ids.get(d["id"], "?")] = by_intent.get(owners_of_ids.get(d["id"], "?"), 0) + 1
        lines.append("  By intent: " + ", ".join(f"{k} {v}" for k, v in sorted(by_intent.items(), key=lambda kv: -kv[1])[:12]) + (" ..." if len(by_intent) > 12 else ""))
        lines.append(f"  The nearest 20 of {len(found)}:")
    lines += [f"  {d['distance']}. {d['kind']} {d['id']}: {d['name']}  (through {d['via']}) review with `{d['review']}`" for d in found[:20]]
    if len(found) > 20:
        lines.append(f"  ... and {len(found) - 20} more (they are all recorded with --apply, and `esoi next ID` returns the review for each)")
    if apply and found:
        from esoi.understanding.solution_consideration import knowledge
        owners = {n["id"]: n["intent"] for n in index(config).values()}
        for d in found:
            scope = d["id"] if d["kind"] in ("solution", "intent") else owners.get(d["id"], "")
            if scope:
                knowledge.add(config, {"claim": f"{ident}: {why_text.strip()} @ {stamp()}", "kind": "review", "source": f"{by}:{today()}", "solution_ids": [scope], "perspective": by})
        lines.append(f"Recorded REVIEW on the solutions and intents above; `esoi next ID` returns a review act for each until `esoi reviewed ID --of {ident} --why TEXT --apply`")
    elif found and not apply:
        lines.append("Add --apply --why TEXT to record a review on each (a dry run writes nothing)")
    return lines, None


def open_reviews(config: Config, scope: str) -> List[Dict[str, str]]:
    """The REVIEW items on a solution or intent not yet closed by a REVIEWED item for the same change."""
    return still_open(knowledge_of(config, scope))


def still_open(items: List[Dict[str, Any]]) -> List[Dict[str, str]]:
    from esoi.understanding.solution_consideration.knowledge import event_of
    items = sorted(items, key=lambda i: str(i.get("claim", "")).rpartition(" @ ")[2])
    opened: Dict[str, str] = {}
    for item in items:
        kind, body = event_of(item)
        if kind == "review":
            change, _, why_text = body.partition(": ")
            opened[change] = why_text
        elif kind == "reviewed":
            opened.pop(body.partition(": ")[0], None)
    return [{"changed": c, "why": w} for c, w in opened.items()]


def reviewed(config: Config, ident: str, of: str, why_text: str, apply: bool = False, by: str = "person") -> Tuple[List[str], Optional[str]]:
    nodes = index(config)
    scope = ident if ident in nodes and nodes[ident]["kind"] in ("solution", "intent") else nodes.get(ident, {}).get("intent", "")
    if not scope:
        return [], f"{ident!r} is not a solution or intent here"
    opened_now = open_reviews(config, scope)
    if of in ("recheck-dependents", "the-act") and len(opened_now) == 1:   # the act id shown by `next` stands for the one change that waits
        of = opened_now[0]["changed"]
    if not any(r["changed"] == of for r in opened_now):
        return [f"{ident} has no open review of {of}; nothing to close" + (f" (open: {', '.join(r['changed'] for r in opened_now)}; give one with --of)" if opened_now else "")], None
    if apply and not why_text.strip():
        return [], "a review records what was decided: pass --why TEXT"
    lines = [f"{'Closed' if apply else 'Would close (add --apply and --why TEXT)'} the review of {ident} after the change of {of}"]
    if apply:
        from esoi.understanding.solution_consideration import knowledge
        knowledge.add(config, {"claim": f"{of}: {why_text.strip()} @ {stamp()}", "kind": "reviewed", "source": f"{by}:{today()}", "solution_ids": [scope], "perspective": by})
    return lines, None


def feedback(config: Config, ident: str, text: str, by: str, apply: bool = False) -> Tuple[List[str], Optional[str]]:
    """An owner says ESOI was applied wrongly and says how: the words are kept as a review on the specification (so ``esoi next`` returns it), with the commands that look at what it rests on, put a field back and write a better one.
    Nothing is changed for the person; what is wrong, and what is right, is theirs to say."""
    nodes = index(config)
    if ident not in nodes:
        return [], f"{ident!r} is not a specification here (`esoi specs where ID` finds one)"
    if not (text or "").strip() or not (by or "").strip():
        return [], "feedback says what was wrong and who says it: --text TEXT and --by KEY"
    scope = ident if nodes[ident]["kind"] in ("solution", "intent") else nodes[ident]["intent"]
    lines = [f"{'Recorded' if apply else 'Would record (add --apply)'} the feedback of {by} on {ident}: {text.strip()[:120]}",
             f"  It then waits as a review on {scope}: `esoi next {scope}` returns it, and `esoi reviewed {scope} --of feedback-by-{by} --why \"WHAT YOU DECIDED\" --apply` closes it",
             f"  To look: `esoi why {ident}`; to put a field back: `esoi rollback {ident} --why TEXT`; to write it better: `esoi specs write {ident} FIELD \"TEXT\" --by person --apply`"]
    if apply:
        from esoi.understanding.solution_consideration import knowledge
        knowledge.add(config, {"claim": f"feedback-by-{by}: {text.strip()} @ {stamp()}", "kind": "review", "source": f"person:{by}, {today()}", "solution_ids": [scope], "perspective": by})
    return lines, None
