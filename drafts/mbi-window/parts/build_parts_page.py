"""Builds the mbi-window parts map: a labelled sketch of the window, the Settings window and
the pop-ups, a table of the parts, and a table of every button with its scope (fixed in every
product, or per product) and its state (active, or inactive until decided).

usage: python -I build_parts_page.py <svg dir> <out index.html> [<out buttons.md>]
The optional third path receives the buttons table as Markdown, for the record.
The SVGs are untrusted downloads: only whitelisted shapes with numeric or path-data values
are copied into the page; anything else stops the build.
"""
import html
import re
import sys
from pathlib import Path

svg_dir, out = (Path(a) for a in sys.argv[1:3])
md_out = Path(sys.argv[3]) if len(sys.argv) > 3 else None
LSHA = "3c3f548ec1fffe0bd9d0d9661250e9559d586bf0"
e = html.escape
FIX, PER, ON, OFF = "fixed", "per", "on", "off"
OK = "ok"  # a piece the owner approved after its review; True marks one still proposed

# Pieces: (code, name, Arabic name, what it holds, review state: False, True for proposed, or OK)
PARTS = [
    ("A", "Title bar", "شريط العنوان", "The strip across the top, 44 high as in Claude. Dragging it moves the window. While the side pane is open, the pane's header takes the strip's right part.", False),
    ("A1", "Sidebar header", "رأس القائمة الجانبية", "As in Claude: menu, sidebar toggle, back, forward, and the mode switch at the end. No mark or name.", True),
    ("A2", "Page header", "رأس الصفحة", "As in Claude's newer pictures: the page title, whose {cd} opens the title menu (G1); then the page's main action, Share and the Activity panel toggle. No path and no More: Claude's newer top row has neither. It ends where the side pane begins; the side pane toggle moves to D1.", True),
    ("A3", "Window controls", "أزرار النافذة", "Minimize, maximize or restore, close, in Windows' own glyphs, 46 wide each as in Claude. Desktop only.", False),
    ("B", "Sidebar", "القائمة الجانبية", "Three states: expanded, icons only, hidden.", False),
    ("B1a", "Top block", "الكتلة العليا", "As in Claude: a block of fixed items at the top (New, Search, Projects, Artifacts, Plugins in Claude), then More.", True),
    ("B1b", "Groups", "المجموعات", "Groups under small headings that fold: {cd} open, {cr} folded. They hold the product's sections, such as the mock-up's Modules and Tools. An item may have children and a sign at the end of its row.", True),
    ("B2", "Account button", "زر الحساب", "As in Claude: avatar, name · plan, and a chevron {cd}. It opens the account menu (G4). The same in every product.", True),
    ("C", "Main area", "المنطقة الرئيسية", "The open section's page. Claude's main area holds the conversation and its message box instead.", False),
    ("C1", "Page", "الصفحة", "The section's content: banners, cards, tables, an empty state while nothing is open.", False),
    ("D", "Side pane", "اللوحة الجانبية", "Beside the page, shown or closed. As in Claude, it runs the full height of the window when open, and its header takes the top row between A2 and A3.", False),
    ("D1", "Pane header", "رأس اللوحة", "In the top row, as in Claude: the open tabs (an icon and a label each; the open one is a raised pill; a long label fades out), {cd} beside some kinds of tab (the pictures show it beside an Artifacts tab only), + to open a tab (G5), the move button (G6), and the side pane toggle just before A3. No Close button.", True),
    ("D2", "Tab toolbar", "شريط أدوات التبويب", "A row under the top row that belongs to the open tab, as in Claude: the tab's title, whose {cd} opens the tab's menu (G1), and the tab's own buttons. The mock-up's caption, such as \"Selected row · 3\", becomes the title.", True),
    ("D3", "Pane body", "محتوى اللوحة", "The open tab's content.", False),
    ("D4", "Pane edge", "حافة اللوحة", "The line between the page and the pane, the full height of the window. Drag it to make the pane wider or narrower; the pictures do not show the drag.", True),
    ("D5", "Activity panel", "لوحة النشاط", "A second panel on the right, opened by its button in A2 (Ctrl+Shift+A in Claude). It sits under the top row, which runs on above it. In Claude it shows the session: where it runs, how much context it has used, and what it made. What it shows here is per product.", True),
    ("E", "Status line", "سطر الحالة", "A line along the bottom of the main area only, as Claude's line under its message box; not a strip across the window. The sidebar's bottom keeps B2, and the side pane runs to the window's bottom.", False),
    ("E1", "Status message", "رسالة الحالة", "At the start of the line: Ready, Loading, and the result of the last action.", OK),
    ("E2", "Indicators", "المؤشرات", "At the end of the line, where Claude shows the model, the effort, the permission mode and a ring: here the look, theme, direction and data source.", OK),
    ("F", "Settings window", "نافذة الإعدادات", "Opens over the window, which dims behind it. In Claude about 1,026 by 581 in a 1,280 by 672 window, centred, with rounded corners.", False),
    ("F1", "Settings header", "رأس الإعدادات", "The title at the start and Close at the end, 44 high, as in Claude.", False),
    ("F2", "Settings navigation", "تنقل الإعدادات", "As in Claude: Search, then the sections in groups split by short lines, the open one a grey pill. Claude's own sections stay, inactive and per product: Account, Billing, Usage; Your Claude, Capabilities, Notifications, Privacy, Wellbeing beside Appearance; Plugins, Code. Ours: Appearance, Accessibility, Language, and Window alone at the end, where Claude has Desktop app.", True),
    ("F3", "Settings content", "محتوى الإعدادات", "As in Claude: headings that split the page, then rows of a title (with a small tag when needed, such as Claude's Local only), a description under it, and the control at the end: a button, a switch, a list or a text box.", True),
    ("G", "Menus and dialogs", "القوائم والنوافذ المنبثقة", "Small layers that open over the window.", False),
    ("G1", "Title menu", "قائمة العنوان", "Opens from {cd} beside a title, as in Claude: the page title's in A2, or the open tab's in D2. A muted line first (in Claude, when it was updated), then the actions in groups split by lines, Delete last in red. What it lists is per product.", True),
    ("G2", "Confirm dialog", "نافذة التأكيد", "Before an action that cannot be undone: a title, one line of text, Cancel and the action. No picture of Claude's yet.", False),
    ("G3", "Tooltip", "التلميح", "Names an icon button on hover or keyboard focus and, as in Claude, gives its shortcut after the name in grey: a near-black box just under the button.", True),
    ("G4", "Account menu", "قائمة الحساب", "Opens from B2, as in Claude: who is signed in, then Settings, Usage, Language, Help, Send feedback; Upgrade plan, Get apps and extensions; Log out.", True),
    ("G5", "Tab menu", "قائمة التبويبات", "Opens from + in D1, as in Claude: the kinds of tab a product offers, each with its shortcut.", True),
    ("G6", "Move menu", "قائمة النقل", "Opens from the move button in D1, as in Claude: move this tab to the left, right, top or bottom; Expand; Open in new window.", True),
    ("G7", "App menu", "قائمة التطبيق", "Opens from Menu in A1, as in Claude: File, Edit, View, Go and Help, each opening a submenu that no picture shows.", True),
]

