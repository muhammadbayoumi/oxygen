"""The broken cases, in parts: CI breaks every guard on both systems, and each case in one part.

On Windows all the cases together took 3 h 42 min, and on Ubuntu 4 min, for the same commit
(oxygen#101). So CI gives each Windows machine one part of them. These tests hold what that can
lose: a case that is in no part, a part that no machine runs, and a part number that means nothing.
"""
from __future__ import annotations

import argparse
import re

import break_guards
import pytest

from conftest import workflow_job

COMMAND = "python -I tools/break_guards.py"
PART = "--part ${{ matrix.part }}/${{ strategy.job-total }}"


def _commands(job: str) -> list[str]:
    return [line for line in re.findall(r"^        run: (.+)$", job, re.MULTILINE) if "break_guards" in line]


def _may_be_skipped(job: str) -> list[str]:
    """What lets a job or a step be green without having run, or after it failed."""
    return re.findall(r"^\s*(?:- )?(if|continue-on-error|exclude|include):", job, re.MULTILINE)


@pytest.mark.parametrize("total", [1, 2, 3, 8, len(break_guards.CASES), len(break_guards.CASES) + 1])
def test_the_parts_hold_every_case_once(total):
    parts = [break_guards.in_part(break_guards.CASES, (number, total)) for number in range(1, total + 1)]
    names = [case[0] for part in parts for case in part]
    assert sorted(names) == sorted(case[0] for case in break_guards.CASES)
    sizes = {len(part) for part in parts}
    assert max(sizes) - min(sizes) <= 1, f"the parts are not even: {sizes}"


def test_a_part_is_read_as_its_number_and_the_total():
    assert break_guards.part("3/8") == (3, 8)


@pytest.mark.parametrize("text", ["0/8", "9/8", "-1/8", "1/0", "0/0", "1", "1/", "/8", "1/8/8", "a/8", "1.5/8",
                                  "1 / 8", "", "\u0661/8"])
def test_a_part_that_does_not_exist_is_refused(text):
    with pytest.raises(argparse.ArgumentTypeError):
        break_guards.part(text)


def test_ci_breaks_every_guard_on_ubuntu():
    job = workflow_job("broken-on-ubuntu")
    assert re.search(r"^    runs-on: ubuntu-", job, re.MULTILINE)
    assert _commands(job) == [COMMAND]
    assert "strategy:" not in job
    assert _may_be_skipped(job) == []


def test_ci_breaks_every_guard_on_windows():
    job = workflow_job("broken-on-windows")
    assert re.search(r"^    runs-on: windows-", job, re.MULTILINE)
    # The total is the number of machines GitHub starts, so the two cannot differ.
    assert _commands(job) == [f"{COMMAND} {PART}"]
    assert _may_be_skipped(job) == []
    matrix = re.search(r"^      matrix:\n((?:        .*\n)+)", job, re.MULTILINE)
    assert matrix is not None, "broken-on-windows has no matrix"
    keys = re.fullmatch(r"        part: \[([0-9, ]+)\]\n", matrix[1])
    assert keys is not None, f"the matrix holds more than the parts: {matrix[1]!r}"
    parts = [int(number) for number in keys[1].split(",")]
    assert parts == list(range(1, len(parts) + 1)), f"the parts are {parts}"


def test_a_run_breaks_its_own_part_only(monkeypatch, capsys):
    ran = []

    def run_case(folder, number, case):
        ran.append(case[0])
        return case[0], case[2], 1, [case[2]]

    monkeypatch.setattr(break_guards, "run_case", run_case)
    monkeypatch.setattr(break_guards, "run_guards", lambda copy: (0, []))
    monkeypatch.setattr(break_guards.scratch, "copy_tracked", lambda root, target: target)
    assert break_guards.main(["--part", "2/8", "--jobs", "1"]) == 0
    assert ran == [case[0] for case in break_guards.in_part(break_guards.CASES, (2, 8))]
    assert f"part 2 of 8: {len(ran)} of {len(break_guards.CASES)} cases" in capsys.readouterr().out
