"""Break each guard on purpose, in a scratch copy, and name the test that catches it.

A guard nobody has seen fail is a guard nobody knows works. Each case below copies the tracked
tree into a temporary repository, breaks one thing there, runs the guards (not the process
tests), and reports which tests failed. A case fails the run when nothing catches it ("NOTHING -
THE GUARD IS BLIND", as mbi-skills@66ea77cfa59747944c95fa20246b85b5117719fa:tools/break_guards.py:82 prints) or when the guard
written for it is not among the catchers. The tree this file stands in is never written. Cases
run side by side, each in its own copy, and report in the order below.

    python -I tools/break_guards.py                every case
    python -I tools/break_guards.py --jobs 1       every case, one at a time
    python -I tools/break_guards.py --part 3/8     the third of eight parts, which together hold
                                                   every case once (CI gives each Windows machine one)
    python -I tools/break_guards.py --blind-probe  one case that breaks nothing, which must be
                                                   reported blind (tests/test_cli.py runs it)
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

TOOLS = pathlib.Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from oxygen import build, repo, scratch  # noqa: E402

ROOT = repo.ROOT


def _read(copy: pathlib.Path, relative: str):
    return json.loads((copy / relative).read_text(encoding="utf-8"))


def _write(copy: pathlib.Path, relative: str, data) -> None:
    target = copy / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    text = data if isinstance(data, str) else json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    target.write_text(text, encoding="utf-8", newline="\n")


def _decisions(copy: pathlib.Path, kind: str | None = None) -> list[str]:
    found = sorted(path.relative_to(copy).as_posix() for path in (copy / "decisions").glob("*.json"))
    return [path for path in found if kind is None or _read(copy, path)["kind"] == kind]


def _edit(copy: pathlib.Path, relative: str, change) -> None:
    data = _read(copy, relative)
    change(data)
    _write(copy, relative, data)


def _bom(copy):
    target = copy / _decisions(copy)[0]
    target.write_bytes(b"\xef\xbb\xbf" + target.read_bytes())


def _machine_path(copy):
    # Built from pieces, so that this file does not carry the thing the guard refuses.
    _write(copy, "tools/planted.txt", "ROOT = " + "C:" + "\\Users\\" + "someone" + "\\Desktop\\oxygen\n")


def _product_in_readme(copy):
    # The name comes from the registry, so that this file names no product.
    name = repo.product_names(copy)[0]
    readme = copy / "README.md"
    readme.write_text(readme.read_text(encoding="utf-8") + f"\nUsed by {name}.\n", encoding="utf-8")


def _agents_without_the_architecture(copy):
    agents = copy / repo.ARCHITECTURE_POINTER
    agents.write_text(repo.architecture_address(copy).sub("the address", agents.read_text(encoding="utf-8")),
                      encoding="utf-8")


def _rules_without_the_import(copy):
    _replaced(copy, "CLAUDE.md", "@AGENTS.md\n", "")


def _product_beside_the_architecture(copy):
    agents = copy / repo.ARCHITECTURE_POINTER
    agents.write_text(agents.read_text(encoding="utf-8") + f"\nBuilt for {repo.product_names(copy)[0]}.\n",
                      encoding="utf-8")


def _empty_registry(copy):
    _edit(copy, "consumers/registry.json", lambda data: data.update(products=[]))


def _loose_json(copy):
    _write(copy, "contract/loose.json", {"nobody": "governs this"})


def _decision_without_where(copy):
    _edit(copy, _decisions(copy, "ruling")[0], lambda data: data.pop("where"))


def _schema_outside_subset(copy):
    def change(schema):
        schema["properties"]["date"]["format"] = "date"
    _edit(copy, "schemas/oxygen/decision.schema.json", change)


def _renamed_decision(copy):
    source = copy / _decisions(copy)[-1]
    source.rename(source.with_name("9999-renamed.json"))


def _ruling_without_his_words(copy):
    def change(data):
        data.pop("words", None)
        data.pop("chose", None)
    _edit(copy, _decisions(copy, "ruling")[0], change)


def _dangling_reference(copy):
    _edit(copy, _decisions(copy, "pointer")[0], lambda data: data.update(ruled_by=["9999-missing"]))


def _short_sha(copy):
    def change(data):
        data["points_to"] = [target.replace(target.split("@", 1)[1].split(":", 1)[0],
                                            target.split("@", 1)[1][:8]) if "@" in target else target
                             for target in data["points_to"]]
    _edit(copy, _decisions(copy, "pointer")[0], change)


def _no_decisions(copy):
    for relative in _decisions(copy):
        (copy / relative).unlink()


def _gitignore_without_worktrees(copy):
    target = copy / ".gitignore"
    kept = [line for line in target.read_text(encoding="utf-8").splitlines() if line.strip() != ".claude/worktrees/"]
    target.write_text("\n".join(kept) + "\n", encoding="utf-8")


def _gitattributes_without_text_auto(copy):
    target = copy / ".gitattributes"
    kept = [line for line in target.read_text(encoding="utf-8").splitlines() if line.strip() != "* text=auto"]
    target.write_text("\n".join(kept) + "\n", encoding="utf-8")


def _changelog_by_hand(copy):
    target = copy / "CHANGELOG.md"
    target.write_text(target.read_text(encoding="utf-8") + "\n- a line typed by hand\n", encoding="utf-8")


def _version_without_entry(copy):
    _write(copy, "ledger/version.json", {"version": "9.9.9"})


SUPABASE = "systems/supabase"
READING = f"{SUPABASE}/upstream/declarations.json"
GOLDENS = "tests/fixtures/goldens/supabase.json"


def _golden_edited(copy):
    def change(data):
        data["rows"][0]["hex"] = "#fefefe"
    _edit(copy, GOLDENS, change)


def _golden_cites_another_line(copy):
    def change(data):
        row = data["rows"][0]
        path, line = row["formula"].rsplit(":", 1)
        row["formula"] = f"{path}:{int(line) + 1}"
    _edit(copy, GOLDENS, change)


def _upstream_formula_moved(copy):
    """As a re-pin would: Supabase changes --primary, and every value resting on it moves."""
    def change(data):
        for entry in data["files"]:
            for block in entry["blocks"]:
                for declared in block["declarations"]:
                    if declared["name"] == "--primary":
                        declared["value"] = declared["value"].replace("0.76", "0.70")
    _edit(copy, READING, change)


def _notice_lists_another_file(copy):
    notice = copy / SUPABASE / "NOTICE.txt"
    text = notice.read_text(encoding="utf-8")
    notice.write_text(text.replace("    packages/ui/build/css/themes/dark.css\n",
                                   "    packages/ui/build/css/themes/dark.css\n"
                                   "    packages/ui/build/css/themes/classic-dark.css\n", 1), encoding="utf-8")


def _system_repinned_alone(copy):
    def change(data):
        data["upstream"]["commit"] = "0" * 40
    _edit(copy, f"{SUPABASE}/system.json", change)


def _scrapex_pin_moved(copy):
    def change(data):
        for row in data["sources"]:
            if row["id"] == "scrapex-supabase-pin":
                row["records"] = "1" * 40
    _edit(copy, "sources/register.json", change)


def _system_without_admission(copy):
    _edit(copy, f"{SUPABASE}/system.json", lambda data: data.update(admitted_by=["9999-never-ruled"]))


def _light_declares_warning_default(copy):
    def change(data):
        for entry in data["files"]:
            if entry["path"].endswith("themes/light.css"):
                entry["blocks"][0]["declarations"].append(
                    {"name": "--warning-default", "value": "30.3deg 80.3% 47.8%", "line": 999})
    _edit(copy, READING, change)


ROLES = "contract/roles.json"
MANDATES = "sources/mandates.json"
REGISTRY = "dist/registry.json"
LIGHT_PACK = "dist/packs/supabase.light.tokens.json"
CONTRAST_GOLDENS = "tests/fixtures/goldens/contrast.json"
DECLARATIONS = "tests/fixtures/declarations"
PROBES = "tests/fixtures/packs"


def _first_role_with_pairs(data):
    return next(role for role in data["roles"] if role.get("pairs"))


def _contract_without_pairs(copy):
    def change(data):
        for role in data["roles"]:
            role.pop("pairs", None)
    _edit(copy, ROLES, change)


def _role_twice(copy):
    _edit(copy, ROLES, lambda data: data["roles"].append(dict(data["roles"][1])))


def _meaning_without_its_line(copy):
    def change(data):
        role = data["roles"][0]
        role["meaning"] = role["meaning"].split(" (", 1)[0] + "."
    _edit(copy, ROLES, change)


def _pair_on_no_role(copy):
    _edit(copy, ROLES, lambda data: _first_role_with_pairs(data)["pairs"][0].update(on=["color.nowhere"]))


def _pair_twice(copy):
    def change(data):
        pairs = _first_role_with_pairs(data)["pairs"]
        pairs.append(dict(pairs[0]))
    _edit(copy, ROLES, change)


def _class_without_decision(copy):
    _edit(copy, ROLES, lambda data: data["classes"][0].update(decided_by="9999-never-ruled"))


def _two_roles_one_name(copy):
    """`color.brand200` and `color.brand-200` both generate `ThemeColors.Brand200`."""
    def change(data):
        twin = dict(next(role for role in data["roles"] if role["id"] == "color.brand-200"))
        twin["id"] = "color.brand200"
        twin.pop("pairs", None)
        data["roles"].append(twin)
    _edit(copy, ROLES, change)


def _switch_class_unknown(copy):
    def change(data):
        family = data["families"][0]
        family["switch"][sorted(family["switch"])[0]]["native"] = "sometimes"
    _edit(copy, "contract/families.json", change)


def _precedence_reordered(copy):
    def change(data):
        rules = data["precedence"]
        rules[1], rules[2] = rules[2], rules[1]
    _edit(copy, "contract/signals.json", change)


def _contract_file_without_comment(copy):
    _edit(copy, "contract/names.json", lambda data: data.pop("$comment"))


def _gaps_emptied(copy):
    _edit(copy, "sources/gaps.json", lambda data: data.update(gaps=data["gaps"][:1]))


def _source_twice(copy):
    _edit(copy, "sources/register.json", lambda data: data["sources"].append(dict(data["sources"][0])))


def _gap_without_its_words(copy):
    _edit(copy, "sources/gaps.json", lambda data: data["gaps"][0].update(snippets=[]))


def _part_governed_twice(copy):
    _edit(copy, "sources/precedence.json", lambda data: data["parts"].append(dict(data["parts"][0])))


def _system_without_governing_source(copy):
    _edit(copy, "sources/precedence.json", lambda data: data.update(
        parts=[row for row in data["parts"] if row["scope"] != "system:supabase"]))


def _dtcg_hash_dropped(copy):
    def change(data):
        for row in data["sources"]:
            if row["location"].endswith("/format.json"):
                row.pop("sha256", None)
    _edit(copy, "sources/register.json", change)


def _packs_gone(copy):
    for path in (copy / "dist" / "packs").glob("*.tokens.json"):
        path.unlink()


def _mandate_for_no_role(copy):
    def change(data):
        row = dict(data["mandates"][0])
        row.update(id="supabase-light-nowhere", role="color.nowhere")
        data["mandates"].append(row)
    _edit(copy, MANDATES, change)


def _pack_edited_by_hand(copy):
    _edit(copy, LIGHT_PACK, lambda data: data["color"]["background"]["$value"].update(hex="#fefefe"))


def _api_edited_by_hand(copy):
    _edit(copy, "dist/api.json", lambda data: data["roles"].pop("color.background"))


def _csharp_argb_edited_by_hand(copy):
    relative = "dist/csharp/OxygenTokens.g.cs"
    text = (copy / relative).read_text(encoding="utf-8")
    _write(copy, relative, re.sub(r"(background: 0x)[0-9A-F]{8}", r"\g<1>12345678", text, count=1))


def _notice_differs(copy):
    relative = "dist/notices/supabase-NOTICE.txt"
    _write(copy, relative, (copy / relative).read_text(encoding="utf-8") + "Edited by hand.\n")


def _adapter_crossed(copy):
    relative = "dist/csharp/OxygenTokens.WinForms.g.cs"
    text = (copy / relative).read_text(encoding="utf-8")
    assert text.count("(int)colors.Background)") == 1, "the adapter converts Background more or less than once"
    _write(copy, relative, text.replace("(int)colors.Background)", "(int)colors.Foreground)"))


def _bootstrap_rules_edited(copy):
    relative = "dist/tools/oxygen_pin.py"
    lines = (copy / relative).read_text(encoding="utf-8").split("\n")
    rules = [number for number, line in enumerate(lines) if line.startswith("RULES = json.loads(")]
    assert len(rules) == 1, "the bootstrap holds its rules line more or less than once"
    assert "winforms-net48" in lines[rules[0]], "the bootstrap's rules name no winforms-net48"
    lines[rules[0]] = lines[rules[0]].replace("winforms-net48", "winforms-net47", 1)
    _write(copy, relative, "\n".join(lines))


def _generated_header_dropped(copy):
    _edit(copy, REGISTRY, lambda data: data.update({"$comment": "Typed by hand."}))


def _pack_with_a_role_outside_the_contract(copy):
    _edit(copy, LIGHT_PACK, lambda data: data["color"].update(nowhere=dict(data["color"]["background"])))


def _value_without_provenance(copy):
    _edit(copy, LIGHT_PACK, lambda data: data["color"]["background"]["$extensions"][build.EXTENSION_KEY].update(
        provenance="typed"))


def _reference_in_a_pack(copy):
    _edit(copy, LIGHT_PACK, lambda data: data["color"]["background"].update({"$value": "{color.foreground}"}))


def _registry_lists_another_system(copy):
    def change(data):
        twin = dict(data["systems"][0])
        twin["id"] = "nowhere"
        data["systems"].append(twin)
    _edit(copy, REGISTRY, change)


def _probe_in_dist(copy):
    probe = sorted((copy / PROBES / "systems").glob("*/system.json"))[0].parent.name

    def change(data):
        twin = dict(data["packs"][0])
        twin.update(id=f"{probe}.{twin['theme']}", system=probe)
        data["packs"].append(twin)
    _edit(copy, REGISTRY, change)


def _map_missing_a_role(copy):
    _edit(copy, f"{SUPABASE}/map.json", lambda data: data["rows"].pop())


def _map_rests_on_another_line(copy):
    def change(data):
        path, line = data["rows"][0]["rests_on"][0].rsplit(":", 1)
        data["rows"][0]["rests_on"][0] = f"{path}:{int(line) + 1}"
    _edit(copy, f"{SUPABASE}/map.json", change)


def _appearances_swapped(copy):
    def change(data):
        for spec in data["themes"].values():
            spec["appearance"] = "dark" if spec["appearance"] == "light" else "light"
    _edit(copy, f"{SUPABASE}/system.json", change)


def _mandate_stale(copy):
    _edit(copy, MANDATES, lambda data: data["mandates"][0].update(replaces="#000000"))


def _mandate_moves_nothing(copy):
    def change(data):
        row = data["mandates"][0]
        row["value"] = build.dtcg_value(build.system_values(copy, row["system"], row["theme"])[row["role"]])
        row.pop("composition", None)
    _edit(copy, MANDATES, change)


def _mandate_borrows_another_value(copy):
    def change(data):
        row = next(row for row in data["mandates"] if row.get("composition"))
        row["composition"] = "color.foreground"
    _edit(copy, MANDATES, change)


def _mandated_roles_off_the_record(copy):
    _edit(copy, REGISTRY, lambda data: data["systems"][0]["mandated"][sorted(data["systems"][0]["mandated"])[0]].pop())


def _ring_mandates_withdrawn(copy):
    _edit(copy, MANDATES, lambda data: data.update(
        mandates=[row for row in data["mandates"] if row["role"] != "color.ring"]))


def _decorative_class_asserted(copy):
    def change(data):
        for spec in data["classes"]:
            if spec["floor"] is None:
                spec["floor"] = 3
    _edit(copy, ROLES, change)


def _backdrop_ends_translucent(copy):
    packs = list(build.compose(copy).packs.values())
    translucent = next(role for role in sorted(packs[0].values)
                       if all(pack.values[role].alpha != 1 for pack in packs))
    _edit(copy, ROLES, lambda data: _first_role_with_pairs(data)["pairs"][0].update(on=[translucent]))


def _contrast_goldens_emptied(copy):
    _edit(copy, CONTRAST_GOLDENS, lambda data: data.update(rows=data["rows"][:10]))


def _contrast_golden_edited(copy):
    def change(data):
        row = data["rows"][0]
        decimals = len(row["ratio"].split(".")[1])
        row["ratio"] = f"{float(row['ratio']) - 1:.{decimals}f}"
    _edit(copy, CONTRAST_GOLDENS, change)


def _contrast_golden_dropped(copy):
    _edit(copy, CONTRAST_GOLDENS, lambda data: data["rows"].pop())


def _declaration_fixtures_gone(copy):
    for path in sorted((copy / DECLARATIONS / "invalid").glob("*.json"))[2:]:
        path.unlink()


def _invalid_declaration_filed_as_valid(copy):
    source = sorted((copy / DECLARATIONS / "invalid").glob("*.json"))[0]
    _write(copy, f"{DECLARATIONS}/valid/{source.name}", source.read_text(encoding="utf-8"))


def _valid_declaration_filed_as_invalid(copy):
    source = sorted((copy / DECLARATIONS / "valid").glob("*.json"))[-1]
    case = _read(copy, source.relative_to(copy).as_posix())
    case["because"] = "nothing: it is valid"
    _write(copy, f"{DECLARATIONS}/invalid/{source.name}", case)


def _probe_palettes_mended(copy):
    """The palette that reaches outside colour loses what it reaches for."""
    for path in sorted((copy / PROBES / "palettes").glob("*/*.tokens.json")):
        relative = path.relative_to(copy).as_posix()
        _edit(copy, relative, lambda data: [data.pop(key) for key in list(data)
                                            if not key.startswith("$") and key != "color"])


CLAY = "systems/clay"


def _clay_fill_for_a_mapped_role(copy):
    """Clay's map gains a row for a role its fills already fill."""
    _edit(copy, f"{CLAY}/map.json", lambda data: data["rows"].append(
        {"role": "color.tertiary", "upstream": "color-border-tertiary",
         "rests_on": ["claude-mcp-apps-theme#color-border-tertiary"]}))


