"""The marks of the app window's control states and of a drawing's lap, measured from the packs.

`numbers()` writes each ratio the way decisions 0039, 0040 and 0041 and their rules quote it, so
the words and the packs are held to each other by one reader (tests/test_control_states.py).
"""
from __future__ import annotations

import pathlib
import re

from oxygen import color, contrast, repo

ROOT = pathlib.Path(__file__).resolve().parents[1]
LOOKS = ("clay", "supabase", "mbi")
THEMES = ("light", "dark")
PACKS = {(look, theme): repo.load_json(ROOT / "dist" / "packs" / f"{look}.{theme}.tokens.json")["color"]
         for look in LOOKS for theme in THEMES}

PAGE = ("background",)
SIDEBAR = ("background", ("muted", .4))
ROW = (*SIDEBAR, "tertiary")
PRESSED = (*PAGE, ("accent", .67))
TRACK = {"light": ("background", "tertiary"), "dark": ("background", "muted")}
PLATE = {"light": (*TRACK["light"], "secondary"), "dark": (*TRACK["dark"], "tertiary")}

# The concrete a drawing lays under its steel: decision 0035's own two colours, at 35 % over the paper.
CONCRETE = {"light": "#938e81", "dark": "#000000"}
CONCRETE_SHARE = .35


def srgb(text: str, alpha: float = 1.0) -> color.Color:
    return color.srgb(*(int(text[at:at + 2], 16) / 255 for at in (1, 3, 5)), alpha)


def laid(pack: tuple[str, str], *stack) -> str:
    """What the eye sees of roles laid one over the other, the lowest first; ("muted", .4) is muted at 40 %."""
    shown = None
    for part in stack:
        role, share = part if isinstance(part, tuple) else (part, 1.0)
        value = PACKS[pack][role]["$value"]
        top = srgb(value["hex"], value.get("alpha", 1.0) * share)
        shown = (top if shown is None else color.composite(top, srgb(shown))).hex
    return shown


def across(mark, on) -> dict[tuple[str, str], float]:
    """The ratio of a mark over what it stands on, in every pack. A stack may differ by theme."""
    def of(stack, theme):
        return stack[theme] if isinstance(stack, dict) else stack
    return {pack: contrast.ratio(laid(pack, *of(mark, pack[1])), laid(pack, *of(on, pack[1]))) for pack in PACKS}


BAR = across((*ROW, "ring"), ROW)
FILL = across(ROW, SIDEBAR)
CHOSEN = across(PLATE, TRACK)
CHOSEN_WORD = across({theme: (*PLATE[theme], "foreground") for theme in THEMES}, PLATE)
PRESS = across((*PRESSED, "muted-foreground"), PRESSED)
PRESS_FILL = across(PRESSED, PAGE)
TITLE = across((*PAGE, "foreground"), PAGE)
LETTER = across(("primary", "primary-foreground"), ("primary",))


def main_action(share: float) -> dict[tuple[str, str], float]:
    """mbi's main action, its words on its fill at a share over the page (rule app-window-mbi-third-look)."""
    return {("mbi", theme): contrast.ratio(laid(("mbi", theme), "background", ("primary", share), "primary-foreground"),
                                           laid(("mbi", theme), "background", ("primary", share))) for theme in THEMES}


def said(ratios: dict) -> str:
    return f"{min(ratios.values()):.2f}:1 to {max(ratios.values()):.2f}:1"


def draft_laps() -> dict[tuple[str, str], str]:
    rows = repo.load_json(ROOT / "drafts" / "mbi-window" / "2026-12-29-mbi-look" / "steel.json")
    return {tuple(name.split(".")): row["lap"] for name, row in rows.items()}


NAMES = {"clay": "Clay", "supabase": "Mint", "mbi": "mbi"}
LAP = re.compile(r"(Clay|Mint|mbi) (#[0-9A-F]{6}) in light and (#[0-9A-F]{6}) in dark")


def laps_said(laps: dict) -> str:
    return "; ".join(f"{NAMES[look]} {laps[look, 'light'].upper()} in light and {laps[look, 'dark'].upper()} in dark"
                     for look in LOOKS)


def laps_in(text: str) -> dict[tuple[str, str], str]:
    """The laps a rule or a decision names, by look and theme."""
    back = {name: look for look, name in NAMES.items()}
    return {(back[name], theme): value.lower() for name, light, dark in LAP.findall(text)
            for theme, value in (("light", light), ("dark", dark))}


def concrete(pack: tuple[str, str]) -> str:
    return color.composite(srgb(CONCRETE[pack[1]], CONCRETE_SHARE), srgb(laid(pack, "background"))).hex


def hue(text: str) -> float:
    return color.srgb_to_oklch(*(int(text[at:at + 2], 16) / 255 for at in (1, 3, 5)))[2]


def apart(one: str, two: str) -> float:
    """The degrees between two hues, the short way round."""
    gap = abs(hue(one) - hue(two)) % 360
    return min(gap, 360 - gap)


def numbers() -> dict[str, str]:
    return {"BAR": said(BAR), "FILL": said(FILL), "PLATE": said(CHOSEN), "PRESS": said(PRESS),
            "PRESSFILL": said(PRESS_FILL), "TITLE": said(TITLE), "LETTER": said(LETTER),
            "MAIN": said(main_action(.9)), "MAIN80": f"{main_action(.8)['mbi', 'light']:.2f}:1",
            "LAPS": laps_said(draft_laps())}
