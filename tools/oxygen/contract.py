"""The contract, as one object: the roles and their pairs, the pair classes, the families with
their switch classes, the generated-name grammar and the precedence (blueprint 3.2, 3.5).

`load` reads whatever of `contract/` a tree holds, so the probe tree under `tests/fixtures/packs/`
loads through the same code as Oxygen itself; the guards then require the files Oxygen needs.
"""
from __future__ import annotations

import pathlib
import re
from dataclasses import dataclass, field

from oxygen import repo


@dataclass(frozen=True)
class Contract:
    roles: list[dict]
    classes: dict[str, dict]
    families: list[dict]
    switch_classes: dict[str, str]
    names: dict = field(default_factory=dict)
    signals: dict = field(default_factory=dict)

    def role(self, role_id: str) -> dict:
        for role in self.roles:
            if role["id"] == role_id:
                return role
        raise KeyError(role_id)

    def family_of(self, role_id: str) -> str:
        return role_id.split(".", 1)[0]


def _optional(path: pathlib.Path) -> dict:
    return repo.load_json(path) if path.is_file() else {}


def load(root: pathlib.Path = repo.ROOT) -> Contract:
    folder = pathlib.Path(root) / "contract"
    roles = repo.load_json(folder / "roles.json")
    families = repo.load_json(folder / "families.json")
    return Contract(
        roles=roles["roles"],
        classes={spec["id"]: spec for spec in roles["classes"]},
        families=families["families"],
        switch_classes=families["switch_classes"],
        names=_optional(folder / "names.json"),
        signals=_optional(folder / "signals.json"),
    )


def switch_platforms(contract: Contract) -> dict[str, list[str]]:
    """Each family's platforms that have a switch class, by family: the one shape of the switch
    classes the bootstrap carries (blueprint 5.3)."""
    return {family["id"]: sorted(family["switch"]) for family in contract.families}


def pascal(words: str) -> str:
    """`muted-foreground` -> `MutedForeground`; `brand-200` -> `Brand200`."""
    return "".join(part[:1].upper() + part[1:] for part in re.split(r"[-_]", words) if part)


def csharp_name(role_id: str, names: dict) -> str:
    """The C# member a role generates, by the grammar contract/names.json holds."""
    family, _, rest = role_id.partition(".")
    grammar = names["csharp"]
    return f"{grammar['classes'][family]}.{pascal(rest)}"


def css_name(role_id: str) -> str:
    """The CSS custom property of a role: `color.muted-foreground` -> `--color-muted-foreground`."""
    return "--" + role_id.replace(".", "-")