def _clay_fill_without_its_gap(copy):
    def change(data):
        for theme in ("light", "dark"):
            data[theme]["color"]["tertiary"]["$extensions"][build.EXTENSION_KEY]["gap"] = "no-such-gap"
    _edit(copy, f"{CLAY}/fills.tokens.json", change)


def _clay_reading_edited(copy):
    """A value of the reading moves, and the page's own words beside it do not."""
    def change(data):
        token = data["light"]["color-text-tertiary"]
        token["$value"] = {"colorSpace": "srgb", "components": [0.4, 0.4, 0.4], "hex": "#666666"}
    _edit(copy, f"{CLAY}/published.tokens.json", change)


def _clay_row_on_an_unpublished_name(copy):
    def change(data):
        row = next(row for row in data["rows"] if row["role"] == "color.border")
        row["upstream"] = "color-border-quaternary"
        row["rests_on"] = ["claude-mcp-apps-theme#color-border-quaternary"]
    _edit(copy, f"{CLAY}/map.json", change)


def _mint_label_moved(copy):
    """Supabase's label on the brand fill rests on another of its names, so Mint's value moves."""
    def change(data):
        row = next(row for row in data["rows"] if row["role"] == "color.brand-fill-foreground")
        row["upstream"] = "--muted-foreground"
    _edit(copy, f"{SUPABASE}/map.json", change)


