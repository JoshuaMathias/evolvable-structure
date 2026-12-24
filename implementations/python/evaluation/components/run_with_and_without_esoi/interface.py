"""The same program run as plain functions and as solutions. Every implementation is ONE function with this signature:

    compare(kind: str, args: dict) -> dict

``kind`` is ``program``. ``args`` holds ``calls`` (how many calls the program makes), ``work`` (the microseconds of work each called function does itself) and ``how``: ``called`` (a solution
called where it is needed) or ``assembled`` (the calls are made inside a system the assembler built).

It returns ``same_answer``, ``added_microseconds`` (what ESOI adds to one call), ``times_as_long`` (the whole program with ESOI over the program without) and ``start_milliseconds`` (what
importing ESOI adds to the start). Each time is the smallest of several repetitions, which is the one least disturbed by whatever else the computer does.

ESOI is worth its cost only where the cost is small beside the work, so the ceilings are generous for one call and strict for a program that does real work. No model is called.
An implementation module in ``impls/`` exposes ``build(meter)``, which returns that function.
"""
