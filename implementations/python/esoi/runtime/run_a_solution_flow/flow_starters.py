"""The flows ``esoi flow new INTENT`` writes: each is a function to read, run and change."""
from __future__ import annotations

HEAD = '"""The flow of {name}. `esoi run-flow {intent}` shows its steps, `--diagram` draws them and `--apply` runs them."""\nfrom esoi.runtime.run_a_solution_flow.flow_function import {uses}\n\n\n'

SMALL = '''@flow("{intent}")
def {function}(items=("first", "second")):
    kept = [item for item in items if ask_person("Keep this one?", show=item, choices=("yes", "no")) == "yes"]
    return ask_model("Say in one sentence what the kept items have in common.", kept)
'''

LOOP = '''@flow("{intent}", budget={{"calls": 10}})
def {function}(draft="", rounds=()):
    for attempt in at_most({max}):    # at the limit the owner is asked: go on, or accept where it stands
        draft = ask_model("Improve this draft with the remarks made so far.", {{"draft": draft, "remarks": rounds}})
        remark = ask_person("What is still missing? Answer `nothing` when it is good.", show=draft)
        if remark == "nothing":
            break
        rounds = (*rounds, remark)
    return draft
'''

CONVERGE = '''@flow("{intent}")
def {function}(suggestions=(), problems=(), source_material="", solution_coherence="", intent=""):
    """From many suggestions to the set of specifications to keep. What a model judges, a person is asked when no model is set."""
    traced = ask_model("For each suggestion, name the problem of the intent that it answers (by id). A suggestion that answers no problem is marked none and is cut.",
                       {{"suggestions": suggestions, "problems": problems}})
    grouped = ask_model("Group the suggestions that remain by purpose: one group for each thing they are for.", traced)
    best = ask_model("Definition-of-best test for each group: say what 'best' means for each member. The same best means the members are merged into one; a different best means they "
                     "stay separate.", grouped)
    survivors = ask_model("Extend-before-adding test for each survivor, three parts: (1) it has a distinct purpose from every existing specification, (2) there are competing alternatives "
                          "for how to carry it out, (3) it lasts beyond the present situation. A survivor that fails a part extends an existing specification instead of being added.", best)
    coherence = ask_model("Lay the survivors against the intent's solution-coherence paragraph. A gap is a missing link between what the paragraph says and a survivor; a surplus is a "
                          "survivor the paragraph does not reach.", {{"survivors": survivors, "solution_coherence": solution_coherence}})
    own_list = ask_model("Name every kind of use this intent has, and every kind of perspective that would judge specifications of it differently, those new to it among them. One list of short names.",
                         {{"intent": intent}})
    heard = ask_model("List the kinds of use this intent has and the kinds of perspective that would judge the survivors differently, then hear at least one perspective of each kind. Would this "
                      "perspective argue that there is a better option than all the existing alternatives, justified by data or evidence that has not been proven wrong? Answer with uses, perspectives "
                      "and heard: for each perspective who, kind, uses, found and argues (option, evidence, answered). own_list was made by someone who hasn't "
                      "seen your lists: give it back unshortened as second_look, by your names where they mean the same.", {{"survivors": survivors, "intent": intent, "own_list": own_list}})
    coverage = call("measure-perspective-coverage", heard)
    settled = ask_model("Settle every tie between a suggestion and the person's own words in the source material in favour of the person's own words, over AI suggestions.",
                        {{"survivors": survivors, "source_material": source_material, "coverage": coverage}})
    decided = ask_person("Keep, cut, merge or reword each survivor? The set is the owner's to decide.", show={{"set": settled, "gaps_and_surplus": coherence}},
                         choices={{"kept": "the set is right as shown", "revise": "change it, then run again"}})
    return {{"set": settled, "decided": decided}}
'''

STARTERS = {"": (SMALL, "ask_model, ask_person, flow"), "loop": (LOOP, "ask_model, ask_person, at_most, flow"), "converge": (CONVERGE, "ask_model, ask_person, call, flow")}


def starter(template: str, intent_id: str, name: str, most: int = 2) -> str:
    """The text of a new ``flow.py`` for an intent."""
    body, uses = STARTERS[template]
    function = "".join(c if c.isalnum() else "_" for c in intent_id.lower())
    function = f"flow_{function}" if function[:1].isdigit() else f"{function}_flow"
    return HEAD.format(name=name or intent_id, intent=intent_id, uses=uses) + body.format(intent=intent_id, function=function, max=most)
