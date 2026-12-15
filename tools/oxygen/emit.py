"""What one product's declaration (`oxygen.json`) asks for, holding only the looks it offers
(blueprint 4.4, 5.1 "Available, not offered").

`outputs` is what a product's `sync` runs at its pin: it refuses a declaration that fails its
schema or promises what Oxygen cannot do, then returns the text of every output the declaration
lists, by its `from`. The C# comes from the same generator as `dist/`, given only the offered packs
and the declaration's default; the adapter, the NOTICEs and the tools are `dist/`'s own text.
"""
from __future__ import annotations

from oxygen import build, emit_csharp, jsonsubset, repo
from oxygen import declaration as declaration_rules


class EmitError(Exception):
    """A declaration refused; the message says why."""


def outputs(the_declaration: dict, root) -> dict[str, str]:
    """The text of every output the declaration asks for, by its `from`."""
    schema = repo.load_json(root / "schemas" / "oxygen" / "declaration.schema.json")
    errors = jsonsubset.validate(the_declaration, schema)
    if errors:
        raise EmitError("the declaration fails its schema: " + "; ".join(errors))

    written = build.outputs(root)
    found = build.compose(root)
    problems = declaration_rules.problems(the_declaration, build.registry(found), found.contract)
    if problems:
        raise EmitError("the declaration promises what Oxygen cannot do: " + "; ".join(problems))

    offers = the_declaration["offers"]
    wanted = {f"{system}.{theme}" for system, offer in offers.items() for theme in offer["themes"]}
    offered = sorted((pack for pack in found.packs.values() if pack.id in wanted), key=lambda pack: pack.id)
    available = {
        "csharp/OxygenTokens.g.cs": emit_csharp.tokens(offered, found.systems, found.contract,
                                                       build.text_header(".cs"),
                                                       default=the_declaration["default"]),
        "csharp/OxygenTokens.WinForms.g.cs": written["csharp/OxygenTokens.WinForms.g.cs"],
    }
    for system in offers:
        key = f"notices/{system}-NOTICE.txt"
        available[key] = written[key]
    available.update({key: text for key, text in written.items() if key.startswith("tools/")})

    for entry in the_declaration["outputs"]:
        if entry["from"] not in available:
            raise EmitError(f"outputs names {entry['from']!r}, which is no output this declaration can have; "
                            f"it can have {sorted(available)}")
    return {entry["from"]: available[entry["from"]] for entry in the_declaration["outputs"]}
