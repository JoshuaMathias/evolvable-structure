"""The names of the settings inside the tables of ``esoi.toml``, so that a typing mistake in one is an error and never a setting that is quietly left out.

``TABLES`` says which names each table has. Three kinds of table are open, because the project gives the names there: ``NAMED`` holds one table per name (a component, a model,
a library), ``ANY`` takes any names, and a rule that ``esoi check`` doesn't have itself belongs to a plugin of the project. Whether a name the project gives is one of its own
solutions is asked where they are read (``esoi.optimization.leaderboard.settings_in_use``)."""
from __future__ import annotations

import difflib
from typing import Any, Dict, List, Mapping, Sequence

ANY = "any names"        # the project names what stands here
NAMED = "*"              # each name the project gives has a table of its own, with these settings
VALUE = None             # a value, whose kind the module that reads it knows
GONE = {"best_guess_switch": "Write require_significance = true for false, and leave true out."}      # a name of earlier versions, and what stands for it now
RULE_COUNT = 76          # the rules S1 to S76 are ESOI's own, and their settings are known; another name is a rule of the project's plugins

FLOORS = dict.fromkeys(("precision", "coverage", "min_lift", "max_fan_out", "max_depth", "max_names_per_sentence"))
SOURCE_ACCESS = dict.fromkeys(("usd_per_record", "usd_per_mb", "usd_per_call", "max_records_per_request", "max_mb_per_request", "max_calls_per_request", "allowed_scopes", "forbid_full_scan"))
SWITCHING = dict.fromkeys(("alpha", "min_cases", "require_stage", "require_significance", "sufficient_tier"))
RULES: Dict[str, Dict[str, Any]] = {
    "S13": dict.fromkeys(("layers", "paths", "hint")), "S26": {"require_parent": VALUE}, "S28": {"life_design": VALUE}, "S37": dict.fromkeys(("timeout", "installed")),
    "S38": {**dict.fromkeys(("max_fan_out", "max_depth", "min_lift", "max_names_per_sentence", "code_floor", "coverage_floor")), "floors": {NAMED: FLOORS}},
    "S39": {"base": VALUE}, "S74": {"stale_after_days": VALUE}}
TABLES: Dict[str, Any] = {
    "adopts": {NAMED: dict.fromkeys(("repo", "url"))},
    "balance": {NAMED: {"weights": dict.fromkeys(("accuracy", "cost", "time")), **dict.fromkeys(("cost_per_case_usd", "seconds_per_case", "source")), "source_access": SOURCE_ACCESS,
                        "diagnostics": {NAMED: dict.fromkeys(("min", "max"))}, "own": ANY}},
    "builds_on": {NAMED: {NAMED: dict.fromkeys(("repo", "component", "share", "on_stale", "arm_prefix"))}},
    "consider": {**dict.fromkeys(("budget", "places", "solutions")), "records": dict.fromkeys(("file", "kind", "id", "solution", "candidate", "results", "scale"))},
    "consumer": dict.fromkeys(("library", "column_prefix", "port_modules", "pin_name", "selection", "solutions_csv")),
    "docs": {"wiki_extra": VALUE},
    "evidence": {"file": VALUE, "aliases": ANY, "agreement": ANY, "benchmarks": ANY},      # the kinds under `agreement` are checked where they are weighed
    "examples": dict.fromkeys(("page", "records", "corrections")),
    "expiration": {"default": VALUE},
    "harness": {"cassette": VALUE, "also_runs": ANY},
    "hermetic": {"prefixes": VALUE, "names": VALUE, "set": ANY},
    "hygiene": {**dict.fromkeys(("allow_email_domains", "allow_mailboxes", "allow_users", "exclude", "accepted_commits")), "patterns": ANY},
    "parent": dict.fromkeys(("records", "snapshot")),
    "philosophy": {"assumptions": VALUE},
    "prices": {NAMED: dict.fromkeys(("input", "output"))},
    "readme": {"layout": VALUE},
    "records": {**dict.fromkeys(("template_version", "operator_types", "beside_code", "arm_folders", "complete")), "approved_fields": ANY},
    "remote": {**dict.fromkeys(("adapter", "state_file")), "options": ANY},
    "session": {"order": VALUE},
    "sheets": {**dict.fromkeys(("sheet_id_env", "sheet_id", "credentials_env", "credentials", "state_file", "env_file")), "tabs": {NAMED: dict.fromkeys(("csv", "key", "prefix"))},
               "after_run": {NAMED: dict.fromkeys(("csv", "title", "key", "colors", "person", "sheet_id_env"))}},
    "skill": {**dict.fromkeys(("dir", "include", "copies", "notice", "private_dirs", "source")), "substitute": dict.fromkeys(("file", "pattern", "replacement", "reason"))},
    "tests": dict.fromkeys(("choose", "seconds")),
    "tier_one": dict.fromkeys(("verifier", "owner")),
}


def nearest(name: str, known: Sequence[str]) -> str:
    """What to say after a name nobody knows: the nearest one there is, else all of them."""
    near = difflib.get_close_matches(name, known, 1, 0.5)
    if name in GONE:
        return GONE[name]
    return f"Did you mean {near[0]}?" if near else f"The names here are {', '.join(sorted(known))}."


def unknown_in(path: str, value: Any, names: Any) -> List[str]:
    """A sentence for each name below ``path`` that no table has; ``names`` is what may stand there."""
    if isinstance(value, list):      # [[a.b]]: several tables with the same settings
        return [line for one in value for line in unknown_in(path, one, names)] if isinstance(names, dict) else []
    if not isinstance(value, Mapping) or not isinstance(names, dict):
        return []
    if NAMED in names:
        return [line for key, one in value.items() for line in unknown_in(f"{path}.{key}", one, names[NAMED])]
    return [line for key, one in value.items()
            for line in (unknown_in(f"{path}.{key}", one, names[key]) if key in names else [f"[{path}] has no setting {key}. {nearest(key, list(names))}"])]


def unknown_in_rules(rules: Mapping[str, Any], plugins: bool) -> List[str]:
    """The same for ``[rules.<id>]``: the settings of ESOI's own rules are known, and another rule needs a plugin of the project."""
    own = {f"S{n}" for n in range(1, RULE_COUNT + 1)}
    return [line for rule, options in rules.items()
            for line in (unknown_in(f"rules.{rule}", options, {"enabled": VALUE, **RULES.get(rule, {})}) if rule in own
                         else [] if plugins else [f"[rules.{rule}] is no rule. The rules are S1 to S{RULE_COUNT} (`esoi rules` lists them), and those of your `plugins`."])]


def unknown_settings(data: Mapping[str, Any]) -> List[str]:
    """A sentence for each setting of the parsed configuration that ESOI doesn't know, inside any table that isn't open."""
    out: List[str] = []
    for table, value in data.items():
        if table == "rules" and isinstance(value, Mapping):
            out += unknown_in_rules(value, bool(data.get("plugins")))
        elif table == "switching" and isinstance(value, Mapping):      # its own settings, and a table of them per solution
            out += unknown_in(table, {k: v for k, v in value.items() if not isinstance(v, Mapping)}, SWITCHING)
            out += [line for name, one in value.items() if isinstance(one, Mapping) for line in unknown_in(f"switching.{name}", one, SWITCHING)]
        elif table in TABLES:
            out += unknown_in(table, value, TABLES[table])
    return out
