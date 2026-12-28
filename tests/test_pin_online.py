"""`check --online`, run as a process in a product: what only Oxygen at the pin can prove. The declared
tag points at the pinned commit, every output equals a regeneration from the declaration at that
commit, and the bootstrap equals Oxygen's copy (blueprint 5.3, 5.6, 8.3 step 6; oxygen#64).

The remote is a local copy of this Oxygen (`conftest.py`'s `oxygen_remote`) and the cache sits
under `tmp_path`: nothing reaches the network or the real `~/.cache/oxygen`. The bootstrap runs
from `dist/tools/oxygen_pin.py`, the file a product gets; `OXYGEN_PIN_PYTHON` names the
interpreter, as in `tests/test_pin_offline.py`.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

import pytest

from conftest import History
from oxygen import build
from test_pin import _bootstrap
from test_pin_sync import PLACES, list_web_files

pytestmark = pytest.mark.process

PYTHON = os.environ.get("OXYGEN_PIN_PYTHON") or sys.executable
BOOTSTRAP = "tools/oxygen/oxygen_pin.py"
TOKENS = "src/DesignSystem/Generated/OxygenTokens.g.cs"
NOTICE = "src/DesignSystem/Generated/supabase-NOTICE.txt"


def run(product, remote, *args: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "OXYGEN_CACHE": str(product.parent / "cache")}
    return subprocess.run([PYTHON, "-I", BOOTSTRAP, "--remote", remote, *args], cwd=product,
                          capture_output=True, text=True, encoding="utf-8", env=env)


def _passed(result):
    assert result.returncode == 0, result.stdout + result.stderr
    return result


def _refused(result, *expected):
    assert result.returncode == 1, result.stdout + result.stderr
    for text in expected:
        assert text in result.stderr, result.stderr
    assert "Traceback" not in result.stderr, result.stderr
    return result


def _synced(product, remote):
    _passed(run(product, remote, "sync"))


def _declare(product, change):
    """Rewrite the product's oxygen.json after `change` edits its parsed declaration."""
    declaration = json.loads((product / "oxygen.json").read_text(encoding="utf-8"))
    change(declaration)
    with open(product / "oxygen.json", "w", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(declaration, indent=2) + "\n")


def _rewrite(product, to, source, change, notices):
    """Replace the product's file at `to` by `change` of its body, under the header `sync` would write
    for that new body, so the offline check still passes."""
    pin = _bootstrap()
    suffix = os.path.splitext(to)[1]
    marker = pin.RULES["comment"][suffix] + " " + pin.RULES["body_marker"] + pin.RULES["comment_end"].get(suffix, "")
    lines = (product / to).read_bytes().decode("utf-8").split("\n")
    body = change("\n".join(lines[lines.index(marker) + 1:]))
    oxygen = json.loads((product / "oxygen.json").read_text(encoding="utf-8"))["oxygen"]
    header = pin.render_header(suffix, BOOTSTRAP, oxygen["tag"], oxygen["commit"], source, body, notices)
    (product / to).write_bytes((header + body).encode("utf-8"))


def _later(tmp_path):
    """A second commit, `later`, in `oxygen_remote`'s repository after the one tagged v0.1.0; its SHA."""
    remote = tmp_path / "remote"
    subprocess.run(["git", *History.IDENTITY, "commit", "-q", "--allow-empty", "-m", "later"], cwd=remote,
                   capture_output=True, check=True)
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=remote, capture_output=True, text=True,
                          check=True).stdout.strip()


def test_a_product_at_a_released_pin_passes(pin_product, oxygen_remote):
    remote, commit = oxygen_remote
    _synced(pin_product, remote)
    result = _passed(run(pin_product, remote, "check", "--online"))
    assert result.stdout == f"check: 4 outputs equal Oxygen v0.1.0 at {commit[:12]}\n"


