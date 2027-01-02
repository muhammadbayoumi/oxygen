"""The structure guards: what every file in Oxygen must be, whatever it holds.

Each guard names the failure it exists for. Each one also asserts that it found at least a
floor of things to check, because "a glob that matches nothing turns the whole file green"
(mbi-skills@66ea77cfa59747944c95fa20246b85b5117719fa:tests/test_skills.py:25-27), and `tools/break_guards.py` breaks every
guard on purpose to prove it can fail.

Test cases are read from the files themselves (the tracked tree, `schemas/oxygen/index.json`,
`consumers/registry.json`, `decisions/`), never from a list typed here a second time.
"""
from __future__ import annotations

import json
import re
import subprocess

import pytest

from oxygen import jsonsubset, repo

ROOT = repo.ROOT
TRACKED = repo.tracked_files(ROOT)
TEXT = {path: text for path in TRACKED if (text := repo.read_text(ROOT / path)) is not None}

# Floors sit below today's counts on purpose: they may fall as files are retired, never to
# nothing. Raise one when a count grows for good; never lower one to make a guard pass.
FLOOR_TRACKED = 40
FLOOR_DECISIONS = 27
FLOOR_SCHEMAS = 5

DECISIONS = sorted(path for path in TRACKED if repo.under(path, "decisions") and path.endswith(".json"))
SCHEMAS = sorted(path for path in TRACKED if repo.under(path, "schemas/oxygen") and path.endswith(".schema.json"))


def load(path: str):
    return json.loads(TEXT[path])


def test_the_guards_see_the_repository():
    assert len(TRACKED) >= FLOOR_TRACKED, (
        f"git lists {len(TRACKED)} tracked files; every guard below walks that list, so a "
        f"walk that finds almost nothing would pass silently")
    assert len(DECISIONS) >= FLOOR_DECISIONS, (
        f"found {len(DECISIONS)} files in decisions/; the decision guards are parametrised "
        f"over them")
    assert len(SCHEMAS) >= FLOOR_SCHEMAS, (
        f"found {len(SCHEMAS)} schemas in schemas/oxygen/; the schema guards are parametrised "
        f"over them")


def test_no_tracked_file_starts_with_a_byte_order_mark():
    """P7. An editor that adds a BOM changes every byte comparison and every hash after it,
    and PowerShell 5.1's `Set-Content -Encoding utf8` adds one without saying so
    (mbi-skills@66ea77cfa59747944c95fa20246b85b5117719fa:tests/test_skills.py:47-53). A BOM is a hand edit."""
    found = [path for path in TRACKED if (ROOT / path).read_bytes()[:3] == b"\xef\xbb\xbf"]
    assert not found, f"{found} start with a UTF-8 BOM; write them as UTF-8 without one"


# A path inside one Windows user profile, as cmd, PowerShell, a JSON string or Git Bash
# writes it. Ported from mbi-skills@66ea77cfa59747944c95fa20246b85b5117719fa:tests/test_skills.py:161-165.
SEP = r"(?:\\{1,2}|/)"
MACHINE_PATH = re.compile(rf"(?:[A-Za-z]:|/[a-z]){SEP}Users{SEP}[\w.\-]+{SEP}")


def test_nothing_outside_drafts_names_a_path_on_one_machine():
    """A path from one machine is true on that machine only (blueprint 2.5). The drafts are
    exempt: the owner's Decision 11 carried them in as they stand, citations and all."""
    scanned = {path: text for path, text in TEXT.items() if not repo.under(path, "drafts")}
    assert len(scanned) >= FLOOR_TRACKED // 2, (
        f"read {len(scanned)} text files outside drafts/; a walk that finds almost nothing "
        f"would pass silently")
    found = {path: MACHINE_PATH.findall(text) for path, text in scanned.items()
             if MACHINE_PATH.search(text)}
    assert not found, (
        f"{found}: a path inside one machine's user profile. Say ~ or %USERPROFILE%, or "
        f"resolve the path from the file's own location")


