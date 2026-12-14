"""What a product's declaration promises, checked against what Oxygen holds (blueprint 3.5, 5.1).

The declaration's shape is `schemas/oxygen/declaration.schema.json`, validated by the standard-
library validator (and held equal to jsonschema in CI). This module checks what a schema cannot:
that every offered look exists and is complete, that the default is offered, and that every
family the product lets a switch move has a switch class on its platform. Product code draws the
controls; the choices come from here, so the rule "a control with one option is never drawn"
(blueprint 3.5) has one implementation.
"""
from __future__ import annotations


def choices(declaration: dict, registry: dict) -> dict:
    """The Style options a declaration offers, and whether the Style control is drawn: only for
    two or more complete systems (blueprint 3.5). Theme and Colour arrive with the picker (T4)."""
    complete = {pack["system"] for pack in registry["packs"]}
    labels = {system["id"]: system["label_key"] for system in registry["systems"]}
    style = [{"system": system, "label_key": labels[system]}
             for system in declaration["offers"] if system in complete]
    return {"style": style, "drawn": {"style": len(style) >= 2}}


def problems(declaration: dict, registry: dict, contract) -> list[str]:
    """Every promise in the declaration that Oxygen cannot keep; empty when it can keep them all."""
    found = []
    systems = {system["id"]: system for system in registry["systems"]}
    palettes = {(palette["system"], palette["id"]) for palette in registry["palettes"]}
    platform = declaration["platform"]
    families = {family["id"]: family for family in contract.families}
    if not any(platform in family["switch"] for family in families.values()):
        found.append(f"platform {platform}: no family has a switch class there (contract/families.json)")
    for system_id, offer in declaration["offers"].items():
        system = systems.get(system_id)
        if system is None:
            found.append(f"offers {system_id}, which is no complete system in this release")
            continue
        themes = {theme["id"] for theme in system["themes"]}
        for theme in offer["themes"]:
            if theme not in themes:
                found.append(f"offers {system_id} theme {theme}, which {system_id} does not have")
        for palette in offer["palettes"]:
            if (system_id, palette) not in palettes:
                found.append(f"offers {system_id} palette {palette}, which is not admitted for {system_id}")
    default = declaration["default"]
    offer = declaration["offers"].get(default["system"])
    if offer is None:
        found.append(f"default system {default['system']} is not offered")
    else:
        if default["theme"] != "follow" and default["theme"] not in offer["themes"]:
            found.append(f"default theme {default['theme']} is not offered with {default['system']}")
        if default["palette"] is not None and default["palette"] not in offer["palettes"]:
            found.append(f"default palette {default['palette']} is not offered with {default['system']}")
    for family in declaration["switchable"]:
        spec = families.get(family)
        if spec is None:
            found.append(f"switchable family {family} is not in the contract")
        elif platform not in spec["switch"]:
            found.append(f"switchable family {family} has no switch class on {platform}")
    return found
