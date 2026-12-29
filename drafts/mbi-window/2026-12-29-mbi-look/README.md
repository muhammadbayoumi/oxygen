# mbi: a third look for the window

**Status: a proposal. It admits no system and changes no pack.** Clay stays the window's
default look and Mint its second. `mbi` is a look the user picks in Settings. That the window
offers it is the owner's answer of 2026-12-29, relayed on Xadd-in#2932; his own words are still
to be quoted here before a decision is recorded.

`values.json` holds the 30 roles `mbi` sets itself, light and dark. Every other role is Clay's,
unchanged (the statuses). `measure.py` holds all of them to the contract's own pairs and to the
marks of `../2026-12-29-control-states/`, writes `ratios.md`, and fails when one reads under its
floor. `steel.json` holds the greys a drawing's steel takes in each look (rule 6).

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

6. **The steel in a drawing is grey, and each look has its own three greys** (`steel.json`): the
   bars, the ring and the spiral, in that order from strong to faint. The bars take
   `muted-foreground` and the ring `tertiary-foreground`. The spiral has no role: it is the
   faintest grey that still holds 3.1:1 on the paper and on the band over a selected zone, and
   on the concrete 3:1 in light and 3.6:1 in dark. `measure.py` holds all three looks to it.
   The greys of Clay and Mint are drawn today from Xadd-in#2945.
7. **The selection must not look like something the drawing already says in colour.** `mbi`
   breaks this today: see the open questions.

## Open questions

- **The source of the surfaces**, above.
- **A lap is blue, and so is what is selected.** In `mbi` light the selection is `#155BB5` and a
  lap is `#1F5FBF`: 1.08:1 and one hue, so a selected bar and a lap cannot be told apart by
  colour. In dark they are `#75B2FF` and `#256EDC`, 2.20:1. Clay selects in orange and Mint in
  green, so neither has the question.
  Proposed for the drawing's selection in `mbi` alone: Mint's green, `#0A844E` and `#00C573`.
  It reads 3.30:1 on the concrete in light and 8.37 in dark, and stands CIEDE2000 45 or more
  from the lap's line and 23.9 or more from the ochre, teal and magenta a user may give the
  steel (Xadd-in#2920). Clay's orange, `#AE5630` and `#D97757`, also passes, at 20.7 from the
  ochre, but it is 11 to 12 from the red `#CC0000` and `#FF6B6B`. The other choice is to keep the blue.
- **The account's letter mark.** Xadd-in#2950 draws it green, `#197C67`, in `mbi` alone. White
  on it reads 5.10:1. No source is given, and rule 2 says that nothing else has a colour of its
  own. Clay and Mint draw it in the brand's fill.

## What it takes to become a pack

- the owner's words, quoted in a decision that admits it;
- the source of the surfaces: named with its licence, or recorded as the owner's own palette by mandate;
- `systems/mbi/` with its values and map, and the packs `mbi.light` and `mbi.dark` that the build
  writes from them; the contract's pairs then guard it on every pull request, as they do Clay;
- a release, which every product receives as a pin it chooses to take.
