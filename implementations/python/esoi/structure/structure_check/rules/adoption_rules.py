"""S53: a repository that adopts solutions from a library keeps the library's jobs as references and its own jobs as full specifications. Advisory: informs, never fails.

The specifications and the reasons are in ``docs/explanation/adopting-solutions-from-a-library.md``. A row of ``solutions.csv`` with an ``adopts`` cell
(``@library/solution_id``) is ADOPTED; one with a ``specializes`` cell is SPECIALIZED; any other is the repository's OWN. The library is the one
``[adopts.<library>] repo`` names. S53 informs of

* a reference that does not resolve (no such library configured, the library cannot be read, it has no such solution), and an adoption chain
  (the library's row itself adopts from another library) that does not reach a root row: a cycle, a missing link, more than ``MAX_CHAIN_DEPTH`` hops;
* an adopted row that carries what the library already says (a description, purpose, approach, scope, milestones, problems, ideals, role);
* an own solution whose purpose and description say the same job as a solution of a configured library (a person decides; the finding asks);
* an arm under an adopted solution whose code does not declare ``@implementation("<the library's solution id>", ...)``, so the library's
  interface does not reach it.

A waiver excuses one key: the local solution id (or ``own+@library/solution`` for one overlap).
"""
from __future__ import annotations

import ast
from typing import Dict, List, Optional

from esoi.structure.intent_registry import artifacts
from esoi.structure.intent_registry.tables import general_of
from esoi.structure.library_adoption.interface import Libraries, Reference, follow, references, unresolved
from esoi.structure.intent_registry import kept_facts
from esoi.structure.intent_registry.parsed_source import decorator_calls, nodes_of, tree_of
from esoi.structure.structure_check.rules.base import Context, RuleGroup
from esoi.structure.structure_quality.interface import OVERLAP, OVERLAP_WORDS, content

SUMMARIES = {
    "S53": "Advisory adoption: a reference `adopts` or `specializes` (`@library/solution_id`, library named in `[adopts.<library>]`) resolves to a "
           "solution of a readable library; an adopted row holds no description, purpose, approach, scope, milestones, problems, ideals or role of its "
           "own (it does take the application's own arms, metrics, ports and components, and its id resolves like any solution's); an own solution does not say the same job as a library solution; an arm under an adopted solution declares the library's solution "
           "id (waive as the local solution id, or own+@library/solution_id for one overlap).",
}

#: What the library already says about an adopted solution: the application records none of it.
INHERITED = ("description", "purpose", "approach", "out_of_scope", "milestones", "knowledge", "measures_of_success",
             "milestones_sentence", "milestones_end_condition", "problem_ids", "ideal_ids")


def restated(ctx: Context) -> List[str]:
    """An adopted row that carries a field the library defines."""
    out: List[str] = []
    for row in ctx.registry.adopted:
        sid = row.get("solution_id", "")
        filled = [k for k in INHERITED if (row.get(k) or "").strip()]
        if filled and not ctx.waived("S53", sid):
            out.append(f"S53 {sid}: it adopts {row.get('adopts', '').strip()} but records {', '.join(filled)} of its own, which the library already says; "
                       "next: empty those cells (the library's words are shown on the page), or make this a specialized solution (`specializes`) "
                       "if it is a different job")
    return out


def overlapping(ctx: Context, libraries: Libraries) -> List[str]:
    """An own solution whose purpose and description share most of their content words with a library solution's ROOT text (the words of the row an adoption chain ends at)."""
    out: List[str] = []
    for lib in libraries.every():
        if lib.registry is None:
            continue
        theirs = [(r, content(" ".join([root.get("purpose", ""), root.get("description", "")]))) for r, root in roots_of(libraries.of(lib), lib)]
        for own in ctx.registry.every_solution():
            sid = own.get("solution_id", "")
            if not ctx.waived("S53", sid):
                out += overlap_lines(ctx, lib, own, theirs)
    return out


