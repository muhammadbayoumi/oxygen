"""Every pack's colours as C# 7.3 data: `dist/csharp/OxygenTokens.g.cs` (blueprint 2.2, 4.6).

ARGB as `uint`, with no `System.Drawing`, so a WinForms product and its net8 test projects compile
Oxygen's values alike. The names come from the contract (`contract/names.json`, `contract/roles.json`),
never from this file; `build` passes the packs, the systems and the header.
"""
from __future__ import annotations

from oxygen import color, contract as contract_module

PACK_CLASS = "Pack"
REGISTRY_CLASS = "PackRegistry"
ADAPTER_CLASS = "WinFormsColors"
INDENT = "    "


def argb(hex_text: str) -> int:
    """'#rrggbb' or '#rrggbbaa' (the form `color.Color.hex` gives) as AARRGGBB, the order
    `System.Drawing.Color.FromArgb(Int32)` reads; alpha 255 when the text has none."""
    red, green, blue = (int(hex_text[start:start + 2], 16) for start in (1, 3, 5))
    alpha = int(hex_text[7:9], 16) if len(hex_text) == 9 else 255
    return (alpha << 24) | (red << 16) | (green << 8) | blue


def member(role_id: str, names: dict) -> str:
    """`color.muted-foreground` -> `MutedForeground`: the C# name after its class."""
    return contract_module.csharp_name(role_id, names).split(".", 1)[1]


def parameter(member_name: str) -> str:
    """`MutedForeground` -> `mutedForeground`."""
    return member_name[:1].lower() + member_name[1:]


def field(pack_id: str) -> str:
    """`supabase.light` -> `SupabaseLight`."""
    return contract_module.pascal(pack_id.replace(".", "-"))


def _literal(text: str | None) -> str:
    if text is None:
        return "null"
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _lines(level: int, *texts: str) -> list[str]:
    return [INDENT * level + text if text else "" for text in texts]


def _colors_class(colors: str, members: list[str]) -> list[str]:
    out = _lines(1, f"public sealed class {colors}", "{")
    out += _lines(2, f"public {colors}(")
    out += _lines(3, *(f"uint {parameter(name)}" + (")" if index == len(members) - 1 else ",")
                       for index, name in enumerate(members)))
    out += _lines(2, "{")
    out += _lines(3, *(f"{name} = {parameter(name)};" for name in members))
    out += _lines(2, "}", "")
    out += _lines(2, *(f"public uint {name} {{ get; }}" for name in members))
    out += _lines(1, "}")
    return out


def _pack_class(colors: str) -> list[str]:
    fields = [("string", "Id"), ("string", "SystemId"), ("string", "ThemeId"), ("string", "Appearance"),
              ("string", "SystemLabelKey"), ("string", "ThemeLabelKey"), (colors, "Colors")]
    signature = ", ".join(f"{kind} {parameter(name)}" for kind, name in fields)
    out = _lines(1, f"public sealed class {PACK_CLASS}", "{")
    out += _lines(2, f"public {PACK_CLASS}({signature})", "{")
    out += _lines(3, *(f"{name} = {parameter(name)};" for _, name in fields))
    out += _lines(2, "}", "")
    out += _lines(2, *(f"public {kind} {name} {{ get; }}" for kind, name in fields))
    out += _lines(1, "}")
    return out


def _pack_block(pack, system: dict, colors: str, roles: list[dict], members: list[str]) -> list[str]:
    strings = [pack.id, pack.system, pack.theme, pack.appearance, system["label_key"],
               system["themes"][pack.theme]["label_key"]]
    out = _lines(2, f"public static readonly {PACK_CLASS} {field(pack.id)} = new {PACK_CLASS}(")
    out += _lines(3, ", ".join(_literal(text) for text in strings) + ",", f"new {colors}(")
    last = len(roles) - 1
    out += _lines(4, *(f"{parameter(name)}: 0x{argb(pack.values[role['id']].hex):08X}"
                       + ("));" if index == last else ",")
                       for index, (role, name) in enumerate(zip(roles, members))))
    return out


def tokens(packs, systems, contract, header: str, default: dict | None = None) -> str:
    """The whole of `OxygenTokens.g.cs`: `header`, then the namespace, LF only, ending in one LF."""
    for pack in packs:
        if pack.palette is not None:
            raise ValueError(f"pack {pack.id} has a palette; palettes reach C# with trigger T4")
    grammar = contract.names["csharp"]
    colors = grammar["classes"]["color"]
    roles = contract.roles
    members = [member(role["id"], contract.names) for role in roles]
    by_id = {system["id"]: system for system in systems}
    ordered = sorted(packs, key=lambda pack: pack.id)
    default = default or {}

    out = [f"namespace {grammar['namespace']}", "{"]
    out += _lines(1, "using System.Collections.Generic;", "")
    out += _colors_class(colors, members) + [""]
    out += _pack_class(colors) + [""]
    out += _lines(1, f"public static class {REGISTRY_CLASS}", "{")
    out += _lines(2, *(f"public const string Default{name.capitalize()} = {_literal(default.get(name))};"
                       for name in ("system", "theme", "palette")), "")
    for pack in ordered:
        out += _pack_block(pack, by_id[pack.system], colors, roles, members) + [""]
    out += _lines(2, f"public static readonly IReadOnlyList<{PACK_CLASS}> All = new {PACK_CLASS}[] "
                     f"{{ {', '.join(field(pack.id) for pack in ordered)} }};", "")
    out += _lines(2, "public static readonly IReadOnlyDictionary<string, string> Aliases = "
                     "new Dictionary<string, string>();")
    out += _lines(1, "}")
    out += ["}"]
    return header + "\n".join(out) + "\n"


def adapter(contract, header: str) -> str:
    """The whole of `OxygenTokens.WinForms.g.cs`: `header`, then a class that turns each ARGB `uint`
    of the colour class into a `System.Drawing.Color`, one property per role, LF only, ending in one LF.
    `Color.FromArgb(Int32)` reads AARRGGBB, the order `argb` packs; `unchecked` keeps an alpha of
    0x80 or more from overflowing."""
    grammar = contract.names["csharp"]
    colors = grammar["classes"]["color"]
    members = [member(role["id"], contract.names) for role in contract.roles]
    out = [f"namespace {grammar['namespace']}", "{"]
    out += _lines(1, "using System.Drawing;", "", f"public sealed class {ADAPTER_CLASS}", "{")
    out += _lines(2, f"private readonly {colors} colors;", "", f"public {ADAPTER_CLASS}({colors} colors)", "{")
    out += _lines(3, "this.colors = colors ?? throw new System.ArgumentNullException(nameof(colors));")
    out += _lines(2, "}", "")
    out += _lines(2, *(f"public Color {name} => Color.FromArgb(unchecked((int)colors.{name}));" for name in members))
    out += _lines(1, "}")
    out += ["}"]
    return header + "\n".join(out) + "\n"
