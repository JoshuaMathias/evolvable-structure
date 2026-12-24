"""Values of a run written as JSON and read back as they were: numbers, text, lists and dictionaries, and also dates, durations, ids, bytes, tuples (named ones too), sets, enums and dataclasses,
which JSON alone would change."""
from __future__ import annotations

import base64
import dataclasses
import datetime
import decimal
import enum
import re
import sys
import uuid
from pathlib import Path
from typing import Any
from zoneinfo import ZoneInfo

KIND = "esoi:kind"
AS_TEXT = {"date": (datetime.date, datetime.date.isoformat, datetime.date.fromisoformat),
           "time": (datetime.time, datetime.time.isoformat, datetime.time.fromisoformat), "uuid": (uuid.UUID, str, uuid.UUID), "decimal": (decimal.Decimal, str, decimal.Decimal),
           "bytes": (bytes, lambda held: base64.b64encode(held).decode("ascii"), base64.b64decode), "zone": (ZoneInfo, str, ZoneInfo)}


class NotKept(ValueError):
    """The value cannot be written and read back as it was."""


def encode(value: Any) -> Any:
    if value is None or type(value) in (str, int, float, bool):
        return value
    if type(value) is list:
        return [encode(v) for v in value]
    if type(value) is dict and all(type(k) is str for k in value) and KIND not in value:
        return {k: encode(v) for k, v in value.items()}
    if type(value) is dict:
        return {KIND: "dict", "items": [[encode(k), encode(v)] for k, v in value.items()]}
    if type(value) is tuple:
        return {KIND: "tuple", "items": [encode(v) for v in value]}
    if type(value) in (set, frozenset):
        return {KIND: type(value).__name__, "items": sorted((encode(v) for v in value), key=repr)}
    if type(value) in (datetime.datetime, datetime.time) and (value.tzinfo is not None or value.fold):    # its text holds only the offset of that moment, not the zone
        return {KIND: "moment", "items": [encode(value.replace(tzinfo=None, fold=0)), encode(value.tzinfo), value.fold]}
    if type(value) is datetime.datetime:
        return {KIND: "datetime", "items": value.isoformat()}
    if type(value) is datetime.timedelta:
        return {KIND: "timedelta", "items": [value.days, value.seconds, value.microseconds]}
    if type(value) is datetime.timezone:
        offset, name = value.utcoffset(None), value.tzname(None)
        return {KIND: "timezone", "items": [encode(offset)] + ([] if datetime.timezone(offset).tzname(None) == name else [name])}
    for name, (kind, write, read) in AS_TEXT.items():
        if type(value) is kind and str(value) != "None":    # a zone read from a file has no name to find it by
            return {KIND: name, "items": write(value)}
    if type(value) is re.Pattern:
        return {KIND: "pattern", "items": [encode(value.pattern), value.flags]}
    if isinstance(value, Path):
        return {KIND: "path", "items": str(value)}
    findable = "<locals>" not in type(value).__qualname__
    if isinstance(value, enum.Enum) and findable:
        return {KIND: "enum", "type": named(value), "items": encode(value.value)}
    if isinstance(value, tuple) and hasattr(value, "_fields") and findable:
        return {KIND: "namedtuple", "type": named(value), "items": [encode(v) for v in value]}
    if dataclasses.is_dataclass(value) and not isinstance(value, type) and findable:
        return {KIND: "object", "type": named(value), "items": {f.name: encode(getattr(value, f.name)) for f in dataclasses.fields(value) if f.init}}
    raise NotKept(f"a {type(value).__name__} can't be written down and read back; return numbers, text, dates, lists, dictionaries, tuples, enums or a dataclass")


def named(value: Any) -> str:
    return f"{type(value).__module__}:{type(value).__qualname__}"


def can_keep(value: Any) -> bool:
    try:
        encode(value)
        return True
    except NotKept:
        return False


def identity(value: Any) -> Any:
    """The value as part of what a call is known by: as ``encode`` writes it, and by its type where that can't be written, such as an open connection."""
    if type(value) in (list, tuple):
        return {KIND: type(value).__name__, "items": [identity(v) for v in value]} if type(value) is tuple else [identity(v) for v in value]
    if type(value) is dict and all(type(k) is str for k in value) and KIND not in value:
        return {k: identity(v) for k, v in value.items()}
    return encode(value) if can_keep(value) else {KIND: "not-kept", "type": named(value)}


def decode(held: Any) -> Any:
    if isinstance(held, list):
        return [decode(v) for v in held]
    if not isinstance(held, dict):
        return held
    kind = held.get(KIND)
    if kind is None:
        return {k: decode(v) for k, v in held.items()}
    if kind == "dict":
        return {decode(k): decode(v) for k, v in held["items"]}
    if kind == "datetime":
        return datetime.datetime.fromisoformat(held["items"])
    if kind == "moment":
        moment, zone, fold = held["items"]
        return decode(moment).replace(tzinfo=decode(zone), fold=fold)
    if kind == "timedelta":
        return datetime.timedelta(*held["items"])
    if kind == "timezone":
        return datetime.timezone(decode(held["items"][0]), *held["items"][1:])
    if kind in AS_TEXT:
        return AS_TEXT[kind][2](held["items"])
    if kind == "pattern":
        return re.compile(decode(held["items"][0]), held["items"][1])
    if kind == "path":
        return Path(held["items"])
    if kind in ("tuple", "set", "frozenset"):
        return {"tuple": tuple, "set": set, "frozenset": frozenset}[kind](decode(v) for v in held["items"])
    module, _, name = held["type"].partition(":")
    found: Any = sys.modules[module]    # the flow has imported it: a file of kept outputs never causes an import
    for part in name.split("."):
        found = getattr(found, part)
    if kind == "enum":
        return found(decode(held["items"]))
    if kind == "namedtuple":
        return found(*(decode(v) for v in held["items"]))
    if not dataclasses.is_dataclass(found):
        raise NotKept(f"{held['type']} is not a dataclass")
    return found(**{k: decode(v) for k, v in held["items"].items()})


def plain(value: Any) -> Any:
    """The value as a person reads it: the parts of an object by name, anything else that JSON has no form for as text."""
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {f.name: plain(getattr(value, f.name)) for f in dataclasses.fields(value)}
    if isinstance(value, dict):
        names = [str(k) for k in value]
        return {name if names.count(name) == 1 else repr(k): plain(v) for (k, v), name in zip(value.items(), names)}    # 1 and "1" are two keys, and both are shown
    if isinstance(value, (list, tuple, set, frozenset)):
        return [plain(v) for v in value]
    return value if value is None or isinstance(value, (str, int, float, bool)) else str(value)