def _clay_success_moved(copy):
    """Clay's success role rests on another of the theme's greens, so it is no longer the owner's."""
    def change(data):
        row = next(row for row in data["rows"] if row["role"] == "color.success")
        row["upstream"] = "color-border-success"
        row["rests_on"] = ["claude-mcp-apps-theme#color-border-success"]
    _edit(copy, "systems/clay/map.json", change)


def _clay_canvas_mandate_dropped(copy):
    _edit(copy, MANDATES, lambda data: data.update(
        mandates=[row for row in data["mandates"] if row["id"] != "clay-light-background"]))


def _mbi_grey_edited(copy):
    """A grey of mbi's reading moves, and Fluent's own text beside it does not."""
    def change(data):
        data["dark"]["SystemFillColorSolidNeutral"]["$value"].update(components=[0.6, 0.6, 0.6], hex="#999999")
    _edit(copy, "systems/mbi/published.tokens.json", change)


def _mbi_status_moved(copy):
    """mbi's warning rests on another of the theme's colours, so it no longer reads as Clay's."""
    def change(data):
        row = next(row for row in data["rows"] if row["role"] == "color.warning")
        row["upstream"] = "color-border-warning"
        row["rests_on"] = ["claude-mcp-apps-theme#color-border-warning"]
    _edit(copy, "systems/mbi/map.json", change)


