"""A free stand-in for a model, for ``esoi run-flow INTENT --simulate-calls``: it answers every ask_model step with a marked placeholder, so a person can see where a budget stops a flow without an arm and without spending."""
from __future__ import annotations

from typing import Any


def ask(prompt: str, data: Any) -> dict:
    return {"simulated": True, "prompt": str(prompt)[:80]}
