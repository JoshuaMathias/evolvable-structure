"""A model arm that uses the Claude Code subscription CLI (no API key, no network library of our own): ``claude -p --model haiku``.

``ESOI_ASK_MODEL=esoi.ask_model_claude:ask`` answers the ``ask_model`` steps of a flow: the step's prompt and data go to the CLI, its text comes back, and the run counts it as one call.
``ESOI_CLASSIFIER=esoi.ask_model_claude:classify`` maps a person's free words to one candidate id ESOI passes (an id, or ``none``). The CLI is named by ``ESOI_CLAUDE_BIN`` (default ``claude``) and
the model by ``ESOI_CLAUDE_MODEL`` (default ``haiku``). A model that does not answer within 120 seconds, or a CLI that is not installed, is a plain error, never a hang or a traceback. The text asked for
contains no em dashes, and any that come back are replaced by commas."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from typing import Any, Dict, List, Mapping, Sequence

PAID = False   # the subscription CLI, not a metered API: no spend to approve
TIMEOUT_SECONDS = 120
RULES = "Do not use em dashes anywhere in your answer: use two sentences, a comma, a colon or parentheses. Answer with the text asked for and nothing else."


class ModelArmError(RuntimeError):
    """The model did not answer: said in one plain line."""


def run_cli(prompt: str) -> str:
    binary = os.environ.get("ESOI_CLAUDE_BIN", "claude")
    if shutil.which(binary) is None:
        raise ModelArmError(f"the `{binary}` command is not installed or not on PATH, so the model arm cannot answer (set ESOI_CLAUDE_BIN, or answer the step as a person: `esoi run-flow INTENT --answer STEP=TEXT --apply`)")
    try:
        done = subprocess.run([binary, "-p", "--model", os.environ.get("ESOI_CLAUDE_MODEL", "haiku")], input=prompt, capture_output=True, text=True, timeout=TIMEOUT_SECONDS)
    except subprocess.TimeoutExpired as error:
        raise ModelArmError(f"the model did not answer within {TIMEOUT_SECONDS} seconds; answer the step as a person, or try again") from error
    if done.returncode != 0:
        raise ModelArmError(f"`{binary} -p` failed ({done.returncode}): {(done.stderr or done.stdout).strip()[:200]}")
    return re.sub(r"\s*\u2014\s*", ", ", done.stdout.strip())


def ask(prompt: str, data: Any = None) -> str:
    """The answer to one ``ask_model`` step: its prompt, then its data as JSON."""
    body = f"{prompt}\n\nData (JSON):\n{json.dumps(data, ensure_ascii=False, default=str)[:60000]}\n\n{RULES}"
    return run_cli(body)


def classify(text: str, candidates: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    """``{"choice": id or None}``: which candidate the words mean, answered by the model as an id or ``none``; nothing else is accepted."""
    ids: List[str] = [str(c.get("id")) for c in candidates if isinstance(c, Mapping) and c.get("id")]
    listed = "\n".join(f"- {c.get('id')}: {c.get('name', '')} ({str(c.get('purpose', ''))[:100]})" for c in candidates if isinstance(c, Mapping) and c.get("id"))
    answer = run_cli(f"A person said: {text!r}\n\nWhich one of these do they mean?\n{listed}\n\nAnswer with exactly one id from the list, or the word none. {RULES}").strip().strip("`'\".").lower()
    for known in ids:
        if answer == known.lower():
            return {"choice": known}
    return {"choice": None}