def _mbi_blue_back(copy):
    """The blue comes back: the selection takes the one mbi had, in light."""
    _edit(copy, "systems/mbi/map.json", lambda data: data.update(
        rows=[row for row in data["rows"] if row["role"] != "color.brand-link"]))

    def change(data):
        for theme, hex_, parts in (("light", "#155bb5", [0.082353, 0.356863, 0.709804]), ("dark", "#ffffff", [1.0, 1.0, 1.0])):
            colours = data[theme]["color"]
            colours["brand-link"] = json.loads(json.dumps(colours["background"]))
            colours["brand-link"]["$value"] = {"colorSpace": "srgb", "components": parts, "hex": hex_}
    _edit(copy, "systems/mbi/fills.tokens.json", change)


def _mbi_licence_dropped(copy):
    path = copy / "systems/mbi/NOTICE.txt"
    text = path.read_text(encoding="utf-8")
    path.write_text(text[:text.index("The licence of the first source")], encoding="utf-8", newline="\n")


def _rule_edited(copy, rule: str, old: str, new: str):
    def change(data):
        row = next(row for row in data["rules"] if row["id"] == rule)
        assert old in row["rule"], (rule, old)
        row["rule"] = row["rule"].replace(old, new)
    _edit(copy, MANDATES, change)


def _bar_ratio_raised(copy):
    _rule_edited(copy, "app-window-current-row-bar", "4.06:1 to", "5.06:1 to")


def _lap_too_dark(copy):
    """A lap dark enough to hide the spiral drawn over it, named the same everywhere."""
    _rule_edited(copy, "drawing-lap-grey", "#707070", "#303030")
    _edit(copy, "decisions/0041-drawing-lap-grey.json",
          lambda data: data.update(ruled=data["ruled"].replace("#707070", "#303030")))
    _edit(copy, "drafts/mbi-window/2026-12-29-mbi-look/steel.json",
          lambda data: [row.update(lap="#303030") for row in data.values()])


def _pressed_icon_faint(copy):
    """Clay's muted-foreground pack value is too faint for a pressed button's icon."""
    def change(data):
        data["color"]["muted-foreground"]["$value"] = {"colorSpace": "srgb", "components": [0.6, 0.6, 0.6], "hex": "#999999"}
    _edit(copy, "dist/packs/clay.light.tokens.json", change)


def _rule_without_its_decision(copy):
    _edit(copy, MANDATES, lambda data: data["rules"][0].update(decision="0999-no-such-decision"))


def _rule_sharing_a_mandate_s_id(copy):
    _edit(copy, MANDATES, lambda data: data["rules"][0].update(id=data["mandates"][0]["id"]))


def _title_bar_rule_dropped(copy):
    _edit(copy, MANDATES, lambda data: data.update(
        rules=[row for row in data["rules"] if row["id"] != "app-window-draws-its-title-bar"]))


def _clay_pressed_ratio_raised(copy):
    _edit(copy, "decisions/0033-app-window-main-action-from-the-pack.json",
          lambda data: data.update(ruled=data["ruled"].replace("reads 4.40:1", "reads 4.60:1")))


def _rule_carrying_a_role(copy):
    _edit(copy, MANDATES, lambda data: data["rules"][0].update(role="color.ring"))


def _system_read_and_published(copy):
    _edit(copy, f"{SUPABASE}/system.json", lambda data: data.update(published="published.tokens.json"))


def _probe_fill_mapped(copy):
    _edit(copy, f"{PROBES}/systems/epsilon/map.json", lambda data: data["rows"].append(
        {"role": "color.text", "upstream": "color.text"}))


HARNESS_NET48 = "tests/csharp/net48/Oxygen.Net48.csproj"


def _harness_drops_a_file(copy):
    target = copy / HARNESS_NET48
    lines = target.read_text(encoding="utf-8").splitlines()
    kept = [line for line in lines if "OxygenTokens.WinForms.g.cs" not in line]
    assert len(lines) - len(kept) == 1
    target.write_text("\n".join(kept) + "\n", encoding="utf-8", newline="\n")


