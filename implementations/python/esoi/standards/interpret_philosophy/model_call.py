"""The one place the framework's judges call a model: a cheap pinned model through the library's command provider (``ESOI_MODEL_COMMAND``).

``ESOI_MODEL_COMMAND`` is a command that reads a prompt on standard input and prints a reply; on a Claude Code subscription it is
``claude -p --model {model} --no-session-persistence --tools "" --disable-slash-commands --setting-sources ""``, so a call costs no API credit.
``ESOI_MODEL`` overrides the pinned model. The judges only ever see a provider, so a test passes its own.
"""
from __future__ import annotations

import json
import os
import re
from typing import Any, Dict, Mapping, Optional

from esoi.understanding.esoi_for_ai.interface import CommandProvider

PINNED_MODEL = "claude-haiku-5-5"   # cheap tier for ordinary served judgements
FOUNDATIONAL_MODEL = "claude-sonnet-5-5"   # a person's layer is merged once and kept, and every judgement after it depends on the merge, so it is not left to the cheapest tier
COMMAND_ENV = "ESOI_MODEL_COMMAND"
MODEL_ENV = "ESOI_MODEL"


def provider_from(command: str = "", environ: Optional[Mapping[str, str]] = None) -> CommandProvider:
    """A provider for the given command, else the one ``ESOI_MODEL_COMMAND`` names."""
    env = os.environ if environ is None else environ
    return CommandProvider(command or env.get(COMMAND_ENV, ""))


def model_of(model: str = "", environ: Optional[Mapping[str, str]] = None) -> str:
    env = os.environ if environ is None else environ
    return model or env.get(MODEL_ENV, "") or PINNED_MODEL


def ask_json(provider: Any, model: str, system: str, user: str) -> Dict[str, Any]:
    """One call, and the one JSON object the reply holds (a reply with none is an error, never a guess)."""
    reply = provider.answer([{"role": "user", "content": user}], model=model, system=system)
    found = re.search(r"\{.*\}", reply, re.S)
    if not found:
        raise ValueError("the model's reply holds no JSON object: " + " ".join(reply.split())[:120])
    return json.loads(found.group(0))
