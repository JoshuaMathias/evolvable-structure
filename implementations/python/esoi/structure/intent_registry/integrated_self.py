"""``esoi intent design NAME --vision TEXT --areas "Body;Work=I do work I value" [--apply]``: the deterministic part of Specify an integrated self. It writes ONE top intent (the integrated
self), one solution of it for each area of life, and for each area an intent that implements that solution (placed at once, in the top intent's folder). The areas are what the person gathered
and confirmed, proposed from it (Brainstorm specifications: a model or the person), and ``--areas`` carries them. Nothing here chooses or words the areas for the person. ``data/integrated_self_areas.csv`` is only a
LABELLED SEED for when nothing was gathered: it is used only with ``--seed``, and every line it prints says so. A dry run unless ``--apply``; refuses a project that already has an intent."""
from __future__ import annotations

import csv
from pathlib import Path
from typing import List, Optional, Tuple

import esoi
from esoi.terminal_text import amount, failure
from esoi.structure.intent_registry import add_intent, intents, specs_edit
from esoi.structure.intent_registry.config import Config
from esoi.structure.intent_registry.tables import read_csv

DEFAULTS = Path(esoi.__file__).resolve().parent / "data" / "integrated_self_areas.csv"


def default_areas() -> List[Tuple[str, str, str]]:
    """``(name, purpose, vision)`` of the default areas."""
    with DEFAULTS.open(newline="", encoding="utf-8") as fh:
        return [(r["name"], r["purpose"], r["vision"]) for r in csv.DictReader(fh)]


def parse_areas(text: str) -> List[Tuple[str, str, str]]:
    """The areas of ``Name`` or ``Name=vision`` items joined by ``;``; an area with no vision says so plainly (its name is the area)."""
    out = []
    for item in [t.strip() for t in (text or "").split(";") if t.strip()]:
        name, _, vision = item.partition("=")
        name = name.strip()
        out.append((name, f"The part of the integrated self that is {name.lower()}.", vision.strip() or f"{name}, as I want it."))
    return out


def area_id(name: str) -> str:
    return add_intent.intent_id(name) + "-area"


def design(config: Config, name: str, vision: str, areas: Optional[str], by: str = "person", apply: bool = False, say=print, seed: bool = False) -> int:
    if not areas and not seed:
        say(failure("The areas are proposed from what the person gathered (their end statement and the list of what they want and must do): pass them with --areas \"Name;Name=vision\" "
            "(a model or the owner proposes them; `esoi next` for the entry names who). With nothing gathered yet, `--seed` uses a labelled seed of four areas to start from"))
        return 2
    chosen = parse_areas(areas) if areas else default_areas()
    label = "" if areas else " [a labelled seed, not proposed from anything the person gathered]"
    if not chosen:
        say(failure("--areas names no area"))
        return 2
    existing = {i.intent_id: i for i in intents.discover(config) if i.intent_id}
    top_id = add_intent.intent_id(name)
    area_ids = [add_intent.intent_id(n) for n, _, _ in chosen]
    if top_id in existing and all(a in existing for a in area_ids):   # the same design again: nothing is duplicated, nothing is changed
        say(f"Unchanged: the integrated self {top_id} is already written with its {amount(len(area_ids), 'area')}: " + ", ".join(n for n, _, _ in chosen))
        return 0
    if existing:
        say(failure("This project already has an intent; the integrated self is the top intent of an empty project (add areas with `esoi specs add` and `esoi intent add --implements`)"))
        return 2
    top = add_intent.intent_id(name)
    ids = [add_intent.intent_id(n) for n, _, _ in chosen]
    clash = sorted({i for i in ids if ids.count(i) > 1} | ({top} & set(ids)))
    if not top or clash:
        say(failure(f"A name is empty or used twice: {', '.join(clash) or name!r}"))
        return 2
    say(f"{'Wrote' if apply else 'Would write (add --apply to write)'} the integrated self {top} with {amount(len(chosen), 'area')}{label}: " + ", ".join(n for n, _, _ in chosen))
    if not apply:
        for n, purpose, _ in chosen:
            say(f"  Solution {area_id(n)} ({n}): {purpose}; intent {add_intent.intent_id(n)} implements it")
        return 0
    code = add_intent.run_cli(config, name, vision, "", None, True, say=lambda t: None, by=by)
    if code:
        return code
    for n, purpose, area_vision in chosen:
        lines, error = specs_edit.add(config, top, "solution", purpose, "person" if by == "owner" else "ai", True, ident=area_id(n), name=n)
        if error:
            say(failure(f"{error}"))
            return 2
        add_intent.run_cli(config, n, area_vision, "", None, True, say=lambda t: None, by=by, implements=area_id(n))
        say(f"  {area_id(n)} ({n}): intent {add_intent.intent_id(n)} implements it")
    if config.package:   # a project with code lists its components: the specification folders are one, so `esoi check` has no S1 for them
        from esoi.structure.intent_registry import components_edit
        have = [r.get("path", "") for r in read_csv(config.structure / "components.csv")] if (config.structure / "components.csv").is_file() else []
        if not any("esoi/**" in p or f"{config.structure_dir}/**" in p for p in have):
            lines, _ = components_edit.set_field(config, "specifications", "path", f"esoi.toml;{config.structure_dir}/**", True)
            components_edit.set_field(config, "specifications", "role", "The intents and specifications of the project: what it is for and how it is carried out.", True)
            say("  " + lines[0] if lines else "")
    return 0
