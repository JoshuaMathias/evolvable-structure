"""What tags call for. Every implementation is ONE function with this signature:

    apply(kind: str, args: dict) -> dict

``kind`` is ``apply``. ``args`` holds ``found`` (tag names), ``table`` (each tag with its settings and measures) and ``standards`` (each rule with its tags).
It returns ``rules`` (each rule with the tag that brought it), ``settings`` and ``measures``. An implementation module in ``impls/`` exposes ``build(meter)``, which returns that function."""
