"""The CSS subset's refusals: an HSL triple that cannot be read, or that leaves its range, is
refused by name, under the declaration that holds it.
"""
from __future__ import annotations

import re

import pytest

from oxygen import color
from oxygen import css


def _evaluate(text: str, **others: str):
    declarations = {"--x": (text, "test.css:1")}
    for index, (name, value) in enumerate(others.items(), start=2):
        declarations["--" + name] = (value, f"test.css:{index}")
    return css.Environment(declarations).get("--x")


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


def test_a_hue_in_percent_is_refused():
    with pytest.raises(css.CssError, match=re.escape("a hue in %, in 'oklch(0.5 0.1 50%)'")):
        _evaluate("oklch(0.5 0.1 50%)")


def test_a_hue_in_rad_is_refused():
    with pytest.raises(css.CssError, match=re.escape("expected ) in 'oklch(0.5 0.1 2rad)', found 'rad'")):
        _evaluate("oklch(0.5 0.1 2rad)")


def test_a_self_reference_is_refused_with_its_name():
    with pytest.raises(css.CssError) as refused:
        _evaluate("var(--x)")
    assert str(refused.value) == "--x (test.css:1): --x refers to itself through --x"


def test_a_cycle_through_two_declarations_is_refused():
    with pytest.raises(css.CssError) as refused:
        _evaluate("var(--y)", y="var(--x)")
    assert str(refused.value) == "--x (test.css:1): --y (test.css:2): --x refers to itself through --x -> --y"


def test_var_with_a_fallback_is_refused():
    with pytest.raises(css.CssError, match=re.escape("var() with a fallback is outside the subset, in 'var(--y, 1)'")):
        _evaluate("var(--y, 1)", y="1")


def test_a_division_by_zero_is_refused():
    with pytest.raises(css.CssError, match=re.escape("a division by zero in 'calc(1 / 0)'")):
        _evaluate("calc(1 / 0)")


def test_a_product_of_two_units_is_refused():
    with pytest.raises(css.CssError, match=re.escape("a product of two units in 'calc(2% * 3%)'")):
        _evaluate("calc(2% * 3%)")


def test_clamp_with_two_values_is_refused():
    with pytest.raises(css.CssError, match=re.escape("clamp() takes three values in 'clamp(1, 2)'")):
        _evaluate("clamp(1, 2)")


def test_an_unknown_function_is_refused():
    with pytest.raises(css.CssError, match=re.escape("the function rgb() is outside the subset, in 'rgb(1, 2, 3)'")):
        _evaluate("rgb(1, 2, 3)")


def test_a_relative_oklch_from_a_colour_that_is_not_oklch_is_refused():
    expected = "a relative oklch() from something that is not an oklch() colour, in 'oklch(from var(--h) l c h)'"
    with pytest.raises(css.CssError, match=re.escape(expected)):
        _evaluate("oklch(from var(--h) l c h)", h="#ff0000")


def test_calc_evaluates_with_precedence_and_parentheses():
    assert _evaluate("calc(2 * (3 + 4) - 1)") == css.Number(13.0, "")
    assert _evaluate("calc(10% + 5%)") == css.Number(15.0, "%")


def test_clamp_keeps_the_middle_value_within_its_bounds():
    assert _evaluate("clamp(0, 5, 3)") == css.Number(3.0, "")
    assert _evaluate("clamp(2, 1, 3)") == css.Number(2.0, "")


def test_a_relative_oklch_reads_the_channels_of_its_origin():
    found = _evaluate("oklch(from var(--base) calc(l + 0.1) c h)", base="oklch(0.5 0.1 120)")
    assert isinstance(found, color.Color)
    assert found.space == "oklch"
    assert found.components == pytest.approx((0.6, 0.1, 120.0))
    assert found.alpha == 1.0
    assert found.source == "test.css:1"
