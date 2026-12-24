"""CURRENT: the live assembler, ``esoi.runtime.assemble_by_name.assemble.Assembler``, with solutions written as functions that call each other's interfaces: the same cases, on a package whose index and report are functions.
The needs are read from the calls in their code. Zero model calls."""
from assemble_by_name.impls.live_assembler import strategy
from shared_fixtures.interface import assemble_fixture as world

build = world.arm_builder(strategy, functions=True)
