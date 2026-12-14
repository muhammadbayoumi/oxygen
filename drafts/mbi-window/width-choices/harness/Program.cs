using System;
using System.Collections.Generic;
using System.Text;
using mbi.window.core;

static class Program
{
    static readonly StringBuilder Out = new StringBuilder();

    static void Frame(string q, string opt, string seq, string step, dynamic w)
    {
        Out.Append("{\"q\":\"" + q + "\",\"opt\":\"" + opt + "\",\"seq\":\"" + seq + "\",\"step\":\"" + step + "\"");
        Out.Append(",\"width\":" + (int)w.Width + ",\"sidebar\":" + (int)w.SidebarWidth);
        Out.Append(",\"over\":" + ((bool)w.SidebarOverPage ? "true" : "false"));
        Out.Append(",\"page\":" + (int)w.PageWidth + ",\"pane\":" + (int)w.SidePaneWidth + ",\"activity\":" + (int)w.ActivityPanelWidth);
        Out.Append(",\"modeSwitch\":" + ((bool)w.ShowsModeSwitch ? "true" : "false") + "}\n");
    }

    static void Main()
    {
        var q1 = new List<KeyValuePair<string, Func<int, int, int, dynamic>>> {
            new KeyValuePair<string, Func<int, int, int, dynamic>>("head", (a, b, c) => new WidthShare(a, b, c)),
            new KeyValuePair<string, Func<int, int, int, dynamic>>("A", (a, b, c) => new WidthShareQ1A(a, b, c)) };
        foreach (var o in q1)
        {
            dynamic w = o.Value(1100, 420, 280);
            w.OpenActivityPanel();
            foreach (int x in new[] { 1100, 1060, 1059, 1040, 1039, 900 }) { w.Resize(x); Frame("q1", o.Key, "narrowing", x.ToString(), w); }
        }

        var q2 = new List<KeyValuePair<string, Func<int, int, int, dynamic>>> {
            new KeyValuePair<string, Func<int, int, int, dynamic>>("head", (a, b, c) => new WidthShare(a, b, c)),
            new KeyValuePair<string, Func<int, int, int, dynamic>>("A", (a, b, c) => new WidthShareQ2A(a, b, c)),
            new KeyValuePair<string, Func<int, int, int, dynamic>>("B", (a, b, c) => new WidthShareQ2B(a, b, c)) };
        foreach (var o in q2)
        {
            dynamic w = o.Value(1280, 280, 280);
            w.ToggleSidebar(); Frame("q2", o.Key, "opened", "1280 turned off", w);
            w.Resize(700); Frame("q2", o.Key, "opened", "700", w);
            w.ToggleSidebar(); Frame("q2", o.Key, "opened", "700 opened over the page", w);
            w.Resize(1280); Frame("q2", o.Key, "opened", "1280 again", w);
            w.Resize(700); Frame("q2", o.Key, "opened", "700 again", w);

            dynamic v = o.Value(1280, 280, 280);
            Frame("q2", o.Key, "closed", "1280 on", v);
            v.Resize(700); Frame("q2", o.Key, "closed", "700", v);
            v.ToggleSidebar(); Frame("q2", o.Key, "closed", "700 opened over the page", v);
            v.ToggleSidebar(); Frame("q2", o.Key, "closed", "700 closed again", v);
            v.Resize(1280); Frame("q2", o.Key, "closed", "1280 again", v);
        }

        {
            dynamic a = new WidthShareQ3A(1280, 280, 400);
            Frame("q3", "A", "closed", "1280", a);
            a.DragSidebar(1200); Frame("q3", "A", "closed", "dragged to 1200", a);
            dynamic b = new WidthShareQ3A(1280, 280, 400);
            b.OpenSidePane(); Frame("q3", "A", "pane", "1280 side pane 400", b);
            b.DragSidebar(1200); Frame("q3", "A", "pane", "dragged to 1200", b);
            dynamic h = new WidthShare(1280, 280, 400);
            Frame("q3", "B", "closed", "1280", h);
            h.OpenSidePane(); Frame("q3", "B", "pane", "1280 side pane 400", h);
        }
        Console.Write(Out.ToString());

        foreach (var o in q1)
        {
            int flicker = 0, first = 0, last = 0, floorBreaks = 0, sumBreaks = 0, panelFlicker = 0;
            for (int s = 1; s <= 1500; s++)
            {
                dynamic w = o.Value(2400, s, 280);
                w.OpenActivityPanel();
                bool wasShown = false, returned = false, started = false, panelWas = false, panelBack = false;
                for (int x = 2400; x >= 0; x--)
                {
                    w.Resize(x);
                    bool shown = (int)w.SidebarWidth > 0 && !(bool)w.SidebarOverPage;
                    if (started && shown && !wasShown) returned = true;
                    bool panel = (int)w.ActivityPanelWidth > 0; if (started && panel && !panelWas) panelBack = true; panelWas = panel; wasShown = shown; started = true;
                    if (x >= 600 && (int)w.PageWidth < 320) floorBreaks++;
                    int beside = shown ? (int)w.SidebarWidth : 0;
                    if (beside + (int)w.PageWidth + (int)w.SidePaneWidth + (int)w.ActivityPanelWidth != x) sumBreaks++;
                }
                if (returned) { flicker++; if (first == 0) first = s; last = s; } if (panelBack) panelFlicker++;
            }
            Console.WriteLine("# q1 " + o.Key + ": sidebar widths that hide and come back while narrowing: " + flicker
                + (flicker > 0 ? " (" + first + " to " + last + ")" : "") + "; panel hides and comes back: " + panelFlicker + "; floor breaks at 600+: " + floorBreaks + "; sum breaks: " + sumBreaks);
        }

        int differ = 0, firstDiffer = 0, lastDiffer = 0;
        for (int s = 1; s <= 1500; s++)
        {
            var h = new WidthShare(2400, s, 280); h.OpenActivityPanel();
            var a = new WidthShareQ1A(2400, s, 280); a.OpenActivityPanel();
            bool d = false;
            for (int x = 2400; x >= 0 && !d; x--)
            {
                h.Resize(x); a.Resize(x);
                d = h.SidebarWidth != a.SidebarWidth || h.PageWidth != a.PageWidth || h.ActivityPanelWidth != a.ActivityPanelWidth;
            }
            if (d) { differ++; if (firstDiffer == 0) firstDiffer = s; lastDiffer = s; }
        }
        Console.WriteLine("# q1 head vs A: sidebar widths where any window differs: " + differ + (differ > 0 ? " (" + firstDiffer + " to " + lastDiffer + ")" : ""));
    }
}
