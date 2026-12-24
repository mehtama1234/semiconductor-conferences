"""Keep the committed reports as they are when the tests run.

Several tests run the report generators, and the generators write into reports/ and data/ in this checkout.
Some committed reports carry edits made by hand after they were generated. Without this file, a test run
would overwrite those edits.

At the start of the run, this file copies the folders below to a temporary folder. At the end of the run, it
puts back every file the run changed and removes every file the run created. The tests still see what the
generators wrote while they run.

To keep what the generators wrote, for example after changing a generator on purpose, run:
    KEEP_TEST_OUTPUT=1 python3 -m pytest tests
If a run is killed before it ends, `git status` shows what it changed and `git checkout -- <path>` restores it."""
from __future__ import annotations

import filecmp
import os
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WATCH = ["reports", "data", "analysis", "dac", "iccad", "isca"]
_snapshot: Path | None = None


def _files(base: Path):
    for name in WATCH:
        top = base / name
        if top.exists():
            yield from (p.relative_to(base) for p in top.rglob("*") if p.is_file())


def pytest_sessionstart(session):
    global _snapshot
    if os.environ.get("KEEP_TEST_OUTPUT"):
        return
    _snapshot = Path(tempfile.mkdtemp(prefix="reports-before-tests-"))
    for name in WATCH:
        if (ROOT / name).exists():
            shutil.copytree(ROOT / name, _snapshot / name, symlinks=True)


def pytest_sessionfinish(session, exitstatus):
    global _snapshot
    if _snapshot is None:
        return
    before = set(_files(_snapshot))
    after = set(_files(ROOT))
    restored = removed = 0
    for rel in after - before:
        (ROOT / rel).unlink()
        removed += 1
    for rel in before:
        src, dst = _snapshot / rel, ROOT / rel
        if not dst.exists() or not filecmp.cmp(src, dst, shallow=False):
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            restored += 1
    shutil.rmtree(_snapshot, ignore_errors=True)
    _snapshot = None
    if restored or removed:
        print(f"\nconftest: put back {restored} committed files the tests had rewritten; removed {removed} files the tests had created.")