def _harness_language_raised(copy):
    target = copy / HARNESS_NET48
    text = target.read_text(encoding="utf-8")
    assert text.count("<LangVersion>7.3</LangVersion>") == 1
    target.write_text(text.replace("<LangVersion>7.3</LangVersion>", "<LangVersion>8.0</LangVersion>"),
                      encoding="utf-8", newline="\n")


PROBE_SHEET = "web/probe/one.css"


def _replaced(copy, relative: str, old: str, new: str) -> None:
    text = (copy / relative).read_text(encoding="utf-8")
    assert text.count(old) == 1, f"{relative} holds {old!r} more or less than once"
    _write(copy, relative, text.replace(old, new))


def _web_file_edited_in_dist(copy):
    _write(copy, PROBE_SHEET, ".probe { color: var(--color-foreground); }\n")
    build.write(copy)
    _replaced(copy, "dist/" + PROBE_SHEET, "--color-foreground", "--color-background")


def _web_header_without_its_end(copy):
    _replaced(copy, "tools/oxygen/build.py", 'COMMENT_END = {".css": " */"}', "COMMENT_END = {}")


def _css_name_edited_by_hand(copy):
    _edit(copy, "dist/api.json", lambda data: data["names"]["css"].update({"color.background": "--color-ground"}))


def _css_name_of_another_grammar(copy):
    _edit(copy, "contract/names.json", lambda data: data["css"]["examples"].update(
        {"color.brand-200": "--color-brand200"}))


def _web_file_with_a_colour(copy):
    _write(copy, PROBE_SHEET, ".probe { color: #fff; }\n")


def _look_of_a_pack_that_is_not_there(copy):
    _replaced(copy, "web/looks/button.css", '[data-theme="supabase.dark"]', '[data-theme="supabase.drak"]')


def _look_under_the_root(copy):
    _replaced(copy, "web/looks/button.css", ':root[data-theme="supabase.dark"]', ':root [data-theme="supabase.dark"]')


def _mix_of_two_roles(copy):
    _replaced(copy, "web/controls/button.css", "var(--color-accent) 67%, transparent)", "var(--color-accent) 67%, var(--color-card))")


def _look_that_holds_more_than_variables(copy):
    _replaced(copy, "web/looks/button.css", "  --button-corner: 8px; ", "  border-radius: 8px; ")


def _look_drawn_in_a_control(copy):
    _replaced(copy, "web/controls/button.css", ".button svg {", ':root[data-theme="clay.dark"] .button svg {')


def _look_without_its_notice_let_through(copy):
    _replaced(copy, "tools/oxygen/emit.py", "for system in web.systems(source, available[source]):", "for system in ():")


def _notice_without_a_moved_value(copy):
    _replaced(copy, "systems/supabase/NOTICE.txt", "       color.warning, light: #ca8a10 is #c08100 (decisions/0019)\n", "")


def _web_file_taken_away(copy):
    (copy / "web/controls/button.js").unlink()


def _browser_tests_not_run(copy):
    _replaced(copy, ".github/workflows/ci.yml", "        run: dotnet test tests/web/", "        # run: dotnet test tests/web/")


def _case_in_no_part(copy):
    # Built from pieces, because this file is the one the break edits.
    _replaced(copy, "tools/break_guards.py", "cases[number - 1" + "::total]", "cases[number::total]")


def _part_that_does_not_exist_let_through(copy):
    _replaced(copy, "tools/break_guards.py", " or int(found[1])" + " > int(found[2])", "")


def _part_not_given_to_the_run(copy):
    _replaced(copy, "tools/break_guards.py", "in_part(CASES, " + "args.part)", "in_part(CASES, (1, args.part[1]))")


def _first_part_when_none_is_named(copy):
    _replaced(copy, "tools/break_guards.py", "type=part, " + "default=(1, 1)", "type=part, default=(1, 8)")


def _machine_that_skips_its_part(copy):
    _replaced(copy, ".github/workflows/ci.yml", "      - name: One part of the guards broken on purpose\n",
              '      - name: One part of the guards broken on purpose\n        "if": matrix.part != 8\n')


def _more_machines_than_parts(copy):
    _replaced(copy, ".github/workflows/ci.yml", "        part: [1, 2, 3, 4, 5, 6, 7, 8]\n",
              "        part: [1, 2, 3, 4, 5, 6, 7, 8]\n\n        replica: [1, 2]\n")


def _part_without_a_machine(copy):
    _replaced(copy, ".github/workflows/ci.yml", "part: [1, 2, 3, 4, 5, 6, 7, 8]", "part: [1, 2, 3, 4, 5, 6, 7, 7]")


def _guards_not_broken_on_ubuntu(copy):
    _replaced(copy, ".github/workflows/ci.yml", "        run: python -I tools/break_guards.py\n",
              "        run: python -I tools/break_guards.py --blind-probe || true\n")


def _script_without_its_import_let_through(copy):
    _replaced(copy, "tools/oxygen/emit.py", "    if unmet:\n", "    if False:\n")


