"""Colour arithmetic, each rule held to a measurement the design reference recorded.

The method is the reference's B-001 (drafts/design-reference/facts/foundations.part1.verified.json):
OKLCH with L clamped to [0, 1] and C to at least 0, Ottosson's matrices, out-of-gamut channels
clipped, gamma-encoded, times 255, rounded half up; translucent colours composited from unrounded
channels and rounded once.
"""
from __future__ import annotations

import pytest

from oxygen import color


def test_the_matrices_reproduce_the_reference_check():
    """B-001 checked its matrices with #ff0000 -> oklch(0.627955 0.257683 29.2339)."""
    lightness, chroma, hue = color.srgb_to_oklch(1.0, 0.0, 0.0)
    assert (round(lightness, 6), round(chroma, 6), round(hue, 4)) == (0.627955, 0.257683, 29.2339)


@pytest.mark.parametrize("hsl,expected", [((206, 100, 50), "#0091ff"), ((211, 100, 15), "#00254d")])
def test_a_channel_on_an_exact_tie_rounds_away_from_zero(hsl, expected):
    """Python's round() sends ties to even; a CSS engine does not. Chromium returns
    rgb(0, 145, 255) and rgb(0, 37, 77) for these two
    (ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:tools/read_supabase_tokens.py:153-164)."""
    assert color.hsl(*hsl).hex == expected


def test_lightness_above_one_clamps_to_white():
    """B-012: light --card computes L 0.995 + 0.024 = 1.019, which clamps to 1."""
    assert color.oklch(1.019, 0, 34).hex == "#ffffff"


def test_lightness_is_clamped_before_the_conversion_not_clipped_after():
    """CSS clamps L itself. Clipping the channels afterwards gives another colour whenever the
    colour has chroma, so the white of B-012, which has none, cannot tell the two apart; this
    one can: oklch(1.05 0.1 150) is oklch(1 0.1 150), #cfffdc, never #dfffec."""
    assert color.oklch(1.05, 0.1, 150).hex == color.oklch(1.0, 0.1, 150).hex == "#cfffdc"


def test_an_ink_slightly_outside_srgb_is_clipped():
    """B-028: light --destructive-foreground is oklch(0.99 0.0112 25), outside sRGB."""
    assert color.oklch(0.99, 0.0112, 25).hex == "#fff9f8"


def test_negative_chroma_clamps_to_zero():
    assert color.oklch(0.5, -0.1, 120).hex == color.oklch(0.5, 0, 120).hex


@pytest.mark.parametrize("alpha,byte", [(0.55, "8c"), (0.30, "4d"), (0.026816, "07"), (1.0, "")])
def test_alpha_is_a_fourth_byte_rounded_half_up(alpha, byte):
    assert color.oklch(0.76, 0.15, 159, alpha).hex == "#45cd8e" + byte


def test_composites_use_unrounded_channels_and_round_once():
    """B-001: compositing the rounded hexes instead moves 19 composites by one unit; dark --ring
    over dark --background is #2e7a57, not #2f7a57."""
    ring = color.oklch(0.76, 0.15, 159, 0.55)
    background = color.oklch(0.19, 0.0025, 159)
    assert color.composite(ring, background).hex == "#2e7a57"


def test_a_channel_outside_a_byte_is_refused():
    """A lightness above 100% would pad to three hex digits rather than truncate
    (ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:tools/read_supabase_tokens.py:176-197)."""
    with pytest.raises(ValueError):
        color.channel_byte(1.2)
