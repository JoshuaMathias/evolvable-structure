"""What somebody says is kept as they said it, and nothing is guessed that nobody said."""
from __future__ import annotations

import json
import re

import pytest
import stories
from test_stories import FIRST, SECOND, begun, page


# ---- which way is better -------------------------------------------------------------------------------------------------------------------------------------------------------------------

@pytest.mark.parametrize("how", ["the form", "attest", "answer"])
@pytest.mark.parametrize("measured", [True, False])
def test_a_share_ranks_nothing_before_somebody_says_which_way_is_better(tmp_path, how, measured):
    project = begun(tmp_path, stories.FORM, (FIRST, SECOND), kind=stories.UNSURE if measured else stories.WORKED)
    project.tell = project.run      # a form that is asked back is no fault here
    for way, said in ((FIRST, "8/10"), (SECOND, "1/10")):
        asked = {"the form": lambda: project.answer(said, answers=[{"for": project.line, "origin": "stated", "about": "outcome", "field": way, "answer": said, "words": said}]),
                 "attest": lambda: project.run(["attest", project.ident, way, "--result", said]),
                 "answer": lambda: project.run(["answer", "weekdays", "--went", f"{project.line}:{'-'.join(way.lower().split())}={said}", "--apply"])}[how]()
        assert re.search("more or less of it better|which way is better|\"better\"", asked), asked
    shown = page(project) + project.run("leaderboard") + project.run("next --once")
    assert not re.search("counts as better|results propose|Didn't work before", shown), shown


# ---- intents that don't belong together --------------------------------------------------------------------------------------------------------------------------------------------

def test_intents_that_have_nothing_to_do_with_each_other_stand_side_by_side(tmp_path):
    project = begun(tmp_path, stories.FORM, (FIRST,))
    for name in ("Sleep better", "See my daughter more"):
        (project.root / "other.json").write_text(json.dumps({"said": name, "answers": [{"about": "intent", "field": field, "answer": name, "origin": "stated", "words": name} for field in ("name", "vision_statement")]}), encoding="utf-8")
        project.tell("answer --new --from other.json --apply", ai=True)
    its = (project.root / "esoi" / "sleep-better" / "README.md").read_text(encoding="utf-8")
    for one, others in ((page(project), ("Sleep better", "See my daughter more")), (its, ("Weekdays", "See my daughter more"))):
        beside = stories.part(one, "## Beside it", "\n## ")
        assert all(f"[{name}]" in beside for name in others) and "sub-intent" not in one and "What this consists of" not in one and "arises as" not in one
    assert "carry it out" not in project.run("next sleep-better --once") and "Weekdays" not in stories.part(its, "## Already decided", "\n## ")


def test_whether_one_intent_helps_another_has_a_no_that_stays(tmp_path):
    project = begun(tmp_path, stories.COMMANDS, (FIRST,))
    project.run('intent add "Sleep better" --vision "I sleep" --by person --apply')
    for kind, text in (("problem", "I lie awake"), ("solution", "Read a book")):
        project.run(["specs", "add", "sleep-better", kind, text, "--apply"])
    asked = project.run("next sleep-better --all")
    assert "No, Sleep better stands on its own" in asked
    project.run("place sleep-better --solution none --apply")
    assert project.code == 0 and "carry it out" not in project.run("next sleep-better --all") and "## Beside it" in page(project) and "One level below" not in page(project)
