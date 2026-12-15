"""The CSS subset's refusals: an HSL triple that cannot be read, or that leaves its range, is
refused by name, under the declaration that holds it.
"""
from __future__ import annotations

import pytest

from oxygen import css


def _get(value: str):
    return css.Environment({"--x": (value, "f.css:1")}).get("--x")


def test_an_hsl_number_that_does_not_parse_is_refused_by_name():
    with pytest.raises(css.CssError) as refused:
        _get("1.2.3 50% 50%")
    assert str(refused.value) == "--x (f.css:1): cannot read '1.2.3' as a number in '1.2.3 50% 50%'"


def test_a_saturation_over_100_is_refused_by_name():
    with pytest.raises(css.CssError) as refused:
        _get("0 150% 50%")
    assert str(refused.value) == "--x (f.css:1): a saturation of 150% is outside 0% to 100%, in '0 150% 50%'"


def test_a_lightness_over_100_is_refused_by_name():
    with pytest.raises(css.CssError) as refused:
        _get("0 50% 101%")
    assert str(refused.value) == "--x (f.css:1): a lightness of 101% is outside 0% to 100%, in '0 50% 101%'"


@pytest.mark.parametrize(("value", "expected"), [("0 100% 100%", "#ffffff"), ("0 0% 0%", "#000000")])
def test_the_ends_of_0_to_100_are_accepted(value, expected):
    assert _get(value).hex == expected


def test_a_value_error_under_a_declaration_names_it(monkeypatch):
    def refuse(*numbers):
        raise ValueError("a channel converted to 300, which is not a byte")

    monkeypatch.setattr(css.color, "hsl", refuse)
    with pytest.raises(css.CssError) as refused:
        _get("0 50% 50%")
    assert str(refused.value) == "--x (f.css:1): a channel converted to 300, which is not a byte"


@pytest.mark.parametrize("text", ["var(--a)", "calc(1 + 2)", "clamp(1, 2, 3)", "min(1, 2)", "max(1, 2)",
                                  "oklch(from #ffffff l c h)"])
def test_a_value_that_calls_a_function_of_the_subset_is_computed(text):
    assert css.is_computed(text) is True


@pytest.mark.parametrize("text", ["14deg 80.4% 58%", "#ffffff", "oklch(0.5 0.1 120)", "fromage"])
def test_a_literal_is_not_computed(text):
    assert css.is_computed(text) is False


def test_a_function_added_to_the_subset_is_computed(monkeypatch):
    monkeypatch.setattr(css, "NUMERIC", (*css.NUMERIC, "hypot"))
    assert css.is_computed("hypot(3, 4)") is True
