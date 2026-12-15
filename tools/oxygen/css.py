"""Evaluate custom properties written in the subset of CSS a design system's themes use.

Supabase's semantic colours are formulas over a few inputs per theme
(supabase/packages/ui/build/css/source/semantic.css@86c813ec03e3:1-267), and DTCG has "no
operation, function or expression syntax" (blueprint 3.3), so Oxygen evaluates them. It does so
from the declarations as written, never from a retyped copy: a re-pin that changes a formula
changes the result, and the pull request shows every value that moved.

The subset, and nothing more: numbers with `%` or `deg`; `var(--name)`; `calc()` with + - * /
and parentheses; `clamp()`, `min()`, `max()`; `oklch(L C H [/ A])` and its relative form
`oklch(from <colour> ... )`, whose channel keywords are `l`, `c`, `h` and `alpha`; and, as whole
values, the HSL triple `H S% L%` and a hex colour. Anything else is refused with its name, so no
expression is skipped in silence.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

from oxygen import color


class CssError(Exception):
    """A value outside the subset, or one that cannot be evaluated; the message says which."""


@dataclass(frozen=True)
class Number:
    value: float
    unit: str = ""


# ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:tools/read_supabase_tokens.py:125-126, ported.
HSL_TRIPLE = re.compile(r"([\d.]+)(?:deg)?\s+([\d.]+)%\s+([\d.]+)%")
HEX = re.compile(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})")
TOKEN = re.compile(r"\s*(?:(?P<number>[+-]?(?:\d+\.?\d*|\.\d+))(?P<unit>%|deg)?|(?P<ident>--?[A-Za-z_][\w-]*|[A-Za-z_][\w-]*)|(?P<punct>[(),/*+-]))")
NUMERIC = ("calc", "clamp", "min", "max")
CHANNELS = ("l", "c", "h", "alpha")


def tokenize(text: str) -> list[tuple[str, object]]:
    tokens, position = [], 0
    text = text.strip()
    while position < len(text):
        match = TOKEN.match(text, position)
        if not match or match.end() == position:
            raise CssError(f"cannot read {text[position:position + 20]!r} in {text!r}")
        if match.group("number") is not None:
            tokens.append(("number", Number(float(match.group("number")), match.group("unit") or "")))
        elif match.group("ident") is not None:
            tokens.append(("ident", match.group("ident")))
        else:
            tokens.append(("punct", match.group("punct")))
        position = match.end()
    return tokens


def is_computed(text: str) -> bool:
    """Whether a declared value is computed rather than written as a literal: it calls var() or a
    function of NUMERIC, or it is a relative colour (`from`)."""
    functions = "|".join(("var", *NUMERIC))
    return re.search(rf"(?:{functions})\(|\bfrom\b", text) is not None


def is_metadata(value: str) -> bool:
    """A bare word such as `Light`: a label the theme carries, not a value to evaluate."""
    return re.fullmatch(r"[A-Za-z][\w-]*", value.strip()) is not None and value.strip() not in CHANNELS


def _same_unit(left: Number, right: Number, what: str) -> str:
    if left.unit != right.unit:
        raise CssError(f"{what} of {left.unit or 'a number'} and {right.unit or 'a number'}")
    return left.unit


class _Parser:
    def __init__(self, text: str, environment: "Environment", channels: dict | None = None):
        self.text = text
        self.tokens = tokenize(text)
        self.position = 0
        self.environment = environment
        self.channels = channels

    def peek(self):
        return self.tokens[self.position] if self.position < len(self.tokens) else (None, None)

    def take(self, kind=None, value=None):
        token = self.peek()
        if token[0] is None or (kind and token[0] != kind) or (value is not None and token[1] != value):
            raise CssError(f"expected {value or kind} in {self.text!r}, found {token[1]!r}")
        self.position += 1
        return token

    def value(self):
        result = self.primary()
        if self.position != len(self.tokens):
            raise CssError(f"unexpected {self.peek()[1]!r} after a value in {self.text!r}")
        return result

    def primary(self):
        kind, token = self.peek()
        if kind == "number":
            self.position += 1
            return token
        if kind == "punct" and token == "(":
            self.take("punct", "(")
            result = self.sum()
            self.take("punct", ")")
            return result
        if kind == "ident":
            self.position += 1
            if self.peek() == ("punct", "("):
                return self.function(token)
            if self.channels is not None and token in CHANNELS:
                return Number(self.channels[token])
            raise CssError(f"the word {token!r} is outside the subset, in {self.text!r}")
        raise CssError(f"expected a value in {self.text!r}, found {token!r}")

    def sum(self):
        left = self.product()
        while self.peek() in (("punct", "+"), ("punct", "-")):
            operator = self.take()[1]
            right = self.product()
            unit = _same_unit(left, right, "a sum")
            left = Number(left.value + right.value if operator == "+" else left.value - right.value, unit)
        return left

    def product(self):
        left = self.primary()
        while self.peek() in (("punct", "*"), ("punct", "/")):
            operator = self.take()[1]
            right = self.primary()
            if not isinstance(left, Number) or not isinstance(right, Number):
                raise CssError(f"arithmetic on a colour in {self.text!r}")
            if operator == "*":
                if left.unit and right.unit:
                    raise CssError(f"a product of two units in {self.text!r}")
                left = Number(left.value * right.value, left.unit or right.unit)
            else:
                if right.unit:
                    raise CssError(f"a division by a {right.unit} in {self.text!r}")
                if right.value == 0:
                    raise CssError(f"a division by zero in {self.text!r}")
                left = Number(left.value / right.value, left.unit)
        return left

    def arguments(self) -> list:
        found = [self.sum()]
        while self.peek() == ("punct", ","):
            self.take("punct", ",")
            found.append(self.sum())
        self.take("punct", ")")
        return found

    def function(self, name: str):
        self.take("punct", "(")
        if name == "var":
            variable = self.take("ident")[1]
            if not variable.startswith("--"):
                raise CssError(f"var() names a custom property, not {variable!r}")
            if self.peek() == ("punct", ","):
                raise CssError(f"var() with a fallback is outside the subset, in {self.text!r}")
            self.take("punct", ")")
            return self.environment.get(variable)
        if name == "calc":
            result = self.sum()
            self.take("punct", ")")
            return result
        if name in ("clamp", "min", "max"):
            values = self.arguments()
            if not all(isinstance(each, Number) for each in values):
                raise CssError(f"{name}() of a colour in {self.text!r}")
            for each in values[1:]:
                _same_unit(values[0], each, f"{name}()")
            if name == "clamp":
                if len(values) != 3:
                    raise CssError(f"clamp() takes three values in {self.text!r}")
                low, middle, high = (each.value for each in values)
                return Number(max(low, min(middle, high)), values[0].unit)
            pick = min if name == "min" else max
            return Number(pick(each.value for each in values), values[0].unit)
        if name == "oklch":
            return self.oklch()
        raise CssError(f"the function {name}() is outside the subset, in {self.text!r}")

    def oklch(self) -> color.Color:
        channels = None
        if self.peek() == ("ident", "from"):
            self.take("ident", "from")
            origin = self.primary()
            if not isinstance(origin, color.Color) or origin.space != "oklch":
                raise CssError(f"a relative oklch() from something that is not an oklch() colour, in {self.text!r}")
            lightness, chroma, hue = origin.components
            channels = {"l": lightness, "c": chroma, "h": hue, "alpha": origin.alpha}
        outer = self.channels
        self.channels = channels
        try:
            parts = [self.primary() for _ in range(3)]
            alpha = Number(channels["alpha"]) if channels else Number(1.0)
            if self.peek() == ("punct", "/"):
                self.take("punct", "/")
                alpha = self.primary()
        finally:
            self.channels = outer
        self.take("punct", ")")
        lightness, chroma, hue = parts
        if not all(isinstance(each, Number) for each in (*parts, alpha)):
            raise CssError(f"an oklch() channel that is not a number, in {self.text!r}")
        if hue.unit not in ("", "deg"):
            raise CssError(f"a hue in {hue.unit}, in {self.text!r}")
        return color.oklch(lightness.value / 100 if lightness.unit == "%" else lightness.value,
                           chroma.value / 100 * 0.4 if chroma.unit == "%" else chroma.value,
                           hue.value,
                           alpha.value / 100 if alpha.unit == "%" else alpha.value)


def literal(value: str) -> color.Color | None:
    """A whole value that is a colour literal: an HSL triple or a hex colour."""
    triple = HSL_TRIPLE.fullmatch(value)
    if triple:
        numbers = []
        for part in triple.groups():
            try:
                numbers.append(float(part))
            except ValueError:
                raise CssError(f"cannot read {part!r} as a number in {value!r}") from None
        for name, part, number in (("saturation", triple.group(2), numbers[1]),
                                   ("lightness", triple.group(3), numbers[2])):
            if number < 0 or number > 100:
                raise CssError(f"a {name} of {part}% is outside 0% to 100%, in {value!r}")
        return color.hsl(*numbers)
    solid = HEX.fullmatch(value)
    if solid:
        digits = solid.group(1)
        if len(digits) in (3, 4):
            digits = "".join(each * 2 for each in digits)
        channels = [int(digits[index:index + 2], 16) / 255 for index in range(0, len(digits), 2)]
        return color.srgb(*channels[:3], channels[3] if len(channels) == 4 else 1.0)
    return None


class Environment:
    """The declarations one element sees: a system's root defaults, overridden by a theme's."""

    def __init__(self, declarations: dict[str, tuple[str, str]]):
        self.declarations = declarations
        self._values: dict[str, object] = {}
        self._resolving: list[str] = []

    def get(self, name: str):
        if name in self._values:
            return self._values[name]
        if name not in self.declarations:
            raise CssError(f"{name} is declared neither by the theme nor at the root")
        if name in self._resolving:
            raise CssError(f"{name} refers to itself through {' -> '.join(self._resolving)}")
        self._resolving.append(name)
        try:
            value, source = self.declarations[name]
            text = " ".join(value.split())
            found = literal(text) or _Parser(text, self).value()
        except (CssError, ValueError) as failed:
            raise CssError(f"{name} ({self.declarations[name][1]}): {failed}") from None
        finally:
            self._resolving.pop()
        if isinstance(found, color.Color):
            found = found.citing(source)
        self._values[name] = found
        return found
