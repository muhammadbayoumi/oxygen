"""The web files a product's page loads as they stand: the CSS and JavaScript under `web/`
(oxygen#132, oxygen#134).

A web file holds no colour, only the names of roles, so one file serves every pack. What a system
gave it besides, such as a corner or a share, is under that system's packs in `web/looks/`, and such
a file goes to a product with each of those systems' NOTICE (`systems`, `emit`). `problems` holds
what a web file may contain; the build refuses a tree with any. The rules are those a product's own page keeps
(Xadd-in@bb085abe6feaa912b82ded354efa4b52a86fa46c:tests/Web.Tests/PageRuleTests.cs:129-153).
"""
from __future__ import annotations

import pathlib
import posixpath
import re

from oxygen import contract as contract_module, repo

FOLDER = "web"
SUFFIXES = (".css", ".js")

# css-color-4 (sources/register.json), section 6.1: every named colour. `transparent`, `currentColor`
# and the system colours are other sections' and are allowed.
COLOUR_NAMES = tuple("""
aliceblue antiquewhite aqua aquamarine azure beige bisque black blanchedalmond blue blueviolet brown
burlywood cadetblue chartreuse chocolate coral cornflowerblue cornsilk crimson cyan darkblue darkcyan
darkgoldenrod darkgray darkgreen darkgrey darkkhaki darkmagenta darkolivegreen darkorange darkorchid
darkred darksalmon darkseagreen darkslateblue darkslategray darkslategrey darkturquoise darkviolet
deeppink deepskyblue dimgray dimgrey dodgerblue firebrick floralwhite forestgreen fuchsia gainsboro
ghostwhite gold goldenrod gray green greenyellow grey honeydew hotpink indianred indigo ivory khaki
lavender lavenderblush lawngreen lemonchiffon lightblue lightcoral lightcyan lightgoldenrodyellow
lightgray lightgreen lightgrey lightpink lightsalmon lightseagreen lightskyblue lightslategray
lightslategrey lightsteelblue lightyellow lime limegreen linen magenta maroon mediumaquamarine
mediumblue mediumorchid mediumpurple mediumseagreen mediumslateblue mediumspringgreen mediumturquoise
mediumvioletred midnightblue mintcream mistyrose moccasin navajowhite navy oldlace olive olivedrab
orange orangered orchid palegoldenrod palegreen paleturquoise palevioletred papayawhip peachpuff peru
pink plum powderblue purple rebeccapurple red rosybrown royalblue saddlebrown salmon sandybrown
seagreen seashell sienna silver skyblue slateblue slategray slategrey snow springgreen steelblue tan
teal thistle tomato turquoise violet wheat white whitesmoke yellow yellowgreen
""".split())

_NAMES = "(?i:" + "|".join(COLOUR_NAMES) + ")"
_CSS_NAME = re.compile(rf"(?<![\w-]){_NAMES}(?![\w-])")
_JS_NAME = re.compile(rf"(?<=(['\"`])){_NAMES}(?=\1)")
_DECLARED = re.compile(r":([^;{}]*)[;}]")
_GAP = r"(?:\s|/\*.*?\*/|//[^\n]*)*+"  # what may stand between two words of either language, taken whole
# A text, an address and a comment in CSS: a colour's name there is no colour. An address in quotes is a text.
_NO_VALUE = re.compile(r""" "(?:\\.|[^"\\\n])*" | '(?:\\.|[^'\\\n])*' | url\([^)"']*\) | /\*.*?\*/ """,
                       re.DOTALL | re.IGNORECASE | re.VERBOSE)
# `--color-input${more}` names another one when it runs.
_ROLE = re.compile(r"(?<![\w-])--color-[\w-]*(?:\$\{)?")
_FALLBACK = re.compile(rf"(?i:var)\({_GAP}(--color-[\w-]+){_GAP},", re.DOTALL)
_IMPORT = re.compile(rf"(?:(?<![\w$.])from{_GAP}|(?<![\w$])import{_GAP}(?P<call>\({_GAP})?)"
                     r"(['\"`])(?P<name>.*?)\2", re.DOTALL)
