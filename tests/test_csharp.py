"""The packs as C# 7.3 data: `dist/csharp/OxygenTokens.g.cs` (blueprint 4.6, oxygen#9 row 4a).

Every expected value is read from the packs in `dist/packs/` and the index `dist/registry.json`,
never computed by the emitter under test; the floors keep an empty parse from passing.
"""
from __future__ import annotations

import dataclasses
import re

import pytest

from oxygen import build, color, contract, emit_csharp, repo

ROOT = repo.ROOT
CONTRACT = contract.load(ROOT)
NAMES = CONTRACT.names
ROLES = repo.load_json(ROOT / "contract" / "roles.json")["roles"]
REGISTRY = repo.load_json(ROOT / "dist" / "registry.json")
PATH = ROOT / "dist" / "csharp" / "OxygenTokens.g.cs"
TEXT = repo.read_text(PATH)
BLOCK = re.compile(r"public static readonly Pack (\w+) = new Pack\(\n\s+\"([^\"]+)\"")
CONSTANT = re.compile(r"(\w+): 0x([0-9A-F]{8})")

FLOOR_PACKS = 4
FLOOR_ROLES = 49


def _blocks() -> list[tuple[str, str, str]]:
    """Each pack block as (field, pack id, its text up to `));`)."""
    found = []
    for match in BLOCK.finditer(TEXT):
        end = TEXT.index("));", match.start())
        found.append((match.group(1), match.group(2), TEXT[match.start():end + 3]))
    return found


def _pack_values(pack_id: str) -> dict[str, dict]:
    pack = repo.load_json(ROOT / "dist" / "packs" / f"{pack_id}.tokens.json")
    return {f"{family}.{name}": token["$value"] for family, group in pack.items() if not family.startswith("$")
            for name, token in group.items() if not name.startswith("$")}


def _constants(block: str) -> dict[str, int]:
    pairs = CONSTANT.findall(block)
    named = [name for name, _ in pairs]
    assert len(named) == len(set(named)), f"a role is named twice: {named}"
    return {name: int(digits, 16) for name, digits in pairs}


def _by_parameter(pack_id: str) -> dict[str, dict]:
    values = _pack_values(pack_id)
    return {emit_csharp.parameter(emit_csharp.member(role["id"], NAMES)): values[role["id"]] for role in ROLES}


def test_every_argb_constant_equals_its_pack_hex():
    blocks = _blocks()
    assert len(REGISTRY["packs"]) >= FLOOR_PACKS and len(ROLES) >= FLOOR_ROLES, (REGISTRY["packs"], len(ROLES))
    assert len(blocks) == len(REGISTRY["packs"]), [block[1] for block in blocks]
    for _, pack_id, block in blocks:
        constants = _constants(block)
        expected = _by_parameter(pack_id)
        assert len(constants) >= FLOOR_ROLES and set(constants) == set(expected), (
            f"{pack_id}: missing {sorted(set(expected) - set(constants))}; "
            f"outside the contract {sorted(set(constants) - set(expected))}")
        for name, value in expected.items():
            hex_text = build.value_hex(value)
            alpha = int(hex_text[7:9], 16) if len(hex_text) == 9 else 255
            assert constants[name] == (alpha << 24) | int(hex_text[1:7], 16), (
                f"{pack_id}.{name}: 0x{constants[name]:08X} in the C# file, {hex_text} in the pack")


def test_a_translucent_role_keeps_its_alpha_in_the_high_byte():
    translucent = 0
    for _, pack_id, block in _blocks():
        constants = _constants(block)
        for name, value in _by_parameter(pack_id).items():
            top = constants[name] >> 24
            if "alpha" in value:
                translucent += 1
                assert top == color.channel_byte(value["alpha"]) and top < 255, (pack_id, name, top)
            else:
                assert top == 255, (pack_id, name, top)
    assert translucent >= 1, "no pack has a translucent value, so the alpha byte is untested"


def test_the_members_follow_the_contract_s_grammar():
    expected = [emit_csharp.member(role["id"], NAMES) for role in ROLES]
    assert re.findall(r"public uint (\w+) \{ get; \}", TEXT) == expected
    colors = NAMES["csharp"]["classes"]["color"]
    start = TEXT.index(f"public {colors}(\n")
    constructor = TEXT[start:TEXT.index(")\n", start)]
    assert re.findall(r"uint (\w+)", constructor) == [emit_csharp.parameter(name) for name in expected]
    assert "namespace " + NAMES["csharp"]["namespace"] in TEXT.splitlines()


