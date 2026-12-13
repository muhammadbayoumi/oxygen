"""Probe packs: the system and palette axes, proven before a second look exists (blueprint 3.7,
judge G9; P8 "built for many, shipped for one").

`tests/fixtures/packs/` is a small Oxygen of its own: a probe contract with two colour roles
and one role of another family, two complete systems, a system missing one role, a system no
decision admitted, a colour palette and a palette that reaches outside colour. Each behaves as
3.7 says. None of it ever reaches `dist/` (tests/test_packs.py holds that).
"""
from __future__ import annotations

import pathlib

import pytest

from oxygen import build, contract, contrast, declaration, repo

PROBES = pathlib.Path(__file__).resolve().parent / "fixtures" / "packs"
COMPOSED = build.compose(PROBES)
PROBE_CONTRACT = contract.load(PROBES)


def refusals_naming(word: str) -> list[str]:
    return [refusal for refusal in COMPOSED.refusals if word in refusal]


def test_the_probe_contract_holds_a_colour_role_and_another_family():
    families = {role["family"] for role in PROBE_CONTRACT.roles}
    assert "color" in families and families - {"color"}, families


def test_a_second_complete_system_resolves():
    for system in ("alpha", "beta"):
        for theme in ("light", "dark"):
            pack = COMPOSED.packs.get(f"{system}.{theme}")
            assert pack, f"{system}.{theme} did not resolve: {COMPOSED.refusals}"
            assert set(pack.values) == {role["id"] for role in PROBE_CONTRACT.roles}


def test_a_declaration_offering_both_systems_lists_two_styles():
    """The Style control is drawn only when a product offers two or more complete systems
    (blueprint 3.5), and the list holds exactly what the declaration offers."""
    offered = repo.load_json(PROBES / "declaration.json")
    choices = declaration.choices(offered, build.registry(COMPOSED))
    assert [style["system"] for style in choices["style"]] == ["alpha", "beta"]
    assert choices["drawn"]["style"] is True
    alone = dict(offered, offers={"alpha": offered["offers"]["alpha"]})
    assert declaration.choices(alone, build.registry(COMPOSED))["drawn"]["style"] is False


def test_a_palette_resolves_as_its_own_pack_and_is_contrast_tested():
    for theme in ("light", "dark"):
        pack = COMPOSED.packs.get(f"alpha.{theme}+warm")
        assert pack, f"alpha.{theme}+warm did not resolve: {COMPOSED.refusals}"
        assert pack.palette == "warm" and pack.values["color.surface"] != COMPOSED.packs[f"alpha.{theme}"].values["color.surface"]
        assert pack.values["radius.corner"] == COMPOSED.packs[f"alpha.{theme}"].values["radius.corner"]
        results = contrast.measure(pack.values, PROBE_CONTRACT, pack.appearance)
        assert results and all(result.ratio >= result.floor for result in results if result.floor)


def test_a_system_missing_one_role_is_refused_whole():
    """Not merged role by role: no theme of it resolves, and the refusal names the role."""
    assert not [pack for pack in COMPOSED.packs if pack.startswith("gamma.")]
    found = refusals_naming("gamma")
    assert found and any("radius.corner" in refusal for refusal in found), COMPOSED.refusals


def test_a_palette_with_a_radius_key_is_refused():
    assert not [pack for pack in COMPOSED.packs if pack.endswith("+round")]
    found = refusals_naming("round")
    assert found and any("radius" in refusal for refusal in found), COMPOSED.refusals


def test_a_system_without_an_admitting_decision_is_refused():
    assert not [pack for pack in COMPOSED.packs if pack.startswith("delta.")]
    found = refusals_naming("delta")
    assert found and any("decision" in refusal for refusal in found), COMPOSED.refusals


def test_a_gap_fill_completes_a_system_and_names_its_gap():
    """A role the map leaves empty is filled from `fills.tokens.json`, and the pack says which row
    of the gap register the fill rests on (blueprint 3.3: nothing is filled in silence)."""
    for theme in ("light", "dark"):
        pack = COMPOSED.packs.get(f"epsilon.{theme}")
        assert pack, f"epsilon.{theme} did not resolve: {COMPOSED.refusals}"
        assert pack.provenance["color.text"]["provenance"] == "fill"
        assert pack.provenance["color.text"]["gap"] == "probe-ink"
        assert pack.provenance["color.surface"]["provenance"] == "published"


def test_a_fill_for_a_mapped_role_is_refused():
    """A fill never overrides the system's own value: a role mapped and filled is refused."""
    assert not [pack for pack in COMPOSED.packs if pack.startswith("zeta.")]
    found = refusals_naming("zeta")
    assert found and any("color.text" in refusal and "maps" in refusal for refusal in found), COMPOSED.refusals


def test_a_fill_without_its_gap_row_is_refused():
    assert not [pack for pack in COMPOSED.packs if pack.startswith("eta.")]
    found = refusals_naming("eta")
    assert found and any("no-such-gap" in refusal for refusal in found), COMPOSED.refusals


def test_the_probe_tree_refuses_exactly_its_five_broken_pieces():
    named = {word for word in ("gamma", "delta", "round", "zeta", "eta") if refusals_naming(word)}
    assert named == {"gamma", "delta", "round", "zeta", "eta"}
    assert len(COMPOSED.refusals) == 5, COMPOSED.refusals


def test_writing_the_probe_tree_is_refused():
    """In Oxygen itself any refusal stops the build, so a broken system can never ship half."""
    with pytest.raises(build.BuildError):
        build.outputs(PROBES)
