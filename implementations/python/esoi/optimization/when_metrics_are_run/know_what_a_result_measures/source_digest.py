"""The text of a syntax tree without docstrings and comments, the same under every version of Python, so that a digest of it can be stored and compared on another machine."""
from __future__ import annotations

import ast
from typing import Any

PROSE_IN = (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
NOT_CODE = ("ctx", "kind", "type_comment", "type_ignores")   # fields that say nothing about what the code does, or that depend on how it was parsed


def without_prose(tree: ast.AST) -> Any:
    """The tree with its docstrings dropped (comments never reach it). It is changed in place, so give it a tree of your own."""
    for node in ast.walk(tree):
        body = getattr(node, "body", None)
        if isinstance(node, PROSE_IN) and body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
            node.body = body[1:] or [ast.Pass()]
    return tree


def plain(node: Any) -> str:
    """A node and what is in it, as text. An empty field is left out, because a later Python adds fields that older code never fills; ``ast.dump`` writes some of them."""
    if isinstance(node, list):
        return "[" + ",".join(map(plain, node)) + "]"
    if not isinstance(node, ast.AST):
        return repr(node)
    held = [(name, getattr(node, name, None)) for name in node._fields if name not in NOT_CODE]
    empty = isinstance(node, ast.Constant)   # ``None`` is what the constant holds, not a missing field
    return type(node).__name__ + "(" + ",".join(f"{name}={plain(value)}" for name, value in held if empty or (value is not None and value != [])) + ")"
