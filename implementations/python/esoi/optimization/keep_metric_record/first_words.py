"""What somebody says first, when it asks for something else than a name: they don't know yet what they want, or it is more than anybody can do.

``unnamed_act`` gives the act for such words, or None, and then the words are taken as what to work on (``next_milestone.prompt_act``). Only plain signs count, a few of each kind: words that say neither go on as before, so
a sign that is missing here costs one question and nothing else."""
from __future__ import annotations

import re
from typing import Any, Dict, Optional

NOT_KNOWN_YET = re.compile(r"\b(?:do not|don'?t|dont|not sure|no idea|unsure)\b(?: \w+){0,3}? what (?:(?:i|we)(?:'d)?(?: \w+){0,2} (?:want|wish|like)\b|to do (?:next|with my life)\b)")   # "I don't know what I want", and what follows it
MANY = r"(?:[5-9]|\d{2,}|six|seven|eight|nine|ten|eleven|twelve|dozens of|hundreds of|so many|too many|all these)"
TOO_MUCH = re.compile(rf"\btoo (?:much|many (?:things|tasks|projects|ideas|requests))\b|\b(?:what|which)(?: \w+){{0,3}} (?:comes?|goes|to do|do i do|to start|to begin(?: with)?) (?:first|with)\b|\bwhere to (?:start|begin)\b"
                      rf"|\b{MANY}\b.*\b(?:which|what|where)\b.*\b(?:first|stop|drop|cut|start|begin|matters?|choose|pick)\b|\bprioriti[sz]\w*\b")
PAGE = "https://github.com/JoshuaMathias/evolvable-structure/blob/main/docs/how-to/choose-what-comes-first.md"


def unnamed_act(said: str, base: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """The act for words that are nothing to name yet: what to notice and whom to ask (``notice-first``), or how to find what comes first (``too-much``)."""
    words = said.lower().replace("’", "'")
    if NOT_KNOWN_YET.search(words):
        route, command = "notice-first", 'esoi next --prompt "WHAT YOU NOTICED"'
        question = ("That is fine, and nothing needs a name yet. For two weeks, write down each evening what you looked forward to and what you put off. Ask two people whose days draw you what an ordinary day is like, "
                    "and what they gave up for it. Then try the smallest piece of it for a day. When a sentence about what you want comes by itself, come back with it.")
    elif TOO_MUCH.search(words):
        route, command = "too-much", 'esoi next --prompt "THE ONE THAT COMES FIRST"'
        question = ("That is a lot at once, so choose what comes first before you name anything. Say in one sentence what it is all for, write everything down one line each, cross out what does little for it, and begin with "
                    f"what could be lost for good, then the one that most of the others wait on. The page Choose what comes first goes through it, with examples: {PAGE}")
    else:
        return None
    return {"kind": "entry-routed", "route": route, **base, "question": question, "command": command, "holder": {"type": "", "name": ""}, "text": f"{question} `{command}`"}
