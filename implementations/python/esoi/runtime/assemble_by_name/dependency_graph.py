"""Check the declared needs of the solutions against the specifications: every disagreement, and a cycle among the default arms."""
from __future__ import annotations

from typing import Dict, List, Mapping, Sequence, Set

from esoi.structure.intent_registry import interface_items
from esoi.structure.intent_registry.tables import calls, is_approach
from esoi.structure.library_adoption.inheritance import BEST



def cycle_of(edges: Mapping[str, Set[str]]) -> List[str]:
    """One dependency cycle in ``{solution: {solutions it needs}}`` as a list ending where it began, or []."""
    state: Dict[str, int] = {}
    stack: List[str] = []

    def visit(node: str) -> List[str]:
        state[node] = 1
        stack.append(node)
        for nxt in sorted(edges.get(node, ())):
            if state.get(nxt) == 1:
                return stack[stack.index(nxt):] + [nxt]
            if state.get(nxt) is None:
                ring = visit(nxt)
                if ring:
                    return ring
        stack.pop()
        state[node] = 2
        return []

    for node in sorted(edges):
        if state.get(node) is None:
            ring = visit(node)
            if ring:
                return ring
    return []


def is_parameter(need: str, rows: Mapping[str, Mapping[str, str]], solution_id: str) -> bool:
    """Whether the solution ``solution_id`` lists ``need`` among its interface parameters (its ``parameters`` field names the
    solution id or its interface name), so whoever incorporates the solution supplies it."""
    wanted = {need, interface_items.snake(need), interface_items.snake(rows[need].get("name", ""))} - {""}
    return bool(wanted & set(interface_items.names(rows.get(solution_id, {}).get("parameters", ""))))


def need_problems(row: Mapping[str, str], rows: Mapping[str, Mapping[str, str]], needs: Mapping[str, Set[str]]) -> List[str]:
    """How one implementation's recorded uses and declared needs disagree, and which needs have no arm to build and are no parameter."""
    bad: List[str] = []
    iid = row["implementation_id"]
    recorded = set(calls(row))
    if iid in needs and recorded != {n for n in needs[iid] if not is_approach(rows.get(n, {}))}:   # which approach an implementation applies is stated, not read from its parameters
        bad.append(f"{iid}: uses_solution_ids is {sorted(recorded) or 'empty'} but its constructor parameters need "
                   f"{sorted(needs[iid]) or 'nothing'} (sync_uses writes it)")
    for need in sorted(needs.get(iid, set())):
        if need not in rows:
            bad.append(f"{iid}: needs {need}, which is no solution in the specifications")
        elif not (rows[need].get("selected") or rows[need].get(BEST) or "").strip() and not is_parameter(need, rows, row["solution_id"]):
            bad.append(f"{iid}: needs {need}: the solution has no default arm and {row['solution_id']} does not list it among its parameters")
    return bad


def default_edges(rows: Mapping[str, Mapping[str, str]], implementations: Sequence[Mapping[str, str]], needs: Mapping[str, Set[str]]) -> Dict[str, Set[str]]:
    """The needs of each solution's default arm, as edges between solutions."""
    default = {sid: s.get("selected", "").strip() for sid, s in rows.items()}
    edges: Dict[str, Set[str]] = {}
    for row in implementations:
        sid = row["solution_id"]
        if default.get(sid) and row["implementation_id"].partition(":")[2] == default[sid]:
            edges.setdefault(sid, set()).update(needs.get(row["implementation_id"], set()))
    return edges


def problems(solutions: Sequence[Mapping[str, str]], implementations: Sequence[Mapping[str, str]],
             needs: Mapping[str, Set[str]]) -> List[str]:
    """Every way the specifications and the declared needs disagree. Empty means the graph is sound. ``needs`` is
    ``{implementation_id: {solution ids}}`` as ``Assembler.declared_needs`` reads it from the constructor parameters."""
    bad: List[str] = []
    rows = {s["solution_id"]: s for s in solutions}
    for row in implementations:
        bad += need_problems(row, rows, needs)
    ring = cycle_of(default_edges(rows, implementations, needs))
    if ring:
        bad.append("default arms form a cycle: " + " -> ".join(ring))
    return bad
