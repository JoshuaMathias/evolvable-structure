"""S76: what a tag's row calls for exists. A misspelled setting would otherwise take its caution away without anyone knowing."""
from __future__ import annotations

from typing import List

from esoi.structure.structure_check.rules.base import Context, RuleGroup

SUMMARIES = {
    "S76": "What a row of `tags.csv` calls for exists: each `settings` part is `name=value`, with a setting esoi has and a value that setting can have, and each "
           "measuring solution is a solution of this project or of a library it names (`@library/solution`).",
}


def run(ctx: Context) -> List[str]:
    if ctx.config.is_disabled("S76"):
        return []
    from esoi.runtime.implementation_selection.settings import VALUES
    from esoi.structure.intent_registry.specs import overall_ids
    from esoi.understanding.spec_search.standards_nav import load_tags
    known = {row.get("solution_id", "") for row in ctx.registry.every_solution()}
    if ctx.config.overall:   # the older layout keeps the top solutions in a folder of their own
        known |= overall_ids(ctx.config.root / ctx.config.overall)["solution"]
    out: List[str] = []
    for tag in load_tags(ctx.config.root).values():
        for said in tag.settings:
            name, _, value = (part.strip() for part in said.partition("="))
            if value not in VALUES.get(name, ()):
                out.append(f"S76 tag {tag.tag}: the setting {said!r} does nothing; the settings are: {', '.join(f'{k}={v}' for k, values in VALUES.items() for v in values)}")
        out += [f"S76 tag {tag.tag}: {one!r} is not a solution here, so nothing judges a change by it; next: correct the id in measuring_solution_ids"
                for one in tag.measures if not one.startswith("@") and one not in known]
    return out


GROUP = RuleGroup(SUMMARIES, run)   # reads the tag table, which no kind of input covers, so it always runs