def test_a_stale_body_fails(pin_product, oxygen_remote):
    remote, commit = oxygen_remote
    _synced(pin_product, remote)
    notice = (pin_product / NOTICE).read_bytes().decode("utf-8")

    def one_constant_changed(body):
        value = re.search(r": 0x([0-9A-F]{8}),", body)
        assert value is not None
        changed = value.group(1)[:-1] + ("0" if value.group(1)[-1] != "0" else "1")
        return body[:value.start(1)] + changed + body[value.end(1):]

    _rewrite(pin_product, TOKENS, "csharp/OxygenTokens.g.cs", one_constant_changed, {"supabase": notice})
    _passed(run(pin_product, remote, "check", "--offline"))
    _refused(run(pin_product, remote, "check", "--online"),
             f"check: {TOKENS}: differs from what Oxygen writes for this declaration at {commit[:12]}; "
             f"run {BOOTSTRAP} sync")


def test_the_bootstrap_edited_with_its_hash_fails(pin_product, oxygen_remote):
    remote, commit = oxygen_remote
    _synced(pin_product, remote)
    _rewrite(pin_product, BOOTSTRAP, "tools/oxygen_pin.py", lambda body: body + "# edited\n", {})
    _passed(run(pin_product, remote, "check", "--offline"))
    result = _refused(run(pin_product, remote, "check", "--online"),
                      f"check: {BOOTSTRAP}: the bootstrap differs from Oxygen's copy at {commit[:12]}")
    assert "differs from what Oxygen writes" not in result.stderr, result.stderr


def test_a_tag_not_pointing_at_the_pin_fails(pin_product, oxygen_remote, tmp_path):
    remote, commit = oxygen_remote
    later = _later(tmp_path)
    _passed(run(pin_product, remote, "pin", "--sha", later))
    _synced(pin_product, remote)
    result = _refused(run(pin_product, remote, "check", "--online"),
                      f"check: oxygen.json: v0.1.0 points at {commit[:12]}, not at the pinned {later[:12]}; "
                      "the pin must be a released tag")
    assert result.stderr.count("check: ") == 1, result.stderr


def test_an_unreleased_pin_fails(pin_product, oxygen_remote):
    remote, _ = oxygen_remote
    _declare(pin_product, lambda declaration: declaration["oxygen"].update(tag="v0.2.0"))
    _synced(pin_product, remote)
    _refused(run(pin_product, remote, "check", "--online"),
             "check: oxygen.json: v0.2.0 is not a released tag of Oxygen; the pin must be a released tag "
             "(run pin --tag after the release)")


def test_a_dirty_cache_fails(pin_product, oxygen_remote):
    remote, commit = oxygen_remote
    _synced(pin_product, remote)
    with open(pin_product.parent / "cache" / commit[:12] / "tools" / "oxygen.py", "a", encoding="utf-8") as stream:
        stream.write("# dirty\n")
    _refused(run(pin_product, remote, "check", "--online"), f"has changes on top of {commit[:12]}")


def test_a_cache_at_another_commit_fails(pin_product, oxygen_remote, tmp_path):
    remote, commit = oxygen_remote
    later = _later(tmp_path)
    _synced(pin_product, remote)
    cache = pin_product.parent / "cache" / commit[:12]
    for args in (("fetch", "-q", "--depth", "1", "origin", later), ("checkout", "-q", later)):
        subprocess.run(["git", *args], cwd=cache, capture_output=True, check=True)
    _refused(run(pin_product, remote, "check", "--online"), f"holds Oxygen at another commit ({later[:12]})")


def test_an_offline_failure_stops_the_online_check(pin_product, oxygen_remote):
    remote, _ = oxygen_remote
    _synced(pin_product, remote)
    path = pin_product / TOKENS
    text = path.read_bytes().decode("utf-8")
    at = text.index(build.BODY_MARKER) + len(build.BODY_MARKER) + 10
    path.write_bytes((text[:at] + ("x" if text[at] != "x" else "y") + text[at + 1:]).encode("utf-8"))
    result = _refused(run(pin_product, remote, "check", "--online"), "its body does not hash to its header")
    assert "differs from what Oxygen writes" not in result.stderr, result.stderr


