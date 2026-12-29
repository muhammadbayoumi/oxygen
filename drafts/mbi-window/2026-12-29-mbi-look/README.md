# mbi: the study behind decisions 0040, 0041 and 0042

**Ruled on 2026-12-29.** The look is `systems/mbi/`; its rules are in `sources/mandates.json`
(app-window-mbi-third-look, app-window-mbi-white-to-black, drawing-lap-grey), and
`tests/test_mbi.py` and `tests/test_control_states.py` hold them. What stays here:

- `values.json`: the 30 roles `mbi` sets itself, light and dark, which `systems/mbi/` was written from.
  Its one grey darker than Fluent's is cited from here at a commit. The commit still shows the blue it had
  first, which decision 0042 took out.
- `steel.json`: the greys a drawing's steel takes in each look, and the one grey of a lap.
- `measure.py`: holds the values to the contract's pairs and the greys to their grounds, and writes `ratios.md`.

## What Fluent's greys changed

| role | Fluent's value | reads | taken | reads |
|---|---|---|---|---|
| `tertiary-foreground` and `border-control-hover`, light | `#8D8D8D`, its tertiary text on white | 3.32:1 on the page, floor 4.5 | `#6F6F6F` | 4.53:1 on `field` |
| `control-raised`, dark | `#373737` | the quiet words on it 4.39:1, floor 4.5 | `#333333`, one step lower in the same scale | 4.66:1 |

## The steel in a drawing

The steel is grey and each look has its own three greys: the bars, the ring and the spiral, from strong to
faint. The bars take `muted-foreground` and the ring `tertiary-foreground`. The spiral is the faintest grey
that still holds 3.1:1 on the paper and on the band over a selected zone, and on the concrete 3:1 in light and
3.6:1 in dark. A lap is a tint under the steel, `#707070` at 35 % in every look: a spiral over it reads about 2:1 to 2.5:1, as over the
blue it had.
