"""Derive a system's colours per theme from its reading at the pin (blueprint 3.3, step 2).

What a theme sees is the system's root declarations overridden by the theme's own, as the
cascade gives them on the one element that carries both, so an input a theme omits falls back
to the root (fact B-M1-002's case). Which file and selector hold the root and each theme is
data, in the system's system.json.
"""
from __future__ import annotations

from oxygen import color, css, upstream


def environment(system: dict, reading: dict, theme: str | None) -> css.Environment:
    spec = system["derive"]
    declarations: dict[str, tuple[str, str]] = {}
    places = [spec["root"]] + ([spec["themes"][theme]] if theme else [])
    for place in places:
        for declared in upstream.block(reading, place["file"], place["selector"]):
            declarations[declared["name"]] = (declared["value"], f"{place['file']}:{declared['line']}")
    return css.Environment(declarations)


def derive(system: dict, reading: dict, theme: str | None) -> dict[str, color.Color]:
    """Every colour the theme declares or computes, each citing its declaration's line.
    `theme` None is the root alone, which no product ships (fact B-006)."""
    seen = environment(system, reading, theme)
    found = {}
    for name, (value, _) in seen.declarations.items():
        if css.is_metadata(value):
            continue
        result = seen.get(name)
        if isinstance(result, color.Color):
            found[name] = result
    return found


def scalar(system: dict, reading: dict, theme: str | None, name: str) -> float:
    result = environment(system, reading, theme).get(name)
    if not isinstance(result, css.Number):
        raise css.CssError(f"{name} is a colour, not a number")
    return result.value
