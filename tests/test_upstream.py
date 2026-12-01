"""Reading an upstream at its pin, and checking it out for a design study (blueprint 3.3, 4.4).

The checkout is driven against a local repository, as ScrapeX's own test drives its tool
(ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:tests/test_checkout_supabase_pin.py:33-38):
the rules under test are the tool's, whatever the repository.
"""
from __future__ import annotations

import json
import subprocess
import sys

import pytest

from oxygen import repo, upstream

ROOT = repo.ROOT
CLI = str(ROOT / "tools" / "oxygen.py")

CSS = """/* a comment
   that spans lines */
:root {
  --a: 1; /* trailing */
  --b: calc(
    var(--a) * 2
  );
}

[data-theme='dark'],
.dark {
  /* --c: 3; */
  --c: 4;
}
"""


def test_the_parser_keeps_lines_and_drops_comments():
    blocks = upstream.parse(CSS)
    assert [block["selector"] for block in blocks] == [":root", "[data-theme='dark'], .dark"]
    root, dark = blocks
    assert root["declarations"] == [{"name": "--a", "value": "1", "line": 4},
                                    {"name": "--b", "value": "calc( var(--a) * 2 )", "line": 5}]
    assert dark["declarations"] == [{"name": "--c", "value": "4", "line": 14}], (
        "a commented-out declaration is not a declaration")


def test_a_rule_nested_in_a_block_is_refused():
    with pytest.raises(upstream.UpstreamError):
        upstream.parse(":root { .x { --a: 1; } }")


@pytest.fixture
def remote(history):
    history.git("config", "uploadpack.allowFilter", "true")
    history.git("config", "uploadpack.allowAnySHA1InWant", "true")
    pin = history.commit("pin", {"packages/ui/build/css/a.css": CSS, "elsewhere/b.txt": "not studied\n"})
    later = history.commit("later", {"packages/ui/build/css/a.css": CSS.replace("--c: 4", "--c: 5")})
    return {"url": history.path.as_uri(), "pin": pin, "later": later}


def checkout(*args, cwd=ROOT):
    return subprocess.run([sys.executable, "-I", CLI, "upstream-checkout", "supabase", *args],
                          cwd=cwd, capture_output=True, text=True, encoding="utf-8")


@pytest.mark.process
def test_the_checkout_holds_the_study_paths_at_the_commit(remote, tmp_path):
    destination = tmp_path / "checkout"
    done = checkout("--remote", remote["url"], "--commit", remote["pin"], "--dest", str(destination),
                    "--path", "packages/ui/build/css")
    assert done.returncode == 0, done.stderr
    assert (destination / "packages/ui/build/css/a.css").is_file()
    assert not (destination / "elsewhere").exists(), "a path outside the study set was checked out"
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=destination, capture_output=True, text=True)
    assert head.stdout.strip() == remote["pin"]


@pytest.mark.process
def test_the_checkout_refuses_a_short_sha(remote, tmp_path):
    done = checkout("--remote", remote["url"], "--commit", remote["pin"][:12], "--dest", str(tmp_path / "c"))
    assert done.returncode != 0 and "40" in done.stderr


@pytest.mark.process
def test_the_checkout_refuses_a_cache_at_another_commit(remote, tmp_path):
    destination = tmp_path / "checkout"
    assert checkout("--remote", remote["url"], "--commit", remote["later"], "--dest", str(destination)).returncode == 0
    done = checkout("--remote", remote["url"], "--commit", remote["pin"], "--dest", str(destination))
    assert done.returncode != 0 and "another commit" in done.stderr


@pytest.mark.process
def test_the_checkout_refuses_a_half_filled_cache(remote, tmp_path):
    destination = tmp_path / "checkout"
    destination.mkdir()
    subprocess.run(["git", "init", "-q"], cwd=destination, check=True)
    done = checkout("--remote", remote["url"], "--commit", remote["pin"], "--dest", str(destination))
    assert done.returncode != 0 and "unfinished" in done.stderr


@pytest.mark.process
def test_read_upstream_check_fails_when_the_reading_is_stale(remote, tmp_path):
    """`read-upstream --check` reads the pinned files again and exits non-zero when the stored
    reading differs. Driven in a scratch copy whose system reads the local repository."""
    from oxygen import scratch
    copy = scratch.copy_tracked(ROOT, tmp_path / "copy")
    system_path = copy / "systems" / "supabase" / "system.json"
    system = json.loads(system_path.read_text(encoding="utf-8"))
    system["upstream"]["commit"] = remote["pin"]
    system["reads"] = ["packages/ui/build/css/a.css"]
    system_path.write_text(json.dumps(system, indent=2) + "\n", encoding="utf-8")
    run = lambda *extra: subprocess.run(
        [sys.executable, "-I", "tools/oxygen.py", "read-upstream", "supabase", "--remote", remote["url"],
         "--dest", str(tmp_path / "cache"), *extra], cwd=copy, capture_output=True, text=True, encoding="utf-8")
    assert run().returncode == 0
    assert run("--check").returncode == 0
    reading = copy / "systems" / "supabase" / "upstream" / "declarations.json"
    reading.write_text(reading.read_text(encoding="utf-8").replace('"4"', '"9"'), encoding="utf-8")
    stale = run("--check")
    assert stale.returncode != 0 and "stale" in stale.stderr
