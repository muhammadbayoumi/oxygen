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