_CALL = re.compile(rf"(?<![\w$])import{_GAP}\({_GAP}(?!['\"`\s])", re.DOTALL)
_ENDS = re.compile(rf"{_GAP}[,)]", re.DOTALL)
_PATH = re.compile(r"[A-Za-z0-9._/-]+")  # schemas/oxygen/api.schema.json, and a header's one word
_OWN = re.compile(r"\./[\w.-]+\.js")
_OWN_ONLY = "a script imports only ./<file>.js from its own folder"

# The one mix a web file holds: a role let through by a share. It has no colour of its own. A role's name has no
# capital letter, so the form is taken as it is written.
_SHARED = r"(?-i:color-mix\(in srgb, var\(--color-[\w-]+\) \d{1,2}%, transparent\))"
# Each of these is refused wherever it stands, in a comment too, by what it says after the text found.
_ANYWHERE = (
    (r"#(?:[0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})(?![\w-])", "is a colour value; a web file names a role"),
    (rf"\b(?!{_SHARED})(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color|color-mix)\(",
     "is a colour function; a web file names a role"),
)
_OUTSIDE = (
    (r"https?:", "is an address; a web file holds none"),
    (r"prefers-color-scheme", "is not a page's question; the pack decides light or dark"),
    (r"\bchrome\s*\??\.\s*webview\b", "is the host's; a web file knows none"),
    (r"\b(?:innerHTML|outerHTML|insertAdjacentHTML|createContextualFragment|document\s*\.\s*write(?:ln)?)\b",
     "puts text in as HTML"),
)

LOOKS = f"{FOLDER}/looks/"
DEFAULT_SYSTEM = "clay"  # what a looks file gives under `:root` alone, for a page that names no pack
# The only forms a looks file's selector has, so that every system it draws can be read from it.
_LOOK = re.compile(r""":root(?P<of>\[data-theme(?:="(?:(?P<pack>[a-z0-9-]+)\.[a-z0-9-]+|contrast)"
                                              |\^="(?P<all>[a-z0-9-]+)\.")\])?""", re.VERBOSE)
_NO_LOOK = 'is no look; a looks file names :root alone, or with [data-theme="<pack>"] or [data-theme^="<system>."]'
_NO_VARIABLES = "holds more than variables; a looks file gives each as --<name>: <value>; with no text, address or escape"
_COMMENT = re.compile(r"/\*.*?\*/", re.DOTALL)
_PART = re.compile(r"(?P<selector>[^{}]*)(?:\{(?P<body>[^{}]*)(?P<end>\})?)?")
# A value holds no quote, no backslash and no address: with none of those in the file, a comment and
# a brace are what they look like, and no rule can hide from the reading of `looks`.
_VARIABLES = re.compile(r"(?:\s*--[\w-]+\s*:(?:(?!url\()[\w\s.,()%+*-])*;)*\s*", re.ASCII | re.IGNORECASE)
# An attribute's selector on data-theme, in a sheet whose texts are spaces.
_THEMED = re.compile(r"\[[^\[\]]*(?<![\w-])data-theme(?![\w-])[^\[\]]*\]", re.IGNORECASE)


def _spaces(left: re.Match) -> str:
    """As many spaces as the text left out, so that what follows it keeps its place."""
    return re.sub(r"[^\n]", " ", left.group())


def looks(text: str) -> list[tuple[int, str, bool]]:
    """Each rule of a looks file: where it stands, its selector, and whether it holds variables and
    nothing else. The reading ends at a rule that holds another one or does not close."""
    bare = _COMMENT.sub(_spaces, text)
    found, at = [], 0
    while left := bare[at:].lstrip():
        at = len(bare) - len(left)
        part = _PART.match(bare, at)
        found.append((at, part["selector"].strip() or bare[at],
                      part["end"] is not None and _VARIABLES.fullmatch(part["body"]) is not None))
        if part["end"] is None:
            break
        at = part.end()
    return found


def systems(path: str, text: str) -> list[str]:
    """The systems a web file holds something of: those a looks file's selectors name, and none for
    any other file."""
    if not path.startswith(LOOKS):
        return []
    named = [_LOOK.fullmatch(selector) for _, selector, _ in looks(text)]
    return sorted({look["pack"] or look["all"] or DEFAULT_SYSTEM for look in named
                   if look and (look["pack"] or look["all"] or not look["of"])})


