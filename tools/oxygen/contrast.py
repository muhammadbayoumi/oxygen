"""Contrast: WCAG 2.2's ratio, and every pair the contract declares measured in one pack.

The ratio is "(L1 + 0.05) / (L2 + 0.05)" with WCAG 2.2's relative luminance, on 8-bit hex
(https://www.w3.org/TR/WCAG22/, "contrast ratio" and "relative luminance"; sources/register.json
row wcag-2.2). The 0.04045 threshold is the sRGB standard's, which WCAG 2.2's definition note
names in place of its older 0.03928; at 8 bits no channel falls between the two.

A pair is its role composited over its backdrop stack (top first, the last opaque), from
unrounded channels and rounded once, then compared with the colour named by `against`, or with
the backdrop itself (blueprint 3.7; the design reference's method 8.1). One pair gives one figure:
where a boundary must be read against two neighbours, the contract declares two pairs.
"""
from __future__ import annotations

from dataclasses import dataclass

from oxygen import color


class ContrastError(ValueError):
    """A pair that cannot be measured: it names a role the pack does not fill, or its backdrop
    stack ends on a translucent colour, so the plate under it is unknown."""


def _linear(byte: int) -> float:
    channel = byte / 255
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def luminance(hex_colour: str) -> float:
    digits = hex_colour.lstrip("#")
    if len(digits) != 6:
        raise ValueError(f"{hex_colour}: contrast is measured on an opaque 6-digit hex")
    red, green, blue = (int(digits[i:i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * _linear(red) + 0.7152 * _linear(green) + 0.0722 * _linear(blue)


def ratio(one: str, two: str) -> float:
    high, low = sorted((luminance(one), luminance(two)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def flatten(values: dict, stack: list[str]) -> color.Color:
    """The backdrop a stack of roles makes: each composited over the one below, from unrounded
    channels; the last must be opaque, or the plate under it is unknown."""
    under = values[stack[-1]]
    if under.alpha != 1:
        raise ContrastError(f"{stack[-1]} ends a backdrop stack but is translucent ({under.hex})")
    for role in reversed(stack[:-1]):
        under = color.composite(values[role], under)
    return under


def _opaque_hex(colour: color.Color) -> str:
    return colour.hex[:7]


def pair_ratio(values: dict, role: str, pair: dict) -> tuple[float, str, str]:
    """(ratio, the role as drawn, the colour it is compared with), both as 6-digit hex."""
    backdrop = flatten(values, pair["on"])
    drawn = color.composite(values[role], backdrop)
    against = flatten(values, pair["against"]) if pair.get("against") else backdrop
    return ratio(_opaque_hex(drawn), _opaque_hex(against)), _opaque_hex(drawn), _opaque_hex(against)


@dataclass(frozen=True)
class Result:
    role: str
    number: int
    on: tuple[str, ...]
    against: tuple[str, ...]
    cls: str
    floor: float | None
    ratio: float
    foreground: str
    against_hex: str
    where: str

    @property
    def passed(self) -> bool:
        return self.floor is None or self.ratio >= self.floor


def measure(values: dict, contract, appearance: str) -> list[Result]:
    """Every pair of every colour role that applies to a pack of this appearance."""
    found = []
    for role in contract.roles:
        for number, pair in enumerate(role.get("pairs", [])):
            if pair.get("appearance") not in (None, appearance):
                continue
            try:
                measured, drawn, against = pair_ratio(values, role["id"], pair)
            except KeyError as missing:
                raise ContrastError(f"{role['id']} pair {number} names {missing}, which this pack does not fill") from None
            found.append(Result(
                role=role["id"], number=number, on=tuple(pair["on"]),
                against=tuple(pair.get("against", pair["on"])), cls=pair["class"],
                floor=contract.classes[pair["class"]]["floor"], ratio=measured,
                foreground=drawn, against_hex=against, where=pair.get("where", "")))
    return found