def test_no_product_is_named_outside_its_exemptions():
    """Oxygen holds references, never a product's facts (blueprint 2.5): a product's name in
    a portable file is true in that product and false in the next. The names come from
    `consumers/registry.json`, the one file that names products. Exempt: the registry,
    `decisions/` (they quote where the owner spoke), `drafts/` (Decision 11), the one address
    decision 0043 lets stand in AGENTS.md, and a pinned citation `Name@<sha>:path`, which stays true wherever it is read."""
    names = repo.product_names(ROOT)
    assert names, ("consumers/registry.json names no product, so this guard has nothing to "
                   "look for and would pass silently")
    scanned = {path: text for path, text in TEXT.items() if not repo.portability_exempt(path)}
    assert len(scanned) >= FLOOR_TRACKED // 2, (
        f"read {len(scanned)} portable text files; a walk that finds almost nothing would "
        f"pass silently")
    found = {}
    for path, text in scanned.items():
        if path == repo.ARCHITECTURE_POINTER:
            text = repo.architecture_address(ROOT).sub("", text)
        hits = repo.product_mentions(text, names)
        if hits:
            found[path] = hits
    assert not found, (
        f"{found}: a product named in a portable file. Say what the product needs in generic "
        f"words, or cite it pinned (Name@<40-hex sha>:path:line)")


def test_every_agent_is_sent_to_the_platform_architecture():
    """Decision 0043: AGENTS.md gives the address, for the agents that read that name, and
    CLAUDE.md imports it, because Claude Code does not read AGENTS.md beside a CLAUDE.md."""
    def rules(name):
        return re.sub(r"<!--.*?-->|^```.*?^```", "", TEXT.get(name, ""), flags=re.S | re.M)
    assert repo.architecture_address(ROOT).search(rules(repo.ARCHITECTURE_POINTER)), (
        f"{repo.ARCHITECTURE_POINTER} does not give the address {repo.ARCHITECTURE_DECISION} points to")
    assert re.search(r"^@AGENTS\.md\r?$", rules("CLAUDE.md"), re.M), "CLAUDE.md has no line `@AGENTS.md`"


def test_every_json_file_is_governed_by_exactly_one_schema():
    """A JSON file no schema governs is a file no guard reads. `schemas/oxygen/index.json` is
    the one place that says which schema governs which files."""
    index = repo.schema_index(ROOT)
    loose, doubled = [], []
    governed = 0
    for path in TRACKED:
        if not path.endswith(".json") or repo.under(path, "drafts") or repo.under(path, "tests/fixtures"):
            continue
        if path in SCHEMAS:
            continue
        matches = [rule["pattern"] for rule in index if repo.path_matches(path, rule["pattern"])]
        if not matches:
            loose.append(path)
        elif len(matches) > 1:
            doubled.append((path, matches))
        else:
            governed += 1
    assert governed >= FLOOR_DECISIONS, f"only {governed} JSON files are governed; expected more"
    assert not loose, f"{loose}: no rule in schemas/oxygen/index.json governs these files"
    assert not doubled, f"{doubled}: more than one rule governs these files"


GOVERNED = [(path, rule["schema"]) for path in TRACKED for rule in repo.schema_index(ROOT)
            if path.endswith(".json") and repo.path_matches(path, rule["pattern"])]


def test_the_schema_guard_sees_the_governed_files():
    assert len(GOVERNED) >= FLOOR_DECISIONS, (
        f"found {len(GOVERNED)} governed files; the validation below is parametrised over them")


@pytest.mark.parametrize("path,schema", GOVERNED, ids=[path for path, _ in GOVERNED])
def test_every_governed_file_validates_against_its_schema(path, schema):
    instance = load(path)
    errors = jsonsubset.validate(instance, load(f"schemas/oxygen/{schema}"))
    assert not errors, f"{path} does not satisfy schemas/oxygen/{schema}: {errors}"


@pytest.mark.parametrize("schema", SCHEMAS)
def test_every_schema_stays_inside_the_subset_the_validator_implements(schema):
    """Oxygen validates with its own standard-library validator, so a product's bootstrap
    can run the same checks with no package installed (blueprint 5.3). A keyword the
    validator does not implement would be skipped in silence, so it is refused."""
    errors = jsonsubset.check_schema(load(schema))
    assert not errors, f"{schema} leaves the subset: {errors}"


def test_decision_ids_are_their_file_names_and_unique():
    ids = [load(path)["id"] for path in DECISIONS]
    stems = [path.rsplit("/", 1)[-1][: -len(".json")] for path in DECISIONS]
    mismatched = [(stem, got) for stem, got in zip(stems, ids) if stem != got]
    assert not mismatched, f"{mismatched}: a decision's id must equal its file name"
    numbers = [stem.split("-", 1)[0] for stem in stems]
    assert len(set(numbers)) == len(numbers), f"two decisions share a number: {sorted(numbers)}"


