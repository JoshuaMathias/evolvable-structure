"""Know which scope applies now: from the actor's own schedule, the part of their intents that the present moment belongs to.

A schedule is blocks of time, each given to one scope (an intent, or a solution that contains others). Rules only; no model. A block with no actor is everyone's."""
from __future__ import annotations

import datetime
from dataclasses import asdict, dataclass
from typing import Any, Dict, Mapping, Optional, Protocol, Sequence, Tuple, runtime_checkable

from esoi.runtime.implementation_selection.declare import implementation, solution

__all__ = ["Block", "ScopeKnowing", "block_now"]


@dataclass(frozen=True)
class Block:
    """``start`` and ``end`` are wall times ("HH:MM") of the actor; an end before the start runs past midnight. ``days``: 0 is Monday, none means every day."""
    scope: str
    start: str
    end: str
    days: Tuple[int, ...] = ()
    actor: str = ""


def minutes(clock: str) -> int:
    hour, minute = clock.split(":")[:2]
    return int(hour) * 60 + int(minute)


def length(block: Block) -> int:
    return (minutes(block.end) - minutes(block.start)) % (24 * 60) or 24 * 60


def holds(block: Block, now: datetime.datetime) -> bool:
    """Whether ``now``, read as the actor's wall time, falls in the block. A block that began yesterday counts by yesterday's day."""
    since = (now.hour * 60 + now.minute - minutes(block.start)) % (24 * 60)
    began = now - datetime.timedelta(minutes=since)
    return since < length(block) and (not block.days or began.weekday() in block.days)


def block_now(blocks: Sequence[Block], now: datetime.datetime, actor: str = "") -> Optional[Block]:
    """The block that applies to this actor now: the actor's own before everyone's, then the shortest, being the most particular. None when the moment is not given to anything."""
    open_now = [b for b in blocks if b.actor in ("", actor) and holds(b, now)]
    return min(open_now, key=lambda b: (not b.actor, length(b)), default=None)


@solution("know-scope-for-now", kind="evaluate", entry="know", example={"blocks": [{"scope": "writing", "start": "07:00", "end": "08:00"}], "now": "2027-01-04T07:30:00"})
@runtime_checkable
class ScopeKnowing(Protocol):
    """Which scope the present moment belongs to for this actor, or none."""

    def know(self, blocks: Sequence[Mapping[str, Any]], now: str, actor: str = "") -> Dict[str, Any]: ...


@implementation("know-scope-for-now", "shortest-block-holding-now")
class ShortestBlockHoldingNow:
    """The shortest of the actor's blocks that holds the present moment."""

    def know(self, blocks: Sequence[Mapping[str, Any]], now: str, actor: str = "") -> Dict[str, Any]:
        found = block_now([Block(**{**b, "days": tuple(b.get("days") or ())}) for b in blocks], datetime.datetime.fromisoformat(now), actor)
        return {"scope": found.scope if found else "", "block": asdict(found) if found else None}
