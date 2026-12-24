"""Which tags apply. Every implementation is ONE function with this signature:

    find(kind: str, args: dict) -> dict

``kind`` is ``find``. ``args`` holds ``specifications`` (the solution's row, then those of what it specializes), ``files`` (path to text) and ``table`` (each tag with when it applies).
It returns ``found``: each tag with what shows it. No model is called. An implementation module in ``impls/`` exposes ``build(meter)``, which returns that function."""
