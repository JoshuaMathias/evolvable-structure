"""Which country this computer is in, from what it knows itself: its time zone first, because somebody who travels is where the time zone says, and its region setting only where the zone's name
says no place (as on Windows), and only when the two agree on the hour. Nothing is asked, sent or stored, and what can't be told stays blank: a wrong country is worse than none."""
from __future__ import annotations

import datetime
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, Optional

LINES = Path(__file__).with_name("crisis_lines.json")      # for each country: its numbers, where each was read, the day it was checked, and its time zones
NOWHERE = re.compile(r"(?:Etc/.*|UTC|UCT|GMT[-+0]*|Universal|Zulu|Greenwich|Factory)?", re.I)      # what a server or a container has


def countries() -> Dict[str, Dict[str, Any]]:
    return json.loads(LINES.read_text(encoding="utf-8"))


def time_zone() -> str:
    """The name of this computer's time zone, such as ``Europe/Berlin``; blank when it isn't known."""
    if said := os.environ.get("TZ", "").lstrip(":").strip():
        return said.partition("zoneinfo/")[2] or said
    try:
        if "zoneinfo/" in (linked := os.path.realpath("/etc/localtime")):
            return re.sub(r"^(?:posix|right)/", "", linked.partition("zoneinfo/")[2])
        return Path("/etc/timezone").read_text(encoding="utf-8").strip()
    except OSError:
        return "Windows" if sys.platform == "win32" else ""


def region() -> str:
    """The country of this computer's region setting, such as ``DE``; blank when there is none."""
    said = ""
    if sys.platform == "darwin":
        try:
            said = subprocess.run(["defaults", "read", "-g", "AppleLocale"], capture_output=True, text=True, timeout=5).stdout
        except (OSError, subprocess.SubprocessError):
            pass
    elif sys.platform == "win32":
        import ctypes
        held = ctypes.create_unicode_buffer(16)
        if ctypes.windll.kernel32.GetUserDefaultGeoName(held, 16):      # type: ignore[attr-defined]
            return held.value.upper()
    found = re.search(r"[a-z]{2,3}[_-](?:[A-Z][a-z]{3}[_-])?([A-Z]{2})\b", said or os.environ.get("LC_ALL") or os.environ.get("LANG") or "")
    return found[1] if found else ""


def same_hour(zones: Any) -> bool:
    """Whether this computer's clock is the clock of one of these time zones today."""
    from zoneinfo import ZoneInfo
    now = datetime.datetime.now(datetime.timezone.utc)
    here = now.astimezone().utcoffset()
    try:
        return any(now.astimezone(ZoneInfo(zone)).utcoffset() == here for zone in zones)
    except Exception:      # no time zone data on this computer
        return False


def country() -> Optional[Dict[str, Any]]:
    """The country this computer is in, with its checked numbers, or None when it can't be told or has none here."""
    zone, known = time_zone(), countries()
    if NOWHERE.fullmatch(zone):
        return None
    if "/" in zone or any(zone in one["time_zones"] for one in known.values()):      # the name of a place decides alone
        return next((one for one in known.values() if zone in one["time_zones"]), None)
    found = known.get(region())
    return found if found and same_hour(found["time_zones"]) else None
