"""How likely a change to a structure is to enable progress over time. Every implementation is ONE function with this signature:

    judge(kind: str, args: dict) -> dict

``args`` is a brief (``change``, ``places``, ``solution``, ``next_priority``, ``exists``). The answer holds ``passes`` (bool), ``Belongs`` and ``Builds`` (levels, or ``None`` where the arm asks no such
question). The cases are mistakes that were made, with the change that mended each where there is one, sound changes, and cases written so that only one of the two questions finds the fault (``description`` says which:
``real``, ``planned-fix``, ``planned-mistake`` or ``written``). ``heldout`` marks the cases the wording of the scale was not adjusted on. An implementation module in ``impls/`` exposes ``build(meter) -> judge``. Every arm
calls a model.
"""
