import sys
src_dir = sys.argv[1]
head = open(src_dir + "/WidthShare.cs", encoding="utf-8").read()
NL = chr(10)

def variant(name, edits):
    text = head.replace("public sealed class WidthShare" + NL, "public sealed class " + name + NL)
    assert text != head, name + ": class rename"
    for old, new in edits:
        n = text.count(old)
        assert n == 1, name + ": expected one match, found " + str(n) + " for " + repr(old[:60])
        text = text.replace(old, new)
    text = text.replace("public WidthShare(", "public " + name + "(")
    open(src_dir + "/" + name + ".cs", "w", encoding="utf-8", newline=NL).write(text)
    print("wrote", name)

act_head = "            return _activityPanelOpen && _width >= WindowSizes.ActivityPanelShownFrom ? WindowSizes.ActivityPanelWidth : 0;"
act_q1a = NL.join([
    "            if (!_activityPanelOpen || _width < WindowSizes.ActivityPanelShownFrom)",
    "                return 0;",
    "            bool bothFit = _width - (long)_sidebarWidth - WindowSizes.ActivityPanelWidth >= WindowSizes.PageFloor;",
    "            return _sidebarOn && !bothFit ? 0 : WindowSizes.ActivityPanelWidth;",
])
variant("WidthShareQ1A", [(act_head, act_q1a)])

tog_head = NL.join([
    "            else",
    "                _sidebarOverPage = !_sidebarOverPage;",
])
tog_q2a = NL.join([
    "            else",
    "            {",
    "                _sidebarOverPage = !_sidebarOverPage;",
    "                _sidebarOn = _sidebarOverPage;",
    "            }",
])
variant("WidthShareQ2A", [(tog_head, tog_q2a)])

variant("WidthShareQ2B", [
    ("        public bool SidebarOverPage => _sidebarOverPage;",
     "        public bool SidebarOverPage => _sidebarOverPage && !SidebarHasRoom();"),
    ("        public int SidebarWidth => SidebarBeside() > 0 || _sidebarOverPage ? _sidebarWidth : 0;",
     "        public int SidebarWidth => SidebarBeside() > 0 || SidebarOverPage ? _sidebarWidth : 0;"),
    (NL.join(["            if (SidebarHasRoom())", "                _sidebarOverPage = false;"]),
     "            // The sheet keeps its own state, as Supabase's openMobile does."),
])

variant("WidthShareQ3A", [
    ("        private readonly int _sidebarWidth;", "        private int _sidebarWidth;"),
    ("        private int ActivityPanel()",
     NL.join([
        "        public void DragSidebar(int width)",
        "        {",
        "            if (SidebarBeside() == 0)",
        "                throw new InvalidOperationException(\"The sidebar is not beside the page, so it has no edge to drag.\");",
        "            long widest = (long)_width - SidePane() - ActivityPanel() - WindowSizes.PageFloor;",
        "            _sidebarWidth = (int)Math.Max(1, Math.Min(width, widest));",
        "            Settle();",
        "        }",
        "",
        "        private int ActivityPanel()"])),
])
