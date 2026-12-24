"""Rule S34: the template version a repository records is the one this library carries.

A repository records the template version its specifications follow under ``[records]`` in ``esoi.toml`` (``esoi version --record``).
The library's version moves once per push to the main branch, and only when a field is added, removed or renamed
(``versioning.template_stamp``), so a recorded version is never behind by a mere rewording. A repository that records none is not failed: ``esoi check`` prints one informational line (``versioning.note``).
"""
from __future__ import annotations

from typing import List

from esoi.structure.intent_registry import fields, intents
from esoi.structure.intent_registry.specs import load_template
from esoi.structure.intent_registry.template_sync.interface import bundled_stamp, describe_version, recorded_version, versions_since, template_version
from esoi.structure.library_adoption.inheritance import applies_as_parent
from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S34": "The template version recorded under `[records] template_version` in `esoi.toml` is the version this library "
           "carries (`esoi version`). When the library's is newer, the finding names the fields that changed since and the "
           "migration command if one applies; when the recorded version is ahead of the library, the library needs upgrading. "
           "Nothing recorded is not a finding.",
}


def run(ctx: Context) -> List[str]:
    recorded, problem = recorded_version(ctx.config)
    if problem:
        return [f"S34 esoi.toml: {problem}"]
    stamp = bundled_stamp()
    current = template_version(stamp)
    if recorded is None or not current or recorded == current:
        return []
    if recorded > current:
        return [f"S34 esoi.toml: the specifications follow template version {recorded}, but this esoi carries version {current}; "
                "upgrade esoi"]
    bad = [f"S34 esoi.toml: the specifications follow template version {recorded}; this esoi carries {current}. "
           + describe_version(entry) for entry in versions_since(stamp, recorded)]
    folders = [folder for _, folder in intents.folders(ctx.config)] if ctx.config.intent_mode else []
    pending = fields.migrate_tree(folders, False)
    applied = any(applies_as_parent(row) for row in ctx.registry.every_solution())
    renaming = fields.rename_tree(folders, load_template(), False)
    bad.append("S34 esoi.toml: " + ("run `esoi fields migrate --apply`, then " if pending else
               "run `esoi fields rename --apply`, then " if renaming else "update the specifications by hand where a "
               "change above affects them, then ") + ("run `esoi migrate approaches`, then " if applied else "") + f"run `esoi version --record` to record version {current}")
    return bad


READS = frozenset({"tree", "records", "code", "docs", "results", "config", "git", "env"})   # version: template stamp, tags and the day
GROUP = RuleGroup(SUMMARIES, run, reads=READS)
