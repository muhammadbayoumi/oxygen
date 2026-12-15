"""The source of `dist/tools/oxygen_pin.py`, the bootstrap every product carries (blueprint 4.4, 5.3).

It imports only the standard library. The build replaces two marked lines: the validator's import
with the text of `tools/oxygen/jsonsubset.py`, and `RULES` with the declaration schema and the
switch classes of this release, so a product checks its declaration with no package installed
and with the same rules as Oxygen's own guards (`tools/oxygen/declaration.py` calls
`switch_problems`, so the switch check has one writer).
"""
from __future__ import annotations

import json

from oxygen.jsonsubset import validate  # the build puts tools/oxygen/jsonsubset.py here

RULES = None  # the build puts the rules of this release here


def switch_problems(declaration: dict, switch: dict) -> list[str]:
    """Every switchable family the declaration's platform cannot switch, given each family's
    platforms that have a switch class (`contract.switch_platforms`)."""
    found = []
    platform = declaration["platform"]
    if not any(platform in platforms for platforms in switch.values()):
        found.append(f"platform {platform}: no family has a switch class there (contract/families.json)")
    for family in declaration["switchable"]:
        if family not in switch:
            found.append(f"switchable family {family} is not in the contract")
        elif platform not in switch[family]:
            found.append(f"switchable family {family} has no switch class on {platform}")
    return found


def declaration_problems(declaration, rules: dict | None = None) -> list[str]:
    """The declaration's schema errors; when it has none, its switch problems. Empty when the
    bootstrap finds nothing wrong."""
    if rules is None:
        rules = RULES
    errors = validate(declaration, rules["declaration_schema"])
    if errors:
        return errors
    return switch_problems(declaration, rules["switch"])
