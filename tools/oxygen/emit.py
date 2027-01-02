"""What one product's declaration (`oxygen.json`) asks for, holding only the looks it offers
(blueprint 4.4, 5.1 "Available, not offered").

`outputs` is what a product's `sync` runs at its pin: it refuses a declaration that fails its
schema or promises what Oxygen cannot do, then returns the text of every output the declaration
lists, by its `from`. The C# comes from the same generator as `dist/`, given only the offered packs
and the declaration's default; the adapter, the NOTICEs, the web files and the tools are `dist/`'s
own text.
"""
from __future__ import annotations

import posixpath

from oxygen import build, emit_csharp, jsonsubset, repo, web
from oxygen import declaration as declaration_rules


class EmitError(Exception):
    """A declaration refused; the message says why."""


def _notice(system: str) -> str:
    return f"notices/{system}-NOTICE.txt"


def _unmet(listed: list[dict], available: dict[str, str]) -> list[str]:
    """What a listed web file needs beside it and the product would not have. A style sheet that holds
    what a system gave it needs that system's NOTICE. A script needs what it imports, in the same
    folder under the name it imports, since a page fails on a missing one only when it runs; each `to`
    is written with `/`, because a backslash is a folder's mark on one system only."""
    places = {(entry["from"], posixpath.normpath(entry["to"])) for entry in listed}
    froms = {source for source, _ in places}
    found = []
    for source in sorted(froms):
        if not source.startswith("web/"):
            continue
        for system in web.systems(source, available[source]):
            if _notice(system) not in froms:
                found.append(f"{source} holds what {system} gave it, and outputs does not carry {_notice(system)}; "
                             f"the NOTICE travels with the values it covers")
    for source, to in sorted(places):
        if not (source.startswith("web/") and source.endswith(".js")):
            continue
        for name in web.imports(available[source]):
            needed = web.imported(source, name)
            if (needed, web.imported(to, name)) not in places:
                found.append(f"{source} imports {name}, and outputs does not put {needed} beside it")
    return found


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
    available.update({key: text for key, text in written.items() if key.startswith(("tools/", "web/"))})
    looks = {entry["from"] for entry in the_declaration["outputs"] if entry["from"].startswith("web/")} & set(available)
    drawn = {system for source in looks for system in web.systems(source, available[source])}
    available.update({_notice(system): written[_notice(system)] for system in {*offers, *drawn}})

    for entry in the_declaration["outputs"]:
        if entry["from"] not in available:
            raise EmitError(f"outputs names {entry['from']!r}, which is no output this declaration can have; "
                            f"it can have {sorted(available)}")
    unmet = _unmet(the_declaration["outputs"], available)
    if unmet:
        raise EmitError("; ".join(unmet))
    return {entry["from"]: available[entry["from"]] for entry in the_declaration["outputs"]}
