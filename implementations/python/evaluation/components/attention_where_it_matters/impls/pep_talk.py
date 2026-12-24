"""VALIDITY: one encouraging text that fits anyone. The metric must place it near zero. Zero model calls."""
from attention_where_it_matters.interface import reader

ALTERNATIVE = True


def build(meter):
    return reader("generic")
