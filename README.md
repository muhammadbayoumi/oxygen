# Oxygen

The one reference every product reads for how it looks, and why: the closed vocabulary of
**roles** a component may name, the **design systems** mapped onto them (Supabase first, read at a
pinned commit), the **packs** a product loads, the native-first **patterns**, and the
**registers** behind every value: its source, its licence as read and where it was read, the
reason, and the owner's decision.

A product never copies a value by hand. It pins an Oxygen release, commits the files Oxygen
generates for its platform, and its checks prove those files equal Oxygen at that release. Every
product shares every value, with no difference between them, even a slight one (`decisions/0009`).

Oxygen is never developed on its own. The product session that meets a need Oxygen lacks designs
it, records it here in the same work, and the release reaches every product as a pull request the
owner merges.

## Where things are

| Path | Holds |
|---|---|
| `decisions/` | the owner's decisions Oxygen rests on, his words quoted as he wrote them, and pointers to rulings made elsewhere |
| `drafts/` | old drafts carried in as they stand (`decisions/0016`); verified and moved out part by part, never the reference as they are |
| `ledger/`, `CHANGELOG.md` | one entry per pull request, the one current version, and the changelog rendered from them |
| `schemas/oxygen/` | the schema of every Oxygen file, in the subset of JSON Schema draft-07 the standard-library validator implements, and `index.json`, which says which schema governs which files |
| `consumers/registry.json` | the one file that names products |
| `systems/supabase/` | Supabase, the first system: its pin, the files read, where its root and themes are declared, its licences as read and the decisions that admitted it (`system.json`); the reading of those files at the pin, every declaration with its line (`upstream/`); and the `NOTICE.txt` that travels with its values |
| `sources/register.json` | every outside source: where it is, its licence as the source writes it, where and when that was read, and what it governs |
| `tools/` | `oxygen.py`, the one command line, and `break_guards.py`, which breaks every guard on purpose |
| `tests/` | the guards, each with a floor so that an empty walk cannot pass; the goldens, the design reference's verified hexes, each naming the line it rests on |

Still to come for v0.1.0, in this order: the contract, the registers and the packs (`contract/`,
`dist/packs/`), then the C# output and the bootstrap every product carries (`dist/csharp/`,
`dist/tools/`). The plan is
`drafts/oxygen-design/OXYGEN-BLUEPRINT.md`, ruled by the owner on 2026-12-01 (`decisions/0006` to
`decisions/0016`).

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
