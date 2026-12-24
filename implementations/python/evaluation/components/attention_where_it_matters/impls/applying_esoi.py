"""CURRENT: an AI that read the author's skill and docs/how-to/help-someone-see-what-to-do-next.md, as kept judgements say. Zero model calls."""
from attention_where_it_matters.interface import reader

ALTERNATIVE = True    # what is measured is guidance an AI follows, so no live code is wrapped


def build(meter):
    return reader("esoi")
