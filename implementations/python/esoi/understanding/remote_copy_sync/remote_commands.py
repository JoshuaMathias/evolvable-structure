"""``esoi remote status|pull|push|sync``: the command line over ``remote_sync``, with the adapter the configuration names."""
from __future__ import annotations

from typing import Callable

from esoi.terminal_text import failure
from esoi.structure.intent_registry.config import Config
from esoi.understanding.remote_copy_sync import remote_adapter, remote_sync


def run_cli(config: Config, mode: str, intent: str = "", prefer: str = "remote", delete: bool = False, dry_run: bool = False,
            accept_matches: bool = False, say: Callable[[str], None] = print) -> int:
    """Run one mode against the adapter in ``[remote]`` of the configuration. Exit 1 when a conflict was found or a first sync needs ``--accept-matches``."""
    spec = str(config.remote.get("adapter", ""))
    if not spec:
        say(failure("No remote is configured: add a [remote] table with adapter = \"module:factory\" to esoi.toml (docs/reference/remote-sync.md)"))
        return 2
    try:
        adapter = remote_adapter.load_adapter(spec, config.remote.get("options", {}), config.root)
    except (ImportError, ValueError) as exc:
        say(failure(f"Cannot load the remote adapter: {exc}"))
        return 2
    result = remote_sync.run(config, adapter, intent, mode, write=mode != "status" and not dry_run, prefer=prefer, delete=delete,
                             accept_matches=accept_matches)
    for line in result.lines:
        say(line)
    if mode == "status" or dry_run:
        say("Nothing was written" + ("" if mode == "status" else " (dry run)"))
    else:
        say("Done: " + (", ".join(f"{n} {what}" for what, n in sorted(result.counts.items())) or "nothing to write"))
    return 1 if result.conflicts or result.stopped else 0
