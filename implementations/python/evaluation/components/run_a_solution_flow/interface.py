"""The flow-running function. Every implementation is ONE function with this signature:

    run(kind: str, args: dict) -> dict

``kind`` is ``flow``. ``args`` holds ``flow`` (the name of a flow of ``flow_fixture.FLOWS``, which each implementation holds in its own way of writing it) and ``acts``, done in order in one
throwaway project: ``run`` (with ``budget`` when given), ``answer`` (a person's answer to the question the last run stopped at), ``edit`` (the flow is replaced by another one), ``goals`` (the
flow starts from other inputs), ``replace`` (the code of a solution, or of one it calls, is replaced) and ``show`` (the steps as shown without running).

It returns ``outcomes`` (one for each run), ``worked`` (which solutions really ran, in order, over all runs), ``question`` (what the last run asked and showed), ``result``, ``shown`` (the
solutions shown before running) and ``unshown`` (the solutions that ran and were not shown).

The cases are what a flow meets: it is done, waits for a person, reaches a loop's limit, runs out of budget, meets a failed call, and is changed while it is under way. No model is called.
An implementation module in ``impls/`` exposes ``build(meter)``, which returns that function.
"""
