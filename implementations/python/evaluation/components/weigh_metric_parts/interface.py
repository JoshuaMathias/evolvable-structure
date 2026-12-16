"""The weighing function. Every implementation is the solution's own ``weigh``, called as

    weigh(parts: list[str], evidence: dict) -> {"weights": {part: share}, "source": str, ...}

A metric folds its parts (accuracy, cost, time, or any named parts) into one score, and the weights say what each part is worth against the others. The cases are
labelled by the owner of an imagined solution: the order in which the owner values the parts. Each case carries every kind of evidence at once (the owner's pairwise
comparisons, the ideals each part serves, recorded results against an outcome), consistent with that order, and an implementation passes it when the weights it
returns sum to 1, say how they were decided, and order every pair of parts as the owner did. A case of kind ``refuse`` carries evidence that decides nothing
(contradictory comparisons, no ideal served, too few rows, or none at all), and an implementation passes it only by refusing with ``ValueError``: no weights are invented.

Kinds and the dict an implementation returns:
  weigh     args {parts, evidence}, owner_pairs [[more, less], ...] -> {"weights": {...}, "source": "..."}
  refuse    args {parts, evidence} -> raises ValueError
Deterministic and offline; no model is called.
"""