def test_check_takes_one_mode(pin_product, oxygen_remote):
    remote, _ = oxygen_remote
    _synced(pin_product, remote)
    result = run(pin_product, remote, "check", "--offline", "--online")
    assert result.returncode == 2, result.stdout + result.stderr


def test_the_check_goes_on_after_a_tag_pointing_elsewhere(pin_product, oxygen_remote, tmp_path):
    """Rule 1.2's "continue": the tag problem and the bootstrap's difference are both reported (#107 review)."""
    remote, commit = oxygen_remote
    later = _later(tmp_path)
    _passed(run(pin_product, remote, "pin", "--sha", later))
    _synced(pin_product, remote)
    _rewrite(pin_product, BOOTSTRAP, "tools/oxygen_pin.py", lambda body: body + "# edited\n", {})
    _refused(run(pin_product, remote, "check", "--online"),
             f"check: oxygen.json: v0.1.0 points at {commit[:12]}, not at the pinned {later[:12]}",
             f"check: {BOOTSTRAP}: the bootstrap differs from Oxygen's copy at {later[:12]}")


def test_the_check_goes_on_after_an_unreleased_tag(pin_product, oxygen_remote):
    """Rule 1.2's "continue" into rule 1.3: an unreleased tag and a dirty cache are both reported."""
    remote, commit = oxygen_remote
    _declare(pin_product, lambda declaration: declaration["oxygen"].update(tag="v0.2.0"))
    _synced(pin_product, remote)
    with open(pin_product.parent / "cache" / commit[:12] / "tools" / "oxygen.py", "a", encoding="utf-8") as stream:
        stream.write("# dirty\n")
    _refused(run(pin_product, remote, "check", "--online"),
             "check: oxygen.json: v0.2.0 is not a released tag of Oxygen", f"has changes on top of {commit[:12]}")


def test_an_edited_notice_with_its_hashes_fails(pin_product, oxygen_remote):
    """A NOTICE edited with both C# headers rendered again over its new hash passes offline; only the
    online check's whole-text compare (rule 1.4) finds it (#107 review)."""
    remote, commit = oxygen_remote
    _synced(pin_product, remote)
    notice = (pin_product / NOTICE).read_bytes().decode("utf-8") + "edited\n"
    (pin_product / NOTICE).write_bytes(notice.encode("utf-8"))
    for to, source in ((TOKENS, "csharp/OxygenTokens.g.cs"),
                       ("src/DesignSystem/Generated/OxygenTokens.WinForms.g.cs", "csharp/OxygenTokens.WinForms.g.cs")):
        _rewrite(pin_product, to, source, lambda body: body, {"supabase": notice})
    _passed(run(pin_product, remote, "check", "--offline"))
    result = _refused(run(pin_product, remote, "check", "--online"),
                      f"check: {NOTICE}: differs from what Oxygen writes for this declaration at {commit[:12]}")
    assert result.stderr.count("check: ") == 1, result.stderr


def test_the_web_files_are_compared_with_oxygen_s_own(pin_product, oxygen_remote):
    remote, _ = oxygen_remote
    list_web_files(pin_product)
    _synced(pin_product, remote)
    result = _passed(run(pin_product, remote, "check", "--online"))
    assert result.stdout.startswith("check: 7 outputs equal Oxygen v0.1.0 at ")

    for source, to in PLACES.items():
        _rewrite(pin_product, to, source, lambda body: body + "/* edited */\n", {})
    _passed(run(pin_product, remote, "check", "--offline"))
    result = _refused(run(pin_product, remote, "check", "--online"))
    said = [line.split(" at ")[0] for line in result.stderr.splitlines()]
    assert said == [f"check: {to}: differs from what Oxygen writes for this declaration" for to in PLACES.values()]
