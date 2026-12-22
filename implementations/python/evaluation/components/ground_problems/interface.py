"""How a set of problems stands against the signals gathered for it. Every implementation is ONE function with this signature:

    ground(kind: str, args: dict) -> dict

``args`` holds ``problems`` (rows with ``problem_id``, ``description`` and ``context``), ``gathered`` (rows with ``when``, ``source``, ``text`` and ``problem_ids`` or
``set_aside``), ``today`` and optionally ``background``. The answer holds ``order`` (problem ids in the order the signals support), ``states`` (each problem's
standing by id), ``occasions`` (by id), ``asked`` (the ids of problems with an open question about their items), ``unexplained`` (texts no problem explains) and
``score``. An implementation module in ``impls/`` exposes ``build(meter) -> ground``. No model is called.
"""
