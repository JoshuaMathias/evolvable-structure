"""What somebody says is kept as they said it, and nothing is guessed that nobody said."""
from __future__ import annotations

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