def files(root: pathlib.Path) -> dict[str, str | None]:
    """The text of every file under `web/`, by its path in the tree and in the order of those
    paths, with None for a file that is not UTF-8 text; empty when the tree has no `web/`."""
    root = pathlib.Path(root)
    found = {path.relative_to(root).as_posix(): path for path in (root / FOLDER).rglob("*") if path.is_file()}
    return {path: repo.read_text(found[path]) for path in sorted(found)}


def imports(text: str) -> list[str]:
    """Every name a script imports, once each, in order. The types a JSDoc comment imports count:
    the check that reads them needs their file as well."""
    return list(dict.fromkeys(match["name"] for match in _IMPORT.finditer(text)))


def imported(path: str, name: str) -> str:
    """The path of the file that `path` imports as `name`."""
    return posixpath.normpath(posixpath.join(posixpath.dirname(path), name))


def _colour_names(path: str, text: str):
    """Each colour name used as a colour, with where it stands: in CSS inside a declaration's value,
    in JavaScript as a whole text in quotes."""
    if path.endswith(".js"):
        yield from ((match.start(), match.group()) for match in _JS_NAME.finditer(text))
        return
    for declared in _DECLARED.finditer(_NO_VALUE.sub(_spaces, text)):
        yield from ((declared.start(1) + match.start(), match.group()) for match in _CSS_NAME.finditer(declared[1]))


def _imports_problems(path: str, text: str, files):
    for match in _IMPORT.finditer(text):
        name = match["name"]
        if match["call"] and not _ENDS.match(text, match.end()):
            yield match.start(), f"imports a name made while it runs; {_OWN_ONLY}"
        elif not _OWN.fullmatch(name):
            yield match.start(), f"imports {name}; {_OWN_ONLY}"
        elif imported(path, name) not in files:
            yield match.start(), f"imports {name}, and {imported(path, name)} does not exist"
    for match in _CALL.finditer(text):
        yield match.start(), f"imports a name made while it runs; {_OWN_ONLY}"


def problems(path: str, text: str | None, contract: contract_module.Contract, files) -> list[str]:
    """What is wrong with one web file of a tree that holds `files`; empty when nothing is. A
    problem of the text names its line."""
    if pathlib.PurePosixPath(path).suffix not in SUFFIXES:
        return [f"{path}: is neither .css nor .js"]
    if not _PATH.fullmatch(path):
        return [f"{path}: a web file's path holds only a-z, A-Z, 0-9, '.', '_', '-' and '/'"]
    if text is None:
        return [f"{path}: is not UTF-8 text"]
    roles = {contract_module.css_name(role["id"]) for role in contract.roles}

    def said(rules):
        for pattern, why in rules:
            for match in re.finditer(pattern, text, re.IGNORECASE):
                yield match.start(), f"{match.group()} {why}"

    # Every reader turns CRLF into LF once more, so the body `sync` wrote would change under its hash.
    found = [(match.start(), "holds a carriage return that ends no line") for match in re.finditer("\r+", text)]
    found += said(_ANYWHERE)
    found += [(at, f"{name} is a colour name; a web file names a role") for at, name in _colour_names(path, text)]
    found += [(match.start(), f"{match.group()} is not the CSS name of a role")
              for match in _ROLE.finditer(text) if match.group() not in roles]
    found += [(match.start(), f"{match[1]} has a fallback; a role has a value in every pack")
              for match in _FALLBACK.finditer(text)]
    if path.endswith(".css"):
        found += [(match.start(), "@import; a page names each file it loads")
                  for match in re.finditer(r"@import\b", text, re.IGNORECASE)]
        found += [(match.start(), "@charset; it counts only as a file's first bytes, and the header is there")
                  for match in re.finditer(r"@charset\b", text, re.IGNORECASE)]
        if path.startswith(LOOKS):
            for at, selector, variables in looks(text):
                if not _LOOK.fullmatch(selector):
                    found.append((at, f"{selector} {_NO_LOOK}"))
                elif not variables:
                    found.append((at, f"{selector} {_NO_VARIABLES}"))
        else:
            found += [(match.start(), f"{text[match.start():match.end()]} is a look's; what one pack draws goes in {LOOKS}")
                      for match in _THEMED.finditer(_NO_VALUE.sub(_spaces, text))]
    else:
        found += _imports_problems(path, text, files)
    found += said(_OUTSIDE)
    return [f"{path}:{text.count(chr(10), 0, at) + 1}: {why}" for at, why in found]
