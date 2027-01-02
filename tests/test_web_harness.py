"""The browser runner: `tests/web/` opens a hidden Edge and presses real keys on a web file
(oxygen#132, oxygen#134).

These tests read the project and the workflow only; `dotnet test` runs in CI's `csharp` job, never
here.
"""
from __future__ import annotations

import re
import xml.etree.ElementTree as ElementTree

from conftest import workflow_job
from oxygen import repo

PROJECT = repo.ROOT / "tests" / "web" / "Oxygen.Web.Tests.csproj"
COMMAND = "dotnet test tests/web/Oxygen.Web.Tests.csproj -c Release"


def test_ci_runs_the_browser_tests_on_windows():
    job = workflow_job("csharp")
    assert re.search(r"^    runs-on: windows-", job, re.MULTILINE)
    commands = re.findall(r"^        run: (.+)$", job, re.MULTILINE)
    assert commands.count(COMMAND) == 1, f"the csharp job runs {commands}, not `{COMMAND}`"
    # A step or a job that is skipped, or may fail, is green all the same.
    assert re.findall(r"^\s*(?:- )?(if|continue-on-error):", job, re.MULTILINE) == []


def test_the_browser_tests_are_the_ones_dotnet_test_finds():
    project = ElementTree.fromstring(repo.read_text(PROJECT))
    assert [item.text for item in project.iter("TargetFramework")] == ["net8.0"]
    assert list(project.iter("IsTestProject")) == []  # false there, and `dotnet test` passes without a test
    packages = {item.get("Include"): item.get("Version") for item in project.iter("PackageReference")}
    assert packages == {"Microsoft.NET.Test.Sdk": "17.12.0", "xunit": "2.9.2", "xunit.runner.visualstudio": "2.8.2"}


def test_the_build_output_of_the_browser_tests_is_ignored():
    lines = {line.strip() for line in repo.read_text(repo.ROOT / ".gitignore").splitlines()}
    assert {"tests/web/bin/", "tests/web/obj/"} <= lines
