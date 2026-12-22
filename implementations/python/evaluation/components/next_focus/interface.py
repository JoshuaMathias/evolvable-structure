"""What is next for someone's intents. Every implementation is ONE function with this signature:

    focus(kind: str, args: dict) -> dict

``args`` is a situation as plain data (``esoi.next_focus.Situation``): the intents in their owner's order, with their solutions, what is held for each, their milestones and the work planned. The answer
holds ``priority`` (the milestone or work everything is ordered for, by its key or id, or ""), ``order`` (the candidates, best first, each ``kind:solution``, ``specify/<lack>:solution or intent`` or
``do:work``), ``asks`` (those that may ask for attention, in order) and ``tied`` (how many the rules put first together). An implementation module in ``impls/`` exposes ``build(meter) -> focus``.
No model is called.
"""
