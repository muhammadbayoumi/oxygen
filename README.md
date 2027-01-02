# Oxygen

The one reference every product reads for how it looks, and why: the closed vocabulary of
**roles** a component may name, the **design systems** mapped onto them (Supabase, read at a pinned
commit, and Clay and mbi, published as literal values), the **packs** a product loads, the native-first **patterns**, and the
**registers** behind every value: its source, its licence as read and where it was read, the
reason, and the owner's decision.

A product never copies a value by hand. It pins an Oxygen release, commits the files Oxygen
generates for its platform, and its checks prove those files equal Oxygen at that release. Every
product shares every value, with no difference between them, even a slight one (`decisions/0009`).

Oxygen is never developed on its own. The product session that meets a need Oxygen lacks designs
it, records it here in the same work, and the release reaches every product as a pull request there,
which merges by that product's own rule.

## Where things are

| Path | Holds |
|---|---|
| `decisions/` | the owner's decisions Oxygen rests on, his words quoted as he wrote them, and pointers to rulings made elsewhere |
| `drafts/` | old drafts carried in as they stand (`decisions/0016`); verified and moved out part by part, never the reference as they are |
| `ledger/`, `CHANGELOG.md` | one entry per pull request, the one current version, and the changelog rendered from them |
| `schemas/oxygen/` | the schema of every Oxygen file, in the subset of JSON Schema draft-07 the standard-library validator implements, and `index.json`, which says which schema governs which files |
| `consumers/registry.json` | the one file that names products |
| `contract/` | the contract: the closed list of roles a component may name, each with its meaning and the line its name comes from, and the contrast pairs it is drawn in, each with its class and floor (`roles.json`); what a switch may change on each platform (`families.json`); the C# and CSS names the roles generate (`names.json`); and the order in which a product's signals choose a pack (`signals.json`) |
| `systems/supabase/` | Supabase, the first system: its pin, the files read, where its root and themes are declared, its licences as read and the decisions that admitted it (`system.json`); the reading of those files at the pin, every declaration with its line (`upstream/`); the upstream name that fills each role (`map.json`); and the `NOTICE.txt` that travels with its values |
| `systems/clay/` | Clay, the second system, published as literal values rather than read at a pin: its sources and licences as read (`system.json`); every colour its two sources publish, each beside the source's own words (`published.tokens.json`); the name that fills each role, with the source it rests on (`map.json`); the roles neither source has, each naming its gap row (`fills.tokens.json`); and its `NOTICE.txt` |
| `systems/mbi/` | mbi, the third system, published as Clay is: Fluent's greys at a commit, Clay's colours for an error, a warning and a success, and no other hue; a look a user picks in Settings, never the one a product opens in (decision 0040) |
| `sources/` | the registers: every outside source with its licence as the source writes it and where and when that was read (`register.json`); every rule a system is silent on, with the evidence and the source chosen (`gaps.json`); the one source that governs each part (`precedence.json`); and the owner's mandates, each moving one value of one theme by his decision (`mandates.json`) |
| `web/` | the CSS and JavaScript a product's page loads as they stand, which name roles and hold no system's colour (oxygen#132): each control (`controls/`), and what each pack draws of it in a way of its own (`looks/`) |
| `dist/` | what the build writes, and nothing else writes: one pack per system and theme (`packs/`), the pack index (`registry.json`), the public API a release is compared by (`api.json`), every pack as C# data a WinForms product compiles and its adapter to `System.Drawing.Color` (`csharp/`), each system's NOTICE, byte for byte (`notices/`), every file of `web/` under its header (`web/`), and the bootstrap every product carries, standard library only (`tools/oxygen_pin.py`) |
| `tools/` | `oxygen.py`, the one command line, and `break_guards.py`, which breaks every guard on purpose |
| `tests/` | the guards, each with a floor so that an empty walk cannot pass; the goldens, the design reference's verified hexes and contrast ratios, each naming the line or the row it rests on; the shared declaration fixtures; and a probe tree of small systems that proves the machinery for several looks without shipping one (`fixtures/packs/`); and the runner that tests a web file in a hidden Edge, by real keys (`web/`) |

v0.1.0 holds Oxygen's part of oxygen#9: Supabase and Clay, the two rows the window's first build
needs (the drawn title bar and Claude as the window's source), the C# output (`dist/csharp/`) and
the bootstrap every product carries (`dist/tools/`). The rows the window adds as it first draws
them, and the first product's pin, come after it. The plan is
`drafts/oxygen-design/OXYGEN-BLUEPRINT.md`,
ruled by the owner from 2026-12-01 on: the `kind: ruling` files in `decisions/` from 0006 on, whose
`supersedes` and `status` say what still holds.

## Principles

| # | Principle |
|---|---|
| P1 | One writer per piece of knowledge. Everything else is generated, stamped and compared |
| P2 | Automation checks everything and writes only through pull requests. It never merges, admits a system, rules on contrast, re-pins an upstream, or edits a file it did not generate |
| P3 | Every value has a source, every source a licence as read with where it was read, every gap a reason |
| P4 | A pack is complete or it does not exist. No role ever falls back to another system's value |
| P5 | Components read roles; products choose packs; native controls stay native |
| P6 | Products build offline. Only the checks and the update bot touch the network |
| P7 | Every hash and byte comparison normalises CRLF to LF first; generated files are LF without a BOM, and a BOM is a hand edit |
| P8 | Built for many, shipped for one: the machinery for several systems is proven by probe packs in tests, never by shipping a look nobody asked for |

Every pack meets WCAG 2.2 AA, and where a source states a rule imprecisely, Oxygen sets an exact
limit of its own and records it (`decisions/0008`).

## Working here

`CONTRIBUTING.md` holds the commands, which change with Oxygen's version, so a product's session
reads them at the product's pin. `CLAUDE.md` holds the rules a session follows inside Oxygen.