CASES = [
    ("a UTF-8 BOM on a decision", _bom,
     "test_no_tracked_file_starts_with_a_byte_order_mark"),
    ("a path inside one machine's user profile, in a tool", _machine_path,
     "test_nothing_outside_drafts_names_a_path_on_one_machine"),
    ("a product named in the README", _product_in_readme,
     "test_no_product_is_named_outside_its_exemptions"),
    ("a product named in AGENTS.md beside the one address", _product_beside_the_architecture,
     "test_no_product_is_named_outside_its_exemptions"),
    ("AGENTS.md without the architecture's address", _agents_without_the_architecture,
     "test_every_agent_is_sent_to_the_platform_architecture"),
    ("CLAUDE.md without its import of AGENTS.md", _rules_without_the_import,
     "test_every_agent_is_sent_to_the_platform_architecture"),
    ("the registry names no product", _empty_registry,
     "test_no_product_is_named_outside_its_exemptions"),
    ("a JSON file no schema governs", _loose_json,
     "test_every_json_file_is_governed_by_exactly_one_schema"),
    ("a ruling without where he said it", _decision_without_where,
     "test_every_governed_file_validates_against_its_schema"),
    ("a schema keyword outside the validator's subset", _schema_outside_subset,
     "test_every_schema_stays_inside_the_subset_the_validator_implements"),
    ("a decision whose id is not its file name", _renamed_decision,
     "test_decision_ids_are_their_file_names_and_unique"),
    ("a ruling with neither his words nor his choice", _ruling_without_his_words,
     "test_every_ruling_quotes_him_or_names_his_choice_and_every_pointer_points"),
    ("a decision that refers to one that does not exist", _dangling_reference,
     "test_every_reference_between_decisions_resolves"),
    ("a pointer citing a short sha", _short_sha,
     "test_every_pointer_cites_its_original_pinned_or_by_url"),
    ("every decision moved away", _no_decisions,
     "test_the_guards_see_the_repository"),
    ("`.claude/worktrees/` dropped from .gitignore", _gitignore_without_worktrees,
     "test_git_normalises_line_endings_and_ignores_worktrees"),
    ("`* text=auto` dropped from .gitattributes", _gitattributes_without_text_auto,
     "test_git_normalises_line_endings_and_ignores_worktrees"),
    ("CHANGELOG.md edited by hand", _changelog_by_hand,
     "test_the_changelog_is_its_rendering_and_says_it_is_generated"),
    ("the version moved without an entry", _version_without_entry,
     "test_the_version_is_the_one_the_ledger_implies"),
    ("a golden's hex edited", _golden_edited,
     "test_every_derived_role_equals_the_reference"),
    ("a golden citing another line than the reading's", _golden_cites_another_line,
     "test_every_golden_describes_itself_and_cites_the_line_it_rests_on"),
    ("an upstream formula moved in the reading", _upstream_formula_moved,
     "test_every_derived_role_equals_the_reference"),
    ("the NOTICE listing a file the reader does not read", _notice_lists_another_file,
     "test_the_notice_lists_exactly_the_files_read"),
    ("system.json re-pinned without the reading or the NOTICE", _system_repinned_alone,
     "test_one_pin_everywhere"),
    ("ScrapeX's recorded pin moved away from Oxygen's", _scrapex_pin_moved,
     "test_scrapex_reads_supabase_at_the_same_pin"),
    ("a system naming a decision that does not exist", _system_without_admission,
     "test_every_system_names_the_decisions_that_admitted_it"),
    ("light declaring the --warning-default it comments out", _light_declares_warning_default,
     "test_light_declares_no_warning_default"),
    ("a contract with no pair", _contract_without_pairs,
     "test_the_contract_guards_see_the_contract"),
    ("a role defined twice", _role_twice,
     "test_role_ids_are_unique_and_carry_their_family"),
    ("a role's meaning that cites no line at the pin", _meaning_without_its_line,
     "test_every_role_says_what_it_means_and_where_its_name_comes_from"),
    ("a pair drawn on a role the contract does not hold", _pair_on_no_role,
     "test_every_pair_is_drawn_among_roles_in_a_known_class"),
    ("a pair declared twice", _pair_twice,
     "test_no_pair_is_declared_twice"),
    ("a class naming a decision that does not exist", _class_without_decision,
     "test_every_class_has_its_floor_and_its_source"),
    ("two roles that generate one C# name", _two_roles_one_name,
     "test_the_generated_names_are_unique_and_follow_the_grammar"),
    ("a family switched by a class that does not exist", _switch_class_unknown,
     "test_every_family_has_a_switch_class_on_every_platform_with_its_sources"),
    ("the precedence out of order", _precedence_reordered,
     "test_the_precedence_is_written_once_and_in_order"),
    ("a contract file that does not say what it holds", _contract_file_without_comment,
     "test_every_contract_file_says_what_it_is"),
    ("the gap register cut to one row", _gaps_emptied,
     "test_the_register_guards_see_the_registers"),
    ("a source registered twice", _source_twice,
     "test_source_ids_are_unique_and_every_licence_says_where_it_was_read"),
    ("a gap with no quoted words from its source", _gap_without_its_words,
     "test_every_gap_names_its_silence_its_source_and_who_decided"),
    ("a part governed twice", _part_governed_twice,
     "test_one_source_governs_each_part_in_each_scope"),
    ("a system with no governing source", _system_without_governing_source,
     "test_every_system_has_its_governing_source"),
    ("the DTCG schema's SHA-256 dropped from the register", _dtcg_hash_dropped,
     "test_the_dtcg_schema_is_recorded_with_its_hash"),
    ("every pack gone from dist/", _packs_gone,
     "test_the_build_sees_every_pack"),
    ("a mandate for a role the contract does not hold", _mandate_for_no_role,
     "test_the_build_refuses_nothing"),
    ("a pack in dist/ edited by hand", _pack_edited_by_hand,
     "test_dist_is_what_the_build_writes"),
    ("dist/api.json edited by hand", _api_edited_by_hand,
     "test_dist_is_what_the_build_writes"),
    ("an ARGB constant in dist/csharp edited by hand", _csharp_argb_edited_by_hand,
     "test_every_argb_constant_equals_its_pack_hex"),
    ("a NOTICE in dist/ that differs from its system's", _notice_differs,
     "test_every_notice_equals_its_system_s_file"),
    ("an adapter line that converts another role", _adapter_crossed,
     "test_the_adapter_names_each_role_once"),
    ("the rules in the bootstrap edited by hand", _bootstrap_rules_edited,
     "test_the_bootstrap_embeds_the_schema_and_the_switch_classes"),
    ("a file in dist/ that does not say it is generated", _generated_header_dropped,
     "test_every_generated_file_says_it_is_generated"),
    ("a pack holding a role outside the contract", _pack_with_a_role_outside_the_contract,
     "test_every_pack_fills_every_role_and_no_other_key"),
    ("a value whose provenance is none of the three", _value_without_provenance,
     "test_every_value_says_where_it_came_from"),
    ("a curly-brace reference in a pack", _reference_in_a_pack,
     "test_token_files_use_only_oxygen_s_dtcg_subset"),
    ("the pack index listing a system that is not admitted", _registry_lists_another_system,
     "test_the_registry_lists_every_system_and_no_other"),
    ("a probe system in the pack index", _probe_in_dist,
     "test_no_probe_reaches_dist"),
    ("a map that leaves a role unmapped", _map_missing_a_role,
     "test_the_map_fills_every_role_exactly_once"),
    ("a map row resting on another line than the reading's", _map_rests_on_another_line,
     "test_the_supabase_map_rests_on_the_reading"),
    ("the themes' appearances swapped in system.json", _appearances_swapped,
     "test_every_theme_has_the_appearance_its_file_declares"),
    ("a stale mandate", _mandate_stale,
     "test_every_mandate_names_his_decision_and_moves_a_value"),
    ("a mandate that moves nothing", _mandate_moves_nothing,
     "test_every_mandate_names_his_decision_and_moves_a_value"),
    ("a mandate claiming another role's value", _mandate_borrows_another_value,
     "test_every_mandate_names_his_decision_and_moves_a_value"),
    ("a mandated role missing from the pack index", _mandated_roles_off_the_record,
     "test_the_number_of_mandated_roles_is_on_record"),
    ("the focus ring's mandates withdrawn", _ring_mandates_withdrawn,
     "test_every_pair_meets_its_floor_in_every_pack"),
    ("the decorative class given a floor", _decorative_class_asserted,
     "test_a_decorative_pair_is_measured_and_never_asserted"),
    ("a backdrop stack that ends on a translucent role", _backdrop_ends_translucent,
     "test_a_translucent_backdrop_is_composited_and_an_opaque_one_ends_the_stack"),
    ("the contrast goldens cut to ten", _contrast_goldens_emptied,
     "test_the_goldens_are_there"),
    ("a contrast golden's ratio edited", _contrast_golden_edited,
     "test_the_gate_reproduces_the_reference"),
    ("a contrast golden dropped", _contrast_golden_dropped,
     "test_every_pair_from_the_reference_has_its_goldens"),
    ("the invalid declarations cut to two", _declaration_fixtures_gone,
     "test_the_fixtures_are_there"),
    ("an invalid declaration filed among the valid ones", _invalid_declaration_filed_as_valid,
     "test_every_valid_declaration_passes"),
    ("a valid declaration filed among the invalid ones", _valid_declaration_filed_as_invalid,
     "test_every_invalid_declaration_fails"),
    ("the probe palettes mended", _probe_palettes_mended,
     "test_a_palette_with_a_radius_key_is_refused"),
    ("a Clay fill for a role its map maps", _clay_fill_for_a_mapped_role,
     "test_the_map_fills_every_role_exactly_once"),
    ("a Clay fill naming a gap row that does not exist", _clay_fill_without_its_gap,
     "test_dist_is_what_the_build_writes"),
    ("a value of Clay's reading edited, its source's words not", _clay_reading_edited,
     "test_every_value_is_what_its_source_writes"),
    ("a Clay row resting on a name the reading lacks", _clay_row_on_an_unpublished_name,
     "test_every_row_rests_on_its_source_s_own_name"),
    ("Mint's label on the brand fill mapped to another name", _mint_label_moved,
     "test_mint_keeps_its_values_on_the_two_brand_fill_roles"),
    ("Clay's success mapped to another of its greens", _clay_success_moved,
     "test_success_is_each_system_s_own_green"),
    ("Clay's light canvas mandate dropped", _clay_canvas_mandate_dropped,
     "test_clay_s_mandates_are_the_owner_s_two"),
    ("a system both read at a pin and published", _system_read_and_published,
     "test_every_governed_file_validates_against_its_schema"),
    ("a probe fill for a role its map maps", _probe_fill_mapped,
     "test_a_gap_fill_completes_a_system_and_names_its_gap"),
    ("a rule naming a decision that does not exist", _rule_without_its_decision,
     "test_every_rule_names_his_decision_in_force"),
    ("two rows sharing one id", _rule_sharing_a_mandate_s_id,
     "test_every_rule_names_his_decision_in_force"),
    ("the title-bar rule dropped", _title_bar_rule_dropped,
     "test_the_window_pattern_s_rules_are_the_owner_s"),
    ("Clay's dark pressed ratio raised in decision 0033", _clay_pressed_ratio_raised,
     "test_clay_s_main_action_states_meet_the_floor_or_the_owner_s_word"),
    ("a grey of mbi's reading edited, Fluent's text not", _mbi_grey_edited,
     "test_every_grey_is_what_fluent_writes"),
    ("mbi's warning mapped to another of the theme's colours", _mbi_status_moved,
     "test_the_statuses_are_clay_s"),
    ("a blue back in mbi", _mbi_blue_back,
     "test_mbi_plays_from_white_to_black"),
    ("the MIT licence cut from mbi's notice", _mbi_licence_dropped,
     "test_the_notice_carries_the_mit_licence_and_names_both_sources"),
    ("the open row's bar said to read more than it does", _bar_ratio_raised,
     "test_a_control_rule_says_the_ratio_the_packs_give"),
    ("a lap in a drawing too dark for the spiral over it", _lap_too_dark,
     "test_a_lap_keeps_its_own_two_floors"),
    ("a pressed button's icon under its floor", _pressed_icon_faint,
     "test_every_control_state_keeps_its_floor"),
    ("a rule carrying a role", _rule_carrying_a_role,
     "test_every_governed_file_validates_against_its_schema"),
    ("a generated C# file the harness does not compile", _harness_drops_a_file,
     "test_every_project_compiles_every_generated_file"),
    ("the net48 harness at a later C# version", _harness_language_raised,
     "test_the_net48_project_compiles_at_csharp_7_3_against_the_reference_assemblies"),
    ("a web file in dist/ edited by hand", _web_file_edited_in_dist,
     "test_dist_is_what_the_build_writes"),
    ("a style sheet's header lines without their end", _web_header_without_its_end,
     "test_each_web_file_is_at_its_own_path_with_its_body_unchanged"),
    ("a CSS name in dist/api.json edited by hand", _css_name_edited_by_hand,
     "test_dist_is_what_the_build_writes"),
    ("a CSS name the grammar does not give", _css_name_of_another_grammar,
     "test_the_css_names_are_unique_and_follow_the_grammar"),
    ("a colour value in a web file", _web_file_with_a_colour,
     "test_every_web_file_keeps_the_rules"),
    ("a mix of two roles in a web file", _mix_of_two_roles,
     "test_every_web_file_keeps_the_rules"),
    ("a looks file that holds more than variables", _look_that_holds_more_than_variables,
     "test_every_web_file_keeps_the_rules"),
    ("a look drawn in a control's own sheet", _look_drawn_in_a_control,
     "test_every_web_file_keeps_the_rules"),
    ("a look of a pack that is not there", _look_of_a_pack_that_is_not_there,
     "test_a_looks_file_has_one_rule_for_each_pack_it_names"),
    ("a look on an element under the root", _look_under_the_root,
     "test_every_web_file_keeps_the_rules"),
    ("a look written without its system's NOTICE", _look_without_its_notice_let_through,
     "test_a_look_without_the_notice_of_what_it_holds_is_refused"),
    ("a value a mandate moved, not in the NOTICE", _notice_without_a_moved_value,
     "test_the_notice_lists_every_value_a_mandate_moved"),
    ("a web file taken away", _web_file_taken_away,
     "test_every_web_file_keeps_the_rules"),
    ("a script written without what it imports", _script_without_its_import_let_through,
     "test_a_script_without_what_it_imports_is_refused"),
    ("CI no longer runs the browser tests", _browser_tests_not_run,
     "test_ci_runs_the_browser_tests_on_windows"),
    ("a case that is in no part", _case_in_no_part, "test_the_parts_hold_every_case_once"),
    ("a part that does not exist, let through", _part_that_does_not_exist_let_through,
     "test_a_part_that_does_not_exist_is_refused"),
    ("every machine running the first part", _part_not_given_to_the_run,
     "test_a_run_breaks_the_cases_it_is_asked_for"),
    ("a run without a part that takes the first one", _first_part_when_none_is_named,
     "test_a_run_breaks_the_cases_it_is_asked_for"),
    ("a Windows machine that skips its part", _machine_that_skips_its_part,
     "test_ci_breaks_every_guard_on_windows"),
    ("more Windows machines than parts", _more_machines_than_parts,
     "test_ci_breaks_every_guard_on_windows"),
    ("a part that no Windows machine runs", _part_without_a_machine,
     "test_ci_breaks_every_guard_on_windows"),
    ("CI no longer breaks the guards on Ubuntu", _guards_not_broken_on_ubuntu,
     "test_ci_breaks_every_guard_on_ubuntu"),
]
BLIND_PROBE = ("a change that breaks nothing (the blind probe)", lambda copy: None, None)


