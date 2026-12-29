# mbi: a third look for the window

**Status: a proposal. It admits no system and changes no pack.** Clay stays the window's
default look and Mint its second. `mbi` is a look the user picks in Settings. That the window
offers it is the owner's answer of 2026-12-29, relayed on Xadd-in#2932; his own words are still
to be quoted here before a decision is recorded.

`values.json` holds the 30 roles `mbi` sets itself, light and dark. Every other role is Clay's,
unchanged (the statuses). `measure.py` holds all of them to the contract's own pairs and to the
marks of `../2026-12-29-control-states/`, writes `ratios.md`, and fails when one reads under its
floor.

## Where the values come from

They were written in Xadd-in#2932 by the session that built it. Its note says only that the
surfaces were "sampled from the desktop frame in both modes and the light Appearance dialog",
without naming the product. **That is not a source Oxygen can record** (P3: a source, and its
licence as read). It is an open question, below.

Three light values were under a floor, and differ here from the ones in that pull request:

| role | there | reads | here | reads |
|---|---|---|---|---|
| `tertiary-foreground`, `border-control-hover` | `#707070` | 4.46 on `field`, floor 4.5 | `#6F6F6F` | 4.53 |
| `input` | `#969696` | 2.96 on `field`, floor 3 | `#949494` | 3.03 |
| `brand-400` | `#317FDD` | 4.03 under `brand-fill-foreground`, floor 4.5 | `#155BB5` | 6.57 |

## Rules proposed

1. **What it is for.** The desktop window only, as a choice in Settings beside Clay and Mint.
   No product opens in it by default.
2. **Surfaces are neutral grey, and one blue marks what acts or is chosen**: the main action,
   links, the focus ring and the chosen state. Nothing else is blue except `border-info`.
3. **The statuses are Clay's**, so a warning reads the same in both looks.
4. **It draws controls as the other looks do.** It brings values and no control rule of its own.
5. **It holds every contrast pair of the contract**, and the marks of the four control states.

## What it takes to become a pack

- the owner's words, quoted in a decision that admits it;
- the source of the surfaces: named with its licence, or recorded as the owner's own palette by mandate;
- `systems/mbi/` with its values and map, and the packs `mbi.light` and `mbi.dark` that the build
  writes from them; the contract's pairs then guard it on every pull request, as they do Clay;
- a release, which every product receives as a pin it chooses to take.
