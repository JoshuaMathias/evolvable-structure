"""Finding the tags that apply and applying them: two solutions, so that how a tag is found can change (another library may ask a model) while what it brings stays the same.

**A tag or a general solution?** Ask whether everything promised about the general one holds for this one too. Then it is a narrower case of it: write ``specializes``, which brings its
interface, its measures and its improvements. When it is only true of the job, in jobs that are otherwise unrelated (it writes to people, it can't be undone), it is a tag. A tag never repeats
what ``specializes`` says: what a general solution is tagged with holds for each narrower one, what an approach is tagged
with holds for each solution whose implementation applies it, and both are worked out each time.

A tag can only add: a rule to hold, a measure, or a cautious setting. So a tag found wrongly costs attention and never allows anything."""
from __future__ import annotations

from typing import List, Mapping, NamedTuple, Sequence, Tuple

from esoi.runtime.implementation_selection.declare import implementation, solution
from esoi.understanding.spec_search.standards_nav import Standard, Tag


class Found(NamedTuple):
    tag: str
    because: str   # what shows it: the specification, a general solution, a file or a word in it, or the reason a model gave


class Called(NamedTuple):
    rules: Tuple[Tuple[Standard, str], ...] = ()       # each rule and why it applies
    settings: Tuple[Tuple[str, str, str], ...] = ()    # (tag, setting, value)
    measures: Tuple[str, ...] = ()                     # the measuring solutions that judge it


@solution("find-risk-tags")
def find_tags(specifications: Sequence[Mapping[str, str]], files: Mapping[str, str], table: Mapping[str, Tag]) -> List[Found]:
    """The tags that apply, each once with what shows it. ``specifications``: the solution's row, then those of what it specializes, the nearest first; ``files``: path to the text being
    written; ``table``: the project's tags."""


@solution("apply-risk-tags")
def apply_tags(found: Sequence[Found], table: Mapping[str, Tag], standards: Sequence[Standard]) -> Called:
    """The rules, settings and measures the found tags call for."""


@implementation("find-risk-tags", "stated_only")
def stated_only(specifications: Sequence[Mapping[str, str]], files: Mapping[str, str], table: Mapping[str, Tag]) -> List[Found]:
    """What the author wrote on the solution itself, and nothing else: the baseline."""
    from esoi.understanding.risk_tags.find_tags import stated
    return [Found(tag, "its specification says so") for row in specifications[:1] for tag in stated(row)]


@implementation("find-risk-tags", "stated_and_conditions")
def stated_and_conditions(specifications: Sequence[Mapping[str, str]], files: Mapping[str, str], table: Mapping[str, Tag]) -> List[Found]:
    """What the author wrote, what the general solutions are tagged with, and each tag whose ``applies_when`` a file or a word in it meets."""
    from esoi.understanding.risk_tags.find_tags import inherited, shown_by
    found = {one.tag: one for one in reversed([*stated_only(specifications, files, table), *inherited(specifications[1:]), *shown_by(files, table)])}
    return sorted(found.values())


@implementation("apply-risk-tags", "from_the_tag_table")
def from_the_tag_table(found: Sequence[Found], table: Mapping[str, Tag], standards: Sequence[Standard]) -> Called:
    """The standards that carry a found tag, and the settings and measures in the tag's row."""
    from esoi.understanding.risk_tags.apply_tags import settings_called_for
    why = {one.tag: f"the tag {one.tag}: {one.because}" for one in found}
    rules = tuple((standard, next(why[tag] for tag in standard.tags if tag in why)) for standard in standards if set(standard.tags) & set(why))
    measures = tuple(dict.fromkeys(measure for one in found if one.tag in table for measure in table[one.tag].measures))
    return Called(rules, tuple(settings_called_for([one.tag for one in found], table)), measures)
