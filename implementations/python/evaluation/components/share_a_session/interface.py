"""The pages of a session. Every implementation is ONE function with this signature:

    pages(kind: str, args: dict) -> dict

``status``: ``args`` holds ``facts`` (as ``esoi.ui.share_a_session.session_page.facts`` gives them) and the ``page`` as it stands. ``answers``: ``args`` holds the ``page`` and the ``entries`` asked, renewed
``times`` times. Both name ``find``, texts to look for. The answer holds ``sections`` (the titles in order), ``found`` (which of ``find`` the page holds, in the order they stand on it) and ``questions`` (how many).
An implementation module in ``impls/`` exposes ``build(meter) -> pages``. No model is called.
"""
