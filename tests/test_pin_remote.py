"""`fetch` and `pin`, run as a process in a product: the bootstrap checks Oxygen out at the
declaration's pin into the cache, refusing a short SHA and a cache it did not leave clean at that
commit, and moves the pin to a tag's commit or to a commit (blueprint 4.4, 5.4, 5.5, 6.1 step 6;
oxygen#62).

Every remote is a local repository (`conftest.py`'s `history`) and the cache sits under
`tmp_path`: nothing reaches the network or the real `~/.cache/oxygen`. The bootstrap runs from
`dist/tools/oxygen_pin.py`, the file a product gets; `OXYGEN_PIN_PYTHON` names the interpreter,
as in `tests/test_pin_offline.py`.
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys

import pytest

from oxygen import repo

pytestmark = pytest.mark.process

PYTHON = os.environ.get("OXYGEN_PIN_PYTHON") or sys.executable
DIST_PIN = repo.ROOT / "dist" / "tools" / "oxygen_pin.py"
FIRST_RELEASE = repo.ROOT / "tests" / "fixtures" / "declarations" / "valid" / "01-the-first-release.json"
BOOTSTRAP = "tools/oxygen/oxygen_pin.py"


@pytest.fixture
def remote(history):
    """Oxygen's remote: a commit `pin` tagged v0.1.0 (annotated), then a commit `later`."""
    history.git("config", "uploadpack.allowFilter", "true")
    history.git("config", "uploadpack.allowAnySHA1InWant", "true")
    pin = history.commit("pin", {"tools/oxygen.py": "print('oxygen at the pin')\n"})
    history.tag("v0.1.0")
    later = history.commit("later", {"tools/oxygen.py": "print('oxygen later')\n"})
    return {"url": history.path.as_uri(), "pin": pin, "later": later}


@pytest.fixture
def product(tmp_path):
    """A product holding only its bootstrap and the first release's declaration."""
    root = tmp_path / "product"
    (root / BOOTSTRAP).parent.mkdir(parents=True)
    shutil.copyfile(DIST_PIN, root / BOOTSTRAP)
    return root


@pytest.fixture
def cache(tmp_path):
    return tmp_path / "cache"


def _declare(product, commit):
    declaration = json.loads(FIRST_RELEASE.read_text(encoding="utf-8"))["declaration"]
    declaration["oxygen"]["commit"] = commit
    with open(product / "oxygen.json", "w", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(declaration, indent=2) + "\n")
    return declaration


def run(product, cache, remote, *args: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "OXYGEN_CACHE": str(cache)}
    return subprocess.run([PYTHON, "-I", BOOTSTRAP, "--remote", remote["url"], *args], cwd=product,
                          capture_output=True, text=True, encoding="utf-8", env=env)


def _passed(result):
    assert result.returncode == 0, result.stdout + result.stderr
    return result


def _refused(result, expected):
    assert result.returncode == 1, result.stdout + result.stderr
    assert expected in result.stderr, result.stderr
    assert "Traceback" not in result.stderr, result.stderr


def _oxygen(product):
    return json.loads((product / "oxygen.json").read_text(encoding="utf-8"))["oxygen"]


def test_fetch_checks_oxygen_out_at_the_pin(product, cache, remote):
    _declare(product, remote["pin"])
    result = _passed(run(product, cache, remote, "fetch"))
    dest = cache / remote["pin"][:12]
    assert result.stdout == dest.as_posix() + "\n"
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=dest, capture_output=True, text=True)
    assert head.stdout.strip() == remote["pin"]
    assert (dest / "tools" / "oxygen.py").is_file()


def test_fetch_reuses_a_cache_at_the_pin(product, cache, remote):
    _declare(product, remote["pin"])
    _passed(run(product, cache, remote, "fetch"))
    _passed(run(product, cache, remote, "fetch"))


def test_fetch_refuses_a_short_sha(product, cache, remote):
    _declare(product, "0123456")
    _refused(run(product, cache, remote, "fetch"), "fetch: '0123456' is not a full 40-character commit SHA")


def test_fetch_refuses_a_cache_at_another_commit(product, cache, remote):
    _declare(product, remote["later"])
    _passed(run(product, cache, remote, "fetch"))
    (cache / remote["later"][:12]).rename(cache / remote["pin"][:12])
    _declare(product, remote["pin"])
    _refused(run(product, cache, remote, "fetch"), f"holds Oxygen at another commit ({remote['later'][:12]})")


def test_fetch_refuses_a_dirty_cache(product, cache, remote):
    _declare(product, remote["pin"])
    _passed(run(product, cache, remote, "fetch"))
    with open(cache / remote["pin"][:12] / "tools" / "oxygen.py", "a", encoding="utf-8") as stream:
        stream.write("print('a hand edit')\n")
    _refused(run(product, cache, remote, "fetch"), f"has changes on top of {remote['pin'][:12]}")


def test_fetch_refuses_a_half_filled_cache(product, cache, remote):
    _declare(product, remote["pin"])
    (cache / remote["pin"][:12] / ".git").mkdir(parents=True)
    _refused(run(product, cache, remote, "fetch"), "holds an unfinished fetch with no commit")


def test_fetch_refuses_a_cache_no_fetch_wrote(product, cache, remote):
    _declare(product, remote["pin"])
    (cache / remote["pin"][:12]).mkdir(parents=True)
    (cache / remote["pin"][:12] / "stray.txt").write_text("stray\n", encoding="utf-8")
    _refused(run(product, cache, remote, "fetch"), "holds files that no fetch wrote")


def test_pin_tag_writes_the_tag_s_commit(product, cache, remote):
    declared = _declare(product, remote["later"])
    _passed(run(product, cache, remote, "pin", "--tag", "v0.1.0"))
    data = (product / "oxygen.json").read_bytes()
    written = json.loads(data.decode("utf-8"))
    assert written["oxygen"] == {"tag": "v0.1.0", "commit": remote["pin"]}
    assert list(written) == list(declared)
    assert b"\r" not in data
    assert data.endswith(b"}\n")


def test_pin_tag_refuses_a_tag_the_remote_lacks(product, cache, remote):
    _declare(product, remote["pin"])
    _refused(run(product, cache, remote, "pin", "--tag", "v9.9.9"), "pin: v9.9.9 is not a tag of")


def test_pin_tag_refuses_a_name_that_is_no_release_tag(product, cache, remote):
    _declare(product, remote["pin"])
    _refused(run(product, cache, remote, "pin", "--tag", "0.1.0"), "pin: '0.1.0' is not a release tag such as v0.1.0")


def test_pin_sha_moves_the_commit_and_keeps_the_tag(product, cache, remote):
    _declare(product, remote["pin"])
    _passed(run(product, cache, remote, "pin", "--sha", remote["later"]))
    assert _oxygen(product) == {"tag": "v0.1.0", "commit": remote["later"]}


def test_pin_sha_refuses_a_short_sha(product, cache, remote):
    _declare(product, remote["pin"])
    _refused(run(product, cache, remote, "pin", "--sha", "abc1234"), "'abc1234' is not a full 40-character commit SHA")


@pytest.mark.parametrize("args", [["--tag", "v0.1.0", "--sha", "0" * 40], []])
def test_pin_takes_one_of_tag_and_sha(product, cache, remote, args):
    _declare(product, remote["pin"])
    result = run(product, cache, remote, "pin", *args)
    assert result.returncode == 2, result.stdout + result.stderr
