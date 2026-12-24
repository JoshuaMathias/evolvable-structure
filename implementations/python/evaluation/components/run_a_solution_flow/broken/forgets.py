"""VALIDITY: a runner that keeps nothing between runs, so every resumption does all the work again; the cases must fail it."""
import shutil

from shared_fixtures.interface import flow_fixture


class Forgetful(flow_fixture.Project):
    def python(self, asked):
        shutil.rmtree(self.root / "cache", ignore_errors=True)
        return super().python(asked)


def run(kind, args):
    import tempfile
    from pathlib import Path
    with tempfile.TemporaryDirectory() as folder:
        return Forgetful(Path(folder).resolve(), flow_fixture.written_as_function, args["flow"], args.get("goals") or ["write", "rest"]).act(args["acts"])


def build(meter):
    return run
