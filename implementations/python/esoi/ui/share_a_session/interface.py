"""The interface of SharedSession: a Protocol declared with ``@solution``, and the arm this solution ships beside it. Importing this module runs nothing."""
from typing import Any, Dict, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry.config import load

__all__ = ["SharedSession"]


@solution("share-a-session", kind="event", entry="facts", example=(".", "the-steps"))
@runtime_checkable
class SharedSession(Protocol):
    """What the owner of a session needs in view about the solution it works on, as plain data for any surface to show; with the file of their ``page``, also its status, prompt, questions and decisions, and which of these need them, the most important first (``owner``)."""

    def facts(self, project: str, solution_id: str, page: str = "") -> Dict[str, Any]: ...


@implementation("share-a-session", "two_pages")
class TwoPages:
    """Two pages: one the AI writes and the specifications fill, one the owner writes and ``esoi next`` adds to."""

    def facts(self, project: str, solution_id: str, page: str = "") -> Dict[str, Any]:
        from pathlib import Path
        from esoi.ui.share_a_session import needs, owner_page, session_page
        return {**session_page.facts(load(Path(project)), solution_id)[0], **({"owner": {**owner_page.as_data(owner_page.read(page)), "needs": needs.grouped(needs.of_page(page))}} if page else {})}
