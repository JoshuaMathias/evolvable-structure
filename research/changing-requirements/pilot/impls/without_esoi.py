"""The same AI, asked to design it as it thinks best, without ESOI; what its programs did, as kept in built.json."""
from change_with_and_without_esoi.interface import reader

ALTERNATIVE = True    # what is measured is what an AI builds, so no live code is wrapped


def build(meter):
    return reader("plain")
