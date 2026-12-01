"""Colour arithmetic: OKLCH and HSL to sRGB, hex, alpha, compositing.

One method, the design reference's B-001, so that a value has one implementation everywhere:
OKLCH with L clamped to [0, 1] and C to at least 0, OKLab to linear sRGB with Ottosson's
matrices, out-of-gamut channels clipped, gamma-encoded, times 255, rounded half up; HSL through
the standard conversion; translucent colours composited from unrounded channels and the
unrounded alpha, rounded once.

Sources (sources/register.json): Ottosson's OKLab, https://bottosson.github.io/posts/oklab/
(the matrices below); CSS Color 4, https://www.w3.org/TR/css-color-4/ (the sRGB transfer
function). B-001 clips where CSS Color 4 maps out-of-gamut colours by reducing chroma; one role
is out of gamut at the pin (B-028), and the goldens hold the result (blueprint 4.5).
"""
from __future__ import annotations

import colorsys
import math
from dataclasses import dataclass


def channel_byte(value: float) -> int:
    """A 0-1 channel as 0-255, rounded HALF AWAY FROM ZERO, as a CSS engine rounds.

    Not Python's round(), which sends ties to even. For a channel in [0, 1], floor(v + 0.5)
    is half away from zero (ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:tools/read_supabase_tokens.py:153-198,
    ported). A result outside a byte is refused: '%02x' pads rather than truncates, so it would
    pass as a plausible hex.
    """
    byte = math.floor(value * 255 + 0.5)
    if not 0 <= byte <= 255:
        raise ValueError(f"a channel converted to {byte}, which is not a byte")
    return byte


def _encode(linear: float) -> float:
    """sRGB's transfer function, CSS Color 4 section 19 (sample code)."""
    if linear <= 0.0031308:
        return 12.92 * linear
    return 1.055 * linear ** (1 / 2.4) - 0.055


def _decode(encoded: float) -> float:
    if encoded <= 0.04045:
        return encoded / 12.92
    return ((encoded + 0.055) / 1.055) ** 2.4


def _clip(value: float) -> float:
    return min(1.0, max(0.0, value))


@dataclass(frozen=True)
class Color:
    """A colour as it was declared (`space`, `components`), with its unrounded sRGB channels.

    `source` names the declaration it came from (`path:line`), so no value is without its line.
    """
    space: str
    components: tuple[float, ...]
    alpha: float
    rgb: tuple[float, float, float]
    source: str = ""

    @property
    def hex(self) -> str:
        digits = "".join(f"{channel_byte(channel):02x}" for channel in self.rgb)
        byte = channel_byte(self.alpha)
        return f"#{digits}" if byte == 255 else f"#{digits}{byte:02x}"

    def citing(self, source: str) -> "Color":
        return Color(self.space, self.components, self.alpha, self.rgb, source)


def oklch(lightness: float, chroma: float, hue: float, alpha: float = 1.0) -> Color:
    lightness = min(1.0, max(0.0, lightness))
    chroma = max(0.0, chroma)
    a = chroma * math.cos(math.radians(hue))
    b = chroma * math.sin(math.radians(hue))
    # Ottosson's OKLab -> linear sRGB.
    l_ = lightness + 0.3963377774 * a + 0.2158037573 * b
    m_ = lightness - 0.1055613458 * a - 0.0638541728 * b
    s_ = lightness - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    linear = (+4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
              -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
              -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
    rgb = tuple(_encode(_clip(channel)) for channel in linear)
    return Color("oklch", (lightness, chroma, hue), _clip(alpha), rgb)


def hsl(hue: float, saturation: float, lightness: float, alpha: float = 1.0) -> Color:
    """Hue in degrees, saturation and lightness in percent, as CSS writes them."""
    red, green, blue = colorsys.hls_to_rgb((hue % 360) / 360, lightness / 100, saturation / 100)
    for channel in (red, green, blue):
        channel_byte(channel)
    return Color("hsl", (hue, saturation, lightness), _clip(alpha), (red, green, blue))


def srgb(red: float, green: float, blue: float, alpha: float = 1.0) -> Color:
    return Color("srgb", (red, green, blue), _clip(alpha), (red, green, blue))


def srgb_to_oklch(red: float, green: float, blue: float) -> tuple[float, float, float]:
    """Gamma-encoded sRGB -> OKLCH, Ottosson's forward matrices."""
    r, g, b = (_decode(channel) for channel in (red, green, blue))
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(value) ** (1 / 3), value) for value in (l, m, s))
    lightness = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    b2 = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    return lightness, math.hypot(a, b2), math.degrees(math.atan2(b2, a)) % 360


def composite(top: Color, under: Color) -> Color:
    """Source-over in gamma-encoded sRGB, from unrounded channels and the unrounded alpha."""
    alpha = top.alpha + under.alpha * (1 - top.alpha)
    if alpha == 0:
        return srgb(0.0, 0.0, 0.0, 0.0)
    rgb = tuple((t * top.alpha + u * under.alpha * (1 - top.alpha)) / alpha
                for t, u in zip(top.rgb, under.rgb))
    return srgb(*rgb, alpha)
