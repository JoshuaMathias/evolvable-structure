"""Which of several intents comes first, asked before anything is written for one of them.

Several intents that nobody has connected (equals with no parent, or intents placed below the first one and carrying out nothing yet) give no order by themselves. The two questions that do are asked:
what the others wait on, and what gets worse when it is late. An answer is a knowledge item of the intent it names, beginning with the question's words (``ASKED``), so ``esoi next`` can name
one intent with the reason a person gave, and never one it picked itself. With ``none`` to both, or a wish to begin elsewhere, the person names one: ``esoi next ID``."""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Tuple

from esoi.structure.intent_registry.who_writes import written_by
from esoi.terminal_text import quoted

ASKED = {"wait": "The others wait on it", "late": "It gets worse if late"}
QUESTIONS = {"wait": "which one do most of the others wait on, and why", "late": "which one gets worse if it is late, and how"}
NONE = ("none", "no", "nothing", "skip", "neither", "")


def candidates(config: Any, loaded: Any, found: List[Any], retired: Any) -> List[Any]:
    """The intents among which nothing says yet what comes first; fewer than two when there is nothing to ask."""
    from esoi.optimization.keep_metric_record.next_milestone import has_specifications

    def loose(intent: Any) -> bool:
        return bool(intent.intent_id) and intent.intent_id not in (*retired, "unplaced") and not (intent.row.get("implements") or "").strip() and not (intent.row.get("archived") or "").strip()
    parentless = [i for i in found if i.is_top and loose(i)]
    tops = {i.intent_id for i in parentless}
    several = parentless + [i for i in found if i.parent in tops and loose(i)]
    return parentless if any(has_specifications(loaded, i.intent_id) for i in several) else several   # once one has begun, what lies below it waits its turn


def answers(config: Any, several: List[Any]) -> Dict[str, Tuple[str, str]]:
    """``{question: (the intent it names, the reason)}``, the newest answer of each; both blank when the answer was that there is none."""
    from esoi.structure.intent_registry.tables import ids
    from esoi.understanding.solution_consideration import knowledge
    known, found = {i.intent_id for i in several}, {}
    for item in knowledge.rows(config):
        claim = " ".join((item.get("claim") or "").split())
        about = next((i for i in ids(item.get("solution_ids", "")) if i in known), "")
        for key, words in ASKED.items():
            if about and claim.lower().startswith(words.lower() + ":") and (item.get("status") or "active") == "active":
                said = claim.partition(":")[2].strip().rstrip(".")
                found[key] = ("", "") if said.lower() in NONE else (about, said)
    return found


def question(several: List[Any], given: Dict[str, Tuple[str, str]]) -> Optional[Dict[str, str]]:
    """The next of the two questions, with the command that answers it, or None when both are answered or the first already names one."""
    if given.get("wait", ("", ""))[0]:
        return None
    key = next((k for k in ASKED if k not in given), "")
    if not key:
        return None
    names = ", ".join(f"{i.intent_id} ({i.row.get('name') or 'unnamed'})" for i in several)
    return {"asks": key, "question": f"There are several, and nothing says which comes first: {names}. Of these, {QUESTIONS[key]}? Put its id in place of ID. If there is none, write any id and answer none. To begin with one anyway: `esoi next ID`.",
            "command": f'esoi knowledge add --intent ID --claim "{ASKED[key]}: YOUR ANSWER" --source {quoted(written_by())} --apply'}


def first(several: List[Any], given: Dict[str, Tuple[str, str]]) -> Tuple[Optional[Any], str]:
    """``(the intent that comes first, why in one line)`` by the answers: what the others wait on, else what gets worse if late; None when neither names one."""
    by_id = {i.intent_id: i for i in several}
    for key, why in (("wait", "the others wait on it"), ("late", "it gets worse if it is late")):
        ident, reason = given.get(key, ("", ""))
        if ident in by_id:
            others = [i.row.get("name") or i.intent_id for i in several if i.intent_id != ident]
            late, how = given.get("late", ("", ""))
            also = f" {by_id[late].row.get('name') or late} gets worse if late ({how}), so look at it next." if key == "wait" and late in by_id and late != ident else ""
            return by_id[ident], f"{by_id[ident].row.get('name') or ident} comes first, because {why}: {reason}. After it: {', '.join(others)}.{also}"
    return None, ""
