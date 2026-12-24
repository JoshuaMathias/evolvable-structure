"""ALTERNATIVE: the same AI with the same request and limits and no guidance, as kept judgements say. Zero model calls."""
from attention_where_it_matters.interface import reader

ALTERNATIVE = True


def build(meter):
    return reader("plain")
