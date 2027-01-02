"""Where Oxygen's files are and how they are read.

Every comparison and every hash normalises CRLF to LF first (P7): both products and Oxygen
store LF and check text out as CRLF on Windows, so raw bytes differ between two clones of the
same commit ("Never hash a repo file's raw bytes",
ScrapeX@5922369cacedb284941f0eb829022a13d07cc334:CLAUDE.md:165-166).
"""
from __future__ import annotations

import fnmatch
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]

# The files that may name a product (blueprint 2.5): the one registry of products, the
# owner's decisions (which quote where he spoke), and the drafts he carried in as they
# stand (Decision 11). A pinned citation `Name@<40-hex sha>:path` is allowed anywhere.
PORTABILITY_EXEMPT = ("consumers/registry.json", "decisions", "drafts")
PINNED_AFTER_NAME = re.compile(r"@[0-9a-f]{40}:")
# The decision that sends every agent to the platform architecture, and the one file that gives
# its address, which holds a product's name.
ARCHITECTURE_DECISION = "decisions/0043-the-architecture-every-project-follows.json"
ARCHITECTURE_POINTER = "AGENTS.md"


def tracked_files(root: pathlib.Path = ROOT) -> list[str]:
    """Every file git tracks under `root`, as POSIX paths relative to it, that exists on disk."""
    listing = subprocess.run(["git", "ls-files", "-z"], cwd=root, capture_output=True,
                             check=True).stdout.decode("utf-8")
    return sorted(path for path in listing.split("\0") if path and (pathlib.Path(root) / path).is_file())


def normalise(data: bytes) -> bytes:
    """CRLF -> LF, the one normalisation every comparison applies (P7)."""
    return data.replace(b"\r\n", b"\n")


def read_text(path: pathlib.Path) -> str | None:
    """The file's text with CRLF -> LF, or None when it is not UTF-8 text."""
    data = pathlib.Path(path).read_bytes()
    try:
        text = normalise(data).decode("utf-8")
    except UnicodeDecodeError:
        return None
    return None if "\0" in text else text


def under(path: str, folder: str) -> bool:
    folder = folder.rstrip("/")
    return path == folder or path.startswith(folder + "/")


def path_matches(path: str, pattern: str) -> bool:
    """A glob per path segment: `decisions/*.json` matches `decisions/a.json`, not
    `decisions/old/a.json` and not `x/decisions/a.json`."""
    parts, patterns = path.split("/"), pattern.split("/")
    return len(parts) == len(patterns) and all(
        fnmatch.fnmatchcase(part, glob) for part, glob in zip(parts, patterns))


class SourceError(ValueError):
    """A JSON file that is not UTF-8 text, or not JSON, named by its path."""


def load_json(path: pathlib.Path, root: pathlib.Path | None = None):
    """The file's data. Refuses a file that is not UTF-8 text or not JSON, naming it relative to
    `root` in POSIX form when `root` is given, else as `path` reads in POSIX form."""
    path = pathlib.Path(path)
    name = (path.relative_to(root) if root is not None else path).as_posix()
    text = read_text(path)
    if text is None:
        raise SourceError(f"{name} is not UTF-8 text")
    try:
        return json.loads(text)
    except json.JSONDecodeError as failed:
        raise SourceError(f"{name}:{failed.lineno}:{failed.colno}: not JSON: {failed.msg}") from None


def schema_index(root: pathlib.Path = ROOT) -> list[dict]:
    """The rules of `schemas/oxygen/index.json`: which schema governs which files."""
    return load_json(pathlib.Path(root) / "schemas" / "oxygen" / "index.json")["governs"]


def registry(root: pathlib.Path = ROOT) -> dict:
    return load_json(pathlib.Path(root) / "consumers" / "registry.json")


def product_names(root: pathlib.Path = ROOT) -> list[str]:
    return [name for product in registry(root)["products"] for name in product["names"]]


def portability_exempt(path: str) -> bool:
    return any(under(path, exempt) for exempt in PORTABILITY_EXEMPT)


def architecture_address(root: pathlib.Path = ROOT) -> re.Pattern:
    """The address the decision points to, whole: a longer one that starts with it is another."""
    address = load_json(pathlib.Path(root) / ARCHITECTURE_DECISION)["points_to"][0]
    return re.compile(re.escape(address) + r"(?![\w/-]|\.\w)")


def product_mentions(text: str, names: list[str]) -> list[str]:
    """Every place a product name appears, case-insensitively, other than in a pinned
    citation `Name@<40-hex sha>:`."""
    hits = []
    for name in names:
        for match in re.finditer(re.escape(name), text, re.IGNORECASE):
            if PINNED_AFTER_NAME.match(text, match.end()):
                continue
            line = text.count("\n", 0, match.start()) + 1
            hits.append(f"line {line}: {match.group(0)}")
    return hits
