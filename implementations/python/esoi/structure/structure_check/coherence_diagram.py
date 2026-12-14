"""Solution coherence, diagram check (M3, rule S38): the edges the hand-written ``solution_diagram`` of an intent draws and the edges its
``solution_coherence`` paragraph states are the same edges, and the connections that run through a sub-intent are seen.

The diagram is Mermaid written by hand (``A["Name"]; B["Name"]; A -->|"what is transferred"| B``). An arrow runs from the solution that
provides to the one that uses it, so ``A --> B`` is the edge ``B`` uses ``A``. The paragraph states the same edge user first, so the two are
compared as (user, used) pairs. An edge one of them names and the other does not is reported, naming the field that lacks it.
"""
from __future__ import annotations

import re
from typing import Dict, Iterable, List, Set, Tuple

from esoi.structure.structure_check.coherence_paragraph import clauses, reaches, relations

NODE = re.compile(r'(\w+)\s*\[\s*"((?:[^"\\]|\\.)*)"\s*\]')
LABEL = re.compile(r"\|[^|]*\|")


def mermaid_edges(text: str) -> Tuple[Dict[str, str], List[Tuple[str, str]]]:
    """``({node id: display name}, [(provider node id, user node id)])`` read from one hand-written Mermaid flowchart."""
    names = {node: name.replace("\\'", "'") for node, name in NODE.findall(text or "")}
    edges: List[Tuple[str, str]] = []
    for statement in re.split(r"[;\n]", text or ""):
        bare = LABEL.sub(" ", NODE.sub(lambda hit: hit.group(1), statement))
        ends = [part.strip() for part in re.split(r"-->|---|==>", bare)]
        edges += [(a.split()[-1], b.split()[0]) for a, b in zip(ends, ends[1:]) if a.split() and b.split()]
    return names, edges


def solution_of(name: str, every_solution: Dict[str, Dict[str, str]], mine: Iterable[str]) -> str:
    """The solution a diagram's display name stands for (the intent's own first), or an empty string."""
    wanted = " ".join(name.lower().split())
    for pool in (list(mine), list(every_solution)):
        for sid in pool:
            if wanted in (sid.lower(), " ".join((every_solution[sid].get("name") or "").lower().split())):
                return sid
    return ""


def drawn(diagram: str, every_solution, mine: List[str]) -> Tuple[Set[Tuple[str, str]], List[str]]:
    """``({(user, used)}, names that stand for no solution)`` of the diagram: each arrow provider -> user is the edge user uses provider."""
    names, edges = mermaid_edges(diagram)
    stands = {node: solution_of(name, every_solution, mine) for node, name in names.items()}
    unknown = sorted({names[n] for e in edges for n in e if n in names and not stands.get(n)})
    return {(stands[b], stands[a]) for a, b in edges if stands.get(a) and stands.get(b) and stands[a] != stands[b]}, unknown


def trail_of(pairs: Iterable[Tuple[str, str]]) -> Dict[str, List[str]]:
    """The pairs as a table, to ask whether one solution reaches another along them."""
    walk: Dict[str, List[str]] = {}
    for a, b in pairs:
        walk.setdefault(a, []).append(b)
    return walk


def diagram_agreement(diagram: str, para: str, mine: List[str], every_solution, through=()) -> List[str]:
    """The problems of an intent whose hand-written diagram and coherence paragraph name different edges (empty when either is empty).
    An edge the paragraph states counts as drawn when the diagram has a path of arrows for it; an edge the diagram draws counts as stated
    only when a clause of the paragraph states that pair itself."""
    diagram, para = (diagram or "").strip(), (para or "").strip()
    if not diagram or not para:
        return []
    arrows, unknown = drawn(diagram, every_solution, mine)
    found: List[str] = []
    if unknown:
        found.append(f"solution_diagram names {', '.join(unknown)}, which stand for no solution")
    shown = set(mine) | {sid for pair in arrows for sid in pair}   # an edge to a solution the diagram does not show cannot be compared
    stated = {(first, later) for first, later, _ in relations(clauses(para), every_solution)
              if first in shown and later in shown and (first in mine or later in mine)}
    trail, via = trail_of(arrows), set(through)   # a connection through a sub-intent is seen: the specifications hold it, either field may leave it out
    reversed_ = sorted(f"{a}->{b}" for a, b in stated if (b, a) in arrows and (a, b) not in arrows and not reaches(trail, a, b))
    undrawn = sorted(f"{a}->{b}" for a, b in stated if not reaches(trail, a, b) and (a, b) not in via and f"{a}->{b}" not in reversed_)
    unstated = sorted(f"{a}->{b}" for a, b in arrows if (a, b) not in stated and (a, b) not in via and (b, a) not in stated)
    if reversed_:
        found.append("solution_diagram draws the opposite direction of edges solution_coherence states (an arrow runs from the provider to the "
                     "user): " + ", ".join(reversed_))
    if undrawn:
        found.append("solution_coherence states edges the solution_diagram does not draw: " + ", ".join(undrawn))
    if unstated:
        found.append("solution_diagram draws edges the solution_coherence does not state: " + ", ".join(unstated))
    return found
