"""Score one intent folder: does its README read at a glance? Model-free checks over the text an arm writes for the folder.

A case passes when every check passes; ``aggregate`` reports how many folders passed each check. The checks (budgets are in
``esoi.understanding.readable_specs.readme``): ``vision``, ``coherence`` and ``diagram`` all end inside the first screen; ``solutions`` gives every solution a block of its own
with its one-line entry call and its selected implementation; ``links`` resolve, down to each sub-intent and up to the parent; ``finished`` has no em dash, no unconfirmed marker and no machine path; ``pure`` is the same text when
generated again from a fresh read of the specifications (nothing hand-kept, no clock); ``size`` keeps the page within its budget, one for the
page and one for each solution's block, with the long specification tables on a page of their own.
"""
import posixpath
import re

from shared_fixtures.interface import glance_fixture
from shared_fixtures.interface import verdict_score
from esoi.understanding.readable_specs.interface import diagram_block, DIAGRAM_LINES, FIRST_SCREEN_LINES, SUMMARY_LINES, WRAP, link, one_line, readme_view_FILE, recorded_call, screen_lines

CHECKS = ("vision", "coherence", "diagram", "solutions", "links", "finished", "pure", "size")
BLOCK_LINES = 60   # the block of one solution
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")


def window(text):
    """The whole lines that end inside the first screen."""
    kept, total, inside = [], 0, False
    for line in text.splitlines():
        if line.startswith("```"):
            total += 0 if inside else DIAGRAM_LINES
            inside = not inside
        elif not inside:
            total += max(1, -(-len(line) // WRAP))
        if total > FIRST_SCREEN_LINES:
            break
        kept.append(line)
    return "\n".join(kept)


def summary(text):
    return text.split("\n---\n", 1)[0]


def resolves(view, folder, target):
    path = target.partition("#")[0]
    if not path or re.match(r"^[a-z][a-z0-9+.-]*:", path):
        return True
    full = (folder / path).resolve()
    if full.exists():
        return True
    return any(i.folder.resolve() / readme_view_FILE == full for i in view.intents)


def solutions_listed(text: str, loaded, view, intent) -> bool:
    """Whether every solution of the intent has a block naming its entry call and its selected implementation."""
    rows = [r for r in loaded.every_solution() if r.get("intent_id", intent.intent_id) == intent.intent_id]
    blocks = text.split("\n### ")[1:]
    return all(block_listed(blocks, r, view) for r in rows)


def block_listed(blocks: list, r: dict, view) -> bool:
    """Whether the solution's block names its entry call and its selected implementation (by its name, or by its handle when it has no specification)."""
    sid = r.get("solution_id", "")
    block = next((b for b in blocks if f"`{sid}`" in b.split("\n", 1)[0]), "")
    call = f'run("{sid}"' if sid in view.declared and (view.declared[sid].entry or view.declared[sid].kind) else (recorded_call(r) or "No entry declared")
    return "**Entry call:** " in block and call in block and "**Selected implementation:** " in block


def links_resolve(text: str, view, intent) -> bool:
    """Whether every link of the page resolves and the page links the sub-intents and the parent."""
    targets = [t for t in LINK.findall(text)]
    wanted = [link(intent.folder, c.folder / readme_view_FILE) for c in view.intents if c.parent == intent.intent_id]
    parent = view.intent(intent.parent) if intent.parent else None
    if parent is not None:
        wanted.append(link(intent.folder, parent.folder / readme_view_FILE))
    return all(resolves(view, intent.folder, t) for t in targets) and all(w in targets for w in wanted)


def verdicts(text, loaded, view, intent, again):
    vision = one_line(intent.row.get("vision_statement", ""))
    coherence = one_line(intent.row.get("solution_coherence", ""))
    screen = window(text)
    out = {"vision": not vision or vision in screen, "coherence": not coherence or coherence[:80] in screen}
    block = diagram_block(loaded, intent)
    out["diagram"] = not block or "\n".join(block) in screen
    out["solutions"] = solutions_listed(text, loaded, view, intent)
    out["links"] = links_resolve(text, view, intent)
    out["finished"] = bool(text) and not re.search(r"\u2014|unconfirmed|TODO|TBD|/home/", text, re.I)
    out["pure"] = bool(text) and text == again
    top = summary(text)
    solutions = sum(r.get("intent_id", intent.intent_id) == intent.intent_id for r in loaded.every_solution())
    tables = [ln for ln in top.splitlines() if ln.startswith("| Implementation |") or ln.startswith("| Solution | Name |")]
    out["size"] = bool(text) and screen_lines(top) <= SUMMARY_LINES + BLOCK_LINES * solutions and not tables
    return out


def score_case(fn, case):
    args = case["args"]
    try:
        text = fn("page", dict(args, fresh=False))["text"]
        again = fn("page", dict(args, fresh=True))["text"]
        cfg, loaded, view = glance_fixture.load(args["repo"])
        intent = glance_fixture.intent_of(view, args["intent"])
        found = verdicts(text, loaded, view, intent, again)
    except LookupError as exc:
        return dict(ok=False, got="unavailable", note=str(exc))
    return verdict_score.verdict_row(found, CHECKS)


def aggregate(rows):
    return verdict_score.tally(rows, CHECKS)
