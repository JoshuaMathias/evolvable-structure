"""CURRENT: the live assembler, ``esoi.runtime.assemble_by_name.assemble.Assembler``, over a throwaway package in a fresh scope (see
``assemble_fixture``). Zero model calls."""
import contextlib
import threading

from shared_fixtures.interface import assemble_fixture as world
from esoi.runtime.implementation_selection import declare
from esoi.runtime.assemble_by_name.interface import Assembler
from esoi.runtime.assemble_by_name.interface import AssemblyConfig


def configure(pkg, raw):
    environ = {key.replace("PKG", pkg.upper()): value for key, value in raw.get("selection_environ", {}).items()}
    return AssemblyConfig(solutions=tuple(raw.get("solutions", ())), names=raw.get("names", {}), selections=raw.get("selections", {}),
                          options=raw.get("options", {}), selection_environ=environ, consumer_environ=raw.get("consumer_environ", {}))


def kind_of(part):
    """The name of the implementation a part came from: its own name for a function, its class's name for an object."""
    return part.__name__ if hasattr(part, "__name__") else type(part).__name__


def reported(system, value):
    """What the assembled report says once the assembled store holds ``value``."""
    system[world.STORE].put("k", value)
    part = system[world.REPORT]
    return part.render() if hasattr(part, "render") else part()


def strategy(pkg, site, consumer, args):
    parts = Assembler(pkg, site / pkg, (f"{pkg}.solutions",))
    parts.prepare()
    if args.get("only_prepare"):
        return {}
    for solution_id, name, ref, replace in args.get("register", []):
        parts.register(solution_id, name, getattr(consumer, ref.split(":")[1]), replace)
    for solution_id, name, ref in args.get("behind", []):
        declare.register(solution_id, name, getattr(consumer, ref.split(":")[1]), scope=pkg, replace=True)
    provided = world.provided_instances(args, consumer)
    config = configure(pkg, args.get("config", {}))
    with contextlib.ExitStack() as stack:
        for solution_id, name in args.get("override", {}).items():
            stack.enter_context(declare.override(solution_id, name, scope=pkg))
        if args.get("threads"):
            return threaded(parts, config, provided, args["threads"])
        system = parts.assemble(config, provided)
    out = {"built": {sid: kind_of(system[sid]) for sid in system.solutions()}, "order": system.solutions()}
    if args.get("report"):
        out["said"] = reported(system, "one")
    if args.get("beside"):    # a second system with other choices, used in between the calls of the first
        other = parts.assemble(configure(pkg, args["beside"]), provided)
        out["said"] = [reported(system, "one"), reported(other, "two"), reported(system, "one")]
    return out


def threaded(parts, config, provided, count):
    barrier, results, errors = threading.Barrier(count), [], []

    def work():
        barrier.wait()
        try:
            system = parts.assemble(config, provided)
            results.append({sid: kind_of(system[sid]) for sid in system.solutions()})
        except Exception as error:
            errors.append(repr(error))
    threads = [threading.Thread(target=work) for _ in range(count)]
    [t.start() for t in threads]
    [t.join() for t in threads]
    agree = all(r == results[0] for r in results) and len(results) == count
    return {"built": results[0] if results else {}, "agree": agree, "errors": errors}


build = world.arm_builder(strategy)
