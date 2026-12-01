"""Throwaway copies of the tracked tree, for breaking a guard on purpose.

Nothing here ever writes to the tree it copies from: mbi-skills' own breaker rewrites the tree it
stands in and must refuse to run behind the live junction
(mbi-skills@66ea77cfa59747944c95fa20246b85b5117719fa:tools/break_guards.py:11-19); a copy has no such moment.
"""
from __future__ import annotations

import pathlib
import shutil
import subprocess

from oxygen import repo


def stage(copy: pathlib.Path) -> None:
    """Make git's index match the copy, so the guards that list tracked files see each change."""
    subprocess.run(["git", "add", "-A"], cwd=copy, capture_output=True, check=True)


def copy_tracked(root: pathlib.Path, destination: pathlib.Path) -> pathlib.Path:
    """Copy every tracked file of `root` into a new git repository at `destination`."""
    destination.mkdir(parents=True)
    for relative in repo.tracked_files(root):
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(pathlib.Path(root) / relative, target)
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=destination, capture_output=True, check=True)
    stage(destination)
    return destination
