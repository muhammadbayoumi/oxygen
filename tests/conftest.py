"""Shared setup for Oxygen's suite.

Every tool runs as `python -I`, which leaves the script's own folder off `sys.path`, so the
suite puts `tools/` there itself rather than relying on the current directory.
"""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TOOLS = ROOT / "tools"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))


def pytest_configure(config):
    # `process` tests start the CLI (and sometimes the suite itself) in a scratch copy.
    # `tools/break_guards.py` and `oxygen.py check --quick` leave them out, because a guard
    # broken on purpose is caught by the file guards, and the scratch copies would recurse.
    config.addinivalue_line(
        "markers", "process: runs a command as a process in a scratch copy (slow)")


class History:
    """A throwaway git repository for tests that need commits, branches and tags.

    Its commits carry a test identity given on each command line, never written to any git
    configuration: nothing here may change the identity a real commit is made with.
    """

    IDENTITY = ("-c", "user.name=oxygen-tests", "-c", "user.email=tests@oxygen.invalid")

    def __init__(self, path: pathlib.Path):
        self.path = path
        path.mkdir(parents=True, exist_ok=True)
        self.git("init", "-q", "-b", "main")

    def git(self, *args: str, check: bool = True) -> subprocess.CompletedProcess:
        return subprocess.run(["git", *self.IDENTITY, *args], cwd=self.path,
                              capture_output=True, text=True, check=check)

    def write(self, files: dict) -> None:
        for relative, content in files.items():
            target = self.path / relative
            if content is None:
                target.unlink()
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            text = content if isinstance(content, str) else json.dumps(content, indent=2) + "\n"
            target.write_text(text, encoding="utf-8", newline="\n")

    def commit(self, message: str, files: dict | None = None) -> str:
        if files:
            self.write(files)
        self.git("add", "-A")
        self.git("commit", "-q", "--allow-empty", "-m", message)
        return self.git("rev-parse", "HEAD").stdout.strip()

    def tag(self, name: str) -> None:
        self.git("tag", "-a", name, "-m", name)


@pytest.fixture
def history(tmp_path):
    return History(tmp_path / "history")


def entry(kind: str, version: str, summary: str, date: str = "2026-12-01", to: str | None = None,
          section: str = "Changed") -> dict:
    """A ledger entry as `oxygen.py intent` writes one."""
    made = {"kind": kind, "version": version, "date": date, "summary": summary,
            "changes": {section: [summary]}}
    if to:
        made["to"] = to
    return made
