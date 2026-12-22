"""Reuse unchanged outputs: many writers at once lose nothing, and a changed version is never answered from what was kept."""
import threading

from esoi.runtime.reuse_outputs import reuse


def test_writers_at_the_same_time_keep_every_output(tmp_path):
    def write(n):
        for i in range(20):
            reuse.record("s", [n, i], {}, "v", i, directory=str(tmp_path))
    writers = [threading.Thread(target=write, args=(n,)) for n in range(8)]
    [t.start() for t in writers]
    [t.join() for t in writers]
    assert len(reuse.read_store(reuse.store_path(str(tmp_path)))) == 160


def test_a_new_version_replaces_the_output_and_the_old_one_is_not_returned(tmp_path):
    reuse.record("s", 1, {}, "v1", "old", directory=str(tmp_path))
    assert reuse.lookup("s", 1, {}, "v1", directory=str(tmp_path))["outputs"] == "old"
    assert not reuse.lookup("s", 1, {}, "v2", directory=str(tmp_path))["reused"]
    reuse.record("s", 1, {}, "v2", "new", directory=str(tmp_path))
    assert reuse.lookup("s", 1, {}, "v2", directory=str(tmp_path))["outputs"] == "new" and not reuse.lookup("s", 1, {}, "v1", directory=str(tmp_path))["reused"]
