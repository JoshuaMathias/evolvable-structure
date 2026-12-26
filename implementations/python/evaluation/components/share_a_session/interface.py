"""The pages of a session. Every implementation is ONE function with this signature:

    pages(kind: str, args: dict) -> dict

``status``: ``args`` holds ``facts`` (as ``esoi.ui.share_a_session.session_page.facts`` gives them) and the ``page`` as it stands. ``answers``: ``args`` holds the ``page`` and the ``entries`` asked, renewed
``times`` times. ``typed``: ``args`` holds a ``page`` that its owner edited and the
``entries`` asked. The first two name ``find``, texts to look for. The answer holds ``sections`` (the titles in order), ``found`` (which of ``find`` the page holds, in the order they stand on it) and ``questions`` (how many); for ``typed``
``found`` holds what the owner typed as the answer to each entry, and ``questions`` under how many of them words stand elsewhere.
``changed``: ``args`` holds a ``page``, the page as the AI read it last (``old``) and ``find``; ``found`` holds which of these the AI is told, and ``questions`` how many lines were added or taken away.
``held``: ``args`` holds a ``page``; ``found`` is its status and the answer of each decision, ``questions`` how many questions it has.
``needs``: ``args`` holds a ``page`` and the day it is read (``today``), and the numbers that were answered ``before`` anybody kept count; ``found`` names each decision shown to the owner as ``group number``, the most important first, ``questions`` counts the earlier ones that aren't.
An implementation module in ``impls/`` exposes ``build(meter) -> pages``. No model is called.
"""
