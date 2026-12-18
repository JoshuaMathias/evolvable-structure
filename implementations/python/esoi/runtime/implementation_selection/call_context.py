"""The interpretive framework in a served call's context: set in one place, read by every judge.

Resolution order, first that exists: the layer the caller passes (a person's, ``using_framework(layer)`` or ``run(..., framework=layer)``), else
the project's own assumptions (``[philosophy] assumptions = "file"`` in ``esoi.toml``), else the author's framework. The chosen layer is
merged over the author's framework by Interpret philosophy (the author's assumption stays wherever the layer states nothing for it). The result
is resolved once per context and carried: ``framework()`` returns the same framework anywhere inside the call, and a judge
(``esoi.standards.apply_philosophy``, the tier 1 brief, Weighing) reads it from here instead of citing assumptions itself.

With no person's layer the author's framework is built with no model call; a layer needs the model Interpret philosophy's merge calls
(``ESOI_MODEL_COMMAND``). Contextual selection can read ``framework()`` like any other context.
"""
from __future__ import annotations

import json
from contextlib import contextmanager
from contextvars import ContextVar
from pathlib import Path
from typing import Any, Dict, Iterator, Mapping, Optional

LAYER: ContextVar[Optional[Mapping[str, Any]]] = ContextVar("esoi_framework_layer", default=None)
RESOLVED: ContextVar[Optional[Dict[str, Any]]] = ContextVar("esoi_framework_resolved", default=None)
CACHE: Dict[str, Dict[str, Any]] = {}   # one process's resolved frameworks by the layer they came from


def project_table(root: Optional[Path]) -> Dict[str, Any]:
    """The ``[philosophy]`` table and the folder of the project whose ``esoi.toml`` is at or above ``root`` (the working folder by default)."""
    from esoi.structure.intent_registry import config as config_module
    found = config_module.find(Path(root) if root else Path.cwd())
    if found is None:
        return {"root": None}
    cfg = config_module.load(found)
    return {"root": cfg.root, **cfg.philosophy}


def resolve(layer: Optional[Mapping[str, Any]] = None, root: Optional[Path] = None) -> Dict[str, Any]:
    """The framework for a caller's layer, else the project's, else the author's. A layer that already is a resolved framework is used as it is."""
    import importlib
    from esoi.runtime.implementation_selection import declare
    from esoi.standards.interpret_philosophy import framework as shape
    importlib.import_module("esoi.standards.interpret_philosophy.interface")   # declared where it lives, so a project that has no specifications of ESOI's own still finds it
    if layer and layer.get("fingerprint"):
        return dict(layer)
    if layer is None:
        table = project_table(root)
        layer = shape.project_layer(table.get("root"), table)
    key = json.dumps(layer, sort_keys=True, default=str) if layer else ""
    if key not in CACHE:
        arm = declare.resolve("interpret-philosophy", None if layer else "author-layer", scope="esoi")()
        CACHE[key] = arm.interpret(person_layer=layer)
    return CACHE[key]


def framework() -> Dict[str, Any]:
    """The framework this call carries (resolved on first use)."""
    found = RESOLVED.get()
    if found is None:
        found = resolve(LAYER.get())
        RESOLVED.set(found)
    return found


@contextmanager
def using_framework(layer: Optional[Mapping[str, Any]]) -> Iterator[Dict[str, Any]]:
    """Everything run inside the block carries the framework of this layer (None: the project's, else the author's)."""
    first, second = LAYER.set(layer), RESOLVED.set(None)
    try:
        yield framework()
    finally:
        RESOLVED.reset(second)
        LAYER.reset(first)
