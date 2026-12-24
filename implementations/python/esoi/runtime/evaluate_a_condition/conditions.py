"""Evaluate a condition: one exact answer for an expression over named values, the same wherever it is used (a flow's ``if`` and ``repeat until``, a cascade bar, a milestone end condition).

``evaluate(expression, values)`` checks a pure Python expression against an allowlist of syntax before it runs (comparisons, ``and``/``or``/``not``, arithmetic, membership, indexing,
attribute reads, comprehensions over a given collection, and the pure builtins ``len min max sum any all sorted abs round``), refuses an unbound name, a dunder, an import, a lambda and any call
outside the allowlist, and returns ``{"result", "names_read", "findings"}``; an expression with a finding is not run. ``evaluate_circumstance`` is the existing circumstances grammar
(``field op value and field in a|b``, ``circumstances.py``) answered in the same shape, so the two are one evaluator for callers; nothing is restated. No clock, no I/O, no randomness: a time or a
value to compare is a named value the caller binds. Standard library only."""
from __future__ import annotations

import ast
from typing import Any, Dict, List, Mapping

from esoi.structure.intent_registry import circumstances

PURE = {"len": len, "min": min, "max": max, "sum": sum, "any": any, "all": all, "sorted": sorted, "abs": abs, "round": round}
ALLOWED = (ast.Expression, ast.BoolOp, ast.BinOp, ast.UnaryOp, ast.Compare, ast.Name, ast.Load, ast.Constant, ast.Subscript, ast.Slice, ast.Attribute, ast.Tuple, ast.List, ast.Set, ast.Dict,
           ast.IfExp, ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp, ast.comprehension, ast.Call, ast.Store, ast.And, ast.Or, ast.Not, ast.USub, ast.UAdd,
           ast.Add, ast.Sub, ast.Mult, ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.In, ast.NotIn, ast.Is, ast.IsNot)
SIZE_LIMIT = 2000   # characters of an expression


PART = "part of"   # the evaluator's own name for ``part_of``: it holds a space, so no expression can write it


def part_of(held: Any, name: str) -> Any:
    """One part of an object: the value under ``name`` when the object is a mapping (what a flow's inputs and outputs are), else its attribute."""
    if isinstance(held, Mapping):
        if name not in held:
            raise KeyError(f"the object has no part {name!r}; it has {', '.join(sorted(map(str, held))) or 'none'}")
        return held[name]
    return getattr(held, name)


class ReadParts(ast.NodeTransformer):
    """``self.energy`` read through ``part_of``, after the allowlist has passed the expression."""

    def visit_Attribute(self, node: ast.Attribute) -> ast.AST:
        self.generic_visit(node)
        return ast.copy_location(ast.Call(ast.Name(PART, ast.Load()), [node.value, ast.Constant(node.attr)], []), node)


def findings_of(expression: str, bound: Mapping[str, Any]) -> tuple:
    """``(tree or None, names read, findings)``: the static check, run before anything is evaluated."""
    if len(expression) > SIZE_LIMIT:
        return None, [], [f"the expression is longer than {SIZE_LIMIT} characters"]
    try:
        tree = ast.parse(expression.strip(), mode="eval")
    except SyntaxError as error:
        return None, [], [f"not a Python expression: {error.msg}"]
    found: List[str] = []
    read: List[str] = []
    local: set = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.comprehension):
            local |= {n.id for n in ast.walk(node.target) if isinstance(n, ast.Name)}
    for node in ast.walk(tree):
        if not isinstance(node, ALLOWED):
            found.append(f"{type(node).__name__} is not allowed in a condition")
        elif isinstance(node, ast.Attribute) and node.attr.startswith("_"):
            found.append(f"attribute {node.attr!r} is not allowed (no dunder or private access)")
        elif isinstance(node, ast.Call) and not (isinstance(node.func, ast.Name) and node.func.id in PURE):
            found.append("only the pure builtins " + ", ".join(sorted(PURE)) + " may be called")
        elif isinstance(node, ast.Name) and node.id not in PURE and node.id not in local:
            if node.id not in bound:
                found.append(f"{node.id!r} is not bound before this condition")
            elif node.id not in read:
                read.append(node.id)
    return tree, read, list(dict.fromkeys(found))


def evaluate(expression: str, values: Mapping[str, Any]) -> Dict[str, Any]:
    """The result of the expression over the named values, the names it read, and the findings (an expression with a finding is not run, and its result is None)."""
    tree, read, found = findings_of(expression, values)
    if found or tree is None:
        return {"result": None, "names_read": read, "findings": found}
    try:
        ready = ast.fix_missing_locations(ReadParts().visit(tree))
        result = eval(compile(ready, "<condition>", "eval"), {"__builtins__": {}, **PURE, PART: part_of}, dict(values))   # the AST allowlist above is what makes this safe to run
    except Exception as error:   # a value of the wrong kind: a finding, not a crash
        return {"result": None, "names_read": read, "findings": [f"{type(error).__name__}: {error}"]}
    return {"result": result, "names_read": read, "findings": []}


def evaluate_circumstance(expression: str, facts: Mapping[str, Any]) -> Dict[str, Any]:
    """The existing circumstances grammar, answered in the same shape."""
    try:
        terms = circumstances.parse(expression)
    except ValueError as error:
        return {"result": None, "names_read": [], "findings": [str(error)]}
    return {"result": all(circumstances.holds(t, facts) for t in terms), "names_read": [t[0] for t in terms], "findings": []}
