"""The structure completeness walk. Every implementation is ONE function with this signature:

    walk(case: dict) -> dict | None

``case["scenario"]`` is something a person or AI wants to do through the Apply ESOI flow, and ``case["pass_requires"]`` says what a pass
needs: every step has a named handler, nothing is ambiguous, nothing contradicts. The function returns the trial result a blind agent
walked and submitted for that scenario (the schema is ``trial_problems`` in ``impls/blind_agent_walk.py``), or None when nobody has walked it.

What this measures: the share of the scenarios the owner defined as everything people can do that complete through the flow's own
specifications. It is tier 2 of Measure structure completeness. The agent that walks is given only ``esoi run structure_completeness
--impl blind_agent_walk --brief``; it never sees the answer of an earlier walk.
"""