def test_every_ruling_quotes_him_or_names_his_choice_and_every_pointer_points():
    """A ruling is his: it quotes his words as he wrote them, or names the option he chose
    as it was offered. A pointer never restates a ruling; it points at the original, pinned,
    and says what holds for Oxygen (blueprint 3.8, 7.2)."""
    problems = []
    for path in DECISIONS:
        decision = load(path)
        if decision["kind"] == "ruling":
            if not (decision.get("words") or decision.get("chose")):
                problems.append(f"{path}: a ruling with neither his words nor his choice")
            if not decision.get("ruled"):
                problems.append(f"{path}: a ruling that does not say what was ruled")
        else:
            if not decision.get("points_to"):
                problems.append(f"{path}: a pointer that points at nothing")
            if not decision.get("for_oxygen"):
                problems.append(f"{path}: a pointer that does not say what holds for Oxygen")
    assert not problems, problems


DECISION_ID = re.compile(r"^\d{4}-[a-z0-9]+(?:-[a-z0-9]+)*$")


def test_every_reference_between_decisions_resolves():
    known = {load(path)["id"] for path in DECISIONS}
    dangling = []
    for path in DECISIONS:
        decision = load(path)
        for ref in decision.get("ruled_by", []):
            if ref not in known:
                dangling.append(f"{path}: ruled_by {ref}")
        for ref in decision.get("supersedes", []):
            head = ref.split(" ", 1)[0]
            if DECISION_ID.match(head) and head not in known:
                dangling.append(f"{path}: supersedes {head}")
    assert not dangling, f"{dangling}: a decision refers to one that does not exist"


SYSTEMS = sorted(path for path in TRACKED if repo.path_matches(path, "systems/*/system.json"))


def test_every_system_names_the_decisions_that_admitted_it():
    """Automation makes adding a system cheap, which is exactly why a system needs his decision to
    exist (blueprint 7.3). The guard proves a decision file is named and exists, not that he said
    it: its value is that every admission becomes a visible, quoted file in the pull request he
    merges."""
    assert SYSTEMS, "found no systems/*/system.json; the admission guard is parametrised over them"
    known = {load(path)["id"] for path in DECISIONS}
    missing = {path: [ref for ref in load(path)["admitted_by"] if ref not in known] for path in SYSTEMS}
    missing = {path: refs for path, refs in missing.items() if refs}
    assert not missing, f"{missing}: a system names an admitting decision that does not exist"
    folders = {path.split("/")[1] for path in SYSTEMS}
    stray = sorted({path.split("/")[1] for path in TRACKED if repo.under(path, "systems")} - folders)
    assert not stray, f"systems/{stray}: a system folder with no system.json, so no admission"


PINNED = re.compile(r"^[A-Za-z0-9._-]+@[0-9a-f]{40}:[^\s:]+(?::\d+(?:-\d+)?)?$")


def test_every_pointer_cites_its_original_pinned_or_by_url():
    """"A pinned citation stays true; an unpinned one is true in the repository it was
    written in and false in the next one" (blueprint 2.5). A full SHA, because a short one
    can grow ambiguous and a branch moves."""
    bad = []
    seen = 0
    for path in DECISIONS:
        for target in load(path).get("points_to", []):
            seen += 1
            if not (PINNED.match(target) or target.startswith("https://")):
                bad.append(f"{path}: {target}")
    assert seen >= 4, f"found {seen} pointer targets; the four pointers of v0.1 carry more"
    assert not bad, f"{bad}: cite Repo@<40-hex sha>:path:line, or an https URL"


def test_git_normalises_line_endings_and_ignores_worktrees():
    """P7: both products store LF and check out CRLF on Windows, and so does Oxygen. Sessions
    work in `.claude/worktrees/`, which must never be committed."""
    attributes = TEXT.get(".gitattributes", "")
    assert re.search(r"^\*\s+text=auto\s*$", attributes, re.M), (
        ".gitattributes must say `* text=auto`, as both products do")
    probe = ".claude/worktrees/any-branch/README.md"
    result = subprocess.run(["git", "check-ignore", "-q", probe], cwd=ROOT)
    assert result.returncode == 0, f"git does not ignore {probe}; keep .claude/worktrees/ in .gitignore"
