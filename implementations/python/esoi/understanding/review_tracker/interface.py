"""The interface of ReviewTracking: a Protocol declared with ``@solution``, and the arms this solution ships beside it. Importing this module runs nothing."""
from typing import List, Protocol, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.structure.intent_registry.registry import load_project
from esoi.understanding.review_tracker import tracker
from esoi.understanding.review_tracker.tracker import TRACKING, columns  # noqa: F401  (re-exported: other units call this unit through its interface)
from esoi.understanding.review_tracker.tracker import build, extras, stale as tracker_stale, write as tracker_write
from esoi.understanding.review_tracker.sheets import run_cli

__all__ = ["ReviewTracking", "TRACKING", "build", "columns", "extras", "run_cli", "tracker", "tracker_stale", "tracker_write"]


@solution("review-tracker", kind="evaluate", entry="stale", example=".")
@runtime_checkable
class ReviewTracking(Protocol):
    """The tracker tabs that are out of date with the specifications (empty when none is)."""

    def stale(self, project: str) -> List[str]: ...


@implementation("review-tracker", "tracker-and-sheet")
class TrackerAndSheet:
    """Tracker tabs written beside the specifications, and synced with a sheet on request."""

    def stale(self, project: str) -> List[str]:
        from esoi.understanding.review_tracker import tracker
        cfg, found = load_project(project)
        return [str(tab) for tab in tracker.stale(cfg, found)]
