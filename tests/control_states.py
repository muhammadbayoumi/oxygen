"""The marks of the app window's control states and of a drawing's lap, measured from the packs.

`numbers()` writes each ratio the way decisions 0039 to 0042 and their rules quote it, so
the words and the packs are held to each other by one reader (tests/test_control_states.py).
"""
from __future__ import annotations

import pathlib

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


STEEL = {tuple(name.split(".")): row for name, row in repo.load_json(
    ROOT / "drafts" / "mbi-window" / "2026-12-29-mbi-look" / "steel.json").items()}


GREY = STEEL["mbi", "light"]["lap"]


def concrete(pack: tuple[str, str]) -> str:
    return color.composite(srgb(CONCRETE[pack[1]], CONCRETE_SHARE), srgb(laid(pack, "background"))).hex


def on_lap(pack: tuple[str, str], lap: str) -> str:
    """A lap as the eye sees it: its colour laid on the concrete at the share a drawing's areas have."""
    return color.composite(srgb(lap, CONCRETE_SHARE), srgb(concrete(pack))).hex


def lap_step(lap: str) -> dict[tuple[str, str], float]:
    return {pack: contrast.ratio(on_lap(pack, lap), concrete(pack)) for pack in PACKS}


def spiral_on_lap(lap: str) -> dict[tuple[str, str], float]:
    return {pack: contrast.ratio(STEEL[pack]["spiral"], on_lap(pack, lap)) for pack in PACKS}


def lap_edge() -> dict[tuple[str, str], float]:
    """mbi's selected lap: its edge in the selection's colour, over the lap's own grey (decision 0042)."""
    return {pack: contrast.ratio(laid(pack, "brand-link"), on_lap(pack, GREY)) for pack in PACKS if pack[0] == "mbi"}


def spiral_on_filled() -> dict[tuple[str, str], float]:
    """The spiral over a selected lap, were it filled with mbi's selection as a lap is with its grey."""
    return {pack: contrast.ratio(STEEL[pack]["spiral"], on_lap(pack, laid(pack, "brand-link")))
            for pack in PACKS if pack[0] == "mbi"}


def numbers() -> dict[str, str]:
    return {"BAR": said(BAR), "FILL": said(FILL), "PLATE": said(CHOSEN), "PRESS": said(PRESS),
            "PRESSFILL": said(PRESS_FILL), "TITLE": said(TITLE), "LETTER": said(LETTER),
            "MAIN": said(main_action(.9)), "MAIN80": said(main_action(.8)), "LAPEDGE": said(lap_edge()), "LAPFILLED": said(spiral_on_filled()),
            "LAP": GREY.upper(), "LAPSTEP": said(lap_step(GREY)), "LAPSPIRAL": said(spiral_on_lap(GREY))}
