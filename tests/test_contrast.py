"""The contrast gate: every pack, every pair the contract declares, held to its class's floor
(blueprint 3.7; Decision 0008: strict WCAG 2.2 AA in every pack, and no departure).

A pair measures its role composited over its backdrop stack, from unrounded channels and rounded
once, against the colour it is compared with, by "(L1 + 0.05) / (L2 + 0.05)" on 8-bit hex. A
decorative pair is measured and reported, never asserted. The goldens hold the arithmetic and the
pair model to the design reference's own figures, measured on Supabase's values before any
mandate, each row naming the reference row it copies as a label.
"""
from __future__ import annotations

import json

import pytest

from oxygen import build, contract, contrast, repo

ROOT = repo.ROOT
CONTRACT = contract.load(ROOT)
COMPOSED = build.compose(ROOT)
GOLDENS = json.loads(repo.read_text(ROOT / "tests" / "fixtures" / "goldens" / "contrast.json"))["rows"]

def _measure_every_pack():
    """A pack the gate cannot measure is reported by the guards below. An error here, at
    collection, would stop pytest before any guard in any file ran."""
    measured, unmeasured = [], []
    for pack_id, pack in sorted(COMPOSED.packs.items()):
        try:
            measured += [(pack_id, result) for result in contrast.measure(pack.values, CONTRACT, pack.appearance)]
        except contrast.ContrastError as error:
            unmeasured.append(f"{pack_id}: {error}")
    return measured, unmeasured


MEASURED, UNMEASURED = _measure_every_pack()
ASSERTED = [(pack_id, result) for pack_id, result in MEASURED if result.floor is not None]

# v0.1: two packs, each measured against every pair that applies to its appearance.
FLOOR_MEASURED = 160
FLOOR_GOLDENS = 60


def test_the_gate_sees_every_pair_in_every_pack():
    assert not UNMEASURED, f"the gate could not measure {UNMEASURED}"
    assert len(MEASURED) >= FLOOR_MEASURED, (
        f"the gate measured {len(MEASURED)} pairs across {len(COMPOSED.packs)} packs")
    assert len(ASSERTED) >= FLOOR_MEASURED - 10, f"only {len(ASSERTED)} measurements are asserted"


@pytest.mark.parametrize("pack_id,result", ASSERTED,
                         ids=[f"{pack}-{result.role}-{result.number}" for pack, result in ASSERTED])
def test_every_pair_meets_its_floor_in_every_pack(pack_id, result):
    assert result.ratio >= result.floor, (
        f"{pack_id}: {result.role} {result.foreground} on {'/'.join(result.on)} "
        f"against {result.against_hex}: {result.ratio:.3f}:1, under the {result.cls} floor of "
        f"{result.floor}:1. Decision 0008 allows no departure: the owner picks a mandate from "
        f"pictures (sources/mandates.json)")


def test_a_decorative_pair_is_measured_and_never_asserted():
    decorative = [result for _, result in MEASURED if result.cls == "decorative"]
    assert decorative, "no decorative pair is declared, so this rule is untested"
    assert all(result.floor is None and result.ratio >= 1 for result in decorative)


def test_a_translucent_backdrop_is_composited_and_an_opaque_one_ends_the_stack():
    """The last colour of every backdrop stack is opaque in every pack, so nothing composites
    over an unknown plate."""
    for pack_id, pack in COMPOSED.packs.items():
        for role in CONTRACT.roles:
            for pair in role.get("pairs", []):
                if pair.get("appearance") not in (None, pack.appearance):
                    continue
                for stack in (pair["on"], pair.get("against", pair["on"])):
                    assert pack.values[stack[-1]].alpha == 1, (
                        f"{pack_id}: {role['id']} rests on {stack[-1]}, which is translucent here")


def test_the_goldens_are_there():
    assert len(GOLDENS) >= FLOOR_GOLDENS, f"found {len(GOLDENS)} contrast goldens"


@pytest.mark.parametrize("row", GOLDENS, ids=lambda row: f"{row['ref']}-{row['theme']}")
def test_the_gate_reproduces_the_reference(row):
    """Measured on the system's own values (no mandate), each declared pair gives the figure
    the design reference printed for it, to the decimals it printed."""
    matches = [(role, pair) for role in CONTRACT.roles for pair in role.get("pairs", [])
               if row["ref"] in pair.get("ref", []) and pair.get("appearance") in (None, row["appearance"])]
    assert len(matches) == 1, f"{row['ref']} ({row['theme']}) matches {len(matches)} pairs in contract/roles.json"
    role, pair = matches[0]
    values = build.system_values(ROOT, row["system"], row["theme"])
    got = contrast.pair_ratio(values, role["id"], pair)[0]
    decimals = len(row["ratio"].split(".")[1])
    assert abs(got - float(row["ratio"])) <= 0.5 * 10 ** -decimals + 1e-9, (
        f"{row['ref']} {row['theme']}: measured {got:.4f}, the reference printed {row['ratio']}")


def test_every_pair_from_the_reference_has_its_goldens():
    labelled = {(label, appearance) for role in CONTRACT.roles for pair in role.get("pairs", [])
                for label in pair.get("ref", []) for appearance in ([pair["appearance"]] if pair.get("appearance") else ["light", "dark"])}
    golden = {(row["ref"], row["appearance"]) for row in GOLDENS}
    assert labelled == golden, (
        f"pairs without goldens: {sorted(labelled - golden)}; goldens without a pair: {sorted(golden - labelled)}")


def test_the_ratio_is_wcag_s_on_eight_bit_hex():
    """WCAG 2.2's definition, checked at its ends: black on white is 21:1, a colour on itself 1:1."""
    assert contrast.ratio("#000000", "#ffffff") == pytest.approx(21.0)
    assert contrast.ratio("#ffffff", "#000000") == pytest.approx(21.0)
    assert contrast.ratio("#777777", "#777777") == pytest.approx(1.0)
    with pytest.raises(ValueError):
        contrast.ratio("#77777780", "#ffffff")
