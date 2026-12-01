"""An upstream design system at its pinned commit: the checkout a study searches, and the reading
Oxygen derives from (blueprint 3.3, 4.4).

The checkout is ported from ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:tools/checkout_supabase_pin.py
(the owner's own code, ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:LICENSE:1, "MIT License"): a
blobless, sparse, one-commit fetch of a full SHA only, "because a branch or tag moves", into a
cache outside every repository "so a checkout can never be committed by accident". Here the pin
comes from the system's own system.json, so every project reads the upstream at its Oxygen pin.

The reading keeps every declaration with its line, so the derivation runs offline from the
stored reading and every value it produces names the line it rests on.
"""
from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re
import subprocess

from oxygen import repo

FULL_SHA = re.compile(r"[0-9a-f]{40}")
COMMENT = re.compile(r"/\*.*?\*/", re.S)
DECLARATION = re.compile(r"(?<![\w-])(--[A-Za-z0-9_-]+)\s*:\s*([^;{}]+);")


class UpstreamError(Exception):
    """A checkout or a reading refused; the message says why and what to do."""


def cache_root() -> pathlib.Path:
    return pathlib.Path(os.environ.get("OXYGEN_CACHE") or pathlib.Path.home() / ".cache" / "oxygen")


def default_destination(system_id: str, commit: str) -> pathlib.Path:
    return cache_root() / "upstream" / f"{system_id}-{commit[:12]}"


def _git(*args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8")


def _must(result: subprocess.CompletedProcess, what: str) -> None:
    if result.returncode != 0:
        raise UpstreamError(f"{what} failed: {(result.stderr or result.stdout).strip()}")


def checkout(commit: str, destination: pathlib.Path, paths: list[str], remote: str) -> pathlib.Path:
    """Fetch `commit` from `remote` into `destination`, holding only `paths`; a directory already
    at `commit` is re-used and its sparse set replaced."""
    if not FULL_SHA.fullmatch(commit):
        raise UpstreamError(f"{commit!r} is not a full 40-character commit SHA; a branch or tag "
                            "moves, so an upstream is read at a commit")
    destination.mkdir(parents=True, exist_ok=True)
    head = _git("rev-parse", "HEAD", cwd=destination)
    reuse = (destination / ".git").is_dir() and head.returncode == 0 and head.stdout.strip() == commit
    if not reuse:
        if (destination / ".git").exists():
            if head.returncode != 0:
                raise UpstreamError(f"{destination} holds an unfinished checkout with no commit, left by "
                                    "a fetch that failed; remove it or pass --dest")
            raise UpstreamError(f"{destination} holds a checkout at another commit "
                                f"({head.stdout.strip()[:12]}); remove it or pass --dest")
        _must(_git("init", "-q", cwd=destination), "git init")
        _must(_git("remote", "add", "origin", remote, cwd=destination), "git remote add")
    _must(_git("sparse-checkout", "set", "--no-cone", *sorted({f"/{p.strip('/')}/" for p in paths}),
               cwd=destination), "git sparse-checkout")
    if not reuse:
        _must(_git("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", commit, cwd=destination),
              f"fetching {commit[:12]}")
    _must(_git("checkout", "-q", commit, cwd=destination), f"checking out {commit[:12]}")
    return destination


def parse(text: str) -> list[dict]:
    """Every top-level block with its declarations, each with the line it starts on. Comments
    are removed but their lines kept, so a commented-out declaration is never read."""
    body = COMMENT.sub(lambda match: "\n" * match.group(0).count("\n"), text.replace("\r\n", "\n"))
    blocks, depth, start, selector_start = [], 0, 0, 0
    for index, character in enumerate(body):
        if character == "{":
            if depth:
                raise UpstreamError(f"a rule nested inside a block at line {body.count(chr(10), 0, index) + 1}; "
                                    "the reader reads flat blocks only")
            depth, start = 1, index + 1
        elif character == "}":
            if not depth:
                raise UpstreamError(f"an unmatched }} at line {body.count(chr(10), 0, index) + 1}")
            depth = 0
            declarations = [{"name": match.group(1), "value": " ".join(match.group(2).split()),
                             "line": body.count("\n", 0, start + match.start(1)) + 1}
                            for match in DECLARATION.finditer(body[start:index])]
            blocks.append({"selector": " ".join(body[selector_start:start - 1].split()),
                           "declarations": declarations})
            selector_start = index + 1
    if depth:
        raise UpstreamError("a block is never closed")
    return blocks


def read(system: dict, checkout_dir: pathlib.Path) -> dict:
    """The reading of every file the system lists, at the commit the checkout holds."""
    head = _git("rev-parse", "HEAD", cwd=checkout_dir)
    _must(head, "reading the checkout's commit")
    files = []
    for path in system["reads"]:
        data = repo.normalise((checkout_dir / path).read_bytes())
        files.append({"path": path, "sha256": hashlib.sha256(data).hexdigest(),
                      "blocks": parse(data.decode("utf-8"))})
    return {"_generated": f"by `python -I tools/oxygen.py read-upstream {system['id']}`; never edit by hand",
            "system": system["id"], "repository": system["upstream"]["repository"],
            "commit": head.stdout.strip(), "files": files}


def render(reading: dict) -> str:
    return json.dumps(reading, indent=1, ensure_ascii=False) + "\n"


def declared(reading: dict, path: str) -> dict[str, dict]:
    """Every declaration in one file of the reading, by name."""
    for entry in reading["files"]:
        if entry["path"] == path:
            return {d["name"]: d for block in entry["blocks"] for d in block["declarations"]}
    raise UpstreamError(f"{path} is not in the reading")


def block(reading: dict, path: str, selector: str) -> list[dict]:
    for entry in reading["files"]:
        if entry["path"] == path:
            for found in entry["blocks"]:
                if found["selector"] == selector:
                    return found["declarations"]
            raise UpstreamError(f"{path} has no block `{selector}` at {reading['commit'][:12]}")
    raise UpstreamError(f"{path} is not in the reading")
