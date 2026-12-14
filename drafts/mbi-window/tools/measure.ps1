param(
  [Parameter(Mandatory = $true)][string]$Action,
  [string]$Name = 'shot',
  [string]$Png = '',
  [int]$Row = -1,
  [int]$Col = -1,
  [int]$From = 0,
  [int]$To = -1,
  [int]$Tol = 6,
  [int]$Width = 0,
  [int]$Height = 0,
  [string]$Out = '.'
)
# Captures the Claude window alone (PrintWindow), reads its placement, resizes it and
# restores it. Sends no keys or clicks to the app. Coordinates are physical pixels.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
if (-not ('MeasureW' -as [type])) {
Add-Type -ReferencedAssemblies System.Drawing -TypeDefinition @'
using System;
using System.Text;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
public static class MeasureW {
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [StructLayout(LayoutKind.Sequential)] public struct POINT { public int X, Y; }
  [StructLayout(LayoutKind.Sequential)] public struct WINDOWPLACEMENT { public int length; public int flags; public int showCmd; public POINT ptMin; public POINT ptMax; public RECT rcNormal; }
  [DllImport("user32.dll")] static extern IntPtr SetThreadDpiAwarenessContext(IntPtr ctx);
  [DllImport("user32.dll")] static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] static extern bool GetClientRect(IntPtr h, out RECT r);
  [DllImport("dwmapi.dll")] static extern int DwmGetWindowAttribute(IntPtr h, int attr, out RECT r, int size);
  [DllImport("user32.dll")] static extern bool PrintWindow(IntPtr h, IntPtr hdc, uint flags);
  [DllImport("user32.dll")] static extern bool GetWindowPlacement(IntPtr h, ref WINDOWPLACEMENT p);
  [DllImport("user32.dll")] static extern bool SetWindowPlacement(IntPtr h, ref WINDOWPLACEMENT p);
  [DllImport("user32.dll")] static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int cx, int cy, uint flags);
  [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] static extern uint GetDpiForWindow(IntPtr h);
  static void Aware() { SetThreadDpiAwarenessContext(new IntPtr(-4)); }

  public static string Info(IntPtr h) {
    Aware();
    RECT wr, cr, ef; GetWindowRect(h, out wr); GetClientRect(h, out cr);
    DwmGetWindowAttribute(h, 9, out ef, Marshal.SizeOf(typeof(RECT)));
    WINDOWPLACEMENT p = new WINDOWPLACEMENT(); p.length = Marshal.SizeOf(typeof(WINDOWPLACEMENT)); GetWindowPlacement(h, ref p);
    return string.Format("dpi={0} showCmd={1} window={2},{3},{4},{5} frame={6},{7},{8},{9} frameSize={10}x{11} client={12}x{13} normal={14},{15},{16},{17}",
      GetDpiForWindow(h), p.showCmd, wr.L, wr.T, wr.R, wr.B, ef.L, ef.T, ef.R, ef.B, ef.R - ef.L, ef.B - ef.T, cr.R, cr.B,
      p.rcNormal.L, p.rcNormal.T, p.rcNormal.R, p.rcNormal.B);
  }

  public static string Placement(IntPtr h) {
    Aware();
    WINDOWPLACEMENT p = new WINDOWPLACEMENT(); p.length = Marshal.SizeOf(typeof(WINDOWPLACEMENT)); GetWindowPlacement(h, ref p);
    return string.Format("{0} {1} {2} {3} {4} {5}", p.flags, p.showCmd, p.rcNormal.L, p.rcNormal.T, p.rcNormal.R, p.rcNormal.B);
  }

  public static string Restore(IntPtr h, int flags, int showCmd, int l, int t, int r, int b) {
    Aware();
    WINDOWPLACEMENT p = new WINDOWPLACEMENT(); p.length = Marshal.SizeOf(typeof(WINDOWPLACEMENT)); GetWindowPlacement(h, ref p);
    p.flags = flags; p.showCmd = showCmd; p.rcNormal.L = l; p.rcNormal.T = t; p.rcNormal.R = r; p.rcNormal.B = b;
    return SetWindowPlacement(h, ref p) ? "restored" : "restore failed";
  }

  public static string Resize(IntPtr h, int w, int hgt) {
    Aware();
    ShowWindow(h, 9); // SW_RESTORE, so a maximized window can take a size
    RECT wr; GetWindowRect(h, out wr);
    bool ok = SetWindowPos(h, IntPtr.Zero, wr.L, wr.T, w, hgt, 0x0004 | 0x0010); // NOZORDER | NOACTIVATE
    return ok ? "resized" : "resize failed";
  }

  public static string Capture(IntPtr h, string path) {
    Aware();
    RECT wr, ef; GetWindowRect(h, out wr);
    DwmGetWindowAttribute(h, 9, out ef, Marshal.SizeOf(typeof(RECT)));
    int w = wr.R - wr.L, hgt = wr.B - wr.T;
    using (Bitmap bmp = new Bitmap(w, hgt, PixelFormat.Format32bppArgb)) {
      using (Graphics g = Graphics.FromImage(bmp)) {
        IntPtr hdc = g.GetHdc();
        bool ok = PrintWindow(h, hdc, 2); // PW_RENDERFULLCONTENT
        g.ReleaseHdc(hdc);
        if (!ok) return "PrintWindow failed";
      }
      int ox = Math.Max(0, ef.L - wr.L), oy = Math.Max(0, ef.T - wr.T);
      int ew = Math.Min(ef.R - ef.L, w - ox), eh = Math.Min(ef.B - ef.T, hgt - oy);
      using (Bitmap crop = bmp.Clone(new Rectangle(ox, oy, ew, eh), bmp.PixelFormat)) { crop.Save(path, ImageFormat.Png); }
      return string.Format("saved {0}x{1} (window {2}x{3}, frame offset {4},{5})", ew, eh, w, hgt, ox, oy);
    }
  }

  // The window's visible frame as a bitmap, for watching it change.
  public static Bitmap Grab(IntPtr h) {
    Aware();
    RECT wr, ef; GetWindowRect(h, out wr);
    DwmGetWindowAttribute(h, 9, out ef, Marshal.SizeOf(typeof(RECT)));
    int w = wr.R - wr.L, hgt = wr.B - wr.T;
    Bitmap bmp = new Bitmap(w, hgt, PixelFormat.Format32bppArgb);
    using (Graphics g = Graphics.FromImage(bmp)) { IntPtr hdc = g.GetHdc(); PrintWindow(h, hdc, 2); g.ReleaseHdc(hdc); }
    int ox = Math.Max(0, ef.L - wr.L), oy = Math.Max(0, ef.T - wr.T);
    int ew = Math.Min(ef.R - ef.L, w - ox), eh = Math.Min(ef.B - ef.T, hgt - oy);
    Bitmap crop = bmp.Clone(new Rectangle(ox, oy, ew, eh), bmp.PixelFormat);
    bmp.Dispose();
    return crop;
  }

  // Share of sampled pixels (every 12th in each direction) that differ between two frames.
  public static double Change(Bitmap a, Bitmap b) {
    if (a.Width != b.Width || a.Height != b.Height) return 1.0;
    int n = 0, d = 0;
    for (int y = 0; y < a.Height; y += 12) for (int x = 0; x < a.Width; x += 12) { n++; if (Diff(a.GetPixel(x, y), b.GetPixel(x, y)) > 24) d++; }
    return n == 0 ? 0 : (double)d / n;
  }

  static int Diff(Color a, Color b) { return Math.Abs(a.R - b.R) + Math.Abs(a.G - b.G) + Math.Abs(a.B - b.B); }

  // Runs of near-equal colour along one row (row >= 0) or one column (col >= 0).
  public static string Runs(string path, int row, int col, int from, int to, int tol) {
    using (Bitmap bmp = new Bitmap(path)) {
      bool horiz = row >= 0;
      int len = horiz ? bmp.Width : bmp.Height;
      if (to < 0 || to >= len) to = len - 1;
      StringBuilder sb = new StringBuilder();
      sb.AppendFormat("image {0}x{1}; {2} {3}, from {4} to {5}\n", bmp.Width, bmp.Height, horiz ? "row" : "col", horiz ? row : col, from, to);
      Color first = horiz ? bmp.GetPixel(from, row) : bmp.GetPixel(col, from);
      int start = from;
      for (int i = from + 1; i <= to + 1; i++) {
        bool end = i > to;
        Color c = end ? Color.Empty : (horiz ? bmp.GetPixel(i, row) : bmp.GetPixel(col, i));
        if (end || Diff(c, first) > tol) {
          sb.AppendFormat("{0,5}-{1,-5} len {2,-5} #{3:X2}{4:X2}{5:X2}\n", start, i - 1, i - start, first.R, first.G, first.B);
          start = i; first = c;
        }
      }
      return sb.ToString();
    }
  }
}
'@
}
$proc = Get-Process -Name claude -ErrorAction SilentlyContinue | Where-Object { $_.MainWindowHandle -ne 0 } | Select-Object -First 1
if (-not $proc) { throw 'No Claude window found' }
$h = $proc.MainWindowHandle
New-Item -ItemType Directory -Force -Path $Out | Out-Null
$saved = Join-Path $Out 'placement.txt'
switch ($Action) {
  'info'    { [MeasureW]::Info($h) }
  'save'    { if (Test-Path $saved) { "kept existing: $(Get-Content $saved)" } else { [MeasureW]::Placement($h) | Set-Content -Encoding ascii $saved; "saved: $(Get-Content $saved)" } }
  'restore' { $v = (Get-Content $saved).Split(' ') | ForEach-Object { [int]$_ }; [MeasureW]::Restore($h, $v[0], $v[1], $v[2], $v[3], $v[4], $v[5]) }
  'resize'  { [MeasureW]::Resize($h, $Width, $Height); Start-Sleep -Milliseconds 700; [MeasureW]::Info($h) }
  'capture' { Start-Sleep -Milliseconds 300; $p = Join-Path $Out "$Name.png"; [MeasureW]::Capture($h, $p); $p }
  'runs'    { [MeasureW]::Runs($Png, $Row, $Col, $From, $To, $Tol) }
  'watch'   {
    # Saves a frame whenever the window changes by more than 3% of sampled pixels, for $Width seconds.
    $last = $null; $k = 0; $end = (Get-Date).AddSeconds($Width)
    while ((Get-Date) -lt $end) {
      $b = [MeasureW]::Grab($h)
      $ch = if ($last) { [MeasureW]::Change($last, $b) } else { 1.0 }
      if ($ch -gt 0.03) {
        $k++; $f = Join-Path $Out ("{0}-{1:D2}.png" -f $Name, $k)
        $b.Save($f, [System.Drawing.Imaging.ImageFormat]::Png)
        "{0:HH:mm:ss.f} saved {1} change={2:P1} size={3}x{4}" -f (Get-Date), (Split-Path $f -Leaf), $ch, $b.Width, $b.Height
        if ($last) { $last.Dispose() }; $last = $b
      } else { $b.Dispose() }
      Start-Sleep -Milliseconds 700
    }
    "done: $k frames"
  }
  default   { throw "unknown action $Action" }
}