# The guards' own Python, told to write UTF-8, because `run_guards` reads UTF-8. Without it Windows
# writes its ANSI code page, and one "×" from a rule's text in a failure ends the reading.
GUARDS_PYTHON = (sys.executable, "-I", "-X", "utf8")


def run_guards(copy: pathlib.Path) -> tuple[int, list[str]]:
    # A file that fails at collection stops pytest before any guard runs, its own or any other
    # file's; with this flag the other files still run, and that file is reported by its path.
    result = subprocess.run(
        [*GUARDS_PYTHON, "-m", "pytest", "tests", "-q", "-p", "no:cacheprovider",
         "-m", "not process", "--tb=no", "-rfE", "--continue-on-collection-errors"],
        cwd=copy, capture_output=True, text=True, encoding="utf-8")
    caught = []
    for line in result.stdout.splitlines():
        if line.startswith(("FAILED ", "ERROR ")):
            name = line.split(" ", 1)[1].split(" - ", 1)[0]
            caught.append(name.split("::", 1)[-1].split("[", 1)[0])
    return result.returncode, sorted(set(caught))


def run_case(folder: pathlib.Path, number: int, case) -> tuple[str, str | None, int, list[str]]:
    """One case in its own copy, so cases can run side by side without seeing each other."""
    what, breaks, expected = case
    copy = scratch.copy_tracked(ROOT, folder / f"case-{number}")
    breaks(copy)
    scratch.stage(copy)
    code, caught = run_guards(copy)
    return what, expected, code, caught