# Buttons: (piece, button, glyphs, scope, state, scope set by the owner, note)
BUTTONS = [
    ("A1", "Menu", "menu", FIX, OFF, False, "Opens the app menu (G7), as in Claude. Inactive until we decide what G7's submenus hold."),
    ("A1", "Sidebar toggle", "panel-left", FIX, ON, False, "Moves here from A2, as in Claude."),
    ("A1", "Back", "chevron-left", FIX, OFF, False, ""),
    ("A1", "Forward", "chevron-right", FIX, OFF, False, ""),
    ("A1", "Mode switch (Chat | Code in Claude)", "messages-square code-xml", PER, OFF, False, ""),
    ("G7", "File, Edit, View, Go, Help", "chevron-right", FIX, OFF, False, "The same five in every product, as in Claude; each opens a submenu that no picture shows. Help is also in G4."),
    ("A2", "Page title", "chevron-down", FIX, ON, False, "Its {cd} opens the title menu (G1), as the session title's does in Claude. No path: Claude shows the title alone."),
    ("A2", "The page's main action", "", PER, ON, False, "Such as Open. The page's other actions move to the title menu (G1)."),
    ("A2", "Share", "upload", PER, OFF, False, "An icon alone in the newer pictures (17 to 21); icon and label in the earlier ones (1 to 14)."),
    ("A2", "Activity panel toggle", "list", FIX, OFF, False, "Opens D5; Ctrl+Shift+A in Claude. Inactive until we decide what D5 shows."),
    ("G1", "When it was updated", "", PER, ON, False, "A muted line, not a button. Here, when the page's data was loaded."),
    ("G1", "The page's own actions", "", PER, ON, False, "Each product's, moved here from A2."),
    ("G1", "Share, Export, Open in web", "upload arrow-down-to-line external-link", PER, OFF, False, "Claude's first group in an artifact's menu."),
    ("G1", "Pin, Install as app, Rename, Duplicate", "pin laptop pencil copy", PER, OFF, False, "Install as app carries a Beta tag in Claude."),
    ("G1", "Add to project, Refresh, Details, Give feedback", "archive rotate-cw info megaphone", PER, OFF, False, "Add to project and Details open submenus {cr}."),
    ("G1", "Delete", "trash-2", PER, OFF, False, "Last, alone, in red."),
    ("A3", "Minimize, maximize or restore, close", "", FIX, ON, False, "Windows' own glyphs; desktop only."),
    ("B1a", "New", "plus", PER, OFF, False, ""),
    ("B1a", "Search", "search", PER, OFF, False, ""),
    ("B1a", "Projects", "archive", PER, OFF, False, "Carries a Beta tag in Claude."),
    ("B1a", "Artifacts", "layers-2", PER, OFF, False, ""),
    ("B1a", "Plugins", "unplug", PER, OFF, False, ""),
    ("B1a", "More", "ellipsis", FIX, ON, False, "Shows the items that do not fit."),
    ("B1b", "Fold or open a group", "chevron-down chevron-right", FIX, ON, False, ""),
    ("B1b", "The product's sections", "", PER, ON, False, "Each with the product's own icon."),
    ("B1b", "Child items and end-of-row signs", "", PER, ON, False, "A count, a warning or a merged mark, when a product needs them."),
    ("B2", "Account button", "chevron-down", FIX, ON, True, "Opens G4. Where nobody signs in, as in the ScrapeX Console, it shows the product's mark and name."),
    ("G4", "Who is signed in", "", PER, ON, False, "A line, not a button: the user, or the product when there is no user."),
    ("G4", "Settings", "settings", FIX, ON, True, "Opens F. Ctrl+, as in Claude."),
    ("G4", "Usage", "gauge", PER, OFF, True, "A product may drop it, change its job, hide it, or put another button in its place."),
    ("G4", "Language", "globe", FIX, ON, True, "Opens Settings at Language."),
    ("G4", "Help", "circle-help chevron-right", FIX, OFF, True, "Opens a submenu; what it holds is to decide."),
    ("G4", "Send feedback", "message-circle", PER, OFF, False, ""),
    ("G4", "Upgrade plan", "circle-arrow-up", PER, OFF, False, ""),
    ("G4", "Get apps and extensions", "monitor-smartphone", PER, OFF, False, ""),
    ("G4", "Log out", "log-out", PER, OFF, False, "Only where a product has sign-in."),
    ("D1", "Tabs", "", FIX, ON, False, "An icon and a label each; the open one is a raised pill. The kinds a product offers come from G5."),
    ("D1", "Chevron beside a tab", "chevron-down", PER, OFF, False, "Beside an Artifacts tab in the pictures (18 to 20), not beside Files or Background tasks (17). What it opens does not show."),
    ("D1", "Open a tab", "plus", FIX, ON, False, "Opens G5."),
    ("D1", "Move", "maximize-2", FIX, OFF, False, "Opens G6."),
    ("D1", "Side pane toggle", "panel-right", FIX, ON, False, "Moves here from A2. It sits just before A3 and stays there when the pane is closed. It replaces the old Close button."),
    ("D2", "Tab title", "chevron-down", PER, ON, False, "Such as \"Selected row · 3\". Its {cd} opens the tab's menu (G1), as an artifact's title does in Claude."),
    ("D2", "The tab's own buttons", "", PER, ON, False, "28 by 28, as in Claude. Its Files tab has collapse all, tree view and more; an artifact has comments, with {cd}, and Share."),
    ("D5", "The panel's sections", "", PER, OFF, False, "Inactive until we decide what the panel shows in each product."),
    ("G5", "Details, Console, Help", "", PER, ON, False, "The mock-up's tabs become this product's kinds of tab; their icons are to choose."),
    ("G5", "Changes", "diff", PER, OFF, False, "Ctrl+Shift+D in Claude."),
    ("G5", "Browser", "globe", PER, OFF, False, "Ctrl+Shift+B in Claude."),
    ("G5", "Files", "folder", PER, OFF, False, "Ctrl+Shift+F in Claude."),
    ("G5", "Terminal", "terminal", PER, OFF, False, "Ctrl+` in Claude."),
    ("G5", "Side chat", "messages-square", PER, OFF, False, "Ctrl+; in Claude."),
    ("G5", "Artifacts", "layers-2", PER, OFF, False, ""),
    ("G5", "Background tasks", "diamond", PER, OFF, False, ""),
    ("G6", "Move this tab to the left, right, top or bottom", "panel-left panel-right panel-top panel-bottom", FIX, OFF, False, ""),
    ("G6", "Expand", "maximize-2", FIX, OFF, False, "Ctrl+Shift+\\ in Claude."),
    ("G6", "Open in new window", "app-window", FIX, OFF, False, ""),
    ("E2", "Indicators", "", PER, ON, False, "Text for now. In Claude each one opens a picker."),
    ("F1", "Close", "x", FIX, ON, False, ""),
    ("F2", "Search settings", "search", FIX, ON, False, ""),
    ("F2", "Account, Billing, Usage", "user credit-card gauge", PER, OFF, False, "Claude's first group. Only where a product has sign-in; Usage as in G4."),
    ("F2", "Appearance", "palette", FIX, ON, False, ""),
    ("F2", "Accessibility, Language", "accessibility globe", FIX, ON, False, "Ours: Claude's list has neither."),
    ("F2", "Your Claude, Capabilities, Notifications, Privacy, Wellbeing", "concierge-bell briefcase bell shield heart", PER, OFF, False, "Claude's, beside Appearance. Your Claude takes the product's name."),
    ("F2", "The product's own sections", "", PER, ON, False, "In their own group before Window, where Claude has Plugins and Code."),
    ("F2", "Plugins, Code", "unplug code-xml", PER, OFF, False, "Claude's third group."),
    ("F2", "Window", "app-window", FIX, ON, False, "Alone at the end, where Claude has Desktop app."),
    ("F3", "Theme: System, Light, Dark", "monitor sun moon", FIX, ON, False, ""),
    ("F3", "Row controls: button, switch, list, text box", "chevron-down", FIX, ON, False, "As in Claude. Its switch is 36 by 20 and blue (#257DE0) when on, the blue of the Activity panel's meter. You chose this blue for Clay's switches and meters; its dark-theme value is not measured yet."),
]

