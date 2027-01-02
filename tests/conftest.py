"""Shared setup for Oxygen's suite.

Every tool runs as `python -I`, which leaves the script's own folder off `sys.path`, so the
suite puts `tools/` there itself rather than relying on the current directory.
"""
from __future__ import annotations

import json
import pathlib
import re
import shutil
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


def workflow_job(name: str) -> str:
    """The lines of one job of CI's workflow, its comments left out."""
    text = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    found = re.search(rf"^  {name}:\n((?:    .*\n|\n)+)", text, re.MULTILINE)
    assert found is not None, f"ci.yml has no job {name}"
    return "\n".join(line for line in found[1].split("\n") if not line.lstrip().startswith("#"))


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


FIRST_RELEASE = ROOT / "tests" / "fixtures" / "declarations" / "valid" / "01-the-first-release.json"


@pytest.fixture
def oxygen_remote(tmp_path):
    """This Oxygen as a remote a product fetches from: a copy of its tracked files, committed and
    tagged v0.1.0 (annotated). The URI and the commit; nothing reaches the network."""
    from oxygen import repo, scratch

    remote = scratch.copy_tracked(repo.ROOT, tmp_path / "remote")
    for args in (("config", "uploadpack.allowFilter", "true"), ("config", "uploadpack.allowAnySHA1InWant", "true"),
                 (*History.IDENTITY, "commit", "-q", "-m", "release"),
                 (*History.IDENTITY, "tag", "-a", "v0.1.0", "-m", "v0.1.0")):
        subprocess.run(["git", *args], cwd=remote, capture_output=True, check=True)
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=remote, capture_output=True, text=True,
                            check=True).stdout.strip()
    return remote.as_uri(), commit


@pytest.fixture
def pin_product(tmp_path, oxygen_remote):
    """A product holding the first release's declaration, pinned at `oxygen_remote`'s commit, and the
    bootstrap from dist/."""
    from oxygen import repo

    product = tmp_path / "product"
    declaration = json.loads(FIRST_RELEASE.read_text(encoding="utf-8"))["declaration"]
    declaration["oxygen"]["commit"] = oxygen_remote[1]
    (product / "tools" / "oxygen").mkdir(parents=True)
    with open(product / "oxygen.json", "w", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(declaration, indent=2) + "\n")
    shutil.copyfile(repo.ROOT / "dist" / "tools" / "oxygen_pin.py", product / "tools" / "oxygen" / "oxygen_pin.py")
    return product
