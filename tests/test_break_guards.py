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

# Each job whole. A line added to one of them, such as an `if:`, a second list in the matrix or a
# limit on the machines beside each other, can leave it green with cases that never ran.
STEPS = """\
    defaults:
      run:
        shell: bash
    steps:
      - uses: actions/checkout@v4
        with:
          persist-credentials: false
      - uses: actions/setup-python@v5
        with:
          python-version-file: .python-version
      - name: The test dependencies, pinned
        run: python -m pip install --disable-pip-version-check pytest==9.1.1 jsonschema==4.26.0
"""
ON_UBUNTU = f"""\
    runs-on: ubuntu-24.04
{STEPS}\
      - name: Every guard broken on purpose
        run: python -I tools/break_guards.py"""
# The total is the number of machines GitHub starts, so the two cannot differ.
ON_WINDOWS = f"""\
    strategy:
      fail-fast: false
      matrix:
        part: [PARTS]
    runs-on: windows-2022
{STEPS}\
      - name: One part of the guards broken on purpose
        run: python -I tools/break_guards.py --part ${{{{ matrix.part }}}}/${{{{ strategy.job-total }}}}"""


def _lines(job: str) -> str:
    return "\n".join(line for line in job.split("\n") if line.strip())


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
    assert _lines(workflow_job("broken-on-ubuntu")) == ON_UBUNTU


def test_ci_breaks_every_guard_on_windows():
    job = _lines(workflow_job("broken-on-windows"))
    listed = re.search(r"^        part: \[([0-9, ]+)\]$", job, re.MULTILINE)
    assert listed is not None, "broken-on-windows lists no parts"
    parts = [int(number) for number in listed[1].split(",")]
    assert parts == list(range(1, len(parts) + 1)), f"the parts are {parts}"
    assert job == ON_WINDOWS.replace("PARTS", listed[1])


@pytest.mark.parametrize(("argv", "chosen"), [([], (1, 1)), (["--part", "2/8"], (2, 8))])
def test_a_run_breaks_the_cases_it_is_asked_for(monkeypatch, capsys, argv, chosen):
    ran = []

    def run_case(folder, number, case):
        ran.append(case[0])
        return case[0], case[2], 1, [case[2]]

    monkeypatch.setattr(break_guards, "run_case", run_case)
    monkeypatch.setattr(break_guards, "run_guards", lambda copy: (0, []))
    monkeypatch.setattr(break_guards.scratch, "copy_tracked", lambda root, target: target)
    assert break_guards.main([*argv, "--jobs", "1"]) == 0
    assert ran == [case[0] for case in break_guards.in_part(break_guards.CASES, chosen)]
    said = f"part {chosen[0]} of {chosen[1]}: {len(ran)} of {len(break_guards.CASES)} cases"
    assert (said in capsys.readouterr().out) == (argv != [])