ALLOWED = {
    "path": {"d"}, "circle": {"cx", "cy", "r"}, "line": {"x1", "y1", "x2", "y2"},
    "rect": {"x", "y", "width", "height", "rx", "ry"}, "polyline": {"points"}, "polygon": {"points"},
    "ellipse": {"cx", "cy", "rx", "ry"},
}
NUM = re.compile(r"-?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
PATHD = re.compile(r"[MmLlHhVvCcSsQqTtAaZz0-9eE.,\s+\-]+")
POINTS = re.compile(r"[0-9eE.,\s+\-]+")
ATTR = re.compile(r'([\w:-]+)="([^"]*)"')
ROOT = {"viewBox": "0 0 24 24", "fill": "none", "stroke": "currentColor", "stroke-width": "2",
        "stroke-linecap": "round", "stroke-linejoin": "round"}


def shapes(path):
    text = path.read_text(encoding="utf-8")
    m = re.fullmatch(r"\s*<svg\b([^>]*)>(.*)</svg>\s*", text, re.S)
    if not m:
        sys.exit(f"{path}: not one svg element")
    root = dict(ATTR.findall(m.group(1)))
    for k, v in ROOT.items():
        if root.get(k) != v:
            sys.exit(f"{path}: root {k}={root.get(k)!r}")
    body, pos, kept_all = m.group(2), 0, []
    for em in re.finditer(r"<(\w+)\b([^>]*?)/>", body):
        if body[pos:em.start()].strip():
            sys.exit(f"{path}: unexpected content")
        pos = em.end()
        tag, raw = em.group(1), em.group(2)
        if tag not in ALLOWED or ATTR.sub("", raw).strip():
            sys.exit(f"{path}: <{tag}> not allowed")
        kept = []
        for k, v in ATTR.findall(raw):
            if k == "fill" and v in ("currentColor", "none"):
                kept.append(f'fill="{v}"')
                continue
            if k not in ALLOWED[tag]:
                sys.exit(f"{path}: attribute {k} on {tag}")
            check = PATHD if k == "d" else POINTS if k == "points" else NUM
            if not check.fullmatch(v):
                sys.exit(f"{path}: bad value for {k}")
            kept.append(f'{k}="{v}"')
        kept_all.append(f"<{tag} {' '.join(kept)}/>")
    if body[pos:].strip():
        sys.exit(f"{path}: trailing content")
    return "".join(kept_all)


GLYPHS = sorted({g for b in BUTTONS for g in b[2].split()} | {"chevron-down", "chevron-right"})
symbols = "".join(
    f'<symbol id="l-{n}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    f'stroke-linecap="round" stroke-linejoin="round">{shapes(svg_dir / "lucide" / (n + ".svg"))}</symbol>'
    for n in GLYPHS)


def ic(n, cls="i"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#l-{n}"/></svg>'


def b(n, scope=FIX, state=ON):
    cls = "b" + (" per" if scope == PER else "") + (" off" if state == OFF else "")
    return f'<span class="{cls}">{ic(n)}</span>'


def row(n, label, scope, state, extra=""):
    cls = "it" + (" per" if scope == PER else "") + (" off" if state == OFF else "")
    return f'<span class="{cls}">{ic(n)}<span>{e(label)}</span>{extra}</span>'


def review_mark(state):
    """The mark a piece carries: proposed while it waits for the owner, approved once they said yes."""
    if state is True:
        return '<em class="prop">proposed</em>'
    if state == OK:
        return '<em class="apr">approved</em>'
    return ""


def tag(code):
    return f'<b class="tag">{code}</b>' + review_mark(STATE.get(code, False))


def p(code):
    return f'data-p="{code}"'


def fmt(text):
    """Escapes text, then swaps the {cd} and {cr} tokens for the chevrons they name."""
    return e(text).replace("{cd}", ic("chevron-down", "i inl")).replace("{cr}", ic("chevron-right", "i inl"))


STATE = {c: ch for c, *_, ch in PARTS}
CAPS = ('<span class="cap"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10"/></svg></span>'
        '<span class="cap"><svg viewBox="0 0 16 16" aria-hidden="true"><rect x="3.5" y="3.5" width="9" height="9" rx="1"/></svg></span>'
        '<span class="cap"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 4l8 8M12 4l-8 8"/></svg></span>')

window = f"""
<div class="win" role="img" aria-label="Sketch of the mbi-window parts">
 <div class="r a1" {p('A1')}>{tag('A1')}{b('menu', FIX, OFF)}{b('panel-left')}{b('chevron-left', FIX, OFF)}{b('chevron-right', FIX, OFF)}<span class="grow"></span><span class="sw per off">{ic('messages-square')}{ic('code-xml')}</span></div>
 <div class="r a2" {p('A2')}>{tag('A2')}<span class="tt2"><b>StationX</b>{ic('chevron-down')}</span><span class="grow"></span><span class="act per">Open</span>{b('upload', PER, OFF)}{b('list', FIX, OFF)}</div>
 <div class="side">
  <div class="r col b1a" {p('B1a')}>{tag('B1a')}<div class="list">{row('plus', 'New', PER, OFF)}{row('search', 'Search', PER, OFF)}{row('archive', 'Projects', PER, OFF, '<span class="beta">Beta</span>')}{row('layers-2', 'Artifacts', PER, OFF)}{row('unplug', 'Plugins', PER, OFF)}{row('ellipsis', 'More', FIX, ON)}</div></div>
  <div class="r col b1b" {p('B1b')}>{tag('B1b')}<div class="list"><span class="gh">Modules{ic('chevron-down')}</span><span class="it sel per"><i class="ph"></i><span>StationX</span></span><span class="it per"><i class="ph"></i><span>Price analysis</span><span class="cnt">2</span></span><span class="gh">Tools{ic('chevron-down')}</span><span class="it per"><i class="ph"></i><span>Log</span></span><span class="it per"><i class="ph"></i><span>ETL</span><span class="cnt">1</span></span><span class="gh">Recent{ic('chevron-right')}</span></div></div>
  <div class="r b2" {p('B2')}>{tag('B2')}<span class="av">U</span><span>User · Plan</span><span class="grow"></span>{ic('chevron-down')}</div>
 </div>
 <div class="r c1" {p('C1')}>{tag('C1')}<div class="sk-page"><i class="sk bn"></i><span class="cards"><i class="sk"></i><i class="sk"></i></span><i class="sk ln"></i><i class="sk ln"></i><i class="sk ln"></i><i class="sk ln s"></i></div></div>
 <div class="pane">
  <div class="r d4" {p('D4')}>{tag('D4')}</div>
  <div class="ptop">
   <div class="r d1" {p('D1')}>{tag('D1')}<span class="tabs2"><span class="tab per"><i class="ph"></i>Console</span><span class="tab sel per"><i class="ph"></i>Details</span></span>{b('chevron-down', PER, OFF)}{b('plus')}<span class="grow"></span>{b('maximize-2', FIX, OFF)}{b('panel-right')}</div>
   <div class="r a3" {p('A3')}>{tag('A3')}{CAPS}</div>
  </div>
  <div class="r d2" {p('D2')}>{tag('D2')}<span class="per ttl">Selected row · 3{ic('chevron-down', 'i inl')}</span><span class="grow"></span><span class="b per"><i class="ph"></i></span><span class="b per"><i class="ph"></i></span></div>
  <div class="r d3" {p('D3')}>{tag('D3')}<div class="sk-page"><i class="sk ln"></i><i class="sk ln s"></i><i class="sk ln"></i><i class="sk ln s"></i></div></div>
 </div>
 <div class="sb">
  <div class="r e1" {p('E1')}>{tag('E1')}<span>Ready</span></div>
  <div class="r e2" {p('E2')}><span class="per"><i class="dot"></i>Clay · System · LTR</span>{tag('E2')}</div>
 </div>
</div>"""

settings = f"""
<div class="set" role="img" aria-label="Sketch of the Settings window parts">
 <div class="r f1" {p('F1')}>{tag('F1')}<b>Settings</b><span class="grow"></span>{b('x')}</div>
 <div class="fb">
  <div class="r col f2" {p('F2')}>{tag('F2')}<div class="list"><span class="srch">{ic('search')}Search settings</span>
   {row('user', 'Account', PER, OFF)}{row('credit-card', 'Billing', PER, OFF)}{row('gauge', 'Usage', PER, OFF)}<hr>
   <span class="it sel">{ic('palette')}<span>Appearance</span></span>{row('accessibility', 'Accessibility', FIX, ON)}{row('globe', 'Language', FIX, ON)}
   {row('concierge-bell', 'Your product', PER, OFF)}{row('briefcase', 'Capabilities', PER, OFF)}{row('bell', 'Notifications', PER, OFF)}{row('shield', 'Privacy', PER, OFF)}{row('heart', 'Wellbeing', PER, OFF)}<hr>
   <span class="it per"><i class="ph"></i><span>The product's own</span></span>{row('unplug', 'Plugins', PER, OFF)}{row('code-xml', 'Code', PER, OFF)}<hr>
   {row('app-window', 'Window', FIX, ON)}</div></div>
  <div class="r f3" {p('F3')}>{tag('F3')}<div class="rows"><b class="h">Appearance</b>
   <span class="row"><span class="rt"><span>Look</span><small>Clay or Mint</small></span><span class="cards2"><span class="card on">Clay</span><span class="card">Mint</span></span></span>
   <span class="row"><span class="rt"><span>Theme</span><small>System follows Excel, or Windows</small></span><span class="seg"><span class="sel">{ic('monitor')}System</span><span>{ic('sun')}Light</span><span>{ic('moon')}Dark</span></span></span>
   <span class="row"><span class="rt"><span>Interface font</span><small>The look's own, or the system's</small></span><span class="pick">Default · the look's{ic('chevron-down')}</span></span>
   <span class="row per"><span class="rt"><span>A setting <span class="beta">tag</span></span><small>What it does, in one line</small></span><span class="tg"><i></i></span></span></div></div>
 </div>
</div>"""

account_menu = (
    f'<div class="r o col g4" {p("G4")}>{tag("G4")}<div class="menu am">'
    '<small class="who per">user@example.com</small>'
    f'{row("settings", "Settings", FIX, ON, "<kbd>Ctrl+,</kbd>")}'
    f'{row("gauge", "Usage", PER, OFF)}'
    f'{row("globe", "Language", FIX, ON)}'
    f'{row("circle-help", "Help", FIX, OFF, ic("chevron-right", "i end"))}'
    f'{row("message-circle", "Send feedback", PER, OFF)}<hr>'
    f'{row("circle-arrow-up", "Upgrade plan", PER, OFF)}'
    f'{row("monitor-smartphone", "Get apps and extensions", PER, OFF)}<hr>'
    f'{row("log-out", "Log out", PER, OFF)}</div></div>')

tab_menu = (
    f'<div class="r o col g5" {p("G5")}>{tag("G5")}<div class="menu">'
    '<span class="it per"><i class="ph"></i><span>Details</span></span>'
    '<span class="it per"><i class="ph"></i><span>Console</span></span>'
    '<span class="it per"><i class="ph"></i><span>Help</span></span><hr>'
    f'{row("diff", "Changes", PER, OFF, "<kbd>Ctrl+Shift+D</kbd>")}'
    f'{row("globe", "Browser", PER, OFF, "<kbd>Ctrl+Shift+B</kbd>")}'
    f'{row("folder", "Files", PER, OFF, "<kbd>Ctrl+Shift+F</kbd>")}'
    f'{row("terminal", "Terminal", PER, OFF, "<kbd>Ctrl+`</kbd>")}<hr>'
    f'{row("messages-square", "Side chat", PER, OFF, "<kbd>Ctrl+;</kbd>")}'
    f'{row("layers-2", "Artifacts", PER, OFF)}'
    f'{row("diamond", "Background tasks", PER, OFF)}</div></div>')

move_menu = (
    f'<div class="r o col g6" {p("G6")}>{tag("G6")}<div class="menu">'
    '<small class="mlab">Move this tab to</small>'
    f'<span class="places off">{ic("panel-left")}{ic("panel-right")}{ic("panel-top")}{ic("panel-bottom")}</span><hr>'
    f'{row("maximize-2", "Expand", FIX, OFF, "<kbd>Ctrl+Shift+&#92;</kbd>")}<hr>'
    f'{row("app-window", "Open in new window", FIX, OFF)}</div></div>')

BETA = '<span class="beta">Beta</span>'
title_menu = (
    f'<div class="r o col g1" {p("G1")}>{tag("G1")}<div class="menu">'
    '<small class="who per">Loaded 3 minutes ago</small>'
    '<span class="it per"><i class="ph"></i><span>The page\'s own actions</span></span><hr>'
    f'{row("upload", "Share", PER, OFF)}{row("arrow-down-to-line", "Export", PER, OFF)}{row("external-link", "Open in web", PER, OFF)}<hr>'
    f'{row("pin", "Pin", PER, OFF)}{row("laptop", "Install as app", PER, OFF, BETA)}'
    f'{row("pencil", "Rename", PER, OFF)}{row("copy", "Duplicate", PER, OFF)}'
    f'{row("archive", "Add to project", PER, OFF, ic("chevron-right", "i end"))}{row("rotate-cw", "Refresh", PER, OFF)}'
    f'{row("info", "Details", PER, OFF, ic("chevron-right", "i end"))}{row("megaphone", "Give feedback", PER, OFF)}<hr>'
    f'<span class="it per off dn">{ic("trash-2")}<span>Delete</span></span></div></div>')

app_menu = (
    f'<div class="r o col g7" {p("G7")}>{tag("G7")}<div class="menu">'
    + "".join(f'<span class="it off"><span>{n}</span>{ic("chevron-right", "i end")}</span>' for n in ("File", "Edit", "View", "Go", "Help"))
    + '</div></div>')

overlays = f"""
<div class="ovl">
 {app_menu}
 {title_menu}
 {account_menu}
 <div class="r o col g2" {p('G2')}>{tag('G2')}<div class="dlg"><b>Stop the run?</b><small>Rows already loaded stay.</small><span class="btns"><span class="act">Cancel</span><span class="act dn">Stop</span></span></div></div>
 <div class="r o col g3" {p('G3')}>{tag('G3')}<div class="tipw">{b('list', FIX, OFF)}<span class="tip">Activity panel<kbd>Ctrl+Shift+A</kbd></span></div></div>
 {tab_menu}
 {move_menu}
</div>"""

activity = f"""
<div class="awin" role="img" aria-label="Sketch of the window with the Activity panel open">
 <div class="atop">
  <div class="r a2" {p('A2')}>{tag('A2')}<span class="tt2"><b>StationX</b>{ic('chevron-down')}</span><span class="grow"></span><span class="act per">Open</span>{b('upload', PER, OFF)}<span class="b prs off">{ic('list')}</span>{b('panel-right')}</div>
  <div class="r a3" {p('A3')}>{tag('A3')}{CAPS}</div>
 </div>
 <div class="r c1" {p('C1')}>{tag('C1')}<div class="sk-page"><i class="sk bn"></i><i class="sk ln"></i><i class="sk ln"></i><i class="sk ln s"></i></div></div>
 <div class="r col d5" {p('D5')}>{tag('D5')}<div class="list off">
  <small class="sec">Section</small>
  <span class="it per"><i class="ph"></i><span>Row</span><small class="nt">note</small></span>
  <span class="it per"><i class="ph"></i><span>Row</span><small class="nt">note</small></span>
  <span class="it per"><i class="ph"></i><span>Row</span><small class="nt">note</small></span>
  <hr>
  <span class="it per"><span>Row with a meter</span><span class="meter"><i></i></span></span>
  <hr>
  <small class="sec">Section</small>
  <span class="it per"><i class="ph"></i><span>Row</span><small class="nt">note</small></span>
  <span class="it per"><i class="ph"></i><span>Row</span><small class="nt">note</small></span>
 </div></div>
</div>"""

part_rows = []
for code, name, ar, holds, changed in PARTS:
    if len(code) == 1:
        part_rows.append(f'<tr class="grp" {p(code)}><th colspan="4"><span class="gc">{code}</span> {e(name)} · <span lang="ar" dir="rtl">{e(ar)}</span> <small>{fmt(holds)}</small></th></tr>')
    else:
        part_rows.append(f'<tr {p(code)}><td><b class="tag">{code}</b>{review_mark(changed)}</td><td>{e(name)}</td><td lang="ar" dir="rtl">{e(ar)}</td><td>{fmt(holds)}</td></tr>')

btn_rows = []
for piece, label, glyphs, scope, state, owner, note in BUTTONS:
    g = " ".join(f'<span class="gl">{ic(n)}<code>{e(n)}</code></span>' for n in glyphs.split()) or '<span class="mute2">none</span>'
    sc = ("Fixed" if scope == FIX else "Per product") + (" · you said" if owner else "")
    st = "Active" if state == ON else "Inactive"
    btn_rows.append(
        f'<tr {p(piece)}><td><b class="tag">{piece}</b>{review_mark(STATE.get(piece, False))}</td><td>{e(label)}</td><td>{g}</td>'
        f'<td><span class="chip {scope}">{e(sc)}</span></td><td><span class="chip {state}">{st}</span></td><td>{fmt(note)}</td></tr>')

n_on = sum(1 for x in BUTTONS if x[4] == ON)
n_off = len(BUTTONS) - n_on
n_fix = sum(1 for x in BUTTONS if x[3] == FIX)
n_sub = sum(1 for c, *_ in PARTS if len(c) > 1)
n_grp = sum(1 for c, *_ in PARTS if len(c) == 1)

legend = (f'<div class="legend"><span>{b("settings")} Fixed: the same in every product</span>'
          f'<span>{b("gauge", PER)} Per product: a product may change it and its icon, hide it, drop it, or put another button in its place</span>'
          f'<span>{b("circle-help", FIX, OFF)} Inactive until we decide</span>'
          '<span><em class="prop">proposed</em> Changed by your review, waiting for your yes or no</span>'
          '<span><em class="apr">approved</em> You said yes</span></div>')

page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>mbi-window parts</title>
<meta name="claude:search" content="A labelled map of the mbi-window shell: a sketch of the window, its Settings window and its pop-up layers, each part tagged with a letter and number, then a table of the parts with English and Arabic names and a table of every button, marked fixed in every product or per product, and active or inactive until decided. It works like an architect's plan or an exploded diagram with callouts.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,400;7..72,600&family=Noto+Naskh+Arabic:wght@400;600&display=swap" rel="stylesheet">
<style>
/* VOICE: a plan sheet for a build: plain, exact, every part findable at a glance.
   IDEA: an architect's floor plan, the window drawn in thin ink with a tag on every room.
   PICTURE: the window sketch with its buttons in place, inactive ones greyed, per-product ones dashed.
   COLOUR and TYPE: white ground and ink; carmine tags; prussian for names and proposals; Literata, Noto Naskh for Arabic.
   LAYOUT: modest title, legend, the sketches, the parts table, the buttons table. */
:root{{color-scheme:light dark;--bg:light-dark(#ffffff,#0f1217);--ink:light-dark(#10131a,#e6e8ee);--mute:light-dark(#596070,#9ca3b4);--line:light-dark(#cdd1d9,#3a404c);--soft:light-dark(#f2f3f6,#1a1e26);--tag:light-dark(#c1121f,#ff8f97);--hi:light-dark(#fdecee,#3a1c20);--acc:light-dark(#0b4f8a,#8bbcec);--ok:light-dark(#1d6b3a,#7fd39b)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Literata,Georgia,serif;overflow-x:clip}}
[lang=ar]{{font-family:'Noto Naskh Arabic',Literata,serif}}
.band{{padding:clamp(20px,3vw,40px) max(5vw,16px)}}
h1{{font-weight:600;font-size:clamp(28px,4vw,42px);line-height:1.08;text-wrap:balance;margin:0 0 14px;max-width:24ch}}
h2{{font-weight:600;font-size:24px;line-height:1.2;margin:0 0 6px}}
.lead{{font-size:17px;max-width:72ch;margin:0 0 8px}}.mute{{color:var(--mute);font-size:14px;max-width:80ch;margin:0 0 12px}}
.scroll{{overflow-x:auto;padding:4px 2px 10px}}
.tag{{flex:none;font:600 11px/1 Literata,serif;color:var(--tag);background:var(--hi);border:1px solid var(--tag);border-radius:4px;padding:3px 4px}}
.prop,.apr{{flex:none;font:italic 11px/1 Literata,serif;color:var(--acc);border:1px solid var(--acc);border-radius:999px;padding:2px 6px;margin-left:4px}}.apr{{color:var(--ok);border-color:var(--ok)}}
.legend{{display:flex;flex-wrap:wrap;gap:8px 22px;font-size:14px;max-width:1240px;margin:6px 0 0}}.legend>span{{display:flex;align-items:center;gap:8px}}
.i{{width:16px;height:16px;flex:none}}.i.end{{margin-left:auto}}
.b{{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:6px;flex:none}}
.per{{outline:1.5px dashed var(--mute);outline-offset:1px;border-radius:6px}}
.off{{opacity:.38}}
.r{{position:relative;display:flex;align-items:center;gap:6px;padding:6px 10px;border:0 solid var(--line);transition:background-color .15s,box-shadow .15s}}
.r.on,tr.on>*{{background:var(--hi)}}.r.on{{box-shadow:inset 0 0 0 2px var(--tag)}}
.grow{{flex:1}}
.r.col{{flex-wrap:wrap;align-content:flex-start;row-gap:6px}}.r.col>.list,.r.col>.menu,.r.col>.dlg,.r.col>.tipw{{flex:1 0 100%}}
.i.inl{{width:14px;height:14px;vertical-align:-2px;margin:0 1px}}
.win{{width:1256px;height:620px;border:1.5px solid var(--ink);border-radius:10px;display:grid;grid-template-columns:290px minmax(0,1fr) 546px;grid-template-rows:44px minmax(0,1fr) 30px;overflow:hidden;font-size:13px}}
.win>.a1{{grid-row:1;grid-column:1;border-bottom-width:1px}}.win>.a2{{grid-row:1;grid-column:2;border-bottom-width:1px}}.win>.side{{grid-row:2/4;grid-column:1}}.win>.c1{{grid-row:2;grid-column:2}}.win>.pane{{grid-row:1/4;grid-column:3}}
.a1{{border-right-width:1px;gap:4px}}
.sw{{display:inline-flex;gap:6px;padding:3px 6px}}
.tt2{{display:inline-flex;align-items:center;gap:4px}}
.act{{border:1px dashed var(--line);border-radius:6px;padding:2px 10px;font-size:12px}}.act.per{{border-color:transparent}}
.a3{{justify-content:flex-end;gap:0;padding-right:0}}.a3 .tag{{margin-right:auto}}
.cap{{width:40px;height:30px;display:grid;place-items:center}}.cap svg{{width:14px;height:14px;fill:none;stroke:currentColor;stroke-width:1}}
.side{{display:flex;flex-direction:column;border-right:1px solid var(--line)}}
.b1a,.b1b{{align-items:flex-start}}.b1a{{padding-bottom:10px}}.b1b{{flex:1}}.b2{{border-top-width:1px;padding-top:8px;padding-bottom:8px}}
.list{{display:grid;gap:3px;flex:1}}
.gh{{display:flex;align-items:center;gap:4px;font-size:11px;color:var(--mute);padding:6px 8px 1px}}.gh .i{{width:12px;height:12px}}
.it{{display:flex;align-items:center;gap:8px;padding:3px 8px;border-radius:6px}}.it.sel{{background:var(--soft)}}
.beta{{font-size:10px;background:var(--soft);border-radius:999px;padding:0 6px;color:var(--mute)}}
.cnt{{margin-left:auto;font-size:11px;color:var(--mute)}}
.ph{{width:14px;height:14px;border:1.2px dashed var(--mute);border-radius:50%;flex:none}}
.av{{width:20px;height:20px;border-radius:50%;background:var(--acc);color:var(--bg);display:grid;place-items:center;font-size:11px;font-weight:600;flex:none}}
.c1{{grid-row:2;align-items:flex-start}}
.sk-page{{flex:1;display:grid;gap:8px}}.sk{{display:block;background:var(--soft);border-radius:6px;height:14px}}
.sk.bn{{height:26px}}.cards{{display:grid;grid-template-columns:1fr 1fr;gap:8px}}.cards .sk{{height:64px}}.sk.s{{width:60%}}
.pane{{position:relative;display:flex;flex-direction:column;border-left:1px solid var(--line)}}
.d4{{position:absolute;left:-1px;top:0;bottom:0;width:20px;padding:0;border-left:2px dashed var(--tag);z-index:1;align-items:center}}.d4 .tag{{margin-left:4px}}
.ptop{{display:flex;height:44px;flex:none;border-bottom:1px solid var(--line)}}.ptop .d1{{flex:1;gap:4px;padding-left:24px}}.ptop .a3,.atop .a3{{flex:none;padding-left:8px}}
.d2{{color:var(--mute);font-size:12px;padding-left:28px;border-bottom-width:1px;height:38px;flex:none;gap:4px}}.ttl{{padding:1px 6px;color:var(--ink)}}.d3{{flex:1;align-items:flex-start;padding-left:28px}}
.tabs2{{display:flex;gap:4px;align-items:center}}.tab{{display:flex;align-items:center;gap:6px;padding:3px 10px;border-radius:7px;border:1px solid transparent;font-size:12.5px}}.tab.sel{{flex:none;border-color:var(--line);background:var(--bg);box-shadow:0 1px 3px rgb(0 0 0 / .14)}}.tab:not(.sel){{overflow:hidden;white-space:nowrap;-webkit-mask-image:linear-gradient(90deg,#000 60%,transparent);mask-image:linear-gradient(90deg,#000 60%,transparent)}}
.b.prs{{background:var(--soft)}}
.awin{{width:820px;height:340px;border:1.5px solid var(--ink);border-radius:10px;display:grid;grid-template-columns:minmax(0,1fr) 320px;grid-template-rows:44px minmax(0,1fr);overflow:hidden;font-size:13px}}
.atop{{grid-column:1/-1;display:flex;border-bottom:1px solid var(--line)}}.atop .a2{{flex:1}}.awin>.c1{{grid-row:2;grid-column:1}}.awin>.d5{{grid-row:2;grid-column:2;border-left:1px solid var(--line)}}
.d5 .list{{gap:2px}}.sec{{font-size:11px;color:var(--mute);padding:6px 8px 2px}}.nt{{margin-left:auto;font-size:11px;color:var(--mute)}}.d5 hr{{border:0;border-top:1px solid var(--line);margin:4px 0;width:100%}}
.meter{{margin-left:auto;width:36px;height:6px;border-radius:3px;background:var(--soft);overflow:hidden}}.meter i{{display:block;width:41%;height:100%;background:var(--acc)}}
.sb{{grid-row:3;grid-column:2;display:flex;justify-content:space-between;font-size:12px;color:var(--mute)}}.sb .per{{padding:1px 4px}}
.dot{{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--acc);margin-right:6px}}
.set{{width:760px;border:1.5px solid var(--ink);border-radius:14px;display:grid;grid-template-rows:44px auto;overflow:hidden;font-size:13px}}
.f1{{border-bottom-width:1px}}.fb{{display:grid;grid-template-columns:220px minmax(0,1fr)}}
.f2{{align-items:flex-start;border-right-width:1px}}.f3{{align-items:flex-start}}.f2 .list{{gap:2px}}.f2 hr{{border:0;border-top:1px solid var(--line);margin:4px 8px;width:auto}}
.rt{{display:grid;line-height:1.3}}.rt small{{color:var(--mute);font-size:11.5px}}
.tg{{width:30px;height:17px;border-radius:999px;background:var(--acc);position:relative;flex:none}}.tg i{{position:absolute;right:2px;top:2px;width:13px;height:13px;border-radius:50%;background:var(--bg)}}
.srch{{display:flex;align-items:center;gap:8px;background:var(--soft);border-radius:6px;padding:5px 8px;color:var(--mute);margin-bottom:6px}}
.rows{{flex:1;display:grid;gap:12px}}.rows .h{{font-weight:600}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:12px;border-bottom:1px solid var(--line);padding-bottom:10px}}
.cards2{{display:flex;gap:8px}}.card{{width:64px;height:38px;border:1px solid var(--line);border-radius:8px;display:grid;place-items:center}}.card.on{{border:1.5px solid var(--ink)}}
.seg{{display:inline-flex;border:1px solid var(--line);border-radius:8px;overflow:hidden}}.seg span{{display:flex;align-items:center;gap:5px;padding:4px 9px}}.seg .sel{{background:var(--soft)}}
.pick{{display:inline-flex;align-items:center;gap:8px;background:var(--soft);border-radius:6px;padding:4px 10px}}
.ovl{{display:flex;flex-wrap:wrap;gap:16px;margin-top:16px;align-items:flex-start}}
.o{{border:1.5px solid var(--ink);border-radius:10px;align-items:flex-start;width:210px;min-height:118px;font-size:13px}}
.g1{{width:290px}}.g4{{width:300px}}.g5{{width:280px}}.g6{{width:250px}}.g7{{width:170px}}
.mlab{{font-size:11px;color:var(--mute);padding:4px 8px 0}}.menu>.places{{display:flex;gap:14px;padding:6px 8px}}
.menu{{display:grid;gap:2px;border:1px solid var(--line);border-radius:8px;padding:4px;flex:1}}.menu>span{{padding:4px 8px;border-radius:6px}}
.menu hr{{border:0;border-top:1px solid var(--line);margin:3px 6px;width:auto}}
.who{{color:var(--mute);padding:4px 8px;font-size:12px}}
kbd{{margin-left:auto;font:12px Literata,serif;color:var(--mute)}}
.dlg{{display:grid;gap:4px;flex:1}}.dlg small{{color:var(--mute)}}.btns{{display:flex;gap:6px;justify-content:flex-end;margin-top:6px}}.dn{{border-color:var(--tag);color:var(--tag)}}
.tipw{{display:grid;justify-items:start;gap:6px}}.tip{{display:inline-flex;align-items:center;background:var(--ink);color:var(--bg);border-radius:6px;padding:3px 10px;font-size:12px}}.tip kbd{{margin-left:10px;color:light-dark(#a3a9b8,#4f5665)}}
table{{border-collapse:collapse;width:100%;max-width:1240px;font-size:15px}}
th,td{{text-align:start;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}}
thead th{{font-size:13px;color:var(--mute);font-weight:400}}
tr.grp th{{padding-top:22px;font-weight:600;font-size:17px}}tr.grp small{{display:block;font-weight:400;font-size:14px;color:var(--mute)}}
.gc{{color:var(--tag)}}
.gl{{display:inline-flex;align-items:center;gap:5px;margin:0 10px 4px 0;color:var(--acc)}}.gl .i{{color:var(--ink)}}
.chip{{display:inline-block;font-size:13px;border-radius:999px;padding:1px 9px;border:1px solid var(--line);white-space:nowrap}}
.chip.fixed{{border-color:var(--ink)}}.chip.per{{border-style:dashed;outline:0}}.chip.on{{color:var(--ok);border-color:var(--ok)}}.chip.off{{opacity:1;color:var(--mute)}}
.mute2{{color:var(--mute)}}
code{{font-size:13px;overflow-wrap:anywhere}}
.note{{border-left:3px solid var(--tag);padding:2px 0 2px 14px;max-width:80ch}}
@media(max-width:600px){{table{{font-size:13px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:10px}}.stack td{{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}}.stack td::before{{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal}}.stack td:empty{{display:none}}}}
@media(prefers-reduced-motion:reduce){{.r{{transition:none}}}}
</style>
<script>new MutationObserver(()=>{{for(const c of document.querySelectorAll('.stack td:not([data-l])')){{let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}}}).observe(document,{{childList:true,subtree:true}})</script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>
<header class="band">
<h1>mbi-window in {n_grp} parts and {n_sub} pieces, each with a code to point at</h1>
<p class="lead">Your reviews are drawn in, each change marked <em class="prop">proposed</em>: A1, B1 and B2 against Claude's sidebar, with the account menu as G4; part D against Claude's side pane, with the Activity panel as D5 and the pane's two menus as G5 and G6; and now the rest, from your earlier pictures: A2, the status line E, Settings F, the title menu G1, the tooltip G3, and Claude's app menu as G7. You approved E, the status line, so its pieces now read <em class="apr">approved</em>, and you chose Claude's blue for Clay's switches and meters. Every button shows whether it is fixed in every product or decided per product, and whether it works now or waits, inactive, until we decide.</p>
<p class="mute">Not to scale. The sizes will follow Claude's window as measured (the title bar is 44 high). Dashed circles stand for each product's own icons. Point at a piece, or at a row of a table, to light up both. The window sketch is about 1,250 wide: in a narrow pane, scroll it sideways.</p>
{legend}
</header>
<section class="band" style="padding-top:0;padding-inline:max(2vw,12px)">
<h2>The window</h2>
<div class="scroll">{window}</div>
<h2 style="margin-top:22px">When the Activity panel is open</h2>
<p class="mute">In Claude's picture it is open while the side pane is closed. It sits under the top row, which runs on above it to the window controls; the side pane toggle keeps its place.</p>
<div class="scroll">{activity}</div>
<h2 style="margin-top:22px">The Settings window, and the pop-ups</h2>
<div class="scroll">{settings}{overlays}</div>
</section>
<section class="band">
<h2>Changes from the approved mock-up</h2>
<p class="note"><b>Approved on 2026-12-07.</b> The mock-up drew a separate window frame above the window: the mark, the window's title and the window controls. Here it joins the title bar, as in Claude: the window controls sit at the right end of A (A3), and the window's title stays where Windows shows it, in the taskbar and Alt+Tab.</p>
<p class="note"><b>Approved on 2026-12-07.</b> The mock-up drew a status bar across the whole window. Claude has none: its sidebar ends with the account button, its side pane runs to the window's bottom, and only the main area has a line, under its message box (the model, the effort, the permission mode and a ring). So E is that line, along the bottom of the main area only, with the same message and indicators. Your words: <span lang="ar" dir="rtl">«نعم، سطر كما في Claude»</span>.</p>
<h2 style="margin-top:22px">Two sets of Claude pictures</h2>
<p class="note">Your pictures 1 to 14 and 17 to 21 show two versions of Claude's window. In the earlier one, the top row held Terminal, Changes, Browser, Files and More beside Share; an artifact opened in a pane of its own, with a Close button; and Share had a label. In the newer one, those tools open as tabs from + in the side pane (G5), the side pane toggle closes the pane, and Share is an icon alone. This page follows the newer version. The earlier More menu also held Plan and Keep awake for this session, which no newer picture shows.</p>
</section>
<section class="band">
<h2>The parts</h2>
<div class="scroll"><table class="stack"><thead><tr><th>Code</th><th>Part</th><th>الجزء</th><th>What it holds</th></tr></thead><tbody>
{"".join(part_rows)}
</tbody></table></div>
<p class="mute" style="margin-top:14px">States, as in the mock-up: the sidebar is expanded, icons only, or hidden; the side pane and the Activity panel are each shown or closed. In a narrow window the sidebar opens as a drawer over the page and the side pane covers the page, with the page dimmed behind. Settings and the confirm dialog open over the window, which dims behind them.</p>
</section>
<section class="band">
<h2>Every button: {n_fix} fixed, {len(BUTTONS) - n_fix} per product; {n_on} active, {n_off} inactive</h2>
<p class="mute">Glyphs from Lucide 0.436.0 at <a href="https://github.com/lucide-icons/lucide/tree/{LSHA}/icons">lucide-icons/lucide@{LSHA[:7]}</a>; the window controls are Windows' own. "You said" marks a scope you set: the account button, and Settings, Language, Help and Usage in its menu. Every other scope is my proposal.</p>
<div class="scroll"><table class="stack"><thead><tr><th>Piece</th><th>Button</th><th>Glyph</th><th>Scope</th><th>Now</th><th>Note</th></tr></thead><tbody>
{"".join(btn_rows)}
</tbody></table></div>
<p class="mute" style="margin-top:14px">Not drawn yet, because no picture shows them: what the submenus of G7 and of Help in G4 hold, the title menu of a Claude session, Claude's confirm dialog (G2), and Settings' other pages. Each joins, inactive, when a picture shows it.</p>
</section>
<script>
{{
const all = [...document.querySelectorAll('[data-p]')];
function light(code, on) {{ for (const el of all) if (el.dataset.p === code) el.classList.toggle('on', on); }}
for (const el of all) {{
  el.addEventListener('mouseenter', () => light(el.dataset.p, true));
  el.addEventListener('mouseleave', () => light(el.dataset.p, false));
}}
}}
</script>
</body>
</html>
"""
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8", newline="\n")
print(f"wrote {out}: {n_grp} parts, {n_sub} pieces, {len(BUTTONS)} buttons ({n_on} active, {n_off} inactive), {len(GLYPHS)} glyphs, {len(page)} chars")

if md_out:
    def cell(text):
        return text.replace("|", r"\|").replace("{cd}", "⌄").replace("{cr}", "›")
    lines = ["| Piece | Button | Lucide glyph | Scope | Now | Note |", "|---|---|---|---|---|---|"]
    for piece, label, glyphs, scope, state, owner, note in BUTTONS:
        g = ", ".join(f"`{n}`" for n in glyphs.split()) or "none"
        sc = ("Fixed" if scope == FIX else "Per product") + (" (owner)" if owner else "")
        st = "Active" if state == ON else "Inactive"
        lines.append(f"| {piece} | {cell(label)} | {g} | {sc} | {st} | {cell(note)} |")
    md_out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {md_out}: {len(BUTTONS)} rows")
