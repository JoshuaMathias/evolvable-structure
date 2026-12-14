"""The interface of RemoteCopySyncing: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import List, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry.registry import load_project
from esoi.understanding.remote_copy_sync.remote_commands import run_cli as remote_run_cli

__all__ = ["RemoteCopySyncing", "remote_run_cli"]


@solution("remote-copy-sync", kind="evaluate", entry="status", example=".")
@runtime_checkable
class RemoteCopySyncing(Protocol):
    """What differs between the top intent's specifications and the remote copy the configuration names (nothing when no remote is configured)."""

    def status(self, project: str) -> List[str]: ...


@implementation("remote-copy-sync", "adapter_sync")
class AdapterSync:
    """Specifications matched through a map of ids and merged field by field against the last sync, with the other system behind an adapter."""

    def status(self, project: str) -> List[str]:
        from esoi.understanding.remote_copy_sync import remote_adapter, remote_sync
        config, _ = load_project(project)
        spec = str(config.remote.get("adapter", ""))
        if not spec:
            return []
        adapter = remote_adapter.load_adapter(spec, config.remote.get("options", {}), config.root)
        return [line for line in remote_sync.run(config, adapter, "", "status").lines if line != "nothing differs"]
