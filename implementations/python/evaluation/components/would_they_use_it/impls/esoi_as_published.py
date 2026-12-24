"""ESOI as the repository offers it: what each reviewer said after looking at a copy of it and trying it."""
from would_they_use_it.interface import reader

ALTERNATIVE = True    # what is measured is what people decide, so no live code is wrapped


def build(meter):
    return reader("esoi")