def test_each_pack_names_its_registry_entry():
    systems = {system["id"]: system for system in REGISTRY["systems"]}
    entries = {entry["id"]: entry for entry in REGISTRY["packs"]}
    blocks = _blocks()
    for field, pack_id, block in blocks:
        entry = entries[pack_id]
        system = systems[entry["system"]]
        theme = next(theme for theme in system["themes"] if theme["id"] == entry["theme"])
        strings = re.findall(r"\"([^\"]*)\"", block.splitlines()[1])
        assert strings == [entry["id"], entry["system"], entry["theme"], entry["appearance"],
                           system["label_key"], theme["label_key"]], (pack_id, strings)
        assert field == emit_csharp.field(pack_id)
    ordered = [entry["id"] for entry in sorted(REGISTRY["packs"], key=lambda entry: entry["id"])]
    assert [block[1] for block in blocks] == ordered
    listed = re.search(r"IReadOnlyList<Pack> All = new Pack\[\] \{ ([^}]*) \};", TEXT)
    assert listed and listed.group(1).split(", ") == [emit_csharp.field(pack_id) for pack_id in ordered]


def test_dist_has_no_default_and_no_alias():
    for name in ("DefaultSystem", "DefaultTheme", "DefaultPalette"):
        assert f"public const string {name} = null;" in TEXT, name
    assert ("public static readonly IReadOnlyDictionary<string, string> Aliases = "
            "new Dictionary<string, string>();") in TEXT


def _tokens(packs, default=None) -> str:
    found = build.compose(ROOT)
    return emit_csharp.tokens(packs if packs is not None else sorted(found.packs.values(), key=lambda pack: pack.id),
                              found.systems, found.contract, build.text_header(".cs"), default)


def test_a_default_is_written_as_given():
    text = _tokens(None, default={"system": "supabase", "theme": "follow", "palette": None})
    assert 'public const string DefaultSystem = "supabase";' in text
    assert 'public const string DefaultTheme = "follow";' in text
    assert "public const string DefaultPalette = null;" in text


def test_the_csharp_file_holds_no_system_drawing():
    assert "System.Drawing" not in TEXT


def test_the_csharp_file_is_lf_utf8_without_a_bom():
    text = build.outputs()["csharp/OxygenTokens.g.cs"]
    data = text.encode("utf-8")
    assert b"\r" not in data
    assert not data.startswith(b"\xef\xbb\xbf")
    assert text.startswith(build.text_header(".cs"))
    assert text.endswith("\n") and not text.endswith("\n\n")


def test_a_pack_with_a_palette_is_refused():
    pack = dataclasses.replace(build.compose(ROOT).packs["supabase.light"], palette="warm")
    with pytest.raises(ValueError) as refused:
        _tokens([pack])
    assert str(refused.value) == "pack supabase.light has a palette; palettes reach C# with trigger T4"


ADAPTER_PATH = ROOT / "dist" / "csharp" / "OxygenTokens.WinForms.g.cs"
ADAPTER_LINE = re.compile(r"public Color (\w+) => Color\.FromArgb\(unchecked\(\(int\)colors\.(\w+)\)\);")


def test_the_adapter_names_each_role_once():
    lines = ADAPTER_LINE.findall(repo.read_text(ADAPTER_PATH))
    assert len(lines) >= FLOOR_ROLES, f"the adapter has {len(lines)} property lines"
    assert [name for name, _ in lines] == [emit_csharp.member(role["id"], NAMES) for role in ROLES]
    for name, wrapped in lines:
        assert name == wrapped, f"{name} converts colors.{wrapped}"


def test_the_adapter_wraps_the_data_class_by_its_contract_name():
    text = repo.read_text(ADAPTER_PATH)
    assert "namespace " + NAMES["csharp"]["namespace"] in text
    assert "private readonly " + NAMES["csharp"]["classes"]["color"] + " colors;" in text
    assert "public sealed class " + emit_csharp.ADAPTER_CLASS in text


def test_the_adapter_is_lf_utf8_without_a_bom():
    text = build.outputs()["csharp/OxygenTokens.WinForms.g.cs"]
    data = text.encode("utf-8")
    assert b"\r" not in data
    assert not data.startswith(b"\xef\xbb\xbf")
    assert text.startswith(build.text_header(".cs"))
    assert text.endswith("\n") and not text.endswith("\n\n")


@pytest.mark.parametrize("hex_text, expected", [
    ("#000000", 0xFF000000),
    ("#1c1c1c", 0xFF1C1C1C),
    ("#edefee11", 0x11EDEFEE),
    ("#ffffff00", 0x00FFFFFF),
])
def test_argb_packs_alpha_red_green_blue(hex_text, expected):
    assert emit_csharp.argb(hex_text) == expected
