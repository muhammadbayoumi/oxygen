"""The compile harness: `tests/csharp/` compiles every file of `dist/csharp/` (blueprint 4.6, 5.6;
oxygen#9 row 4c, oxygen#57).

One project for `net48` at C# 7.3 against the reference-assemblies package, one for `net8.0`, as
products build. These tests read the project files only; `dotnet build` runs in CI, never here.
"""
from __future__ import annotations

import pathlib
import xml.etree.ElementTree as ElementTree

import pytest

from oxygen import repo

HARNESS = repo.ROOT / "tests" / "csharp"
PROJECTS = sorted(HARNESS.glob("*/*.csproj"))
NET48 = HARNESS / "net48" / "Oxygen.Net48.csproj"
NET8 = HARNESS / "net8" / "Oxygen.Net8.csproj"

FLOOR_PROJECTS = 2
FLOOR_GENERATED = 2


def _ids(path: pathlib.Path) -> str:
    return path.relative_to(repo.ROOT).as_posix()


def _project(path: pathlib.Path) -> ElementTree.Element:
    return ElementTree.fromstring(repo.read_text(path))


def _property(path: pathlib.Path, name: str) -> list[str]:
    return [element.text for element in _project(path).iter(name)]


def _compiled(path: pathlib.Path) -> set[str]:
    """The project's `Compile` items, resolved against its folder, relative to the root."""
    return {(path.parent / item.get("Include")).resolve().relative_to(repo.ROOT).as_posix()
            for item in _project(path).iter("Compile")}


def test_the_harness_sees_its_projects():
    assert len(PROJECTS) >= FLOOR_PROJECTS
    assert [_ids(path) for path in PROJECTS] == [
        "tests/csharp/net48/Oxygen.Net48.csproj", "tests/csharp/net8/Oxygen.Net8.csproj"]


@pytest.mark.parametrize("project", PROJECTS, ids=_ids)
def test_every_project_compiles_every_generated_file(project):
    generated = {p.relative_to(repo.ROOT).as_posix() for p in (repo.ROOT / "dist" / "csharp").glob("*.cs")}
    assert len(generated) >= FLOOR_GENERATED
    assert _compiled(project) == generated
    assert _property(project, "EnableDefaultCompileItems") == ["false"]


def test_the_net48_project_compiles_at_csharp_7_3_against_the_reference_assemblies():
    assert _property(NET48, "TargetFramework") == ["net48"]
    assert _property(NET48, "LangVersion") == ["7.3"]
    packages = [(item.get("Include"), item.get("Version")) for item in _project(NET48).iter("PackageReference")]
    assert packages == [("Microsoft.NETFramework.ReferenceAssemblies", "1.0.3")]
    assert [item.get("Include") for item in _project(NET48).iter("Reference")] == ["System.Drawing"]


def test_the_net8_project_targets_net8():
    assert _property(NET8, "TargetFramework") == ["net8.0"]
    assert _property(NET8, "LangVersion") == []


@pytest.mark.parametrize("project", PROJECTS, ids=_ids)
def test_every_project_treats_warnings_as_errors(project):
    assert _property(project, "TreatWarningsAsErrors") == ["true"]


def test_the_build_output_of_the_harness_is_ignored():
    lines = {line.strip() for line in repo.read_text(repo.ROOT / ".gitignore").splitlines()}
    assert {"tests/csharp/*/bin/", "tests/csharp/*/obj/"} <= lines
