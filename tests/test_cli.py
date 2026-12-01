"""Every command a workflow runs, run as a process: it exits non-zero on its failure input.

"A script a workflow runs gets a test that runs it as a process and sees it exit non-zero"
(ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:CLAUDE.md:104). A command that prints an
error and exits 0 turns a red check green.
"""
from __future__ import annotations

import subprocess
import sys

import pytest

from conftest import entry
from oxygen import repo, scratch

pytestmark = pytest.mark.process

ROOT = repo.ROOT
CLI = str(ROOT / "tools" / "oxygen.py")
BREAK_GUARDS = str(ROOT / "tools" / "break_guards.py")


def run(*args: str, cwd=ROOT) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", *args], cwd=cwd, capture_output=True,
                          text=True, encoding="utf-8")


def test_check_passes_on_a_clean_copy_and_fails_on_a_broken_one(tmp_path):
    clean = scratch.copy_tracked(ROOT, tmp_path / "clean")
    ok = run("tools/oxygen.py", "check", "--quick", cwd=clean)
    assert ok.returncode == 0, ok.stdout + ok.stderr

    broken = scratch.copy_tracked(ROOT, tmp_path / "broken")
    readme = broken / "README.md"
    readme.write_bytes(b"\xef\xbb\xbf" + readme.read_bytes())
    scratch.stage(broken)
    bad = run("tools/oxygen.py", "check", "--quick", cwd=broken)
    assert bad.returncode != 0, bad.stdout + bad.stderr


def test_release_dry_run_says_nothing_to_tag_at_0_0_0(history):
    history.commit("skeleton", {"ledger/version.json": {"version": "0.0.0"},
                                "ledger/entries/skeleton.json": entry("minor", "0.0.0", "Skeleton")})
    result = run(CLI, "--root", str(history.path), "release", "--dry-run")
    assert result.returncode == 0, result.stdout + result.stderr
    assert "nothing to tag" in result.stdout


def test_release_dry_run_exits_non_zero_on_an_entry_without_its_bump(history):
    history.commit("release", {"ledger/version.json": {"version": "0.1.0"},
                               "ledger/entries/packs.json": entry("minor", "0.1.0", "Packs", to="0.1.0")})
    history.tag("v0.1.0")
    history.commit("late", {"ledger/entries/late.json": entry("patch", "0.1.0", "Late")})
    result = run(CLI, "--root", str(history.path), "release", "--dry-run")
    assert result.returncode != 0, result.stdout + result.stderr
    assert "late" in result.stdout + result.stderr


def test_release_writes_its_plan_for_the_workflow(history, tmp_path):
    history.commit("release", {"ledger/version.json": {"version": "0.1.0"},
                               "ledger/entries/packs.json": entry("minor", "0.1.0", "Packs", to="0.1.0")})
    output, notes = tmp_path / "github_output", tmp_path / "notes.md"
    result = run(CLI, "--root", str(history.path), "release", "--dry-run",
                 "--github-output", str(output), "--notes", str(notes))
    assert result.returncode == 0, result.stdout + result.stderr
    written = output.read_text(encoding="utf-8")
    assert "action=tag" in written and "tag=v0.1.0" in written
    assert "Packs" in notes.read_text(encoding="utf-8")


def test_intent_verify_exits_non_zero_without_an_entry(history):
    history.commit("main", {"ledger/version.json": {"version": "0.1.0"},
                            "ledger/entries/base.json": entry("minor", "0.1.0", "Base")})
    history.git("checkout", "-q", "-b", "feature")
    history.commit("feature", {"README.md": "changed\n"})
    result = run(CLI, "--root", str(history.path), "intent", "--verify", "--base", "main")
    assert result.returncode != 0, result.stdout + result.stderr
    assert "no ledger entry" in result.stdout + result.stderr


def test_intent_exits_non_zero_on_0_1_0_from_a_released_version(history):
    history.commit("main", {"ledger/version.json": {"version": "0.1.0"},
                            "ledger/entries/base.json": entry("minor", "0.1.0", "Base")})
    history.git("checkout", "-q", "-b", "feature")
    result = run(CLI, "--root", str(history.path), "intent", "--kind", "minor", "--summary",
                 "Again", "--to", "0.1.0", "--base", "main", "--slug", "again")
    assert result.returncode != 0, result.stdout + result.stderr


def test_break_guards_exits_non_zero_when_a_guard_is_blind():
    result = run(BREAK_GUARDS, "--blind-probe")
    assert result.returncode != 0, result.stdout + result.stderr
    assert "THE GUARD IS BLIND" in result.stdout