def part(text: str) -> tuple[int, int]:
    """`3/8` is the third of eight parts."""
    found = re.fullmatch(r"([1-9][0-9]*)/([1-9][0-9]*)", text)
    if found is None or int(found[1]) > int(found[2]):
        raise argparse.ArgumentTypeError(f"{text!r} is not a part, such as 3/8")
    return int(found[1]), int(found[2])


def in_part(cases: list, chosen: tuple[int, int]) -> list:
    """Every n-th case: the parts hold each case once, and their sizes differ by one at most."""
    number, total = chosen
    return cases[number - 1::total]


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Break each guard on purpose in a scratch copy.")
    which = parser.add_mutually_exclusive_group()
    which.add_argument("--blind-probe", action="store_true",
                       help="run only a case that breaks nothing; it must be reported blind")
    which.add_argument("--part", type=part, default=(1, 1), metavar="N/M",
                       help="run the N-th of M parts of the cases (default: every case)")
    parser.add_argument("--jobs", type=int, default=min(8, os.cpu_count() or 1),
                        help="cases run side by side, each in its own copy (default: the processors, at most 8)")
    args = parser.parse_args(argv)
    cases = [BLIND_PROBE] if args.blind_probe else in_part(CASES, args.part)
    if args.part[1] > 1:
        print(f"part {args.part[0]} of {args.part[1]}: {len(cases)} of {len(CASES)} cases", flush=True)
    failures = 0
    with tempfile.TemporaryDirectory(prefix="oxygen-break-", ignore_cleanup_errors=True) as temporary:
        folder = pathlib.Path(temporary)
        clean = scratch.copy_tracked(ROOT, folder / "clean")
        code, caught = run_guards(clean)
        if code != 0:
            print(f"the unbroken copy already fails ({caught}); fix that first")
            return 1
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.jobs)) as pool:
            # map() hands the results back in the order of the cases, whatever order they finish in.
            for what, expected, code, caught in pool.map(lambda numbered: run_case(folder, *numbered),
                                                         enumerate(cases, start=1)):
                print(f"  break: {what}", flush=True)
                if not caught:
                    print(f"    exit={code}  caught by: NOTHING - THE GUARD IS BLIND", flush=True)
                    failures += 1
                elif expected not in caught:
                    print(f"    exit={code}  caught by: {', '.join(caught)}; NOT BY {expected}", flush=True)
                    failures += 1
                else:
                    print(f"    exit={code}  caught by: {', '.join(caught)}", flush=True)
    print(f"\n{len(cases)} cases, {failures} not caught as they should be; "
          f"the tree this ran from was not written")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
