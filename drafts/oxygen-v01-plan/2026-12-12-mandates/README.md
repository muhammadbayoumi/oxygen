# Mint's contrast choices (2026-12-12)

This page drew the four choices of PR 3 of oxygen#9. Where Mint, Supabase's own look, fails WCAG 2.2 AA, it
draws each failing value beside its candidates, in light and dark, and it lists the class of every contrast pair.

- `index.html` is the page the owner chose from on 2026-12-12. Open it in a browser. It needs no build, and it
  follows the system's light or dark.
- `build_page.py` wrote it. From the root of this repository, `python -I drafts/oxygen-v01-plan/2026-12-12-mandates/build_page.py`
  writes `index.html` beside itself, and `--figures` prints every candidate with its figures as JSON instead. Every
  figure comes from Oxygen's own build and contrast gate (`tools/oxygen/`), applied to Supabase's values at the pin.

His answers are decisions 0017 to 0020. The eight mandates they rule are in `sources/mandates.json`, and each one
points back to this page.

A rebuild today differs in one place. The page proposed to report the warning tile's edge (N19) as decorative, and
he chose to hold the edge of every icon tile to 3:1 (decision 0020). The contract now asserts N19, so a rebuilt
sheet shows it as non-text, and the text of Choice 4 no longer matches the contract it reads. The file kept here
is the page as he saw it.

The folder is a draft, and none of it is part of the contract.