def roots_of(home: Libraries, lib) -> list:
    """``(library row, the root row that owns its words)`` for each solution of a library; a row whose chain breaks has no words to compare (S53 names the break)."""
    out = []
    for row in lib.registry.every_solution():
        found = follow(home, row)
        if found.row is not None:
            out.append((row, found.row))
    return out


def overlap_lines(ctx: Context, lib, own: dict, theirs: list) -> List[str]:
    """S53 for each library solution whose purpose and description share most of their content words with an own solution, except one it already specializes or applies:
    applying a general approach says nothing about any other solution of a library."""
    sid = own.get("solution_id", "")
    words = content(" ".join([own.get("purpose", ""), own.get("description", "")]))
    out: List[str] = []
    general = set(general_of(own))
    for row, other in theirs:
        if f"@{lib.name}/{row.get('solution_id', '')}" in general:
            continue
        shared = words & other
        key = f"{sid}+@{lib.name}/{row.get('solution_id', '')}"
        if len(shared) >= OVERLAP_WORDS and len(shared) / max(1, len(words | other)) >= OVERLAP and not ctx.waived("S53", key):
            out.append(f"S53 {sid}: its purpose and description say much the same job as {row.get('solution_id', '')} of the library {lib.name} "
                       f"({', '.join(sorted(shared)[:6])}); next: adopt it (`adopts` = @{lib.name}/{row.get('solution_id', '')}) and move your "
                       "code in as an arm, specialize it (`specializes`) if it needs this application's data, or waive it with the reason the job differs")
    return out


def declared_for(path_text: str, ctx: Context) -> Optional[set]:
    """The solution ids the module at ``path_text`` declares an implementation of with ``@implementation("<id>", ...)``; None when it cannot be read."""
    path = ctx.root / path_text.partition("::")[0].strip()

    def work_out() -> Optional[List[str]]:
        tree = tree_of(path)
        if tree is None:
            return None
        calls = [deco for node in nodes_of(tree) for deco in decorator_calls(node, "implementation")]
        return sorted({str(deco.args[0].value) for deco in calls if deco.args and isinstance(deco.args[0], ast.Constant)})
    found = kept_facts.of_file("implementations declared", path, work_out, [__file__, decorator_calls.__code__.co_filename])
    return None if found is None else set(found)


def arms(ctx: Context, refs: Dict[str, Reference]) -> List[str]:
    """An arm with code under an adopted solution that does not declare the library's solution id."""
    out: List[str] = []
    for impl in ctx.registry.implementations:
        ref = refs.get(impl.get("solution_id", ""))
        path = (artifacts.code_of(impl)).strip()
        if ref is None or not path or ctx.waived("S53", impl.get("implementation_id", "")):
            continue
        declared = declared_for(path, ctx)
        if declared is None or ref.solution_id not in declared:
            out.append(f"S53 {impl.get('implementation_id', '')}: it is an arm of the adopted solution {ref.local_id}, but {path.partition('::')[0]} does not "
                       f"declare @implementation(\"{ref.solution_id}\", ...), so the interface of {ref.solution_id} in the library {ref.library} does not "
                       "reach it; next: declare the library's solution id and follow its interface")
    return out


def run(ctx: Context) -> List[str]:
    refs, malformed = references(ctx.config, ctx.registry)
    if not refs and not malformed and not ctx.config.adopts:
        return []
    libraries = Libraries(ctx.config)
    found = [f"S53 {line}; next: write `@library/solution_id`, name the library under `[adopts.<library>]` in the configuration, and "
             "check the solution id" for line in unresolved(ctx.config, ctx.registry) if not ctx.waived("S53", line.split(":", 1)[0].split(" ")[0])]
    found += restated(ctx) + overlapping(ctx, libraries)
    found += arms(ctx, {r.local_id: r for r in refs if r.kind == "adopts"})
    ctx.advisory.extend(found)
    return []


READS = None   # adoption: resolves adopted libraries outside the repository: always runs
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
